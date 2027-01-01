---
name: "review-intake"
description: "Workflow: run an intake or prioritization meeting from a pile of requests to scored decisions, named approvers, benefit owners and replies. Use when the user runs /review-intake or has several requests to settle at once."
argument-hint: "[paste or attach the requests]"
---

# /review-intake

Run on: $ARGUMENTS

Takes a stack of requests and gets the intake group to decisions in one meeting.

## Steps

1. **Sort.** Separate mandatory work, complete requests and incomplete ones. Draft the questions for the incomplete ones straight away.
2. **Score.** Use the intake-scoring skill on the complete requests. If there is no scoring model yet, suggest the standard weights and have the user agree to them before you show any scores.
   *Checkpoint: does any rating look wrong to someone who knows the work?*
3. **Draw the line.** Use the intake-scoring skill with the capacity available. Show what sits just above and just below it.
4. **Who decides.** Use the decision-rights skill to confirm one approver for each item that is close, contested or large.
5. **Who owns the result.** For each item likely to be accepted, use the benefits-tracker skill in Define mode for one benefit, one measure and one business owner. If nobody will own the benefit, flag it before the meeting.
6. **Agenda.** Draft 30 minutes: close calls first, then clear accepts as a group, then declines.

## Finish with

- The ranked list with the line drawn
- The close calls, and the question to ask about each one
- A reply for every requester, ready to send after the decision

The group decides and the score informs. Nothing is sent without the user's yes.
