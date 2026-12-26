/**
 * Review bell, push version. Gmail announces new mail through Pub/Sub, which
 * calls doPost. If the mail is GitHub's word of a review, comment or mention in
 * UPSTREAM, one line goes on the bell pull request in Kris's fork.
 *
 * Reads mail headers only (scope gmail.metadata), never the text of a mail.
 * Script property GITHUB_TOKEN: fine-grained token, only the fork,
 * permission "Pull requests: read and write".
 */
const UPSTREAM = 'DenisSergeevitch/whales2human';
const BELL = 'Tenischev/whales2human';
const BELL_PR = 1;
const ME = 'Tenischev';
const TOPIC = 'projects/review-bell/topics/new-mail';
const GMAIL = 'https://gmail.googleapis.com/gmail/v1/users/me/';

/** Run once by hand: connects Gmail and sets the daily renewal. */
function setUp() {
  renew();
  ScriptApp.getProjectTriggers().forEach((t) => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('renew').timeBased().everyDays(1).atHour(4).create();
}

/** Google ends the connection after 7 days, so it is renewed daily. */
function renew() {
  const answer = gmail_('watch', { topicName: TOPIC, labelIds: ['INBOX'], labelFilterBehavior: 'INCLUDE' });
  const store = PropertiesService.getScriptProperties();
  if (!store.getProperty('HISTORY')) store.setProperty('HISTORY', answer.historyId);
  console.log('connected until ' + new Date(Number(answer.expiration)).toISOString());
}

/** Called by Pub/Sub. What it is sent is not trusted, it only says "look now". */
function doPost() {
  const lock = LockService.getScriptLock();
  lock.waitLock(30000);
  try {
    ringForNewMail_();
  } finally {
    lock.releaseLock();
  }
  return HtmlService.createHtmlOutput('ok');
}

function ringForNewMail_() {
  const store = PropertiesService.getScriptProperties();
  const from = store.getProperty('HISTORY');
  const ids = new Set();
  let latest = from;
  let page = '';
  do {
    let part;
    try {
      part = gmail_('history?historyTypes=messageAdded&startHistoryId=' + from + (page && '&pageToken=' + page));
    } catch (e) {
      if (e.status !== 404) throw e; // 404: the bookmark is too old, start afresh
      store.setProperty('HISTORY', gmail_('profile').historyId);
      ring_(['- some mails may have been missed, look at all open pull requests once']);
      return;
    }
    (part.history || []).forEach((h) => (h.messagesAdded || []).forEach((m) => ids.add(m.message.id)));
    latest = part.historyId;
    page = part.nextPageToken || '';
  } while (page);

  const lines = [...ids].map(describe_).filter(Boolean);
  if (lines.length) ring_(lines);
  store.setProperty('HISTORY', latest); // only after ringing, so a failure is tried again
}

/** One line for a mail that matters, else null. */
function describe_(id) {
  let mail;
  try {
    mail = gmail_('messages/' + id + '?format=metadata');
  } catch (e) {
    if (e.status === 404) return null; // deleted meanwhile
    throw e;
  }
  const head = {};
  mail.payload.headers.forEach((h) => (head[h.name.toLowerCase()] = h.value));
  return lineFor(head);
}

function lineFor(head) {
  if (!/<notifications@github\.com>/.test(head['from'] || '')) return null;
  const about = (head['message-id'] || '').match(/^<([^/]+\/[^/]+)\/(pull|issues)\/(\d+)(?:\/([^@]*))?@github\.com>$/);
  if (!about || about[1].toLowerCase() !== UPSTREAM.toLowerCase()) return null;
  const reason = head['x-github-reason'] || '';
  const sender = (head['x-github-sender'] || 'unknown').replace(/[^\w\-\[\]]/g, '');
  if (reason === 'push' || sender.toLowerCase() === ME.toLowerCase()) return null;
  // In code marks: no link back upstream and nobody gets notified.
  const url = 'https://github.com/' + UPSTREAM + '/' + about[2] + '/' + about[3];
  const what = (about[4] || 'opened').replace(/[^\w\/]/g, '');
  return '- `' + about[3] + '`, by `' + sender + '`, `' + what + '`, reason `' + reason.replace(/\W/g, '') + '`: `' + url + '`';
}

function ring_(lines) {
  const token = PropertiesService.getScriptProperties().getProperty('GITHUB_TOKEN');
  fetch_('https://api.github.com/repos/' + BELL + '/issues/' + BELL_PR + '/comments', token,
    { body: 'New upstream:\n\n' + lines.join('\n') });
}

function gmail_(path, body) {
  return fetch_(GMAIL + path, ScriptApp.getOAuthToken(), body);
}

function fetch_(url, token, body) {
  const options = { headers: { Authorization: 'Bearer ' + token }, muteHttpExceptions: true };
  if (body) {
    options.method = 'post';
    options.contentType = 'application/json';
    options.payload = JSON.stringify(body);
  }
  const answer = UrlFetchApp.fetch(url, options);
  const status = answer.getResponseCode();
  if (status >= 300) {
    const error = new Error(url.split('?')[0] + ' answered ' + status);
    error.status = status;
    throw error;
  }
  return JSON.parse(answer.getContentText());
}
