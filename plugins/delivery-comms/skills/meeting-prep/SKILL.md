---
name: meeting-prep
description: "Use this skill whenever the user wants help getting ready for an upcoming meeting, call, or conversation. Trigger on phrases like 'prep me for this meeting', 'help me prepare for my meeting with X', 'meeting prep', 'briefing for my call with Y', 'what should I know before this meeting', or when the user pastes a calendar invite, agenda, attendee list, email thread, or notes and asks for help getting ready. Also trigger when the user names an upcoming meeting and asks what to say, what to ask, or what to expect going in. Produces a briefing document plus a set of talking points and questions, adapted to the type of meeting: sales or client call, internal 1:1 or team meeting, interview, negotiation or vendor call, board or executive meeting, or general purpose."
---

# Meeting Prep

## Purpose

Turn whatever the user gives Claude about an upcoming meeting, a name, a calendar invite, a stray thread, a pile of notes, into two things they can actually use before they walk in: a briefing document and a short list of talking points.

## What this skill always produces

Every time this skill runs, give both deliverables, in this order:

1. A briefing document
2. Talking points and questions

Do not stop at just one unless the user explicitly asks for only the briefing or only the talking points.

## Step 1: Gather what is available

Before writing anything, check what is already on hand:

- Meeting title, date and time, and any invite text the user pasted or attached
- Attendees named or implied, and anything already known about them (role, company, prior history with the user)
- Linked documents, threads, prior notes, or emails the user references
- The user's own goal for the meeting, if they stated one

If any of the following are missing and actually matter for this meeting, ask in a single message rather than guessing:

- Who else is attending, and their relationship to the user
- What outcome or decision the user wants from the meeting
- Whether this is a first meeting or a continuation of an existing relationship or project

Do not ask for information that would not change the output. A recurring internal standup does not need a background check on the attendees. A first call with a new client does.

## Step 2: Identify the meeting type

This skill is general purpose, so detect the flavor of meeting from the title, attendees, and context, then shift emphasis accordingly:

- **Sales or client call**: the account's business context, decision makers in the room, past interactions, likely objections, and the next step the user wants to secure
- **Internal 1:1 or team meeting**: ongoing work, open follow ups from last time, and what needs an actual decision today
- **Interview** (hiring or being interviewed): the role or the company, the other side's background, and a short list of questions to ask or expect
- **Negotiation or vendor call**: each side's leverage, walk away points, and open items still on the table
- **Board or executive meeting**: the ask, the headline numbers, and the tough questions likely to come up
- **General or unclear**: fall back to the generic structure in Step 3 without forcing it into one of the above

## Step 3: Build the briefing document

1. **Meeting at a glance**: who, what, when, and the purpose in one sentence
2. **Attendees**: name, role, and one line of relevant context each. Skip this section if it is just the user and one well known colleague
3. **Background**: what led to this meeting, relevant history, prior decisions or commitments
4. **Objective**: what a good outcome looks like from the user's side
5. **Agenda or likely flow**: bulleted, in the order topics will probably come up
6. **Open questions or risks**: anything unresolved that could surface in the room

## Step 4: Build the talking points and questions

- 3 to 6 points the user should be ready to make, tied directly to the objective
- 2 to 5 sharp questions to ask, chosen to move the meeting toward the objective or surface what is still unknown
- Where relevant to the meeting type, likely pushback or objections and a short line on how to handle each

## Formatting guidelines

- Keep the briefing scannable: short headers, bullets, bold the key facts (names, dates, numbers)
- Never invent facts about attendees or history. If something is unknown, write "not specified" rather than filling in a plausible guess
- Avoid em dashes. Use commas or periods instead
- Default to answering in the chat for a quick prep. Only produce a downloadable file if the user asks to save it, or the briefing is substantial enough to be a real reference document they will return to

## When information is thin

If the user gives almost nothing, for example "prep me for my meeting tomorrow", ask for the essentials in one message: who it is with, what it is about, and what they want out of it. Do not produce a generic template full of placeholders instead.

## About this skill

General purpose meeting prep: a briefing plus talking points, adapted automatically to the type of meeting.
