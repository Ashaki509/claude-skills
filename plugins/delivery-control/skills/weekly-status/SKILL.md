---
name: "weekly-status"
description: "Workflow: review the RAID log and dependencies, set the rating by rule, then draft the week's status report for each audience. Use when the user runs /weekly-status or asks for the full weekly routine, not just a report."
argument-hint: "[program name, or paste this week's notes]"
---

# /weekly-status

Run on: $ARGUMENTS

The weekly routine in one pass: check the risks first, then write. That order matters, because a report written before the review tends to come out green.

## Steps

1. **Gather.** Ask for last week's report, this week's notes, the RAID log and the dependency list. Work with whatever exists, and say what is missing in one line.
2. **RAID review.** Use the raid-log skill in Review mode. Pull new items out of this week's notes too.
3. **Dependencies.** Use the program-dependency-check skill in Review mode. Skip this step if the program has no outside dependencies.
   *Checkpoint: show proposed RAID and dependency changes together. Apply only what is approved.*
4. **Rating.** Use the rules and the watermelon check in the status-report skill. Show the rating and the rule that set it.
   *Checkpoint: does the program manager agree with the rating?*
5. **Report.** Use the status-report skill to write the executive version, then the team version. Add a partner version only if asked.

## Finish with

- The reports, ready to send
- What changed since last week, in three lines
- Any item that should be escalated instead of reported

If nothing much changed, say so and keep the report to a few lines.

Nothing is logged, posted or sent without the user's yes.
