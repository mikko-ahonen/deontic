# The method rules, run by the evaluator

Step 4 of [the sample plan](investigation-sample-plan.md), done with the
real evaluator on 2026-12-29, and the view of step 6 as a kept script.
[investigation-findings.md](investigation-findings.md) §2 has the earlier
result of a throwaway check; this replaces it.

- **Outcomes:**
  [`incidents.outcomes.json`](../examples/investigation/incidents.outcomes.json),
  one per constraint of the method profile, at the case's own `as_of`. It
  carries a digest of the world it was computed from, so a changed record
  shows as stale. The private evaluator's `dev/evaluate-example.py` writes
  it and `--check` compares.
- **Views:** [`view.py`](../examples/investigation/view.py) prints a cause
  tree, a timeline and the general sentences' instances from the case file
  alone.
- **The record grew by one recurrence** while this was done: §4.

## 1. Outcomes

16 of 22 constraints are satisfied. The constructed case
`onboarding-217.json` evaluates to exactly its hand-derived outcomes.

| Constraint | Offenders | Hand check | Reading |
|---|---|---|---|
| `validated-attested` | 45 | 43 | Record incomplete. 44 have the handler's judgement and nobody's since; 1 has none. |
| `rejected-attested` | 7 | 6 | Same. All 7 were rejected by the handler only. |
| `root-cause-accepted` | 4 | 4 | Same: no process owner has accepted a root cause. |
| `root-cause-addressed` | 1 | 1 | The rule is wrong (findings §4.6): the cause was accepted, on purpose. |
| `intervention-assessed` | 14 | 1 | Three different things: §2. |
| `closed-in-time` | 1 | 0 | A real deficiency: §3. |

The counts of the first two moved because the record changed, not because
the evaluator reads them differently.

## 2. `intervention-assessed`: 14 offenders are three groups

The constraint is "Every intervention where implemented on is not empty
must be assessed within 90 days after Implementation."

| Group | Count | Reading |
|---|---|---|
| Assessed on the day it was implemented | 6 | The rule is wrong for dates. |
| Not assessed, 2 to 68 days after implementation | 7 | The evaluator and the corpus disagree with the sequencing shape. |
| Not assessed, 94 days after implementation | 1 | A real deficiency, the one the hand check found. |

**Same day.** "After" is strict, and the record holds dates. Killing a
process and seeing the load return to normal within the hour is an
assessment on the implementation's date, and it offends. Six of the 19
assessed interventions are like this, and they are the containment steps:
the ones whose effect is known soonest. This is the time-of-day gap again
(findings §7, gap 5), now with a count from an evaluator. Until times
exist, the choice is between "on or after" and marking every same-day
check as an offender.

**Window still open.** A fix made two days ago and not yet assessed
offends. The same rule in the sequencing shape, "Assessment must occur
within 90 days after Implementation", was evaluated against the same
record: it leaves those seven alone and reports the other seven. The
evaluate corpus pins the open window for the sequencing shape
(`sequencing-window-still-open`) and has no case for an obligation with an
anchored window, so the evaluator's reading there is its own. Two shapes
that say the same thing give different answers on real data. This needs a
corpus case, and probably the sequencing reading.

Read with both corrections, the constraint has one offender: the
per-request resolver fix of 2026-09-26, never assessed.

## 3. `closed-in-time`

The first investigation was opened on 2026-09-25 and is still open, with
two questions unanswered. The other three were opened in the last four
days. The hand check reported this constraint satisfied. It is a real deficiency of the investigation, and also a
sign that "open" is covering two states: being worked on, and finished
except for questions nobody expects to answer.

## 4. A recurrence, recorded as it happened

On 2026-12-27 the runner's job image was pruned a second time. The fix of
2026-12-04 had put a keep label on the image and described the prune as
honouring it; the filter was written into the comment and the commit
message and never into the command. The record gained 2 occurrences, 3
claims, 4 evidence items, 7 links, 2 interventions and 2 open questions,
and the earlier fix is now assessed as not effective. Four things this
showed:

- **A constraint held and the outcome happened anyway.** The
  infrastructure profile has "Every image tagged local-only must be tagged
  kept", written from the first occurrence. On 2026-12-27 it was satisfied:
  the image carried its label. The constraint measures the label, and the
  outcome depends on the prune reading it. The claim is classified
  "condition, no constraint" in the coverage file, and the hypothesis that
  names the constraint is now recorded as refuted by its test: the fix made
  the constraint hold and the outcome recurred. Five of the record's
  hypotheses are now refuted by the fix that was meant to test them.
- **"Unapplied change" now covers two mechanisms.** Its definition, a
  change decided or committed that did not reach the thing it was for, fits
  both a commit never deployed and a commit that says more than it does.
  The first is found by comparing the repository with the host. The second
  is not: the repository and the host agreed. The general sentence
  "Unapplied changes contribute to outcomes" gained an instance (3, in two
  investigations), and its instances no longer share a way of being
  detected.
- **Evidence written at the time is different in kind.** The four evidence
  items were collected on the day by the handler: the job's own line, the
  run's log, the operations log. Every other occurrence in this
  investigation is evidenced by commits and a report written weeks later.
  Nothing in the dictionary distinguishes the two except the dates.
- **An assessment can be impossible for a known time.** The rebuilt image
  is younger than the prune's two-day age filter until 2026-12-30, so no
  earlier prune can show that the new filter works. The record holds this
  as an open question. An intervention has no field for "cannot be assessed
  before".

## 5. The views

`view.py tree` and `view.py timeline` were read for the disk
investigation in place of its report.

- **The tree is usable.** Each outcome lists its causes with standing,
  evidence counts and the fixes made against each cause, including
  "NOT effective".
- **One outcome has no explanation.** The stretch of 2026-09-23 to 10-07,
  added from the metric history, has no claim under it. The tree prints
  that; the method profile does not ask for it while the investigation is
  open.
- **The timeline now shows the response.** Interventions appear as "did",
  "decided" and "checked" rows beside the occurrences, which was the defect
  noted in findings §6. They are placed by date only, since an
  intervention has no time of day: on 2026-12-27 the rebuild is listed
  after the outcome's end, which it caused.
- **Times are compared as times.** The record mixes `HH:MM` and
  `HH:MM:SS`; the script parses both. 12 of the disk investigation's events
  and outcomes have a date and no time, and their order within a day is
  the file's.
- **A fix with no implementation date reads badly.** The per-build cap
  shows as "decided, not done; effective": it reaches each project when
  that project regenerates, so it has an assessment and no single
  implementation date (findings §4.5).

`view.py general` derives each general sentence's instances from the
record and compares them with the lists stored in `general-claims.json`.
It exits non-zero when they differ, and a test runs it.

## 6. The general sentence incidents A and B support

Step 5 of the plan asks for one general sentence that both incidents
support, with its instances. A is the ingest incident (`inv-ingest`), B the
disk incident (`inv-disk`). The suspected shared cause when they were
picked was "a role change committed and never applied".

> **A change that was decided or committed, and did not reach the thing it
> was for, contributes to an outcome or to its late detection.**

In the record's terms this is two of the sentences in
`general-claims.json`: "Unapplied changes contribute to outcomes" and
"Unapplied changes contribute to late detections".

| Claim | Incident | The change | What it did not reach | Effect |
|---|---|---|---|---|
| `p-c-env-loop` | A | the shipper's environment file | the third host's role never rendered it | an outcome: the shipper crash-looped 2,414 times, unnoticed for 29 hours |
| `p-c-unapplied` | A | the alerting fix, committed and declared verified | no host had the role re-run, and the dashboard service had not loaded the rule | late detection of the second occurrence |
| `d-c-unapplied` | B | the fix of 09-03 | a role that routine deploys do not run; unapplied for two weeks | an outcome: the second disk fill |
| `d-c-filter-unwritten` | B | the keep label's exclusion from the prune | the command; it was in the comment and the commit message | an outcome: CI down a second time |

All four are validated by the handler and by nobody else. **There are no
counter-instances:** no claim with an unapplied change as its cause was
rejected or left inconclusive, in these or the other two investigations.
That is weaker than it sounds. The record has four occurrences tagged as
unapplied changes and every one of them is the cause of a validated claim,
which is how they came to be recorded: nobody wrote down a change that
failed to arrive and did no harm. The denominator is missing, as it is for
every general sentence here (findings §5).

The sentence also joins two mechanisms (§4): three instances are a commit
that was never deployed, and one is a commit that says more than it does.

## 7. Gaps

[`gaps.md`](../examples/investigation/gaps.md) lists what the dictionary or
the rules could not hold, each with the record that was wanted and the
workaround used.

## 8. Next

1. Add an evaluate case for an obligation with an anchored window that is
   still open, and decide the reading.
2. Decide same-day: "on or after" for dates, or wait for time of day.
3. Assess the resolver fix of 2026-09-26, or record why it cannot be.
4. Read the prune of 2026-12-30 and answer the open question about the
   label filter.
5. Split "open" for an investigation, or close the first one with its
   questions marked as not expected to be answered.
