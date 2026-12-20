# Design Interview

An interview system for finishing a design out loud. A model asks the questions in dependency order, you answer in sentences, and it hands back a decision memo a builder can work from.

It works for agent personas, product features, services and writing voices, with a fallback for anything else.

## Run it

1. Pick a kit in `references/subject-kits.md`.
2. Write current status the way the kit says: what exists, what is settled, what is not built.
3. Fill `templates/interview-prompt.md`, replacing `{{MODE}}` with the live block.
4. Paste it into a chat with voice on and answer out loud. Say "memo" when the agenda is done.
5. Check the Decisions section against what you actually said. Anything you did not say goes under Still open.
6. Keep the memo; its Carry-forward block is your current status next time.

## Files

| Path | What it is |
|---|---|
| `SKILL.md` | The spec: loop, rules, modes, memo, failure modes |
| `references/subject-kits.md` | Five kits: what to gather, slots, agenda, memo shape |
| `references/invariant-questions.md` | The ten questions every interview asks |
| `templates/interview-prompt.md` | What you paste, with slots |
| `templates/memo.md` | The six-section memo schema |
| `examples/alpha.md` | A filled prompt for a trading agent profile |
| `scripts/check.py` | Verifies slots, kits, memo sections, no dashes |

## Live or batch

Live, one question at a time, voice on, produces better material: follow-ups land while the thought is warm, contradictions get caught in the same breath, and hesitation after a hard question is information. Batch mode sends five questions a round for when a call is not possible, and exists as the accessibility fallback.

## The rule that matters

If it was not said, it is not a decision. A memo that fills a gap with a sensible default is worse than one with a long Still open list, because the builder cannot tell which is which.
