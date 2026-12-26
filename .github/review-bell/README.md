# Review bell

The pull request from this branch stays open and is never merged. A comment on
it wakes Claude.

`google/` is the Apps Script that rings it: Gmail announces a new mail, the
script looks at its headers, and if GitHub wrote about a review, comment or
mention upstream, it leaves one line on the pull request. No timer is involved,
except that the connection to Gmail is renewed once a day.
