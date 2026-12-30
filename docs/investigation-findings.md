# What recording three real incidents showed

The result of [the sample plan](investigation-sample-plan.md): three
incidents from one small infrastructure, recorded against the investigation
dictionary as one world,
[`examples/investigation/incidents.json`](../examples/investigation/incidents.json).

- **M**, 2026-09-25: a cryptominer in the analytics container, through a
  vulnerable development endpoint in a four-month-old image.
- **P**, 2026-10-15 to 10-28: the analytics service stops ingesting three
  times, each time because ClickHouse's memory tracker read above a cap.
- **D**, 2026-09-03 to 11-24: CI build output fills a host's disk four
  times.

The source was the operators' own reports. Hosts, addresses, domains and
project names are generalised in the record; software, versions and dates
are as reported.

**This is a snapshot.** It describes the record as first made from the
reports: 50 claims, 19 method constraints. A later replay against the
alerting service's history and the metric store corrected the record. It
rejected one claim validated here (that an alert threshold delayed the
miner's detection, which is one of the three instances of "blind alerts
contribute to late detections" in §5), added an occurrence the reports
omit, and answered four of the open questions.
[investigation-constraints.md](investigation-constraints.md) §4 has that.

**Limits of this document.** The method rules were run by a throwaway
script that hard-codes the 19 constraints the profile then had, not by a
conformant evaluator, so the case file carries no outcomes. The profile
has since gained two constraints about hypotheses; see
[investigation-constraints.md](investigation-constraints.md). When this was written nobody had validated any claim as an
investigation lead (three were on 2026-12-29 and the rest on 2026-12-30, [investigation-outcomes.md](investigation-outcomes.md) §8): the record holds the standing the reports give and the
judgements of whoever handled each incident at the time. The recording is
selective; not every row of the reports' timelines became an occurrence.

## 1. The record

| | M | P | D | all |
|---|---|---|---|---|
| occurrences | 19 | 26 | 20 | 65 |
| of which outcomes | 5 | 4 | 5 | 14 |
| of which ruled out | 2 | 3 | 1 | 6 |
| causal claims | 13 | 24 | 13 | 50 |
| of which rejected | 1 | 4 | 1 | 6 |
| interventions | 10 | 10 | 6 | 26 |
| open questions | 3 | 6 | 5 | 14 |

Plus 26 evidence items, 130 evidence links and 49 attestations.

## 2. The method rules over it

Fourteen of 19 constraints are satisfied. The five that are not, and one
that is satisfied too easily:

| Constraint | Offenders | Reading |
|---|---|---|
| `validated-attested` | 43 | The record is incomplete: validated claims were judged by the incident's handler, if by anyone, and by nobody since. |
| `rejected-attested` | 6 | Same. |
| `root-cause-accepted` | 4 | Same: no process owner has accepted a root cause. |
| `intervention-assessed` | 1 | A real deficiency: the per-request resolver fix of 2026-09-26 was never assessed. Three more implemented fixes are unassessed and still inside the 90 days. |
| `root-cause-addressed` | 1 | **The rule is wrong.** See §4.6. |
| `occurrence-evidenced` | 0 | Satisfied, and too easily: 10 occurrences are evidenced only by a lost item or by the report written afterwards. See §4.9. |

The first three are one finding. A real incident is judged as it happens,
by whoever is fixing it, and that judgement is all the standing most claims
ever get. The dictionary now has an `Incident Handler` attester for it, and
the profile correctly refuses to count it as validation.

## 3. The four predictions

**Calendar dates are insufficient: confirmed.** 17 of 65 occurrences needed
a time of day. For 16 of 50 claims the cause and the effect start on the
same date, so their order is in a text field no filter can read.

**The text id for the entity is awkward: confirmed, mildly.** The record
invents 18 entity ids and 13 ids for what an intervention changes. Nothing
resolves them. It cost less than expected because none of these incidents
needed a path through the entity.

**The five-year attestation window looks wrong: not tested.** When this was
written no validation by a lead existed to apply it to. All 64 claims have
one since 2026-12-30, none old enough to test the window.

**Joint causes come up: confirmed, and reclassified.** 17 of 25 explained
effects have more than one validated cause. Two of the three reports say,
under their contributing conditions, that nothing in the record says which
were needed together. The dictionary's silence matches what investigators
actually know. It is a known unknown, not a defect, and comes off the gap
list.

## 4. What the dictionary could not hold

Each of these was met while recording. Version 2 of the dictionary changes
what the dictionary format allows; the rest is open.

### 4.1 An incident recurs

P happened three times and D four. Version 1 gave an investigation one
outcome and an occurrence one interval. **Changed:** an investigation
explains every occurrence tagged `outcome`.

Recurrence also multiplies claims: the memory cap contributed to each of
three refusals and is three claims. That cost bought something. Recorded as
one refusal with three causes, the cause tree was the same for all three
losses. Recorded as three, it shows the second loss tracing to the cgroup
observer and the third to tracker drift, with drift's part in the first
left `inconclusive`. A single record had hidden the incident's actual
shape.

The one cheap structural check, that a cause does not start after its
effect, also depends on this. Before the split it flagged two true claims.
After it, it flags one of 50, and that one names a cause that never
happened.

### 4.2 Things that did not happen

All six rejected claims were rejected because a fact was wrong, five times
the cause and once the effect: the kernel did not kill the container, the
import had landed, the attacker did not write the keys. None was rejected
as "happened, but did not contribute", which is the only kind the
constructed example has. **Changed:** an occurrence may be tagged
`ruled-out` and carries the evidence that refuted it; a new verb, `be
refuted by`, and a constraint require it.

### 4.3 Fixes cause incidents

A claim's cause is an occurrence, and an intervention is not one. In all
three incidents a fix caused a later outcome: the secret rotation took two
services down and broke two API keys, recreating containers made the proxy
serve the wrong site, enabling log shipping started a crash loop elsewhere,
and the disk prune removed an image CI needed. **Changed:** an intervention
may name the occurrence that is its `application`. This is a workaround for
a reference that cannot have two target types.

### 4.4 A fix is not effective or ineffective

Of 26 interventions, 6 are recorded as not effective, and for most the
truth is "held 20 days, outrun by a burst" or "recurrence after 5.6 days
instead of 2". **Changed:** an `effect` text beside the boolean.

Still open: "swap fixed it in practice" was an explanation held for a day
and rejected by the recurrence. It is a claim about a fix's effect, with a
standing and a history, and only claims between occurrences have those.

### 4.5 Implementation is not a date

Two fixes live in a template and reach each project when it regenerates;
whether all have is an open question in the report. One fix has no recorded
date of reaching the host. The record leaves `implemented on` empty for
all three, which reads the same as not done. Open.

### 4.6 A root cause can be accepted

D's root cause is a daily cache-bust in the build templates, chosen for
security freshness, with its cost accepted in the commit that introduced
it. Every fix bounded its consequence; none removed it. The concept's
definition, a root cause is where intervention is worthwhile, and the
constraint `root-cause-addressed` both assume the opposite.

The reports hold three such decisions: this trade-off, accepting the lost
events in P, and a memory limit recommended and deliberately not applied.
**Changed:** an intervention may be tagged `declined`. Open: a decision to
accept is not an intervention and has no record.

### 4.7 Explanations are not claims

Both retrospective reports number the explanations held, in order, with
their fate: rejected, standing, "standing, incomplete", "confirmed, shown
incomplete", "reinstated". An explanation is the set of claims believed at
a time, and incompleteness belongs to the set. In D no explanation was
rejected: each was found too narrow by the next occurrence. The record
holds the claims and loses the explanations as units. A reinstated
explanation became two claims, one inconclusive and one validated. Open.

### 4.8 Known unknowns

Each report ends with what is not known: 14 items. In a closed world an
unknown that is not a record reads as a no. **Changed:** a type, `open
question`. Still open: a date known only as a bound ("by 2026-09-17", from
the timestamp of the commit that fixed it) is recorded as that date with
the caveat in prose.

### 4.9 Evidence decays

P's logs expired after 30 days and survive as quotations; a user's report
was never kept. All three incidents lean on a report written afterwards.
**Changed:** evidence items may be tagged `lost` or `secondhand`.

"No occurrence may be evidenced only by secondhand items" has no shape,
because a tag cannot be negated in a filter. A field can (`where kind is
not interview` parses), so a quality that constraints need to exclude
should be a field, not a tag.

### 4.10 One world

A rejected theory in P names the secret rotation in M as its cause. Three
case files would have been three closed worlds, so the incidents are one
record with three investigations. That is the organizational-memory idea
arriving as a constraint of the format.

## 5. General sentences

[`general-claims.json`](../examples/investigation/general-claims.json) holds
four, in the proposed syntax that no parser accepts, with their instances
among the 50 claims:

| Sentence | Instances | Incidents | Counter-instances |
|---|---|---|---|
| Applied changes contribute to outcomes. | 5 | M, P, D | 0 |
| Blind alerts contribute to late detections. | 3 | M, P | 0 |
| Unapplied changes contribute to outcomes. | 2 | P, D | 0 |
| Unapplied changes contribute to late detections. | 1 | P | 0 |

The first is the strongest pattern in the record and none of the three
reports states it. The third names something both P and D met separately:
a fix committed and never applied to the host.

Three things this showed about the sibling language:

- **Zero counter-instances means little.** An application occurrence was
  recorded only when a fix was needed as a cause: 4 of 18 implemented
  interventions have one. The 14 fixes that caused nothing are not
  applications in the record, so the denominator is missing. A general
  sentence needs to be judged against the matching causes, with and without
  an effect, not only against claims.
- **The terms come from a taxonomy that is just starting.** `Applied
  Change` is defined by structure and needed nothing. `Unapplied Change`,
  `Blind Alert` and `Late Detection` are tags added for the purpose, which
  is how a taxonomy is built, and the set should saturate as reports
  accumulate. Two consequences until it does: a pattern counts as support
  only from incidents recorded after its tag existed, since these three
  defined the tags they match; and tagging is assumed incomplete, so a
  missing tag on any record reads as not assessed and earlier records are
  not re-tagged. Tags are then reviewed from the record itself: uses,
  investigations, first and last use per tag. Old and rarely used tags are
  candidates to drop or merge, heavily used ones are established, recent
  ones wait. Over these three incidents `machine-proposed` is unused and
  `unapplied-change` has three uses in two investigations. Knowing when a
  record was tagged needs a `recorded on` date on the occurrence, which
  the dictionary does not have; the investigation's opening date is a
  poor stand-in, since all three were recorded on one day.
- **Detection is a second causal story in every incident.** Each report
  explains the failure and, separately, why nothing alerted. Both fit the
  same types.

## 6. The generated view

A cause tree and a timeline were printed for P from the record alone. The
tree is usable in place of the report's root cause paragraph, and after the
split in §4.1 says more than it. The timeline is not: a postmortem timeline
is mostly what people did, and interventions are not occurrences, so it
shows what happened and omits the response. It also sorts times of day as
text, which works only while every time is written the same way.

## 7. The language gaps, revisited

Against [investigation.md](investigation.md) §6:

| Gap | After real data |
|---|---|
| 1. Comparing a field with a field reached by a path | Weaker than argued. Undecidable for the 16 same-day claims, and it would have flagged one claim of 50. |
| 2. Attestation with no window | Not tested. |
| 3. Attestation as a filter | Confirmed: all 50 claims carry their standing twice. |
| 4. A reference with one target type | Confirmed, the most expensive: text ids for entities and changes, a third verb for one meaning, and the `application` workaround. |
| 5. Time of day | Confirmed, the most frequent. |
| 7. Joint causes | Withdrawn as a gap (§3). |
| New: a tag cannot be negated | §4.9. |
| New: an occurrence has one interval | §4.1. No format change would help; it is what a recurrence is. |

[investigation.md](investigation.md) §7 has the current list.

## 8. Next

1. Run the profile through the real evaluator and compare with §2. Done
   on 2026-12-29: [investigation-outcomes.md](investigation-outcomes.md).
2. Validate, or reject, the 49 claims tagged validated or rejected, which
   have a handler's judgement at most.
   That also tests gap 2.
3. Decide §4.6: drop `root-cause-addressed`, or add a decision record that
   satisfies it.
4. Record interventions on the timeline, which probably means every
   implemented intervention gets an application occurrence. That fixes the
   view in §6 and the denominator in §5 at once.
5. Take time of day and the two-target reference to the rule of two: they
   now have one lexicon that needs them, on real data.
