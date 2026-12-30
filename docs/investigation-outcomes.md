# The method rules, run by the evaluator

Steps 4 to 7 of [the sample plan](investigation-sample-plan.md), done with
the real evaluator on 2026-12-29: the outcomes, a classification of each
violation, the general sentence the two picked incidents support, a view
script and the gap list.
[investigation-findings.md](investigation-findings.md) §2 has the earlier
result of a throwaway check; §1 here replaces it.

- **Outcomes:**
  [`incidents.outcomes.json`](../examples/investigation/incidents.outcomes.json),
  one per constraint of the method profile, at the case's own `as_of`. It
  carries a digest of the world it was computed from, so a changed record
  shows as stale. The private evaluator's `dev/evaluate-example.py` writes
  it and `--check` compares.
- **Views:** [`view.py`](../examples/investigation/view.py) prints a cause
  tree, a timeline and the general sentences' instances from the case file
  alone.
- **Gaps:** [`gaps.md`](../examples/investigation/gaps.md).
- **The record grew by one recurrence** while this was done: §4.

## 1. Outcomes

18 of 22 constraints are satisfied, on 493 records as of 2026-12-30. It was
16 of 22 a day earlier: the table shows that state, and §8 what changed it.
The constructed case `onboarding-217.json` evaluates to exactly its
hand-derived outcomes.

| Constraint | Offenders on 12-29 | Hand check | Reading |
|---|---|---|---|
| `validated-attested` | 45, now 0 | 43 | The record was incomplete. 44 had the handler's judgement and nobody's since; 1 had none. Judged on 2026-12-30 (§8). |
| `rejected-attested` | 7, now 0 | 6 | Same. All 7 were rejected by the handler only. |
| `root-cause-accepted` | 4 | 4 | Same: no process owner has accepted a root cause. |
| `root-cause-addressed` | 1 | 1 | The rule is wrong (findings §4.6): the cause was accepted, on purpose. |
| `intervention-assessed` | 1 | 1 | Assessed late, with no verdict: §2. |
| `closed-in-time` | 1 | 0 | Closed late: §3. |

The counts of the first two moved because the record changed, not because
the evaluator reads them differently. Three claims have since been
validated by a lead, the first in the record; they are not offenders.

## 2. `intervention-assessed`: 14 offenders became 1

The constraint is "Every intervention where implemented on is not empty
must be assessed within 90 days after Implementation." The evaluator
first reported 14 offenders, in three groups:

| Group | Count | Reading |
|---|---|---|
| Assessed on the day it was implemented | 6 | The window excluded the anchor's own date. |
| Not assessed, 2 to 68 days after implementation | 7 | The window was still open. |
| Not assessed, 94 days after implementation | 1 | A real deficiency, the one the hand check found. |

**Same day.** "After" was strict, and the record holds dates. Killing a
process and seeing the load return to normal within the hour is an
assessment on the implementation's date, and it offended. Six of the 20
assessed interventions are like this, four of them containment steps and
an upgrade: the ones whose effect is known soonest.

**Window still open.** A fix made two days ago and not yet assessed
offended. The same rule in the sequencing shape left those seven alone:
the evaluate corpus pins the open window for that shape
(`sequencing-window-still-open`) and had no case for an obligation with an
anchored window. Two shapes that say the same thing gave different answers
on real data.

**Decided on 2026-12-29.** Both readings changed in the evaluator: the
window of `within … after` includes the anchor's date, and an obligation
with such a window does not offend while the window is open. The cases are
`sequencing-event-on-the-anchor-date` and
`obligation-anchored-window-still-open` in
[`conformance/evaluate/`](../conformance/evaluate/), accepted into the
corpus the same day. No existing evaluate case changed its answer.

**The one that remains.** The per-request resolver fix of 2026-09-26 was
assessed on 2026-12-29, 94 days after it was made, so it offends as late.
The assessment has no verdict: the fix is in place and the three names
serve their own service, and the condition it guards against, an upstream
recreated under a running proxy, has not happened since. A fix can be
assessed and still not be tested.

## 3. `closed-in-time`

The first investigation was opened on 2026-09-25 and closed on
2026-12-29, 95 days later against a rule of 30. The other three were
opened in the last four days. The hand check reported this constraint
satisfied. It was a real deficiency of the investigation, and it stays in
the outcome as a late closure.

What kept it open was not work. Its last two unanswered questions were
answered on 2026-12-29 from the scanner's source and from commit history,
and the two rotations it was thought to be waiting for had been done three
months earlier. Nobody had closed it. `status: open` covered that state
as well as "being worked on".

Until the closure the outcome named the investigation as `overdue`: its
event had not happened. Since the closure it is an offender without that
key, which is the distinction the key was accepted for (§7). Three fixes
decided in the investigation are still not made. The method profile does
not ask for them at closure: `closed-explained` asks for a root cause
finding, and it holds.

## 4. A recurrence, written down as it happened

On 2026-12-27 the runner's job image was pruned a second time. The fix of
2026-12-04 had put a keep label on the image and described the prune as
honouring it; the filter was written into the comment and the commit
message and never into the command. The handler wrote the records the same
day: 2 occurrences, 3 claims, 4 evidence items, 7 links, 2 interventions
and 2 open questions, with the earlier fix assessed as not effective. Of
the offenders in §1 they account for three claims with only the handler's
judgement and for one intervention in each of the first two groups of §2.
Four things the recurrence shows:

- **A constraint held and the outcome happened anyway.** The
  infrastructure profile has "Every image tagged local-only must be tagged
  kept", written from the first occurrence. On 2026-12-27 it was satisfied:
  the image carried its label. The constraint measures the label, and the
  outcome depends on the prune reading it. The claim is classified
  "condition, no constraint" in the coverage file, and the hypothesis that
  names the constraint is now recorded as refuted by its test, as four
  others in the record were refuted by the fix meant to test them.
- **"Unapplied change" now covers two mechanisms.** Its definition, a
  change decided or committed that did not reach the thing it was for, fits
  both a commit never deployed and a commit that says more than it does.
  The first is found by comparing the repository with the host. The second
  is not: the repository and the host agreed.
- **Evidence written at the time is different in kind.** The four evidence
  items were collected on the day by the handler: the job's own line, the
  run's log, the operations log. Every other occurrence in this
  investigation is evidenced by commits and a report written weeks later.
  Nothing in the dictionary distinguishes the two except the dates.
- **An assessment can be impossible for a known time.** The rebuilt image
  is younger than the prune's two-day age filter until 2026-12-30, so no
  earlier prune can show that the new filter works. An intervention has no
  field for "cannot be assessed before".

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
  intervention has no time of day, so a fix is listed after everything
  timed on its day, including what it ended.
- **Times are compared as times.** The record mixes `HH:MM` and
  `HH:MM:SS`; the script parses both. Occurrences with a date and no time
  keep the file's order within the day, and the timeline counts them.
- **A fix with no implementation date reads badly.** The per-build cap
  shows as "decided, not done; effective": it reaches each project when
  that project regenerates, so it has an assessment and no single
  implementation date (findings §4.5).

`view.py general` derives each general sentence's instances from the
record and compares them with the lists stored in `general-claims.json`.
It exits non-zero when they differ, and a test runs it.

## 6. The general sentence incidents A and B support

Step 5 of the plan asks for one general sentence that both picked
incidents support, with its instances. A is the ingest incident
(`inv-ingest`), B the disk incident (`inv-disk`). The suspected shared
cause when they were picked was "a role change committed and never
applied".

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
| `d-c-filter-unwritten` | B | the keep label's exclusion from the prune | the command; it was in the comment and the commit message | an outcome: CI down a second time (§4) |

When this was written all four were validated by the handler and by nobody
else. The lead's review of 2026-12-30 confirmed three and set
`d-c-unapplied` to inconclusive: the change did go unapplied for two
weeks, but the fix it carried kept a cache prune that leaves most of the
cache, so applying it would not have removed what filled the disk (§8).
The sentence has three instances and one claim that is no longer one.

**There were no counter-instances** before that review: no claim with an
unapplied change as its cause was rejected or left inconclusive, in these
or the other two investigations. That is weaker than it sounds. The record has four
occurrences tagged as unapplied changes and every one of them is the cause
of a validated claim, which is how they came to be recorded: nobody wrote
down a change that failed to arrive and did no harm. The denominator is
missing, as it is for every general sentence here (findings §5).

## 7. Next

1. Done on 2026-12-29: both readings decided and implemented (§2), and
   their cases are in the corpus.
2. Done: `overdue`, accepted into the corpus the same day, is in the
   evaluator: it tells an offender whose event has not come from one whose
   event came late (§3).
3. Done: the resolver fix is assessed, without a verdict (§2).
4. Read the prune of 2026-12-30 for whether the label filter holds.
5. Done: the first investigation is closed (§3). Decide whether a closed
   investigation may leave decided fixes unmade without saying so.

## 8. The claims judged by a lead

On 2026-12-30 the investigation lead judged the 61 claims that had no
lead judgement. Each was first read against its incident report, the
working record and the commits by a reader who had not written the claim
and was asked to find where the claim misread its source.

| Result | Claims |
|---|---|
| Confirmed as recorded | 41: 34 validated, 7 rejected |
| Confirmed after the record was corrected | 6 |
| Validated to inconclusive | 5 |
| Machine-proposed, now validated | 3 |
| Left inconclusive, with the lead's judgement | 6: 5 machine-proposed, 1 other |

`validated-attested` and `rejected-attested` hold. The four that remain
violated are about root causes, one late assessment and one late closure.

**What the read found.** 41 claims rest on a passage of their source as
they stand. Most of the other 20 are of four kinds.

- **A claim that outlived its correction.** The report of the first
  incident was corrected on 2026-12-27: the alert fired twenty minutes in
  and was left unattended, it was not twelve hours late. The rejected
  claim still described the late alert as something that happened, and
  its link to the report still said "supports".
- **The right effect under the wrong cause.** Two claims said the build
  cache's size cap removed the runner's job image. The size cap removes
  no image. The image went to the 48-hour age filter of the image prune,
  three weeks older. The report makes the same conflation; the commit
  that fixed it does not.
- **A cause that held and a step nobody showed.** Five validated claims.
  The unapplied fix would not have removed the cache that filled the
  disk. The burst of 10-07 was the tail of a ten-day episode that the
  metric history found only on 12-28. One mechanism was validated two
  days before the measurement that confirms it. One claim had no
  judgement of any kind and evidence that does not mention its cause.
- **Counterfactuals.** Three of the machine-proposed claims say an absent
  control would have prevented or shortened the outcome. The causes held.
  Nothing in the material can settle the rest, and for one the source's
  own evidence cuts against it: three signals inside 13 minutes changed
  nothing. A fourth rests on analogy with a later occurrence and a fifth
  has no evidence for its link. All five stay inconclusive, which is now
  a judgement and not an absence of one.

**What it says about the method.**

- **Two claims in three stood as written, and the rest were wrong in a
  pattern.** None of the 20 was a wrong fact about the outcome. They were
  wrong about which of two similar mechanisms acted, or took "this held"
  for "this contributed".
- **A correction did not propagate.** The report was corrected and the
  record updated on the same day by the same hand, and one claim and one
  link kept the old reading. Nothing connects a claim to the sentence of
  the report it rests on: 91 of 194 evidence links carry no note saying
  what the evidence showed.
- **A second reading found what a later history had already shown.** The
  ten-day episode was in the record, as an occurrence, two days before
  the review. The two claims it undercuts were not revisited when it was
  added. A new occurrence does not ask which claims it bears on.
- **Inconclusive needed a reason.** The record's standing is a tag. The
  reason a claim was left open is written into its rationale, prefixed
  with the date, because a claim has no field for it.

