# Gaps met while recording and checking

The note the [sample plan](../../docs/investigation-sample-plan.md) asks
for: each thing that had no place in the dictionary or that a rule got
wrong, with the record or sentence that was wanted and the workaround
used. Nothing was bent to fit; where a workaround changed the dictionary,
that is said.

The first ten were met while recording the three reports and are argued in
[investigation-findings.md](../../docs/investigation-findings.md) §4. The
rest were met on 2026-12-29, running the evaluator and writing down a
recurrence the day it happened
([investigation-outcomes.md](../../docs/investigation-outcomes.md)).

## From recording the reports

| # | Wanted | Workaround | State |
|---|---|---|---|
| 1 | One incident that happened four times, with one outcome | An investigation explains every occurrence tagged `outcome`; a cause shared by recurrences is a claim per recurrence | Dictionary changed; the duplication stays |
| 2 | "This did not happen", as something a claim can be rejected for | An occurrence tagged `ruled-out`, with what refuted it | Dictionary changed |
| 3 | "This fix caused that outcome" | An intervention names the occurrence that is its `application` | Workaround for a reference with one target type |
| 4 | "It held for 48 days and then was outrun" | An `effect` text beside the `effective` boolean | Dictionary changed; no filter reads the text |
| 5 | A fix that reaches each project when it regenerates | `implemented on` left empty, `assessed on` filled | Open; the view prints "decided, not done; effective" |
| 6 | "The root cause is accepted, on purpose" | An intervention tagged `declined` | The rule `root-cause-addressed` still offends; open |
| 7 | The explanation people held, as distinct from its claims | None; the claims carry it | Open |
| 8 | "Nobody knows this" | A type, `open question` | Dictionary changed |
| 9 | "The evidence existed and is gone" | Evidence items tagged `lost` or `secondhand` | Dictionary changed; a tag cannot be negated, so "evidenced by something still held" cannot be asked |
| 10 | Each investigation as its own world | One world for all | Open |

## From the evaluator

**11. An assessment on the day of the fix.**
Wanted: "the miner was killed and the load was normal within the hour"
to satisfy "assessed within 90 days after Implementation".
What happens: "after" is strict and both fields are dates, so the
intervention offends. Six of 19 assessed interventions.
Workaround: none taken; the offenders are reported and read as the rule's.
Needs time of day, or "on or after" for dates.
Closed on 2026-12-29: the window includes the anchor's date
(`conformance/evaluate/sequencing-event-on-the-anchor-date.json`).

**12. A deadline that has not passed.**
Wanted: a fix made two days ago, not yet assessed, to be neither satisfied
nor violated, or at least not violated.
What happens: the obligation shape offends at once; the sequencing shape,
"Assessment must occur within 90 days after Implementation", does not.
Seven interventions.
Workaround: none taken. The sequencing form needs an `Assessment` event the
dictionary does not declare. The evaluate corpus has no case for an
obligation with an open anchored window.
Closed on 2026-12-29: the obligation does not offend while its window is
open (`conformance/evaluate/obligation-anchored-window-still-open.json`).

**13. An investigation that is finished except for its questions.**
Wanted: "closed, with two questions nobody expects to answer".
What happens: the status stays `open` and `closed-in-time` offends after
30 days, correctly by the rule.
Workaround: none; it is left open and offending.

**14. An outcome nobody has explained.**
Wanted: a rule that notices an outcome with no claim under it while the
investigation is open.
What happens: `closed-explained` asks only of closed investigations. One
outcome in the disk investigation has no claim.
Workaround: the cause tree prints "nothing in the record explains this".

## From writing down a recurrence the day it happened

**15. A commit that says more than it does.**
Wanted: an occurrence "the change was described as made and was not made",
distinct from "the change was made and not applied".
Workaround: the tag `unapplied-change`, whose definition, decided or
committed and did not reach the thing it was for, covers both. The two are
detected differently: comparing the repository with the host finds the
second and not the first.

**16. A constraint that held while its outcome recurred.**
Wanted: to say that "every local-only image must be tagged kept" was
satisfied on the day the image was pruned again, as evidence about that
constraint.
Workaround: the hypothesis's `test` is `refutes` with a note, as four
others already are. The constraint itself is not an entity of any world, so
the evidence hangs on the hypothesis and not on the constraint.

**17. An assessment that cannot be made before a known date.**
Wanted: on the new fix, "cannot be assessed before 2026-12-30": the
rebuilt image is too young for the prune's age filter until then.
Workaround: an open question about the outcome. Meanwhile gap 12 makes the
fix an offender.

**18. Evidence collected at the time.**
Wanted: to tell the handler's own log line, read on the day, from a commit
message read three weeks later.
Workaround: none; only `collected on` differs. `secondhand` marks the
opposite end and there is no tag for this one.

**19. When a fix was made, within the day.**
Wanted: the rebuild at 22:57 to sit on the timeline where it happened, as
the thing that ended the outage.
Workaround: none. An intervention has dates only, so the timeline lists it
after every timed row of its day.

**20. Who recorded it, as a role.**
Wanted: "the handler, an agent, at the time" as something a filter could
select on.
Workaround: free text in `recorded by` and `collected by`. The record now
has five spellings across those fields.
