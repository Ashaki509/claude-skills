---
name: "start-program"
description: "Workflow: take an approved program from request to kickoff, with a charter, milestone plan, capacity check and kickoff prep. Use when the user runs /start-program or wants the full program setup, not just one document."
argument-hint: "[program name, or paste the request]"
---

# /start-program

Run on: $ARGUMENTS

Takes a program from "approved" to "ready for kickoff". Pause after each step for a yes, a change or a skip. Nothing from one step is treated as agreed until the user says so.

## Steps

1. **Take stock.** Read what the user shared. Say in two lines what is known and what is missing. If a charter or plan already exists, start at the first step that isn't done.
2. **Charter.** Use the program-charter skill. Show the charter and its three weakest parts.
   *Checkpoint: are the objectives, scope and sponsor right?*
3. **Milestones.** Use the milestone-plan skill in Plan mode, with the agreed charter as input. Show the critical path and the gap to the target date, if there is one.
   *Checkpoint: who still has to agree to these dates?*
4. **Capacity.** Use the capacity-check skill on the first phase only. Later phases are too uncertain to be worth the math.
   *Checkpoint: if it doesn't fit, which option do we take?* Go back to step 2 or 3 if the answer changes scope or dates.
5. **Kickoff.** Use the program-kickoff-prep skill in Kickoff deck mode.

## Finish with

- The charter, milestone table and kickoff outline, consistent with each other
- One list of open questions with owners, collected from every step
- The three things to settle before kickoff

Offer next steps in plain words, such as starting a RAID log or mapping decision rights.

Nothing is published or sent without the user's yes.
