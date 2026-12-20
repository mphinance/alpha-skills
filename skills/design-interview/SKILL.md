---
name: design-interview
description: Finish a design by being interviewed about it, live by voice or in batches of five questions, and leave with a decision memo a builder can work from. Use when a persona or agent profile, a product feature, a service, a writing voice, or anything else half-exists and its open decisions are the bottleneck. It interviews; it does not design for you.
triggers:
  - "design interview"
  - "interview me about this design"
  - "finish this design"
  - "decision memo"
---

# Design interview

Use this when something half-exists and the open decisions are what is holding it up. You usually know the answers; what you are bad at, like most people, is asking yourself the questions in the right order. So a model does the asking. It does not build, draft or design. You walk away with a short memo in your own words that an engineer or editor can build from, and a block that seeds the next interview.

The system has five parts, and each one earns its place: a framing that tells the model it is interviewing, not building; behavioural rules; a context handover, so you never re-explain your own project; a numbered agenda of open decisions, ordered by dependency; and a closing memo. Everything that changes per subject lives in slots, filled from a subject kit.

## Files

`templates/interview-prompt.md` is what you paste into the chat. `references/subject-kits.md` holds five kits (persona or agent profile, product feature, service or infrastructure, writing voice, unknown subject); each says what to gather and how to fill every slot. `references/invariant-questions.md` holds the ten questions every interview asks in some form. `templates/memo.md` is the memo schema. `examples/alpha.md` is a filled instance.

## The loop

1. **Prepare.** Pick the kit. Gather current status the way it describes. This is the only step that may use tools: read the repo, the docs, the last memo. Fill every slot. If an earlier memo exists, its Carry-forward block is your `{{CURRENT_STATUS}}` and its open list is the start of your `{{AGENDA}}`.
2. **Build the agenda.** Start from the kit skeleton. Delete what the status already answers, add the subject's own open items, and order them so every decision comes after the decisions it depends on. Check that each of the ten invariants is covered by an item, or already answered in the status in your own words; append any that are not. "What are you avoiding deciding" goes last, always. Eight to twelve items. More than twelve is two interviews.
3. **Run.** Paste the filled prompt into a plain chat, with voice on for live mode. No tools from here on. The interview has to work in a bare chat.
4. **Close.** The model writes the memo in the six-section schema.
5. **Audit the memo.** Before it goes to a builder, read each Decision against what was said. Anything you cannot find in the conversation moves to Still open. It is the step people skip.
6. **Carry forward.** Keep the memo. Next time, paste its last section in as current status.

## Behavioural rules

These are in the template and do not change per subject. One question at a time. Short turns: two or three sentences, no lists read aloud, no preamble. Have opinions; where the model disagrees, it says so and says why. Take the answer as given: a settled decision is not re-asked, and if the model thinks it is wrong, it says so once and moves on. Track every decision, verbatim where possible. Call the risk once: the kit names what is at stake on a bad day (`{{STAKES}}`), and when a choice walks into it, the model names it plainly, once, and does not lecture.

## Two modes

**Live** is a spoken session, one question at a time. **Batch** is for when a long call is not possible: in a car, on a phone, between meetings. The model sends five numbered questions in agenda order, you answer all five in one reply (dictation is fine), and the model reflects back what it heard as decided, names contradictions and dodges, and sends the next five. Rounds fold into the same memo.

Live produces better material, and it is not close. Follow-ups happen while the thought is still warm; in batch the follow-up arrives a round later, and you answer it from memory instead of thinking. Contradictions get caught in the same breath ("a minute ago you said one tap, now you said full auto"), which is where most real decisions get made. And the pause after a hard question is information: live, the model hears the hesitation and stays on the item; in batch, a hard question gets a fluent written answer that sounds decided and is not. Treat batch as the accessibility fallback, not the equal alternative. Expect a longer Still open list from it, and take the two hardest items live when you can.

## The memo

One schema, six sections, in this order, under 900 words, because it is going to a builder.

1. **Decisions.** Numbered, one line each, quoted verbatim.
2. **Still open.** Everything dodged, deferred, or waiting on a number you do not have yet.
3. **The test.** The one question, set by the kit, that must be answerable before the design is finished, with your answer or "not yet answerable" and why.
4. **What I would push back on.** The interviewer's own honest paragraph on the weakest decision.
5. **Diff against current status.** Which open items are now specified, which are still sketches, what was reversed.
6. **Carry-forward.** Written to be pasted back in as `{{CURRENT_STATUS}}`: settled decisions one line each, then the open items as the next numbered agenda.

One rule governs all six. If it was not said, it is not a decision; it goes under Still open. A memo that quietly fills a gap with a sensible default is worse than one with a long Still open list, because the builder cannot tell which is which.

Carry-forward is what makes a project accumulate instead of restarting: each interview starts where the last one ended, and the open list either shrinks or the memo says why not.

## How interviews go wrong

Each guard below is an instruction the template gives the interviewer.

**Flattery.** The model praises answers and stops pushing. Guard: no evaluation of answers except disagreement. If three items pass with nothing to disagree with, the model names the weakest thing said so far.

**Agenda drift.** A good tangent eats the session and the hard items never get asked. Guard: after each item, the model says the number of the next one. A tangent gets one follow-up, then is parked by name under Still open.

**Stacked questions.** Three questions in one turn; you answer the easiest. Guard: one question mark per turn in live mode. A second part waits for the follow-up. In batch, five questions, none with parts.

**Answering a different question.** You answer a nearby, easier question, fluently. Guard: before moving on, the model restates the question in one sentence and asks whether that was your answer to it. If not, it asks again, narrower.

**Preference dressed as decision.** "I'd like it to be fast" is a preference; "under two seconds or I turn it off" is a decision. Guard: an answer without a number, a named owner or a condition is offered back as a choice between two concrete versions. If you will not pick, it goes under Still open.

**The invented decision.** The memo states a number or a rule nobody said, because it looked like the obvious default. Guard: every Decision line carries a quote or a marked close paraphrase from this session. No quote, no decision. Things settled before the interview are not new decisions; they stay in Carry-forward.

**The test turns into a wish list.** The test section fills up with everything you want. Guard: the test is one question, answered in one sentence a builder could check. If the answer has an "and" in it, keep the part that, if false, means the design is not finished, and move the rest to Decisions or Still open.

## What it does not do

It does not design for you, write the spec, or decide anything you did not say, and it uses no tools during the interview. It works in text with voice off, at some cost in quality, for the same reasons batch does.
