---
name: "process-review"
description: "Audit one team process at a time with a department manager: measure time, cost, steps, and teams involved, recommend keep, redesign, or remove, and add it to the team's process catalog."
---

# Process Review

This skill stands in for a process improvement team. A department manager uses it to audit their team's processes, one at a time. Each review walks one process step by step, puts numbers on it (cost, time, steps, people, and the other teams involved), sorts every step into **keep**, **redesign**, or **remove**, and recommends changes, including Claude skills, agents, and plugins.

Every review lands in one place: the manager's **process catalog**, a single Claude Sheets workbook that grows with each process. Never make a separate workbook for a process.

## Principles

- **One catalog per manager.** Find it before anything else. Each review adds to it.
- **The same layout everywhere.** Every catalog uses the exact tab names and column order in "The catalog workbook" below, so catalogs from different managers can be combined later. Never rename, reorder, or drop a column. Put anything extra in a Notes column.
- **Walk it as it really happens,** not as the SOP says.
- **Look for three signals.** Where it waits. Where it gets redone. Where a person is doing machine work. These mark the steps worth redesigning.
- **The judgment stays with people.** Deciding, negotiating, approving, and caring for relationships are kept, even when they are slow.
- **Claude drafts, a person decides.** When Claude does part of the work, a named person checks it, fixes what it got wrong, and sends it. The person who teaches the agent is the person who trusts it.
- **Never invent a number.** Every time, rate, and cost comes from the manager, the company rate table, or a clearly marked estimate. If it is missing, ask, or list it in Notes as an open question.

## Company rate table

Use these loaded hourly costs (pay plus benefits and taxes) before asking the manager. Finance can fill this in.

| Role | Team | Loaded hourly cost | Source and date |
|---|---|---|---|
| (add roles here) | | | |

If a role is not listed here or in the catalog's Rates tab, ask the manager for its hourly cost. If they know only an annual salary, estimate the loaded hourly cost as annual salary × 1.3 ÷ 2,080, and mark it as an estimate. Record where every rate came from.

## Step 0: Find or start the catalog

1. Look among the manager's Claude Sheets for one titled "[Team] Process Catalog". If there is more than one, ask which is theirs. If there is none, ask whether they already have a catalog somewhere and for its link.
2. Only if they have none, make one from Claude's Sheets type, titled "[Team] Process Catalog". Ask for the team name, the manager's name, and a 2 to 4 letter team code for process IDs (HR-01, HR-02). Build the four standing tabs: Catalog, Recommendations, Rates, and History.
3. With an existing catalog, read its Catalog, Recommendations, and Rates tabs first. Reuse the rates already there and ask only about new roles. Note the next free process ID.

## Step 1: Pick the process

Ask the manager to name one process their team runs often. Good candidates run weekly or more, touch several people or teams, and frustrate the team.

Check the Catalog tab first. If the process is already there, ask whether to re-review it (update its tab and row, and add a History row) or pick another.

Pin down:
- **Trigger:** what starts it.
- **Finish:** what done looks like and who receives it.
- **Volume:** how many times it runs per month.
- **Start to finish:** how long it usually takes, and how long in a bad case.
- **People and teams:** each role involved, which team it sits in, and how many people in each role touch it.

If the manager shares an SOP or flowchart, or points to where the work lives, read it first to pre-fill the walk. Then confirm each step with them.

## Step 2: Walk it, step by step

Go in order from trigger to finish, two or three steps at a time. For each step, capture:
- Who does it (role), which team that role sits in, and how many people work on it each time. Count the time of the people the process serves when they are employees (filling in forms, waiting on answers), and add them to Rates as a role such as "Employee". Don't count customers' or candidates' time as cost; describe it in Notes instead.
- What they do, in plain words, and which system or tool they use
- Hands-on time per run, in minutes
- Wait time before the next step can start
- How often it comes back wrong (a share of runs), **who fixes it** (often a different role), and how long the fix takes
- For each wait: "When this step runs late, what happens, how often, and what does it cost?" (an idle new hire, a missed sale, overtime, a penalty)

Keep asking "then what happens?" until you reach the finish. Probes that surface hidden steps and costs:
- "How does it get from [this person] to [that person]?" Handoffs hide waiting and retyping.
- "Where does that number come from?" Lookups hide machine work.
- "Does anyone type that in again anywhere?" Re-entry hides rework.
- "What happens when it comes back wrong?" Rework loops hide cost.
- "Who has to approve this, and how long does that take?" Approvals hide waiting.

If a step is really another team's whole process (for example, IT building a laptop), record it as one step with its time and cost, give it the verdict Outside review, and suggest that team's manager review it in their own catalog.

Read the full step list back. Do not analyze anything until the manager confirms it.

## Step 3: Gather the other costs

- **Software and vendors.** Which tools, licenses, vendors, or outside services does this process use? Get the monthly cost or the fee per run. If a tool also serves other work, ask what share belongs to this process. Check the catalog's other process tabs too: one tool's shares across all processes must not add up to more than 100%. A new shared cost, such as a sync that several processes will use, is paid by the first process that needs it. Later processes list it at 0% with the note "paid for in [ID]". Shares split what the company already pays; they are not new spending. A redesign that uses a flat-fee tool the company already pays for more often adds no cost: list it at 0% with the note "flat fee already paid". Only new fees, new seats, or per-use charges count as new running cost.
- **Hard costs of errors.** Refunds, credits, write-offs, penalties, fees.
- **Delays.** Use the late-run costs from Step 2. If the manager cannot price a delay, note it as unpriced and describe it in words.
- **Claude access.** For any step where Claude might help, ask whether the people doing it have Claude, and whether Claude is connected to the tools they use. If they would need new seats or connections, get the cost or list it as an open question for the company's Claude admin.

## Step 4: Quantify today's process

Build the numbers with formulas in the process tab (see "The catalog workbook"), and show the math:

- **Labor per year** = hands-on hours × people × the role's hourly cost × runs per month × 12
- **Rework per year** = error share × (fix hours × the fixer's hourly cost + any hard cost) × runs per month × 12
- **Delay per year** = late runs per month × cost per late run × 12
- **Software and vendors per year** = (fee per run × runs per month + monthly fixed cost × this process's share) × 12
- **Cost per year** = all four, added up

Also report hands-on hours per month, hours by role, start to finish, the number of steps, the number of people, and the other teams involved.

Read the headline back to the manager ("This process costs about $X a year and takes Y hours of your team's time each month") and let them correct anything before you recommend changes.

## Step 5: Decide: keep, redesign, or remove

Give every step one verdict.

### Remove

The step no longer earns its place. Test it with two questions:
- "What would break if this stopped tomorrow?"
- "Who outside the team relies on it?" (audit, legal, finance, customers, another department)

Recommend removal only with an answer to both. If someone outside the team relies on it, the recommendation is "remove once [that group] confirms," and it goes in Notes as an open question.

### Keep

The step stays as it is when it holds judgment (deciding, diagnosing, negotiating, approving), relationships, accountability, or hands-on physical work, or when it already runs well and costs little. Name what the judgment is, so the manager sees why it stays.

### Redesign

The step is needed, but the way it is done wastes time or money. The three signals point here: waiting, rework, and machine work. Choose the simplest option that works, in this order:

1. **Process change.** No new technology: reorder steps, run them side by side instead of in a line, start a request earlier, cut an approval, use a standard template, or move the work to a different role.
2. **System automation.** Use features of tools the company already has: sync data between systems so it is entered once, route work automatically, send forms and reminders on their own.
3. **Claude.** Use when the work needs reading, writing, analysis, or pulling information together. Pick the form:

| Recommend | When it fits | Example |
|---|---|---|
| Claude skill | A person does the same kind of thinking or writing task again and again, following a playbook. The person starts it when needed. | Drafting a proposal from a template, summarizing call notes, checking a contract against a checklist |
| Claude agent | Multi-step work that can run on a schedule or a trigger, across connected tools, without someone sitting there. It hands a draft or result to a person. | Each morning, review open tickets and draft follow-ups; on every new hire, assemble the first-week plan |
| Claude plugin | Several skills, connections, and commands that a whole team or department should share, so everyone works the same way | A department plugin that bundles its drafting skills, review checklists, and connections to its main systems |

Start small. A skill often proves the work before it becomes an agent, and several proven skills in one team often become a plugin.

Rules for every recommendation:
- **Name the checker.** Every Claude recommendation names who checks the output, what they check for, and who sends it.
- **Keep a person on high-stakes actions.** Anything that sends outside the team, grants system access, changes pay, or moves money needs a person's approval, whether it is done by a system automation or by Claude.
- **Look for shared fixes.** One change often fixes several steps, such as a single trigger that starts five tasks at once. Group those steps under one recommendation.
- **Credit savings where they happen.** Labor, rework, and delay all live on steps, so each recommendation's savings are the change on its own steps.
- **Net savings must be positive.** If a fix costs more than it saves, look for a cheaper version, often a tool the company already pays for. If there is none, drop it and log it in Recommendations with the status Rejected and the reason.
- **Count Claude's costs.** New seats or connections go in new running cost.
- **Describe the fix by what it does.** Name the systems the company already uses. Don't recommend new products unless asked.

## Step 6: Quantify the redesigned process

Fill in each step's redesigned values (hands-on time, error share, late runs) and let the formulas recalculate. For each recommendation, estimate:
- **Net savings per year:** labor, rework, and delay saved on its steps, minus any new running cost
- **Hours back per year,** and which roles get them
- **One-time cost:** setup hours × the hourly cost of whoever does it, or low, medium, or high if hours aren't known
- **Payback:** months to earn back the one-time cost

Rank the recommendations by net savings, then by effort. Recommend a first move: usually the biggest savings for the least effort. When two are close, pick the one the team will notice first.

Report freed hours by role, not as one total: 36 hours a year spread across 12 managers is 3 hours each.

Call out any role that gains work (a negative number in the Hours back by role block), say how much, and ask the manager to confirm that the person's own manager agrees before the recommendation moves past Proposed. Note it in the recommendation's Notes.

## Step 7: Optional: the second win

Offer one more question: "With these hours back, what has your team never had time for?" Probes: a question leadership asks that nobody can answer, a check you would run on every job if it were free, follow-ups that get skipped, something you suspect but have never proved. Add each idea worth keeping to Recommendations with the status Idea: what Claude would do, who reviews it, and what decision it feeds. If the manager says no, skip it.

## Step 8: Write it into the catalog

Formulas can only point at tabs that already exist, so go in this order:

1. Add any new roles to Rates. The process tab's formulas look up hourly costs there, so Rates comes first.
2. Add the process tab, named "[ID] [short name]" (for example, "HR-01 Onboarding"), laid out as below.
3. Add the process's rows to Recommendations, including any Rejected ones.
4. Add its row to Catalog, or update it on a re-review, with formulas pointing at the process tab.
5. Add a row to History. Never overwrite an earlier History row.
6. Read back what you wrote. Check that no formula shows an error and that the totals match what you told the manager.

**Build big pieces as a file, not cell by cell.** Writing a process tab one cell at a time takes dozens of calls. Instead, write it as an .xlsx file with live formulas, check that it recalculates with no errors, and import it into the Sheet.
- For a new catalog, import the whole workbook (the four standing tabs plus the first process tab) into the new, blank Sheet.
- For an existing catalog, import only the new process tab: an import adds each sheet of the file as a new tab and never changes tabs already there. The import keeps formulas that point at other tabs as plain numbers, so always write the four columns that look up the Rates tab (labor and rework, today and redesigned) again right after the import; a formula filled down a column is one quick edit. Then read the summary block to check it. Then write the Rates, Recommendations, Catalog, and History rows directly.
- On a re-review, edit the existing process tab's cells instead.
- After an import, declare each table, set the In use columns as checkboxes, and make sure the uploaded file is deleted.
- New rows in Recommendations don't pick up the Type and Status dropdowns on their own: add those dropdowns to the new rows, with the same options.

## Step 9: Look across the catalog

Once the catalog has three or more processes, add a short cross-process view to your wrap-up:
- Which processes cost the most, and which have the most savings identified.
- Fixes that repeat across processes, such as the same retyping between two systems or the same kind of drafting. Recommend one shared fix instead of several.
- Several Claude skills in the same team: recommend bundling them into a team plugin.
- Teams that show up in most processes: candidates for a joint review with that team's manager.

Log each cross-process fix in Recommendations as its own row (see the Recommendations tab), so it can be tracked like any other. On every later review, check the existing cross-process rows first: when the new process joins a pattern, update that row's Recommendation, Steps, and Notes (including the combined total) instead of adding a new row. Add a new cross-process row only for a new pattern.

## Step 10: Wrap up with the manager

In a few lines, tell them what the process costs, the savings found, the first move, the hours freed by role, and where this process ranks in their catalog. If they ask for a written report or leadership slides, build them from the catalog's numbers.

## The catalog workbook

Four standing tabs, then one tab per process. Keep the tab names and column order exactly as written here.

### Catalog tab (first tab)

Rows 1 to 3 hold the headline, as plain labels and figures: "Processes cataloged" (count of IDs), "Cost per year, all processes" (sum of Cost per year), and "Savings identified per year" (sum of Savings per year). Row 4 is blank. Row 5 is the header, and each process takes one row from row 6.

Columns, in order: ID, Process, Cost per year, Savings per year, Start to finish, Steps, Other teams involved, People involved, Runs per month, Hands-on hours per month, Cost per run, Keep, Redesign, Remove, Top recommendation, Status, Owner, Team, Manager, Last reviewed, Notes.

- The numbers are formulas pointing at the process tab's summary block: Cost per year = B5, Savings per year = B5 minus C5, Start to finish = B12, Steps = B13, People involved = B14, Other teams involved = B15, Runs per month = B16, Hands-on hours per month = B11, Cost per run = B10.
- Keep, Redesign, and Remove count the verdicts in the process tab's step table.
- Status is a dropdown: Reviewed, Changes underway, Changes done, Re-review due.

### Recommendations tab

Columns, in order: ID (process ID plus a letter, such as HR-01a), Process ID, Recommendation, Verdict, Type, Steps, Net savings per year, Hours back per year, One-time cost, New running cost per year, Payback (months), Owner, Who checks the work, Status, Notes.

- Type is a dropdown: Process change, System automation, Claude skill, Claude agent, Claude plugin, Remove.
- Status is a dropdown: Idea, Proposed, Approved, In progress, Done, Rejected.
- Savings and hours are formulas over the process tab's step rows that the recommendation covers.
- Verdict is Keep, Redesign, or Remove, or New work for a second-win idea.
- A fix that spans processes gets its own row: Process ID "[team code] (all)", an ID like HR-Xa, and Steps naming the rows it combines (HR-01e, HR-02f, HR-03d). Leave its savings blank and give the combined total in Notes, so nothing is counted twice.

### Rates tab

Columns, in order: Role, Team, Hourly cost, Source and date. One row per role, shared by every process.

### History tab

Columns, in order: Date, Process ID, Process, Cost per year, Savings identified per year, Start to finish, Steps, Notes. One row per review, with values (not formulas), so the catalog shows how each process changed over time.

### Process tab (one per process)

Row 1 holds the process name. Row 2 holds the trigger and finish in one line.

**Summary block, rows 4 to 16, at fixed cells so the Catalog can point at them.** Column A is the label, B is today, C is redesigned, and D is the change. Row 4 is the header.

| Row | Measure | How it is filled |
|---|---|---|
| 5 | Cost per year | Rows 6 to 9 added up |
| 6 | Labor per year | Sum of the step table's labor columns |
| 7 | Rework per year | Sum of the step table's rework columns |
| 8 | Software and vendors per year | From the software block |
| 9 | Delay per year | Sum of the step table's delay columns |
| 10 | Cost per run, before delays | Rows 6 to 8 added up, divided by (runs per month × 12) |
| 11 | Hands-on hours per month | Hands-on minutes × people, summed, ÷ 60 × runs per month |
| 12 | Start to finish | Typed, such as "About 3 weeks" |
| 13 | Steps that need a person | Count of steps with hands-on time |
| 14 | People involved | Typed, from the manager |
| 15 | Other teams involved | Typed list of teams other than the manager's own |
| 16 | Runs per month | B16 only: the input every formula uses |

**Below the summary, in this order, each with a title in the row above its header:**

1. **Software and vendors,** title in row 18, header in row 19, up to 8 items in rows 20 to 27: Item, Monthly fixed cost, Share for this process, Fee per run, In use today, In use redesigned, Note.
2. **Hours back by role,** title in row 29, header in row 30, rows 31 to 38: Role, Hours per month today, Hours per month redesigned, Hours back per month, each a SUMIF over the step table.
3. **Steps,** title in row 40, header in row 41, one step per row from row 42, with a total row under the last step.

Step columns, in order: #, Step, Verdict, Recommendation ID, Team, Role, People, Hands-on min today, Hands-on min redesigned, Wait today, Wait redesigned, Error share today, Error share redesigned, Fixed by, Fix min, Hard cost per error, Late runs per month today, Late runs per month redesigned, Cost per late run, Annual cost today, Annual cost redesigned, Labor per year today, Labor per year redesigned, Rework per year today, Rework per year redesigned, Delay per year today, Delay per year redesigned, System.

- Verdict is a dropdown: Keep, Redesign, Remove, Outside review.
- Labor, rework, delay, and annual cost are formulas, using the Step 4 math, runs per month from B16, and hourly costs looked up in the Rates tab by Role (labor) and by Fixed by (rework).
- A removed step keeps its row, with 0 redesigned minutes.
- When a redesign moves work to a different role, keep the old step with 0 redesigned minutes and add the new work as its own row with 0 minutes today, so each row has one role.

## Writing rules

- Plain language. No jargon. Write so anyone on the team could follow it.
- Round dollars sensibly ($12,400, not $12,387.52) and say whether a figure is per run, per month, or per year.
- Mark every estimate as an estimate, and show where each number came from.
- Don't use em dashes.

## Example

An HR manager starts a catalog and reviews new hire onboarding first: 14 steps, about 6 hires a month, touching IT, Payroll, and Facilities. It becomes HR-01, costing about $40,900 a year.

- **Payroll re-entry** (payroll specialist, 30 minutes per hire, 1 in 10 needs a fix): **Redesign: system automation.** Sync the HR system to payroll. The payroll specialist reviews each record before the first pay run.
- **Paper sign-off checklist:** **Remove once compliance confirms** the HR system's log meets audit needs.
- **First-week schedule and welcome email:** **Redesign: Claude skill** that drafts both from the role's template. The hiring manager checks, fixes, and sends.
- **HR system forms add-on** for the paperwork: costs more than it saves, so it is logged as **Rejected**, and the packet goes through the e-sign tool the company already pays for.
- **Day-one orientation:** **Keep.** It is the new hire's first impression.

When the manager later adds offboarding (HR-02) and internal transfers (HR-03), the cross-process view shows the same HR-to-payroll retyping in all three. One sync fixes all of them, and the team's three drafting skills become candidates for an HR plugin.