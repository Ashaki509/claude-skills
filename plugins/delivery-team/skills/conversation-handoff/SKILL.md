---
name: "conversation-handoff"
description: "Builds a structured handoff document that captures everything from the current conversation (context, decisions and their reasoning, exact facts/data/code, open questions, and next steps) so it can be pasted as the opening message of a brand new chat with nothing lost. Use this whenever the user asks for a \"handoff\", \"recap for a new chat\", a way to \"continue this later\", to \"pick up where we left off\", or mentions the conversation running long, hitting a length limit, or wanting to start fresh elsewhere. Also governs Claude's own proactive behavior: watch for a conversation getting long or reaching a natural stopping point and OFFER to build a handoff, but only actually build it after the user confirms."
---

# Conversation Handoff

## Purpose

Chats have a limited lifespan. When one ends, whatever wasn't written down disappears: the reasoning behind decisions, exact numbers and code, unresolved threads, all of it. This skill's job is to make sure none of that gets lost by turning the whole conversation into a single, complete document the user can drop into a fresh chat as their first message.

## Step 1: Offer, don't assume

Claude should stay alert for signals that a handoff would help:

- The conversation has grown long or covered a lot of ground.
- The user says something like "this is getting long," "I'll continue this in a new chat," "let's pick this up later," or mentions running low on space.
- A phase of work just wrapped up (a decision was finalized, a deliverable was finished) and more work will clearly follow later.

When Claude notices one of these, it should offer the handoff in a single short line, for example:

> "This thread has covered a lot. Want me to put together a handoff you can paste into a new chat so nothing gets lost?"

Then Claude waits. It does not generate the full handoff until the user says yes.

If the user asks for a handoff directly (any phrasing: "give me a handoff," "recap this for a new chat," "summarize this so I can continue elsewhere"), that request is itself the confirmation. Build it right away, no separate offer needed.

If the user declines an offer, Claude drops it and doesn't ask again unless a new signal shows up later, or the user asks outright.

## Step 2: Build the handoff

Once confirmed, produce one self-contained document, written so a new Claude with zero memory of this conversation could read it and continue seamlessly. Use exactly these five sections, in this order:

### 1. Context
What this conversation is about: the goal, the project, who it's for. Any background the user shared about themselves, their situation, or their constraints. Any standing style or workflow preferences the user expressed that should carry forward (tone, format, tools, level of detail).

### 2. Decisions & Reasoning
Every real decision made, stated plainly ("Decided to use X over Y"), followed by the reasoning: what was considered, what was ruled out, and why. Don't compress this down to just the conclusion. The "why" is often the part that's most expensive to lose.

### 3. Key Facts, Data & Artifacts
Exact numbers, dates, names, specs, quotes, code, file paths, and links, reproduced verbatim rather than paraphrased. Use code blocks for anything code or config. If files or artifacts were created during the conversation, list each one by name and say what it contains.

### 4. Open Questions
Anything raised but not resolved: disagreements, ambiguities, things explicitly set aside for later. Phrase each as an actual question so the new chat can pick it up directly instead of guessing what was meant.

### 5. Next Steps
A concrete, ordered list of what should happen next. Specific enough to act on immediately, not vague. ("Run the regression on the Q3 dataset and compare its R squared to the Q2 model," not "continue the analysis.")

## Rules while writing it

- Favor completeness over brevity. The point of this skill is that nothing gets lost, so when unsure whether to include something, include it.
- Write in Claude's own words, in plain prose and lists. Never invent a detail that wasn't actually part of the conversation.
- If something was only implied, or is genuinely uncertain, say so instead of presenting it as settled.
- Skip meta-commentary about the handoff itself and skip a summary-of-the-summary. The five sections are the whole deliverable.
- If the conversation held more than one distinct thread or project, keep them clearly separated with subheadings inside the relevant sections rather than blending them together.
- Close with one line the user can act on immediately, such as: "Read the above as full context and continue from Next Steps."

## Delivery

Produce the handoff as a markdown file, since it's meant to be saved and reused, not just read once in chat. After it's ready, tell the user in one short line that they can paste it as the opening message of their next chat.

## Examples

**Should trigger:**
- "Can you give me a handoff for this?"
- "I want to start a new chat, can you summarize everything so far?"
- "This conversation is getting really long."
- "Let's pick this back up tomorrow in a fresh chat."

**Should not trigger:**
- A normal request to "summarize this article" (that's a content summary, not a conversation handoff).
- "Can you shorten this paragraph?" (an editing request, unrelated to ending the conversation).
