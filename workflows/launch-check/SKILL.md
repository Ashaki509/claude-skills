---
name: "launch-check"
description: "Workflow: check test coverage, launch risks and go/no-go evidence, then prepare the launch decision. Use when the user runs /launch-check or wants a full pre-launch review, not just a checklist."
argument-hint: "[launch name and date]"
---

# /launch-check

Run on: $ARGUMENTS

Brings testing, risks and readiness together so the launch decision rests on evidence.

## Steps

1. **Set the frame.** Confirm the launch date, the decision owner and how many days are left. Pick the mode:
   - More than three weeks out: build what is missing
   - Three weeks or less: assess what exists
2. **Testing.** Use the uat-test-script-builder skill. Build the script if there isn't one. Otherwise, read the results and report failures, blocked cases and open defects.
3. **Risks.** Use the raid-log skill in Review mode, limited to items that could affect launch or the first two weeks after it.
4. **Readiness.** Use the launch-readiness skill to build or assess the checklist. Put the results of steps 2 and 3 in as evidence.
   *Checkpoint: show every must-have that is No, and ask for evidence or a fix date.*
5. **Decision.** Use the launch-readiness skill to draft the recommendation, the go/no-go agenda, and the cutover and rollback plan.

## Finish with

- Go, Conditional go or No-go, in one sentence, with the lines that drove it
- What has to be true by when, with owners
- Who calls a rollback, and the measurable trigger

Nothing is scheduled or sent without the user's yes.
