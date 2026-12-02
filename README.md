# Job Nightshift

> It works the night shift. You review one page over coffee.

Job Nightshift is a set of AI agents that find, screen and prepare job applications overnight on your own machine. It saves you hours of repetitive work, screens roles the way you would, and only asks for you where a person's judgment is really needed.

🚧 **Status: in development.** The workflow runs every night in a private setup and is being moved here piece by piece. Claims not yet backed by numbers are marked *(in progress)*.

<p align="center"><img src="assets/night-timeline.svg" alt="One night: the agent searches, applies and checks overnight; you review one page in the morning; the agent submits what you approved" width="100%"></p>

## Why it is different

<table>
<tr>
<td width="50%" valign="top">
<img src="assets/icons/funnel.svg" width="36" alt="">
<h3>1. It screens like you would</h3>
Every job description is read and checked against your rules, such as sponsorship, years of experience, location and role family. Roles are ranked by how well they match you, by deadline and by how recently they were posted. Only a small share go forward, each placed in a tier: routine, needs a resume adjustment, or needs you first.
</td>
<td width="50%" valign="top">
<img src="assets/icons/arrows-clockwise.svg" width="36" alt="">
<h3>2. It learns from its own failures</h3>
Every stop is logged with the error, the evidence, the cause and how sure that cause is. Before each run the agent reads that log and avoids known failures, and a separate model reviews the work independently. A fix counts only after a real run shows it working.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/icons/user-check.svg" width="36" alt="">
<h3>3. You only step in where judgment matters</h3>
One morning page groups every role by who must act next. Human-only steps (new accounts, passwords, SMS codes, CAPTCHAs) are batched into one pass. Automatic submission is off until you turn it on, and after you approve, the agent picks up your decisions with no further clicks.
</td>
<td width="50%" valign="top">
<img src="assets/icons/link.svg" width="36" alt="">
<h3>4. Every resume line has a source</h3>
For each job it reads the job description's keywords and picks the closest lines from your own bullet library. A new sentence must trace back to facts you already have, and nothing is saved until you approve it on a review page that shows old and new text with the reason.
</td>
</tr>
</table>

<p align="center"><img src="assets/roles.svg" alt="Three roles: the working agent reads its own log (18 to 1 failures after one fix); another model checks the work (12 of 12 errors found and fixed); you decide and verify (1 page each morning)" width="100%"></p>

### The morning page

<p align="center"><img src="assets/review-page.png" alt="The morning review page, rendered from fictional sample data" width="100%"></p>
<p align="center"><sub>Rendered from fictional sample data.</sub></p>

## It never invents an answer

- **Answers come only from a whitelist you approved.** A question it does not recognise stays blank and comes to you once.
- **It knows when two questions mean the same thing.** Each kind of question is stored as a meaning with its many wordings, so an answer you gave once is reused wherever the same question appears in different words.

## More of what it does

| Feature | In one line |
|---|---|
| **Per-site form handling** | A browser extension fills forms from your approved answers, with a handler for each site family (Workday, iCIMS, Greenhouse, Oracle Cloud, SmartRecruiters) and a generic fallback |
| **Email verification, narrowly** | If you turn it on, it reads only the newest verification email from that site within 15 minutes and uses only its code or link |
| **Every file can be traced** | Your approved resume is never renamed or changed |
| **Filled is not applied** | An application counts only with a saved receipt and the exact PDF that was uploaded |
| **Job alerts as a source** | It can read job alerts from your own mailbox to find roles |
| **International students** | Explicit sponsorship rules |
| **Two lanes and a watchdog** | A search lane only finds and screens roles |
| **Cost under control** | Each lane hands off to a fresh chat at a fixed size, scripts do what scripts can, and cheaper models do simple checks |
| **Fits your machine** | Optional resource guard and tab limits, off by default |
| **Your data stays local** | Resumes, answers, records and logins live in a folder on your machine |

<details>
<summary><b>Details for each feature</b></summary>

- **Per-site form handling.** A browser extension fills forms from your approved answers, with a handler for each site family (Workday, iCIMS, Greenhouse, Oracle Cloud, SmartRecruiters) and a generic fallback. Each fix comes with a test page.
- **Email verification, narrowly.** If you turn it on, it reads only the newest verification email from that site within 15 minutes and uses only its code or link. Nothing else in your mailbox is opened or changed.
- **Every file can be traced.** Your approved resume is never renamed or changed; each application gets its own upload copy tied to the resume version and a hash, and the receipt points back to it.
- **Filled is not applied.** An application counts only with a saved receipt and the exact PDF that was uploaded. When it is unclear whether a submit went through, the role waits for you instead of being sent twice.
- **Job alerts as a source.** It can read job alerts from your own mailbox to find roles. *(in progress)*
- **International students.** Explicit sponsorship rules; employers with H-1B filing history rank higher.
- **Two lanes and a watchdog.** A search lane only finds and screens roles; an apply lane is the only one that touches forms. A script, not a model, decides when a lane needs a fresh chat, and the rules freeze before each night so the agent works to one set of rules until morning.
- **Cost under control.** Each lane hands off to a fresh chat at a fixed size, scripts do what scripts can, and cheaper models do simple checks. It runs on your own Claude Code or Codex subscription.
- **Fits your machine.** Optional resource guard and tab limits, off by default; the setup step looks at your machine and suggests values.
- **Your data stays local.** Resumes, answers, records and logins live in a folder on your machine.

</details>

## How a night runs

```mermaid
flowchart LR
    S[Search lane<br/>find and screen roles]:::agent --> M[Match resume]:::agent
    M --> A[Apply lane<br/>fill and check forms]:::agent
    A --> P[Morning review page]:::you
    P -->|your decisions| A
    A --> R[Receipts]:::agent
    classDef agent fill:#2a78d6,stroke:#1d5aa6,color:#ffffff
    classDef you fill:#d9692a,stroke:#b3541f,color:#ffffff
```

<sub>Blue: the agent. Orange: you.</sub>

Architecture and safety docs arrive with the code.

## Compared with hosted auto-apply services

| | Hosted auto-apply services (typical) | Job Nightshift |
|---|---|---|
| What you review | ⚠️ Varies: some send without review | ✅ One page of decisions before anything outside your rules is sent |
| Form answers | ⚠️ Generated by a model | ✅ Only from your approved whitelist |
| Human-only steps | ❔ Usually not stated | ✅ Always yours, batched into one pass |
| Proof | ⚠️ A status in the app | ✅ A receipt and the uploaded PDF |
| Where it runs | ☁️ The vendor's servers | ✅ Your own machine; open source (MIT) |

The left column describes what such services state on their own pages as of November 2026; individual products differ.

## Quick start (outline)

1. Install from this repository (plugin install for Claude Code is planned as one option).
2. Run the setup skill: it checks your machine, suggests settings and walks you through your answer whitelist.
3. Load the browser extension and install its native helper.
4. Try it on the sample data, then run one daytime session before any night run.

## Numbers from real use

| Measure | Value |
|---|---|
| Roles screened per night | `<RANGE>` |
| Share that goes forward | `<RANGE>` |
| Morning review time | `<MINUTES>` *(being measured)* |

## Safety and limits

- It never solves or bypasses a CAPTCHA, never creates an account or types a new password, and never messages anyone in your name.
- A daily cap limits automatic submissions when you turn them on.
- Automating job applications may break some websites' terms of service. You are responsible for how you use it.

## Credits

Icons: [Phosphor](https://phosphoricons.com) (MIT). Illustrations: [Open Peeps](https://www.openpeeps.com) by Pablo Stanley (CC0), via DiceBear.

## License

[MIT](LICENSE)
