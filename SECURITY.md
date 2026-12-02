# Security

Job Nightshift handles personal data: resumes, application answers and, if you turn the modules on, verification codes. Please report problems privately.

## How to report

Use **Report a vulnerability** on the repository's Security tab (GitHub private vulnerability reporting). Do not open a public issue, and do not include your own personal data in the report; describe the problem with sample values.

You should get a first reply within 7 days. This is a one-person project, so a fix may take longer; the report stays private until a fix is released.

## What counts

- Personal data leaving the user's machine or data folder: answers, resume text, receipts, personalised links, codes.
- A path where answers or saved logins reach a model's context or a log.
- Credential handling: anything that types, stores or prints a password, token or code where it should not.
- Mail access beyond the stated limits (newest verification email from that site, within 15 minutes, code or link only, nothing changed).
- Anything that submits an application outside the configured tier and checks, or submits the same role twice.
- Any code that solves, bypasses or hides from a CAPTCHA or bot check. These are removed, not fixed.
- The native helper accepting messages from an extension other than the one registered, or reading files outside its data folder.

## What does not count

- A job site blocking or rate-limiting the tool. That is expected; see the disclaimer in the README.
- Problems in a site's own page. Open a site adapter request instead.

## Supported versions

Only the latest commit on `main` is supported.
