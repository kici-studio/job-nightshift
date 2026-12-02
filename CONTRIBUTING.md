# Contributing

Thanks for helping. Job Nightshift is run by one person, so small, focused pull requests are easiest to review.

## Ground rules

- **No personal data, ever.** Not in code, issues, pull requests, test pages or screenshots. Use the sample identity (Alex Sample, `@example.com`) and fictional companies. Redact logs before you paste them.
- **Code and data are separate.** The repository holds code, templates and sample data. A user's answers, resumes and records live in their own data folder and are never committed.
- **English only** in code, comments, docs and commit messages. Interface strings are translated through the strings table, not in code.
- **Standard-library Python.** Scripts run with the system Python 3.9 or later and no packages. The extension uses no build step.
- **No bot-check workarounds.** Pull requests that solve, bypass or disguise CAPTCHAs or bot detection are closed.

## Before you open a pull request

1. Enable the privacy hook once: `git config core.hooksPath .githooks`. Create your own denylist file outside the repository (see `scripts/privacy_scan.py`).
2. Run the tests: `python3 -m unittest discover -s tests` (once the code and its tests have moved in).
3. For an extension change, run the test pages: `node extension/tests/run-pages.mjs` (same).
4. Update the docs that describe what you changed.

## Site fixes

Every fix for a job site comes with a test page under `extension/tests/pages/` that reproduces the page's structure (element types, nesting, attributes) with no real values. Read the real page first; a test page built from a screenshot can pass while the real page fails. Name the site family, the symptom and the cause in the pull request.

## Question catalog

The catalog holds question meanings and wordings, never answers. A contribution adds a meaning (or a wording to an existing one) with:
- the patterns to match and to avoid,
- the field kinds it applies to,
- whether it is a red-flag question that must never be filled automatically.

## Reporting bugs

Use the issue templates. Include your OS, agent host, which modules are on, the steps and a redacted log. Security problems go through the Security tab, not issues.
