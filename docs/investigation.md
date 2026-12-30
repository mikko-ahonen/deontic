# Investigation knowledge as structured data

**Status:** concept. Nothing here is in the language. It rests on three
real incidents recorded against the unmodified language:
[what recording them showed](investigation-findings.md), and
[their causes written as constraints](investigation-constraints.md). The
examples are under [`examples/investigation/`](../examples/investigation/)
and [`examples/infra/`](../examples/infra/).

## 1. Concept

USM Tools treats services as structured data rather than documents, so that
the same service knowledge serves human and non-human users. Apply the same
principle to root cause analysis: **model the knowledge an investigation
produces, rather than documenting the investigation in a report or a
diagram.**

| Knowledge | Question | Representation |
|---|---|---|
| Service design | How should the organization work? | USM service model |
| Compliance | What is required, permitted or prohibited? | deontic constraints |
| Investigation | What happened, why, and how do we know? | constraints evaluated over time, and a record of what was claimed and tested |

Cause trees, timelines, evidence tables, RCA reports and corrective action
plans are generated views of the same record. The goal is organizational
memory: recurring causes, ineffective controls and fixes that worked,
queryable across investigations.

## 2. Where it sits

deontic is a language that can only judge recorded state
([design](design.md) §1, §3), and it never derives one statement from
another (§15). That stays. The core never infers causality.

What this concept adds is in three places, none of them the core grammar:

1. **Lexicons for the existing language.** An investigation dictionary for
   the record of an inquiry, and a domain dictionary for the constraints
   whose values are in question. Both exist as examples.
2. **A richer evaluation contract**: a constraint's value over a range of
   dates, with what is unknown. It turned out to need one rule and no new
   outcome, so since 2026-12-30 it is a case format of the core's corpus,
   `conformance/history/`. Reading a hypothesis from two histories stays
   outside the core (§8).
3. **One sentence shape with no modal**, for a general claim relating two
   constraints (§8).

## 3. Two ways to explain an incident

An observability platform starts from events. Something deviates from a
learned baseline, other things deviate nearby in time and topology, and
proximity links them into a candidate chain. This concept starts from the
other end: from what was declared should hold, and what its value was.

Both compare reality with a norm. They differ in the kind of norm, and the
rest follows.

| | Event-first | Constraint-first |
|---|---|---|
| The norm | statistical: what usually happens | declared: what must hold |
| Origin of hypotheses | generated from the data afterwards | stated before the data is consulted |
| An observation is | a change | a state, including an absence |
| Time is | evidence: proximity raises belief | a test: precedence can only rule out |
| The causal theory is | one, implicit: connected things that co-occur are related | one per constraint, explicit and open to criticism |
| Kind of cause | production: the chain of happenings | dependence: the condition that made a difference |
| A finding is | about one event at one time | general, with instances |
| The unknown | does not appear | is an answer |
| Explanation stops | where the chain of events runs out | at a norm that was violated or missing |

Consequences worth stating:

- **Absence is observable only against an expectation.** An upgrade not
  done or a fix not applied emits no event. Against a constraint it is a
  violation.
- **A baseline absorbs a standing fault.** A vulnerable endpoint that has
  been there four months is normal.
- **Asking first makes missing data visible.** "We cannot tell" is a
  result only if the question preceded the data.
- **A constraint carries its own contrast.** It can be evaluated when no
  incident occurred. An event exists only where it happened.

They are complementary in practice. Constraints see standing conditions and
miss triggers and anything nobody thought to state; events see the trigger
and the novel. Of 46 causes in three real incidents, 29 were a constraint's
value and 9 were triggers.

## 4. What can be known

Causal truth cannot be established. What can be formalized is our own
epistemic position toward each candidate:

1. A candidate cause is a **constraint**.
2. Some constraints can be **evaluated**.
3. Its value **now** is satisfied, violated or unknown.
4. Its value **before the incident** can sometimes be recovered, from
   repository history, metrics, logs or a record of operations, for the
   parts of the period that those cover.
5. The value **held within the window** in which it could have produced the
   incident. The window comes from the theory: seconds for an exploitable
   endpoint, days for a counter that drifts.
6. There is a **theory** of why that value could produce that outcome.

A candidate that passes all six **could have contributed**. That does not
show that it did, or that it was the only contributor. It is still far more
than before, and the steps are not equal in strength:

- **Exclusion is decidable.** A constraint satisfied throughout the window
  did not contribute by being violated. Every rejected hypothesis in the
  three incidents was rejected this way, on a fact.
- **Inclusion is not.** What survives is "could have".

Three additions sharpen it.

**Contrast.** A constraint violated for six months passes steps 4 and 5
trivially. It means more if incidents fall inside its violated periods and
not outside them.

**Hindsight.** After an incident a constraint can always be written that
was violated beforehand. Such a constraint is **not evidence for the
incident that prompted it**. What the incident produces is a hypothesis:
that this constraint, had its value been otherwise, would have prevented
the outcome, shown it sooner, or bounded it. Support comes only from
afterwards.

**Experiment.** Where the condition can be controlled, replay the incident
with it and without it.

| With the condition | Without | Reading |
|---|---|---|
| fails | does not fail | strong support |
| fails | fails | the condition is not necessary; something else suffices |
| does not fail | does not fail | inconclusive: the hypothesis may be false, or the replay lacks another condition, or time |

A fix applied in production is the without-arm alone. It can refute, and
it can support weakly. Transfer from a replay to the original rests on the
replay matching in what matters.

The strength of claim throughout is *contributed*: had it been otherwise,
the outcome would have been absent, later or smaller. Neither necessity nor
sufficiency is asserted, and the incident reports themselves decline to say
which causes were needed together.

## 5. What is recorded

The investigation dictionary
([`dictionary.json`](../examples/investigation/dictionary.json)):

| Type | Holds |
|---|---|
| `investigation` | one inquiry; it explains every occurrence of it tagged `outcome` |
| `occurrence` | something that happened, held, or failed to happen. Triggers, mechanism, facts about dependencies, and things considered and `ruled-out` |
| `causal claim` | one occurrence contributed to another |
| `hypothesis` | a constraint's value before an outcome made a difference to it: prevent, detect or limit; its value in the window, since when, on what basis, and what tested it |
| `evidence item`, `evidence link` | what can be pointed at, and what it supports or contradicts |
| `intervention` | a change made because of a finding, what was observed after, and the occurrence that is its application |
| `open question` | something the investigation knows it does not know |

Occurrences and claims hold what happened. Hypotheses hold the standing
conditions, as constraints. An incident needs both.

**Standing is recorded acts, not a field.** A claim's standing is the
attestations about it (design §9): a designated system under a rubric for a
machine's proposal, whoever handled the incident for a judgement made at
the time, an investigation lead for validation. The three are different
attesters, and the profile does not count the second as the third.

**The method of investigation is a profile.**
[`investigation-method`](../examples/investigation/profile.json) has 22
ordinary constraints: every statement rests on evidence, standing agrees
with attestations, a root cause is addressed, a fix is assessed, a
hypothesis said to be tested names its test. They judge whether the record
is complete and consistent, never whether its findings are true.

**The domain is another lexicon.**
[`examples/infra/`](../examples/infra/) holds 28 constraints over a small
infrastructure. Three say what an incident is, as the constraint whose
violation is the thing to explain. The rest are conditions.

## 6. What three incidents showed

In brief; the two linked documents have the detail.

- **No new sentence was needed to record them.** 399 records, 29 of
  them hypotheses, on the unmodified language; 461 and 35 with the
  fourth incident below, 481 with the recurrence of 2026-12-27
  ([investigation-outcomes.md](investigation-outcomes.md) §4), 492
  with the loop of 2026-10-24 established and the deploy fix recorded, and
  493 with the migration check of 2026-12-30.
- **Incidents recur**, and recording each recurrence separately changed the
  causal picture.
- **Fixes cause incidents.** Five validated claims across all three have
  an applied change as the cause.
- **A root cause can be accepted**: a security constraint that held, and
  whose holding filled a disk.
- **29 of 46 causes are a constraint's value**; six more are changes an
  operations log would list.
- **Half the constraints are evaluable as of a past date from what exists
  today.** Most of the rest wait on a log of operations.
- **Of 29 hypotheses, 9 have been tested by a fix**: 5 support, 4 refute,
  all one-armed.
- **25 were replayed against history; four have no history.** The replay
  confirmed 24 values and overturned a validated claim. One report blames a
  late alert on its threshold. The alert fired twenty minutes in and went
  unattended for twelve hours; the same happened in a second incident.
  Neither report says so.
- **A replay settles a value, not a theory.** Twenty hypotheses are
  untested by any fix or experiment, fifteen of them with a confirmed
  value.
- **A fourth incident, found later in the alert history, was judged
  against the constraints as they stood.** Detection constraints put in
  force after one incident held at this one, and it was detected in
  minutes. The two constraints it violated were already cited by the
  others and unfixed. Two of its seven causes had no constraint.

## 7. What the language cannot say

Each was met in practice. Under the rule of two (design §4) the first
three now have two lexicons that need them.

1. **Time of day.** The format's finest kind is a date. 16 of 50 claims
   have cause and effect on one date, and a lead of one hour is recorded as
   0 days.
2. **A reference with more than one target type.** Text ids for entities,
   three verbs for one meaning, and an occurrence standing in for an
   intervention.
3. **A constraint as a referent.** Hypotheses, outcomes and general claims
   are statements about constraints. A constraint has a stable id and a
   policy digest and is not an entity of any world, so it is named by text.
4. **Attestation as a filter.** Standing is recorded twice, as a tag and as
   attestations.
5. **A tag cannot be negated** in a filter; a field can.
6. **An attestation with no freshness window.** Not yet tested on real
   data.

Refused by the core permanently, and so the sibling's: reachability over
claims, unknown as distinct from false, and everything in §8.

## 8. The sibling

Proposed. It adds an evaluation contract and one shape, and reuses
everything else.

**Outcome history.** A constraint evaluated over a range of dates gives
intervals of satisfied, violated and unknown, each with its basis:
derived from a record of what was done, or observed. The two can disagree,
and where they do is a finding: twice in three incidents a change was in
the repository and not on the host.

The format is in the core's corpus since 2026-12-30
(`conformance/history/`, three cases over the fixture): it is an evaluate
case with a range, and it uses nothing the core refuses. Unknown did not
need to be an outcome, and the basis of an interval is not recorded. What
stays the sibling's is everything read from histories, below. Two cases
on real data exist:
[`disk-september.json`](../examples/infra/history/disk-september.json),
three constraints on each of twenty days, and
[`disk-cleanup-autumn.json`](../examples/infra/history/disk-cleanup-autumn.json),
four constraints on each of 118. They needed one new rule, that a record
may say when it is in force, and no new outcome value. A constraint over
events, once violated, stays violated, so a violated interval may say
which offenders are still overdue. A hypothesis is then read from two
histories: onsets of the outcome while the condition was violated against
onsets while it held, and for a detector its misses and false alarms
([investigation-constraints.md](investigation-constraints.md) §5).

**A hypothesis is judged from two histories.** Given the condition's
history, the outcome's, and the window: excluded, candidate or unknown,
with the lead time. This replaces what the example records by hand.

**The general claim.**

    Violations of <constraint> contribute to violations of <constraint>
    within <duration>.

It is the theory of §4 step 6, stated once and reused. Judged against the
two histories it yields a contrast: how often the outcome was violated
inside the condition's violated periods, and how often outside. Its answer
is never "true". It is counts, and periods not covered.

**An experiment is two evaluate cases.** Two worlds; in each, the condition
constraint and the outcome constraint. The first confirms that the
manipulation took hold. The hypothesis predicts that both flip together.
The corpus format already expresses this.

**Carried over from the core:** a check that cannot fail must not report
support, and a construct an implementation does not support is skipped.

## 9. AI-native investigation

A model can propose occurrences, claims and constraints from reports and
operational data, find evidence gaps, retrieve comparable findings and
propose changes to the service model. Each leaves records, and its
judgements are attestations under a versioned rubric. About a hundred
records per incident is not something a person writes by hand: the model
records, a person validates, and the profile is where an organization
states how much confirmation a machine's claim needs.

One caution from the examples: the same reader recorded the incidents,
wrote the constraints and found the patterns. A second recorder working
from the same reports is the fair test.

## 10. Continuous improvement

A hypothesis that survives motivates a change to a routine, a
responsibility, a control or a constraint. The change is recorded, and its
application is the experiment. A constraint written after one incident is
in force before the next, so the next investigation starts with candidates
and some violations are seen before anything breaks. That is the loop
between compliance and investigation, closed.

## 11. Scope, in order

1. Done: the investigation dictionary and method profile, a constructed
   example, three real incidents, their causes as constraints, a replay
   by hand of every hypothesis that has a history, a fourth incident judged
   against the constraints as they stood, and two outcome histories with
   hypotheses read from them.
2. Repeat that replay with an implementation, for the constraints that
   need only the repository as of each incident.
3. A record of operations with times and post-checks, as a source of
   history.
4. Done: history cases are a format of the core's corpus, and `overdue` is
   in the evaluate corpus for both shapes that can carry it. The
   hypothesis reading remains an example.
5. Core changes where the rule of two is met: time of day first.

**The goal is shared, machine-readable organizational knowledge connecting
service design, compliance and continuous improvement.**
