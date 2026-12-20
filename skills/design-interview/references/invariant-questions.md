# The ten invariant questions

Every interview asks these ten, in some form, whatever the subject. They are not the agenda. They are a coverage check you run on the agenda while you build it. An invariant counts as covered if an agenda item asks it, or if the current status already answers it in the person's own words. Anything uncovered gets appended to the agenda. Number 9 is always the last question of the session.

The kits tag each agenda item with the invariants it covers (I1 to I10), and every kit covers all ten. So no invariant is asked only for one kind of subject.

## The list

**I1. What is it for, in one sentence you would say to a stranger?**
Everything else is ordered by this. The "stranger" clause matters: the sentence you say to yourself is usually a feature list, and the one you would say to a stranger is the purpose.

**I2. What does it replace, including doing nothing?**
A design that replaces nothing has no baseline, so nobody can say whether it is better. Naming "doing nothing" as a candidate is how you find out it is optional.

**I3. Who uses it, and who is affected by it without choosing to?**
The first half gives you the audience. The second half finds the people a design hurts quietly: the on-call engineer, the reader of a ghostwritten post, the person an agent messages.

**I4. What does it cost, in money and in attention, per week?**
Money is the cost people remember. Attention is the one that kills projects: a tool that needs checking twice a day gets switched off by the third week. Per week, because per month hides it.

**I5. What does it do on the bad day?**
The bad day is when it is wrong, or down, or the person is angry. Design for it now, while nobody is losing anything, because on the day itself the rule will be made up under pressure.

**I6. What must it never do?**
Hard limits are the cheapest part of a design to write and the most expensive to discover. Ask for a rule, not a tone: "never moves more than a set amount" is a limit, "be careful with money" is not.

**I7. What proves it works, that you could check without asking it?**
Sharpened from "what proves it works". Anything that grades itself will find a reason to pass, so the proof has to come from outside: a number, a log, a reader, a price.

**I8. What would make you shut it off?**
The kill criterion. If the person cannot name one, that is a finding, not a gap, and it goes in the memo as such.

**I9. What are you avoiding deciding?**
Asked last, every time, because by the end of a session the person knows which item they talked around. It is the question that most often produces the real next agenda.

**I10. Who is allowed to change it, including itself?**
This replaces the candidate "what would make you not trust it", and it is the one replacement. Trust is what I5 to I8 add up to; asked on its own it gets a feeling, not a decision. What none of the others cover is change authority: who may move a threshold, rewrite a rubric, alter a voice, deploy a config. Designs rot through changes nobody owned, and a system that can rewrite its own scorecard has no scorecard.

## How to ask them

Never read them out as a list. Fold each into the subject's own language: for an agent, I6 is "what is the number it must never cross"; for a newsletter, it is "what claim will you never make in your own name". The kit does this for you. If you write a custom agenda, tag each item with the invariants it covers and check all ten are there before you paste.
