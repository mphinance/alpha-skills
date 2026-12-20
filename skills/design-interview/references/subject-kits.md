# Subject kits

A kit tells you three things for one kind of subject: what to gather before the interview, how to fill every slot in `templates/interview-prompt.md`, and what the memo needs to show a builder. Pick the kit that fits. If two fit, pick the one whose test question you most need answered. If none fits, use the unknown subject kit rather than forcing a near miss, because a forced fit imports the wrong agenda, and a wrong agenda wastes a session more thoroughly than a generic one.

Preparation is the only step where tools are allowed. Read whatever exists, then close the laptop.

## Slots

Every kit fills every slot below except `{{MODE}}`.

`{{SUBJECT}}`: the name of the thing being designed.
`{{SUBJECT_KIND}}`: what kind of thing it is, in a short phrase.
`{{PURPOSE}}`: what it is for, quoted from the person if they have said it anywhere. If they have not, write "not yet stated" and make I1 the first agenda item.
`{{AUDIENCE}}`: who it is for, and who is affected without choosing.
`{{PERSON}}`: how the interviewer refers to the person being interviewed. A first name, or "the owner".
`{{CURRENT_STATUS}}`: what exists, what is settled, what is not built. For a returning subject, the last memo's Carry-forward block, pasted as is.
`{{AGENDA}}`: the numbered open decisions, in dependency order, each with a note on what its answer unlocks.
`{{CONSTRAINTS}}`: what is fixed and not up for discussion this session: budget, deadline, platform, legal, decisions made elsewhere.
`{{STAKES}}`: one or two sentences naming what is lost on a bad day. This is the risk the interviewer calls once.
`{{TEST}}`: the one question that must be answerable before the design is finished.
`{{MODE}}`: not filled by the kit. Replace it with the live or batch block from the template. Live is better; use batch only when a call is not possible.

Agenda items below are tagged with the invariants they cover (see `invariant-questions.md`). Delete items the status already answers, add the subject's own open items, keep the order.

## Kit: persona or agent profile

**Use it for** an assistant, an agent, a character, a bot: anything defined by how it talks, what it remembers, what it may do and what it refuses.

**Gather before.** The current instructions or personality file, a verbatim sample of it speaking, the tools and accounts it can reach, any limits already configured (and who set them), and anything the person has published or said about why it exists. Current status is what runs today and what it can touch, not what it is meant to become.

**Slots.**
`{{SUBJECT}}`: its name.
`{{SUBJECT_KIND}}`: "agent profile" or "persona", plus its domain, for example "trading agent profile".
`{{PURPOSE}}`: the person's own sentence about why it exists.
`{{AUDIENCE}}`: who talks to it, and who it talks to or acts on.
`{{PERSON}}`: the owner's first name, or "the owner".
`{{CURRENT_STATUS}}`: what runs, a verbatim sample of its voice, what it is connected to, what limits exist and who chose them, and the numbered not-built list.
`{{AGENDA}}`: from the skeleton below.
`{{CONSTRAINTS}}`: disclosure rules, accounts it must not touch, anything legally fixed.
`{{STAKES}}`: what it can do with the access it holds: money it can move, people it can message, things it can say in the owner's name.
`{{TEST}}`: "What is the first real thing it is allowed to do on its own, for whom, at what size, and what has to be true before it does it?"

**Agenda skeleton.**
1. Authority: what it does on its own, what it stages for one approval, what it never does. Unlocks every limit and every later item. (I6, I10)
2. The hard limit, as a number or a rule, not a tone. Unlocks the first action. (I4, I6)
3. The first action, concretely. Unlocks the test. (I7)
4. Who it speaks to and for, and who hears it without choosing to. Unlocks the voice and the refusals. (I3)
5. Memory: what it must remember to be useful in six months, and what it must never remember or repeat back. (I6)
6. The voice when it disagrees, and what it may interrupt for. (I1, I4)
7. The bad day: it is wrong and the owner is angry. Name the rule now. (I5)
8. Proof: how you would know it is working without asking it. (I7)
9. Self-change: may it change its own instructions, thresholds or scorecard, or only propose and wait? (I10)
10. What it replaces, if the status does not already say. (I1, I2)
11. The kill criterion. (I8)
12. What are you avoiding deciding? (I9)

**Memo shape.** Decisions must include the authority level and any hard limit as stated, or both go under Still open. The test is written as a rule an engineer could implement.

## Kit: product feature

**Use it for** a feature, a screen, a flow, a plan tier: something users touch, inside a product that already exists.

**Gather before.** The request or problem statement, the users or tickets asking for it, the parts of the product it touches, what has been tried, the metrics you can actually measure, and any deadline. Current status is what ships today near this feature and what is already built or promised for it.

**Slots.**
`{{SUBJECT}}`: the feature's working name.
`{{SUBJECT_KIND}}`: "product feature in" plus the product.
`{{PURPOSE}}`: the problem it solves, in the person's words or the user's.
`{{AUDIENCE}}`: the user it is for, and the users it changes things for without being asked.
`{{PERSON}}`: the product owner's first name, or "the owner".
`{{CURRENT_STATUS}}`: what ships now, what is built, what is promised, what the numbers say, and the open list.
`{{AGENDA}}`: from the skeleton below.
`{{CONSTRAINTS}}`: deadline, platform, pricing already set, anything legal or contractual.
`{{STAKES}}`: what it breaks for existing users if it is wrong: data, money, trust, a workflow they depend on.
`{{TEST}}`: "What is the smallest version that ships, for which user, and what number by what date says it worked?"

**Agenda skeleton.**
1. The job: who has the problem and how they solve it today. Unlocks scope. (I1, I2, I3)
2. The user it is not for. Unlocks what it leaves out. (I3)
3. The smallest version worth shipping. Unlocks cost and the test. (I1, I7)
4. What it will not do, stated as scope that is out. (I6)
5. Cost: build time, running cost, support load, team attention. (I4)
6. The bad day in front of a user: wrong data, slow, down, misused. (I5)
7. The number that says it worked, and the date you check it. (I7)
8. Ownership after launch: who decides changes to its behaviour. (I10)
9. The kill criterion: the number by the date that means you remove it. (I8)
10. What are you avoiding deciding? (I9)

**Memo shape.** Decisions separate in-scope from out-of-scope explicitly. The test names a user, a version and a dated number.

## Kit: service or infrastructure

**Use it for** a service, a pipeline, a deployment, a migration: anything defined by what runs where, what fails, and what it costs.

**Gather before.** A list or diagram of what runs where, current hosting and bills, recent incidents, dependencies in both directions, who gets paged, and any existing backups and how recently they were restored. Current status is what is running in production today, not the target architecture.

**Slots.**
`{{SUBJECT}}`: the service or system name.
`{{SUBJECT_KIND}}`: "service", "pipeline", "migration" or similar, plus where it runs.
`{{PURPOSE}}`: what it serves, in the person's words.
`{{AUDIENCE}}`: who and what depends on it, including whoever gets paged.
`{{PERSON}}`: the owner's first name, or "the owner".
`{{CURRENT_STATUS}}`: what runs where, monthly cost, last incident, backup state, and the open list.
`{{AGENDA}}`: from the skeleton below.
`{{CONSTRAINTS}}`: provider, budget ceiling, compliance, anything another team owns.
`{{STAKES}}`: what is lost on a bad day: data, an outage users see, a bill that runs away overnight.
`{{TEST}}`: "If the most important component dies at the worst hour, what happens in the next ten minutes, and who finds out?"

**Agenda skeleton.**
1. What it serves, and what it replaces or retires. Unlocks everything. (I1, I2)
2. Who depends on it, people and systems, and who gets paged. Unlocks the failure item. (I3)
3. What runs where, and which piece holds state. Unlocks cost and recovery. (I4)
4. The cost ceiling, per month in money and per week in on-call attention. (I4)
5. Failure: which dependency goes first, what users see, what it does with bad state. (I5)
6. Data: what it must never lose and never expose. (I6)
7. Recovery: backups, restores, when one was last tested. (I5, I7)
8. Proof it is healthy, checked from outside the service. (I7)
9. Change: who may deploy, migrate or change config, and how rollback works. (I10)
10. The retirement criterion: what makes you turn it off or replace it. (I8)
11. What are you avoiding deciding? (I9)

**Memo shape.** Decisions include a one-line "runs where" per component if it was decided. The test answer names a person or an alert, not "monitoring".

## Kit: writing voice

**Use it for** a publication, a series, a newsletter, a recurring format, or a voice a model will write in.

**Gather before.** Three to five pieces the person considers on-voice and one they consider off-voice, the audience, the cadence, who edits, and any style notes that exist. Current status is what has been published and what the person already says the voice is.

**Slots.**
`{{SUBJECT}}`: the publication, series or voice name.
`{{SUBJECT_KIND}}`: "writing voice", "series" or "recurring format", plus where it appears.
`{{PURPOSE}}`: what a reader leaves with, in the person's words.
`{{AUDIENCE}}`: the reader, and who reads it without being the target.
`{{PERSON}}`: the writer's or editor's first name, or "the owner".
`{{CURRENT_STATUS}}`: what has been published, a short quoted sample of the voice at its best, what is settled about format and cadence, and the open list.
`{{AGENDA}}`: from the skeleton below.
`{{CONSTRAINTS}}`: platform, legal or disclosure rules, cadence already promised to readers.
`{{STAKES}}`: what goes wrong in the person's name: a false claim, a tone that costs readers, a piece that reads as written by someone else.
`{{TEST}}`: "Could someone else write the next issue from this memo alone, and what is the first thing you would correct?"

**Agenda skeleton.**
1. What it is for and what it replaces in the reader's week. Unlocks everything. (I1, I2)
2. The reader, and who reads it without being the target. (I3)
3. The voice when it disagrees or delivers bad news. (I1)
4. The recurring format: length, structure, cadence. (I4)
5. Words, moves and claims it never uses. (I6)
6. Cost: hours per piece, who edits, attention per week. (I4)
7. The bad day: a piece goes out wrong, or there is nothing to say on deadline. (I5)
8. Proof it is working other than how it feels: a number, a reply, a renewal. (I7)
9. Who may change the voice: an editor, a guest, a model drafting. (I10)
10. The kill criterion: what makes you stop the series. (I8)
11. What are you avoiding deciding? (I9)

**Memo shape.** Decisions quote the person's own examples of on-voice and off-voice lines. The test answer names a correction, not a feeling.

## Kit: unknown subject

**Use it for** anything that fits none of the four above: a process, a policy, a physical project, a personal system. It exists because the alternative is a near-miss kit asking the wrong questions.

**Gather before.** Whatever exists in writing. If nothing does, ask the person for three sentences before the session: what it is, what exists, and what is stuck. Current status is those three sentences plus anything they point you to.

**Slots.**
`{{SUBJECT}}`: the person's name for it.
`{{SUBJECT_KIND}}`: the person's own short description of what kind of thing it is.
`{{PURPOSE}}`: their sentence, or "not yet stated".
`{{AUDIENCE}}`: who it is for, or "not yet stated".
`{{PERSON}}`: their first name, or "the owner".
`{{CURRENT_STATUS}}`: the three sentences, plus anything settled and the open list.
`{{AGENDA}}`: from the skeleton below.
`{{CONSTRAINTS}}`: whatever they say is fixed, or "none stated".
`{{STAKES}}`: what they lose if it goes wrong; if you cannot tell, write "unknown: ask in item 1", and the interviewer will.
`{{TEST}}`: "What is the first concrete thing that gets done, by whom, and what has to be true before it starts?"

**Agenda skeleton.**
1. What it is for, what it replaces, and what is lost if it goes wrong. (I1, I2, I5)
2. Who uses it and who is affected without choosing. (I3)
3. The decision everything else depends on. Ask them to name it, then decide it. (I9)
4. Cost, in money and attention. (I4)
5. What it must never do. (I6)
6. The bad day. (I5)
7. Proof it works, checked from outside. (I7)
8. Who may change it. (I10)
9. The kill criterion. (I8)
10. What are you avoiding deciding? (I9)

**Memo shape.** Unchanged. Expect the Carry-forward to recommend a kit for next time, if the session made the subject's kind clear.
