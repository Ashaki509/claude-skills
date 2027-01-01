# Claude Skills for Delivery Leaders

**40 skills and 10 workflows, in 6 plugins,** for the people who get things delivered: program managers, project managers, PMO leaders and engineering delivery leads. Free to use and change under the MIT license.

A skill is a set of instructions that Claude loads on its own when a task matches it. A workflow chains several skills to finish a bigger job. You stop re-explaining the same work in every chat: you ask for it, and Claude already knows how it should be done.

Every skill follows the same rule: **AI drafts, you decide.** Nothing is sent, posted or created without your yes.

---

## Start here

| You want to | Say or type | Plugin |
| --- | --- | --- |
| Get a new program off the ground | `/start-program` | delivery-planning |
| Get the weekly report done, risks included | `/weekly-status` | delivery-control |
| Decide whether you're ready to launch | `/launch-check` | delivery-control |
| Move a decision that has stalled | `/unstick-decision` | delivery-influence |
| Get a new proposal approved | `/win-approval` | delivery-influence |
| Prepare a steering committee | `/steering-prep` | delivery-comms |
| Take a problem up a level | `/escalate` | delivery-comms |
| Start or reset a PMO | `/stand-up-pmo` | delivery-pmo |
| Settle a pile of project requests | `/review-intake` | delivery-pmo |
| Coach someone on their update | `/coach-update` | delivery-team |

In the `/` menu, each workflow shows with its plugin's name, such as `/delivery-planning:start-program`. Start typing and pick it from the list.

Plain words work too: "prep me for my steering committee on Thursday" or "my proposal got a yes three weeks ago and nothing has happened."

---

## Install

### In the Claude apps (web and desktop)

![Animated drawing of the install steps: open Plugins, select Add and then Add marketplace, enter Ashaki509/claude-skills, add the plugins you want, then type a slash to pick a workflow.](docs/images/install-steps.gif)

1. Open **Plugins** in the sidebar, or go to claude.ai/plugins. If your sidebar says **Customize**, open it and choose the **Plugins** tab.
2. Select **Add**, then **Add marketplace**.
3. Enter `Ashaki509/claude-skills`.
4. Add the plugins you want. You don't need all six.

Once added, they also work in the Claude mobile app with the same account. Official guide: [Use plugins in Claude](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)

### In Claude Code

Add the marketplace once, then install what you need:

```
/plugin marketplace add Ashaki509/claude-skills
/plugin install delivery-planning@delivery-leader-skills
/plugin install delivery-control@delivery-leader-skills
/plugin install delivery-influence@delivery-leader-skills
/plugin install delivery-comms@delivery-leader-skills
/plugin install delivery-pmo@delivery-leader-skills
/plugin install delivery-team@delivery-leader-skills
```

### One skill at a time

Download a ZIP from the tables below. In the Claude apps, select **Plugins**, then **Add**, then **Upload plugin**, and choose the ZIP. Skills need code execution turned on in your Claude settings, and on Team and Enterprise plans an owner may need to turn skills on first.

### In other AI tools

The folders in `skills/` are plain text in the open SKILL.md format. Copy the ones you want into the skills folder of any tool that supports it.

---

## The plugins

### 1. delivery-planning

Planning and kickoff. **Workflow:** [`/start-program`](workflows/start-program/SKILL.md) goes from request to charter, milestones, capacity and kickoff.

| Skill | What it does | Best for | Download |
| --- | --- | --- | --- |
| [program-charter](skills/program-charter/SKILL.md) | Drafts or reviews a two-page charter and tests it for vague goals, missing baselines and unexplained dates. | Starting a program, or checking a charter before sign-off | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/program-charter.zip) |
| [milestone-plan](skills/milestone-plan/SKILL.md) | Builds verifiable milestones with range estimates, a critical path and visible buffer. Also finds out why dates keep slipping. | Realistic dates, and plans that keep moving | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/milestone-plan.zip) |
| [capacity-check](skills/capacity-check/SKILL.md) | Compares the work promised with the people available, finds the bottleneck and lays out the choices. | Saying yes or no to new work with numbers | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/capacity-check.zip) |
| [program-kickoff-prep](skills/program-kickoff-prep/SKILL.md) | Prepares the discovery call, completes the charter from the notes and outlines the kickoff deck. | The weeks between approval and kickoff | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/program-kickoff-prep.zip) |
| [program-kickoff-wrap](skills/program-kickoff-wrap/SKILL.md) | Turns a kickoff transcript into decisions, RAID entries, actions, open questions and a recap. | The hour after a kickoff | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/program-kickoff-wrap.zip) |

### 2. delivery-control

Risks, status and launch. **Workflows:** [`/weekly-status`](workflows/weekly-status/SKILL.md) checks risks and dependencies before it writes the report. [`/launch-check`](workflows/launch-check/SKILL.md) brings testing, risks and readiness together for the launch decision.

| Skill | What it does | Best for | Download |
| --- | --- | --- | --- |
| [raid-log](skills/raid-log/SKILL.md) | Builds, updates and reviews a log of risks, assumptions, issues and dependencies, with clear wording and consistent scores. | Risk logs that change what people do | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/raid-log.zip) |
| [program-dependency-check](skills/program-dependency-check/SKILL.md) | Finds cross-team dependencies with a nine-part checklist, rates each one red, amber or green, and tracks them in your work tracker or a Claude Sheet. | Starting a program, or asking what's blocking you | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/program-dependency-check.zip) |
| [status-report](skills/status-report/SKILL.md) | Sets the rating by rule, checks for reports that are green outside and red inside, and writes for executives, the team or partners. | Weekly and monthly reporting | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/status-report.zip) |
| [change-request](skills/change-request/SKILL.md) | Prices a change across scope, dates, cost and other teams, then drafts the decision with options. | Scope creep and "can we just add" | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/change-request.zip) |
| [uat-test-script-builder](skills/uat-test-script-builder/SKILL.md) | Turns a PRD, spec, chat thread or design link into a UAT test script with test cases, coverage and a feedback log. | User acceptance testing and sign-off | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/uat-test-script-builder.zip) |
| [launch-readiness](skills/launch-readiness/SKILL.md) | Builds a go/no-go checklist, tests it against evidence, and plans cutover, rollback and early support. | Go-live decisions | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/launch-readiness.zip) |
| [program-retrospective](skills/program-retrospective/SKILL.md) | Runs a blameless 60-minute retrospective that ends in a few owned changes. Includes a closure report. | The end of a launch, phase or program | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/program-retrospective.zip) |

### 3. delivery-influence

Moving people from agreement to action when you don't have the authority. **Workflows:** [`/unstick-decision`](workflows/unstick-decision/SKILL.md) finds the blocker and plans the conversation. [`/win-approval`](workflows/win-approval/SKILL.md) builds the case and lines up support.

| Skill | What it does | Best for | Download |
| --- | --- | --- | --- |
| [four-ds-diagnosis](skills/four-ds-diagnosis/SKILL.md) | Works out why an agreed proposal has stalled, then plans the next move: Diagnose, Demonstrate, Drive a decision, Draw a line. | Proposals that got a yes and then went nowhere | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/four-ds-diagnosis.zip) |
| [scarf-resistance-check](skills/scarf-resistance-check/SKILL.md) | Finds the social threat behind resistance (status, certainty, autonomy, relatedness or fairness) and plans moves that lower it. | Defensive pushback, and role or process changes | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/scarf-resistance-check.zip) |
| [calibrated-questions](skills/calibrated-questions/SKILL.md) | Writes open What and How questions that surface constraints without making people defensive. | People who nod along but don't follow through | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/calibrated-questions.zip) |
| [gap-and-gain-framing](skills/gap-and-gain-framing/SKILL.md) | Pairs the gap between where things stand and what's needed with the gain from closing it. | Issues people treat as low priority | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/gap-and-gain-framing.zip) |
| [cost-link-business-case](skills/cost-link-business-case/SKILL.md) | Links a recommendation and the cost of waiting to a metric the stakeholder owns. | Business cases that need to show why now | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/cost-link-business-case.zip) |
| [pre-wiring-alignment](skills/pre-wiring-alignment/SKILL.md) | Plans one-on-ones before a big decision: who to meet, in what order and what to ask. | Steering committees and cross-team decisions | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/pre-wiring-alignment.zip) |
| [decision-funnel-close](skills/decision-funnel-close/SKILL.md) | Narrows a discussion from one shared concern to two options, a recommendation and an explicit yes or no. | Meetings that end in vague agreement | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/decision-funnel-close.zip) |
| [pilot-two-way-door](skills/pilot-two-way-door/SKILL.md) | Tests whether a decision can be reversed, then designs a small, time-boxed pilot with an exit plan. | Risk-averse stakeholders and new ways of working | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/pilot-two-way-door.zip) |
| [circle-of-influence-focus](skills/circle-of-influence-focus/SKILL.md) | Sorts what you control, influence and can't change, and decides where your energy goes. | Blockers that won't move | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/circle-of-influence-focus.zip) |
| [professional-follow-up](skills/professional-follow-up/SKILL.md) | Drafts the next follow-up using a Day 1, 4, 7 and 10 cadence, and changes something useful each time. | Chasing approvals or inputs without nagging | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/professional-follow-up.zip) |

### 4. delivery-comms

Executive communication. **Workflows:** [`/steering-prep`](workflows/steering-prep/SKILL.md) prepares the pack, the agenda, the opening and the hard questions. [`/escalate`](workflows/escalate/SKILL.md) checks the timing, then drafts the brief and the heads-up.

| Skill | What it does | Best for | Download |
| --- | --- | --- | --- |
| [senior-leader-communication](skills/senior-leader-communication/SKILL.md) | Drafts or rewrites executive updates, emails, decks and talking points with six frameworks. | Briefing executives | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/senior-leader-communication.zip) |
| [communication-framework-coach](skills/communication-framework-coach/SKILL.md) | Picks the framework that fits (BLUF, SCQA, RACI, SBI, SBAR, RAG status, 5 Whys or SPIN), then drafts the message. | Hard conversations and unclear messages | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/communication-framework-coach.zip) |
| [steering-pack](skills/steering-pack/SKILL.md) | Builds a steering committee pack that opens with decisions, plus a timed agenda and a decision record. | Steering committees and program boards | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/steering-pack.zip) |
| [escalation-brief](skills/escalation-brief/SKILL.md) | Checks whether it's time to escalate, then drafts a one-page brief and a heads-up to the other party. | Blockers above your authority | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/escalation-brief.zip) |
| [meeting-prep](skills/meeting-prep/SKILL.md) | Turns an invite, agenda, thread or notes into a briefing with talking points and questions. | Any important meeting, interview or negotiation | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/meeting-prep.zip) |
| [effective-meeting-agenda](skills/effective-meeting-agenda/SKILL.md) | Designs agendas where every topic is a question with a purpose, a process and a realistic time. Produces a Word document. | Unprepared or off-track meetings | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/effective-meeting-agenda.zip) |

### 5. delivery-pmo

PMO and governance. **Workflows:** [`/stand-up-pmo`](workflows/stand-up-pmo/SKILL.md) covers purpose, plan, decision rights, intake and benefits. [`/review-intake`](workflows/review-intake/SKILL.md) takes a stack of requests to decisions.

| Skill | What it does | Best for | Download |
| --- | --- | --- | --- |
| [pmo-builder](skills/pmo-builder/SKILL.md) | Walks you through building a PMO in five steps, and says what AI drafts and what a person decides. | Starting or rebuilding a PMO | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/pmo-builder.zip) |
| [new-function-business-plan](skills/new-function-business-plan/SKILL.md) | Builds an outcome-led business plan, maturity model, 90-day roadmap and impact report for a new function. | Launching a PMO, Product Ops or Data team | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/new-function-business-plan.zip) |
| [intake-scoring](skills/intake-scoring/SKILL.md) | Scores requests with weighted criteria, draws a capacity line and drafts every reply. | Too many projects and not enough people | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/intake-scoring.zip) |
| [decision-rights](skills/decision-rights/SKILL.md) | Maps who decides what, with one approver per decision, limits and a decision log. | Slow or reopened decisions | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/decision-rights.zip) |
| [benefits-tracker](skills/benefits-tracker/SKILL.md) | Defines, measures and reports benefits, with baselines, owners and honest savings math. | Proving that it worked | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/benefits-tracker.zip) |
| [process-review](skills/process-review/SKILL.md) | Audits one process at a time, puts numbers on its time and cost, and recommends keep, redesign or remove. | Finding efficiency gains | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/process-review.zip) |
| [pmo-annual-report](skills/pmo-annual-report/SKILL.md) | Drafts the yearly PMO report from your tracker, chat, email and shared files. | Reporting the year's results | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/pmo-annual-report.zip) |
| [ageo-establishment](skills/ageo-establishment/SKILL.md) | Guides an organization in setting up an AI Governance and Executive Office, from discovery to launch review. | Standing up AI oversight | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/ageo-establishment.zip) |

### 6. delivery-team

Team and coaching. **Workflow:** [`/coach-update`](workflows/coach-update/SKILL.md) turns someone's draft into a plan for your next one-on-one.

| Skill | What it does | Best for | Download |
| --- | --- | --- | --- |
| [strategic-update-review](skills/strategic-update-review/SKILL.md) | Scores an update or escalation on six strategic behaviors, then drafts a coaching note and a rewrite. | Managers, or checking your own draft | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/strategic-update-review.zip) |
| [strategic-coaching-questions](skills/strategic-coaching-questions/SKILL.md) | Suggests two or three questions that lead someone to find the gaps themselves. | One-on-ones | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/strategic-coaching-questions.zip) |
| [expectations-template](skills/expectations-template/SKILL.md) | Coaches you through expectations and performance cards, then builds a weighted spreadsheet. | Setting expectations, reviews and self-assessments | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/expectations-template.zip) |
| [conversation-handoff](skills/conversation-handoff/SKILL.md) | Builds a structured handoff of a long chat to paste into a new one. | Long or multi-session work with Claude | [ZIP](https://github.com/Ashaki509/claude-skills/raw/main/zips/conversation-handoff.zip) |

---

## Before you rely on them

- **Make the defaults yours.** status-report and decision-rights use example limits. intake-scoring has starter weights. professional-follow-up has a Team defaults section. process-review has an hourly rate table. Change them to match how you work.
- **Connect your tools, or don't.** Skills read from your work tracker, chat, email, calendar and files when those are connected. Without them, they ask you to paste what they need.
- **Check the output.** These skills are built to leave a placeholder instead of inventing a fact. Read the draft before it goes anywhere.
- **Read before you install.** A skill is a set of instructions Claude follows. Open the SKILL.md and make sure it fits.

## Want memory too?

These skills work from what you share in the chat. If you want Claude to remember each program from week to week, see [PgM OS](https://github.com/Ashaki509/pgm-os), which keeps your RAID log, decisions and milestones in files you own.

## Frameworks and credits

Several skills build on published work. Credit goes to the authors:

- **SCARF model:** David Rock (2008)
- **Calibrated questions:** Chris Voss with Tahl Raz, *Never Split the Difference* (2016)
- **One-way and two-way doors:** Jeff Bezos, 2015 shareholder letter
- **Circle of Influence:** Stephen R. Covey, *The 7 Habits of Highly Effective People* (1989)
- **Pyramid principle:** Barbara Minto, *The Pyramid Principle*
- **Nemawashi (pre-wiring):** a Japanese consensus-building practice
- **Agenda design:** Roger Schwarz, "How to Design an Agenda for an Effective Meeting" (2015)

The Four Ds, Gap and Gain framing, Cost Link and Decision Funnel skills put common leadership practices into a repeatable form. The idea of grouping skills into plugins with chained workflows was inspired by [PM Skills](https://github.com/phuryn/pm-skills) by Paweł Huryn. Everything here is written from scratch for delivery leaders.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Found a problem or have an idea? [Open an issue](https://github.com/Ashaki509/claude-skills/issues).

## More from me

- [TPM Toolkit](https://github.com/Ashaki509/tpm-toolkit): templates for charters, benefits registers, lessons learned and strategic alignment
- [AI tools for PMs and PgMs](https://github.com/Ashaki509/pmpgaiassistant): interactive assistants and a prompt library

## License

[MIT](LICENSE). Use, change and share these skills freely.

Built by **Ashaki Sorrell**, Program, Portfolio and Product Leader. [Connect with me](https://www.linkedin.com/in/ashakisorrell/)
