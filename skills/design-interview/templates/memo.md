# Memo template

The interviewer writes this at the end of the session. Six sections, in this order, under 900 words. It goes to a builder, not to an audience.

Before you hand it on, audit it: read each Decision against the conversation. Anything you cannot find there moves to Still open.

```markdown
# Design memo: <subject>

<date>. <live or batch>. Interview <n> on this subject.

## Decisions

Numbered, one line each, in the person's words. Use a close paraphrase only when the
quote would be unreadable, and mark it (paraphrase). Every line traces to something said
in this session. Things settled before the session are not listed here.

1. "<quote>"
2. "<quote>"

## Still open

Everything dodged, deferred, parked as a tangent, or waiting on a number the person does
not have. For each: what was said, if anything, and what would close it.

- <item>: <what was said>. Closes when <condition>.

## The test

The question: <the kit's test, as written in the prompt>

Answer: <one sentence a builder could check, in the person's words>
or: Not yet answerable, because <what is missing>.

## What I would push back on

One paragraph, the interviewer's own view. The weakest decision made, why, and what it
costs if it is wrong. Said once.

## Diff against current status

Now specified: <open items from the status that this session closed>
Still a sketch: <open items discussed but not closed>
Reversed: <anything previously settled that changed, with the quote that changed it>

## Carry-forward

Paste this block in as {{CURRENT_STATUS}} next time. Its open list is your next {{AGENDA}}.

Settled as of <date>:
- <one line per settled decision, from this memo and every earlier one>

Open, in dependency order:
1. <item>: <what the answer unlocks>
2. <item>: <what the answer unlocks>
```

## Per-kit adjustments

The schema does not change. What changes is what the test asks and what a builder needs to see in Decisions; each kit in `references/subject-kits.md` says this under "Memo shape". Keep adjustments inside the six sections. A seventh section is how memos start growing back into specs.
