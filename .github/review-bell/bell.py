"""Ring when someone answers our pull requests upstream, or mentions us there.

Looks at the upstream repository through the public API and leaves one comment
on the bell pull request of this fork for whatever is new. The comment holds
only kind, author, number and address, never the text that was written, and
everything stands in code marks so that GitHub makes no link back upstream.

What was rung before is read from the bell's own comments, so a late or missed
run loses nothing within WINDOW.
"""
import datetime as dt
import json
import os
import re
import urllib.parse
import urllib.request

UPSTREAM = "DenisSergeevitch/whales2human"
WHO = "Tenischev"
WINDOW = dt.timedelta(hours=48)
API = "https://api.github.com"
FORK = os.environ["GITHUB_REPOSITORY"]
BELL = int(os.environ["BELL_PR"])


def call(path, data=None, **query):
    url = f"{API}/{path}" + ("?" + urllib.parse.urlencode(query) if query else "")
    request = urllib.request.Request(
        url,
        data=json.dumps(data).encode() if data is not None else None,
        headers={
            "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
            "Accept": "application/vnd.github+json",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as answer:
        return json.load(answer)


def pages(path, **query):
    page = 1
    while True:
        got = call(path, per_page=100, page=page, **query)
        yield from got
        if len(got) < 100:
            return
        page += 1


def is_us(item):
    return ((item.get("user") or {}).get("login") or "").lower() == WHO.lower()


def names_us(item):
    pattern = rf"(?<![\w/-])@{re.escape(WHO)}(?![\w-])"
    return re.search(pattern, item.get("body") or "", re.I) is not None


def find(since):
    """All events after `since` that concern us: (key, kind, author, number, url)."""
    up = f"repos/{UPSTREAM}"
    ours = {i["number"]: i for i in pages(f"{up}/issues", creator=WHO, state="open")}
    for i in pages(f"{up}/issues", creator=WHO, state="all", since=since):
        ours[i["number"]] = i
    naming = {}
    for page in range(1, 11):  # search serves at most 1,000 results
        got = call(
            "search/issues",
            q=f"repo:{UPSTREAM} mentions:{WHO} updated:>={since}",
            per_page=100,
            page=page,
        )["items"]
        naming.update((i["number"], i) for i in got)
        if len(got) < 100:
            break

    found = []

    def add(key, kind, item, number):
        author = (item.get("user") or {}).get("login") or "ghost"
        found.append((key, kind, author, number, item["html_url"]))

    for number, item in ours.items():
        closed = item.get("closed_at")
        if closed and closed >= since:
            merged = (item.get("pull_request") or {}).get("merged_at")
            found.append((f"closed-{number}-{closed}", "merged" if merged else "closed",
                          "-", number, item["html_url"]))
    for number, item in naming.items():
        if item["created_at"] >= since and not is_us(item) and names_us(item):
            add(f"opened-{number}", "mention in a description", item, number)

    for number in ours.keys() | naming.keys():
        item = ours.get(number) or naming[number]
        if "pull_request" not in item:
            continue
        for review in pages(f"{up}/pulls/{number}/reviews"):
            if (review.get("submitted_at") or "") < since or is_us(review):
                continue
            if number in ours or names_us(review):
                state = review["state"].lower().replace("_", " ")
                add(f"review-{review['id']}", f"review: {state}", review, number)

    for path, label, field in (
        ("issues/comments", "comment", "issue_url"),
        ("pulls/comments", "comment on a line", "pull_request_url"),
    ):
        for comment in pages(f"{up}/{path}", since=since):
            if comment["created_at"] < since or is_us(comment):
                continue
            number = int(comment[field].rsplit("/", 1)[1])
            if number in ours or names_us(comment):
                add(f"{label.replace(' ', '-')}-{comment['id']}", label, comment, number)
    return found


def main():
    bell = call(f"repos/{FORK}/issues/{BELL}")
    now = dt.datetime.now(dt.timezone.utc)
    since = os.environ.get("SINCE") or max(
        bell["created_at"], (now - WINDOW).strftime("%Y-%m-%dT%H:%M:%SZ")
    )
    rung = set()
    for comment in pages(f"repos/{FORK}/issues/{BELL}/comments", since=since):
        rung.update(re.findall(r"<!-- rung (\S+) -->", comment["body"] or ""))

    new = [event for event in find(since) if event[0] not in rung]
    print(f"since {since}: {len(new)} new, {len(rung)} rung before")
    if not new:
        return
    lines = ["New upstream:", ""]
    for key, kind, author, number, url in sorted(new, key=lambda e: e[3]):
        lines.append(f"- {kind}, `{number}`, by `{author}`: `{url}` <!-- rung {key} -->")
    call(f"repos/{FORK}/issues/{BELL}/comments", data={"body": "\n".join(lines)})
    print("\n".join(lines))


if __name__ == "__main__":
    main()
