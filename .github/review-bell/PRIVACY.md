# Review bell: privacy

Review bell is a private script. Only its owner uses it, on the owner's own
Gmail account.

- It reads the headers of new mails (sender, subject, message ID and GitHub's
  notification headers). It cannot read the text of a mail or its attachments.
- When GitHub reports a review, comment or mention in one public repository, it
  writes the pull request's number, the GitHub name of the author and the kind
  of event on a public pull request of this fork. Nothing from other mails
  leaves the script.
- It keeps one number, Gmail's bookmark of the last mail looked at. It keeps no
  mail, and it shares nothing with anyone else.
