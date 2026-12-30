# The incidents' causes as constraints

[investigation.md](investigation.md) §4 proposes explaining an incident from
constraints: write down what should have held, and ask what its value was
beforehand. This is that idea tried on the three recorded incidents, first
from their reports alone and then against recorded history, and then on a
fourth incident that the constraints were not written from (§6).

- [`examples/infra/dictionary.json`](../examples/infra/dictionary.json): a
  small infrastructure lexicon, written for this.
- [`examples/infra/profile.json`](../examples/infra/profile.json): 28
  constraints, all formal and resolving in the strict setting. Three say
  what an incident is; 25 are conditions.
- [`examples/infra/coverage.json`](../examples/infra/coverage.json): each of
  the 62 causal claims, with what kind of thing its cause is.
- 35 `hypothesis` records in
  [`examples/investigation/incidents.json`](../examples/investigation/incidents.json):
  29 for the three incidents, 6 for the fourth.
- [`examples/infra/history/disk-september.json`](../examples/infra/history/disk-september.json):
  three constraints evaluated on each of twenty days (§5).
- [`examples/infra/history/disk-cleanup-autumn.json`](../examples/infra/history/disk-cleanup-autumn.json):
  four constraints on each of 118 days, and four hypotheses read from
  pairs of their histories (§5).

**Limits.** Every constraint here was written after the incident it is
cited for, by the same reader who recorded the incident. The fourth
incident is the exception, and §1 to §4 do not count it. No constraint was
evaluated by an implementation. 25 of the 29 hypotheses were replayed by
hand against the alerting service's state history, the metric store, and
the history of the infrastructure, template and project repositories; the
other four have nothing to replay against. A replay checks the constraint's
value in the window. It does not test the theory that the value mattered.
The three claims that an unattended alert contributed to an outcome were
proposed by the recorder and validated by the investigation lead on
2026-12-29. They are the only claims in the record validated in review;
the rest carry the standing the reports gave them.

## 1. Coverage

What the cause of each claim of the three incidents is:

| Class | Claims | Of the 42 validated |
|---|---|---|
| a constraint, violated beforehand | 25 | 22 |
| a constraint that held, and whose holding contributed | 1 | 1 |
| a constraint that was satisfied, so the claim is excluded | 3 | — |
| a trigger: an event or an action | 9 | 8 |
| a mechanism: a link inside the incident | 6 | 6 |
| a dependency: how third-party software behaves | 4 | 4 |
| something that did not happen | 3 | — |
| an accepted design | 1 | 1 |

Six claims are links inside an incident ("the refusal caused the loss") and
are not candidates for anything. Of the other 46:

- **29 are a constraint's value.** 63 %.
- **6 more are changes someone applied**: a rotation, a recreation, a
  prune. They are triggers, and an operations log records them. Constraint
  histories and the log together reach 35 of 46.
- **11 are neither**: three other triggers (two bursts of builds, a build
  starving the metric scraper), four facts about third-party software,
  three things that did not happen, one design choice.

**Readings.**

- The framing covers standing conditions and misses triggers, as expected.
  It is not a replacement for a record of what happened.
- The three excluded claims are the framing's firm result. In the record
  they are rejected claims with `ruled-out` causes; here they are a
  constraint that was satisfied throughout the window, which is computed,
  not judged.
- One root cause is a constraint that held. The daily cache-bust is a
  security constraint doing its job. "Which constraint was violated" is the
  wrong question for it, and the hypothesis record has a `direction` for
  that reason.
- The four dependency facts (how Plausible hashes keys, how its supervisor
  exits, where BuildKit keeps cache) are true, causal and not ours to hold.
  They stay as occurrences.
- Three constraints are cited by two incidents each: images are current,
  changes are applied within a day, and a firing alert is acknowledged
  within the hour. The constraints did the work the cause-class tags were
  added for.

## 2. Where the history would come from

For each of the 28 constraints, what would give its past values:

| Source | Constraints |
|---|---|
| repository history, public release dates or metric history alone | 14 |
| the operations log, alone or with another source | 9 |
| observation on the host or in a service, with no log of it | 2 |
| not derivable | 1 |
| other (access logs, each project's repository) | 2 |

So half are evaluable as of a past date from what already exists, and most
of the rest wait on the operations log.

**What that asks of the operations log.**

1. **One entry per application**, with the commit, the host, what ran, and
   a time of day. Five constraints need only this: changes applied within a
   day, the cleanup job's keep, the two ClickHouse settings, log shipping.
2. **Actions that are not commits.** The six applied-change triggers were a
   secret rotation, container recreations, enabling a shipper and a prune.
3. **A post-check result.** Three constraints are about a change taking
   effect, not being made: applications verified, restart counts exported,
   local images kept. The repository said restart counts were exported for
   a day while no host exported them.
4. **Acknowledgements.** That an alert fired is on record for good. That
   anyone acted on it is not recorded anywhere (§4).

**What it cannot give.**

- **State only a service knows.** Whether the alerting service has loaded a
  rule, whether a dictionary is healthy. These need periodic observation.
- **The unregistered credential copy.** A registry cannot list what it does
  not know; it takes a search of every secret store.
- **Metrics from before a metric existed.** Three detection constraints
  have no history before the fix that introduced their metric.

## 3. The hypotheses

29 records, one per constraint and outcome: 15 prevent, 9 detect, 5 limit.

| | Count |
|---|---|
| value in the window: violated | 26 |
| satisfied, direction violation: **excluded** | 2 |
| satisfied, direction holding: candidate | 1 |
| unknown | 0 |
| replayed against history: value confirmed | 24 |
| replayed against history: refuted | 1 |
| replay not possible | 4 |
| tested by a fix: supports | 5 |
| tested by a fix: refutes | 4 |
| untested | 20 |

**Lead time** is known for 17: from under an hour to 50 days. Three leads
are 0, because they are shorter than a day and the field counts days. The
replay shortened one: the stale image had been recorded as violated for 103
days, counted from the fixed release, but the service was only deployed 17
days before the exploit. It was deployed already violating.

**The four refutations by a fix** are the fixes that did not hold:

- The cgroup observer off: the loss recurred. Its violation was not
  necessary.
- Swap: the theory was already wrong, since the container was never killed.
- A healthcheck: it cannot see a container that is healthy, dead ten
  seconds later, and then inside its start period.
- A two-day keep on the cleanup: age was the wrong bound.

**The five supports** are all one-armed: the constraint was made to hold
and the outcome did not return. None was switched back.

**Twenty are untested.** Seven name no fix. Five name a fix that was never
implemented, and four a fix that was never assessed. Four name a fix that
was made and assessed without anything testing the hypothesis: an upgrade
nobody attacked again, alert rules with nothing to fire on.

**The one unknown was collected.** Whether every project has regenerated
since the per-build cap was a constraint with a definite answer that nobody
had looked up. Of 22 local project checkouts with a deploy workflow, 13
have the cap and 9 do not, most of them last regenerated two months before
it existed. The constraint is violated, and the fourth occurrence's fix
covers three fifths of the builds. Local checkouts may lag their remotes.

## 4. Replay against history

25 of 29 hypotheses were replayed, all nine detection ones among them.

| Source | Hypotheses |
|---|---|
| repository history: infrastructure, template, projects | 14 |
| the alerting service's state history | 5 |
| the metric store | 5 |
| a public advisory's date, with the repository | 1 |

Each is counted under its main source. Two of the metric replays are
partial: the series for failed inserts and for the memory tracker begin on
2026-10-29, after the incident. They show the constraint holding over 58
quiet days, which is the contrast, and nothing about the day itself.

Four could not be replayed, and each is state that nothing recorded: an
unregistered credential copy, whether an application was verified, whether
a component inside a service was healthy, whether an image existed only on
the host.

**The replay overturned the miner incident's account of its detection.**
The report says the CPU alert fired about twelve hours late because the
miner held 83 % of the host, under a 90 % threshold, and proposes a rule
for 60 % over an hour.

- The host was at 98 to 100 % from 11:15 until 23:30.
- The existing alert went pending at 11:06:50 and fired at 11:21:50, twenty
  minutes after the miner started. It stayed firing until 23:44:50.
- The proposed rule would have fired about 12:07, later than the one that
  existed.

In the record: the claim that the threshold delayed detection is now
`rejected`, with the handler's validation of 2026-09-25 kept beside it. The
two occurrences it joined are `ruled-out`. A new occurrence says the alert
fired and went unattended for 12 h 20 min. The question "what pushed the
host over 90 % at 23:40" is answered: nothing did.

**The same pattern is in the disk incident.** The report lists the fourth
occurrence's detection as not known. The disk-filling alert fired at
11:56:50 and stayed firing for 10 h 53 min; the fix was committed at 22:44.
The disk peaked at 85.3 % six and a half hours into the firing.

That is a constraint neither report states, violated in both: *every alert
firing must be acknowledged within an hour*. It is the 28th constraint, and
the two claims that an unattended alert contributed to an outcome were
proposed here and validated by the investigation lead on 2026-12-29.

**Why the alerts went unattended.**

- Alerts had one channel on both days: email to one address, repeated
  hourly while firing. That is about twelve mails for the miner and ten
  for the disk.
- The mail arrived. The handler's mailbox holds hundreds if not thousands
  of messages from the alerting service between the two dates. The firing
  history implies about 640 there, and about ten a day over the whole
  period.
- There is a second stream. An hourly digest of the logs, written by a
  model, is mailed when it judges the hour notable: 304 times in
  September, ten a day.
- On 2026-11-24 the alert was named about twenty times. Eleven alert
  mails, and nine digests with it in the headline from 12:17 to 22:17. The
  alert mail gave the remedy and the size of what it would recover. The
  digest turned that into "requires investigation".
- On 2026-09-25 about thirteen alert mails went out, at severity medium.
  Six digests were mailed while the miner ran and none mentions it: the
  digest read logs only, the host shipped none, and alert state was not
  one of its inputs until 2026-10-08. The true alert competed with six
  mails about other things.
- So both alerts were delivered and not taken. Twenty messages a day, most
  of them repeats or judged notable by a model, is not a channel that
  interrupts.
- Nothing recorded that anyone took an alert, on those days or any other.
- Long firings are ordinary. Of 164 firings from 2026-09-07 to 12-27, 42
  lasted over an hour, 26 over six and 11 over a day. Three were open and
  29 hours old when this was written.
- The two days differ. In the fourteen days before the miner there were 3
  firings; before the fourth disk occurrence there were 115, 107 of them
  from one rule. That is about 350 mails against 29. The disk alert
  arrived in a flood. The miner alert arrived in a trickle of two a day,
  and was still not taken.

Five interventions are in the record against the two unattended-alert
claims. A tool that records an acknowledgement and lists the firings
nobody has taken is decided and not yet in use. Four were applied on
2026-12-27 and none is assessed:

- the hourly digest is mailed once for a newly firing alert, and otherwise
  at most every six hours;
- it carries the alert's own text and age, so a remedy is not paraphrased
  away;
- a firing alert repeats every four hours, not every hour;
- an unhealthy container is one firing per episode. The rule behind 111 of
  the 164 firings was reporting one application's 56-hour restart loop as
  104 separate alerts. Replayed over those hours the new rule fires once.

The new rule was wrong when first applied. It measured that a series
existed, and a placeholder series always exists, so it fired on every host
for forty minutes until the next digest showed it. The dry run and the
replay had both passed: the replay was filtered to the one application.
It is the sixth applied change in this record to cause a problem, and the
constraint it violated is already in the profile: an application is
verified.

The 56-hour loop is another unrecorded occurrence. Nobody investigated the
loop, and the old rule made it look like noise.

**An unrecorded occurrence.** The restart counter of the analytics
container shows 174 restarts in about three hours on the evening of
2026-10-24. The report calls 10-22 to 10-27 free of errors. The
restart-loop alert, live for two days by then, fired for it. Its logs have
expired, so whether it was the same failure was an open question. It was:
the hourly log digests of that evening survive, and their error samples
show the database refusing allocations with the error of the other
occurrences, 1.57 GiB tracked against 263 MiB resident (read on
2026-12-29). The observer fix held 1.9 days, not the 5.6 its assessment
records. What ended the loop at 21:14 is not recorded.

**What else the replay showed.**

- *Restart counts exported*: supported. The series begins 2026-10-22 22:10,
  and two days later the rule caught a loop on the very container.
- *Reclaimable space bounded*: mixed. On 11-24 it passed 20 GB at 08:40,
  3 h 17 min before the alert that fired. On 10-07 it had been above 20 GB
  for more than two days. A bound that is also violated when nothing
  happens is the contrast step of the concept, met in data.
- *Disk has room*: the exclusion holds against the alert's own threshold
  (86.5 % at the peak, the rule fires at 90 %). Against this profile's
  85 %, the first and fourth occurrences violate the outcome constraint and
  the second and third never did (80.2 and 81.9 %). What counts as the
  incident depends on the constraint that defines it.
- *Healthcheck, log shipping, swap, the two ClickHouse settings*: the
  repository confirms each value in the window and dates each fix to the
  minute.
- *Changes applied within a day*: violated in both incidents that cite it,
  measured from the commit to the first sign of the change on the host. 14
  days for the cleanup job, 29 and a half hours for the alert rules.
- *Egress restricted*: violated on the day, and still violated now. The
  report's follow-up was never made.
- *No known exposure*: the advisory was published three months before the
  service was deployed. The report's question of whether a scanner would
  have caught it has a narrower form: a check at deployment would have.
- *The cleanup job's keep*: the repository says 48 hours from 2026-09-03.
  The host ran the old job until 09-17. A repository's history gives what
  was intended, and only an application record gives what ran.
- *Upstreams resolved per request*: two of three templates were changed.
  The third has the resolver and still one fixed upstream line.
- The disk alert also fired five more times that the report does not count.

**Four open questions were answered** from the alert history, including
the time of day of three disk occurrences. They stay in the record with
their answers.

**What this says about the method.**

- A replay can refute a validated claim, and here it refuted the report's
  own explanation of the detection. Derived from the report, that
  hypothesis looked sound.
- Of 25 replays, 24 confirmed the value read off the report and one
  refuted it. Three more changed something beside the value: a lead time, a
  date, an unknown made known. The reports were mostly right about what was
  configured and wrong about what was observed.
- A confirmed value is step 5 of the ladder and no more. Twenty hypotheses
  remain untested: the theory that the value mattered has met no fix and no
  experiment.
- Fourteen replays needed only `git`. That is the share of the operations
  log's work the repositories already do, for the intended state.
- The strongest new finding is an absence: nobody acted on a firing alert.
  It is visible only because the question was put as a constraint and then
  asked of history.

## 5. A first outcome history

[`disk-september.json`](../examples/infra/history/disk-september.json) is
one host over twenty days, with real values. It was written as a proposed
format, the smallest one that works. Since 2026-12-30 the format is in the
conformance corpus (`conformance/history/`), with one addition found while
writing the fixture cases: a record may appear in more than one state, as
a loan before and after its return does.

**The format** is an evaluate case with a range in place of a date.

- `from` and `to` replace `as_of`.
- A record may carry `from` and `until`. The world as of a date is the
  records in force on it. This is the only new rule.
- `history` replaces `outcomes`: per sentence, intervals that tile the
  range. Each is what the ordinary evaluation answers on every date in it.
  Neighbours with the same answer are one interval.

Nothing else is added. Unknown needs no new value: a metric with no
reading is already `skipped` with `missing_value`.

**The three histories.**

| Constraint | 09-01 to 09-20 |
|---|---|
| every change applied within a day of its commit | satisfied to 09-04, violated from 09-05 to the end |
| disk use at most 85 % per day | satisfied 09-01, violated 09-02 to 09-06, satisfied from 09-07 |
| reclaimable space at most 20 GB per day | skipped to 09-16, satisfied from 09-17 |

**What it showed about the incident.**

- The first occurrence lasted five days, not one. The record has a single
  peak on 09-03. The disk was above the bound from 09-02, peaked on 09-04
  and came down on 09-07. What brought it down is not recorded.
- The fix was committed on the second day of the violation and did not end
  it: the violation outlasted the commit by three days with the change
  unapplied.
- By the outcome constraint as written there was no second occurrence. The
  peak of 09-17 was 80.2 %. The alert that fired that day predicts
  filling; it does not measure it.
- The detection metric is unknown for sixteen of the twenty days, and its
  first reading is the application of the change. The third history's
  first interval is the second history's evidence.

**What it showed about the format.**

- **A constraint over events never recovers.** The change was applied on
  09-17, fourteen days late, and the first history stays violated to the
  end: late is late. That is right for an audit and useless for a cause.
  A hypothesis needs the days the change was outstanding, 09-05 to 09-16.
  Decided, and in the case: see "Overdue and late" below.
- **A metric with no window never recovers either.** Without `per day`,
  as of any date after 09-02 the highest reading is the one from 09-04.
  Constraints meant for histories need a window. The profile's two metric
  constraints now have one.
- **Dates are too coarse here too.** The alert-rules change of the
  ingestion incident was applied 29 and a half hours after its commit, on
  the next calendar day. By dates it is satisfied.

### Overdue and late

A violated interval of a sequencing sentence, or of an obligation with a
window anchored on an event, may carry `overdue`: those of
its offenders for which the required event has not happened as of the
date. The other offenders are late: the event happened, outside the
window. Nothing else changes. Offenders are who they were, and the
sentence stays violated.

| Every change applied within a day of its commit | |
|---|---|
| 09-01 to 09-04 | satisfied |
| 09-05 to 09-16 | violated, the change overdue |
| 09-17 to 09-20 | violated, the change late |

The interval splits where the answer changes, by the rule that already
merges equal neighbours. An offender goes from overdue to late once and
never back. A hypothesis reads the overdue days; an audit reads all of
them. The evaluate corpus has the same pair, a loan returned late and a
loan never returned, and carries the key for both shapes
(`sequencing-within-after`, `obligation-anchored-late-and-overdue`).

### A hypothesis read from two histories

[`disk-cleanup-autumn.json`](../examples/infra/history/disk-cleanup-autumn.json)
is the same host from 09-01 to 12-27. Four cleanup regimes are four
records, each in force from its first full day. Two sentences are
conditions on the cleanup job and two are outcomes: disk use at most 85 %
per day, reclaimable space at most 20 GB per day. A fifth sentence is
the last one again with 40 GB, a second candidate for the same detector.

A hypothesis names a condition, an outcome and a kind, and its reading
follows from the two histories. An *onset* is the first day of a violated
interval of the outcome.

- **prevent or limit.** Count days and onsets while the condition was
  violated and while it was satisfied. An onset while it was satisfied
  refutes. Onsets only while it was violated, with some satisfied days to
  compare, support. Otherwise untested.
- **detect.** The condition is the detector. An onset on a day the
  condition is not violated is a miss, and a miss refutes. A violated
  spell of the condition with no onset in it is a false alarm.

| Hypothesis | While violated | While satisfied | Reads |
|---|---|---|---|
| keeping two days limits disk use | 17 days, 1 onset | 101 days, 3 onsets | refutes |
| a per-build bound limits disk use | 85 days, 4 onsets | 33 days, 0 onsets | supports |
| a per-build bound limits reclaimable space | 69 days, 4 onsets | 33 days, 4 onsets | refutes |

| Detector | Onsets | Announced | Lead, days | Spells | False | Days in alarm |
|---|---|---|---|---|---|---|
| reclaimable space above 20 GB, for disk use | 3 | 3 | 3, 5, 0 | 8 | 6 | 57 of 102 |
| reclaimable space above 40 GB, for disk use | 3 | 3 | 2, 4, 0 | 5 | 3 | 21 of 102 |

What it showed:

- **The first reading agrees with the record and the second with the
  handler.** The record already said the two-day keep did not hold. The
  per-build bound was recorded as effective on "no recurrence in 32
  days"; the table says the same with its denominator: 0 onsets in 33
  days against 4 in 85.
- **The per-build bound does not hold the detection threshold.**
  Reclaimable space passed 20 GB four times in the 33 days it has been in
  force. The fix works on the outcome and not on the measure the alert
  watches.
- **The detector never missed and is in alarm most of the time.** Every
  onset was announced, two of them days ahead. Six of its eight spells
  were followed by nothing, and it was above its bound on 57 of 102 days.
  The alert that went untaken on 11-24 reports this measure.
- **Two candidates compared on one history.** At 40 GB the detector
  announces the same three onsets, has three false alarms where 20 GB has
  six, and is in alarm on 21 days where 20 GB is on 57. Daily peaks give
  the last onset a lead of 0 at either bound. The ten-minute series,
  which this format does not carry, gives the lead in hours:

  | Bound | Lead, hours | Spells | False | Hours in alarm |
  |---|---|---|---|---|
  | 20 GB | 65, 105, 9.5 | 13 | 11 | 1102 |
  | 30 GB | 65, 105, 9.3 | 11 | 9 | 473 |
  | 40 GB | 65, 104, 9.2 | 5 | 3 | 394 |
  | 50 GB | 56, 95, 7.0 | 6 | 4 | 287 |
  | 60 GB | 7, 31, 4.2 | 7 | 4 | 178 |

  From 20 to 40 GB the shortest lead loses 18 minutes and eight false
  alarms go. Above 40 GB the lead falls and the false alarms do not. The
  profile's bound is now 40 GB. All six of the 20 GB bound's false alarms
  since the per-build cleanup peaked below 24 GB; at 40 GB there are none
  in that time.
- **An occurrence the report does not have.** Disk use peaked above 85 %
  on 09-25, 09-27 and 09-28, with reclaimable space above 57 GB from
  09-23 to 10-02. The report's third occurrence, on 10-07, is the end of
  this one. The alert fired three times in the stretch and nothing
  records a response. It is in the record now.
- **Supports is weak and says so.** 33 days without an onset is the
  evidence. The table carries the days so the reader can weigh it; the
  word alone would not.
- **Day granularity needs a convention.** A fix applied at 22:44 and a
  peak at 18:30 share a date. "In force from the first full day" puts the
  onset under the old regime, which is what happened. Time of day would
  remove the convention.
- **Getting the daily peak right mattered.** A maximum over a day taken
  at one sample per day is not a maximum. The first fetch for this case
  did that and found no violation on 11-24.

## 6. A fourth incident, not written from

On 2026-11-20 a web container on the app host began restarting after a
deploy and did not serve for 56 hours. Nobody recorded it. It was found on
2026-12-27 in the alert history, as 104 of one rule's 111 firings. It is
the first incident judged against constraints that existed before anyone
looked at it, so it is a fairer test than the other three. It is also one
incident, read by the same reader.

What happened, from the alert history, the digest history, the restart
counter, two CI runs and two commits: a commit replaced the framework's
user model. Its message says it needs a fresh database and is "not for
deploy until the prod DB is reset". It reached the branch that deploys.
The migration failed against the existing history at every start, about
5,900 times. Two days later the database was emptied and the same code
redeployed.

**The constraints that were there.** Six of the 28 apply.

| Constraint | Kind | Value | What it shows |
|---|---|---|---|
| an application is verified | prevent | violated | The deploy step reported success while the container was restarting. It does the same today. |
| a firing is acknowledged within an hour | limit | violated | Fired ten minutes in; restarts stopped 55 hours later. No record of anyone taking it or leaving it. |
| restart counts are exported | detect | satisfied | The rule on it was pending 100 seconds after the deploy. |
| logs are shipped | detect | satisfied | The first hourly digest quoted the exception. |
| services have a healthcheck | detect | satisfied | The unhealthy alert fired 13 minutes in. |
| alert rules are loaded | detect | satisfied | Both rules have transitions that day. |

- **Detection held, and worked.** All four detection constraints were
  satisfied and three signals arrived within 13 minutes. In October the
  same kind of loop ran for five days before a user reported it. All four
  constraints are that incident's fixes. Here they are seen holding at a
  later incident, on another service, with nobody arranging it.
- **The two that were violated are the two already cited by other
  incidents.** Unverified applications: the ingestion incident. Untaken
  alerts: the miner and the disk. Neither had been fixed.
- **Detection was not the problem; nothing after it was.** 56 hours is
  response time. The record cannot say whether the loop was seen and left
  on purpose. An acknowledgement that says "seen, leaving it" would have
  answered that, and ended the mail.

**What the constraints did not have.** Of the seven causal claims, two
are a constraint's value, one is the trigger, one is a mechanism and one
is a design nobody proposes to forbid: every push deploys. Two are
conditions someone would forbid that no constraint covers:

- no migration is run against the production schema history before a
  deploy;
- one loop produced a hundred firings.

Two of seven is the first measure of what a profile written from three
incidents misses on a fourth. The second was fixed the day it was found.
Neither is added to the profile here: a constraint written now is a
hypothesis about this incident, like the other 25.

**What it adds to the method.**

- An incident nobody recorded is recoverable five weeks later from four
  stores: alert transitions, digest history, a metric, and the
  repositories. Container logs were past retention; the exception text
  survives only because a digest quoted it.
- A commit message is a record, and here it predicted the incident. No
  machine reads it.
- All seven claims are the recorder's own. The lead validated one, the
  untaken alert, on 2026-12-29, and judged the other six on 2026-12-30:
  two validated, four left inconclusive
  ([investigation-outcomes.md](investigation-outcomes.md) §8).

## 7. What this needs from the language

- **Time of day.** Three leads are recorded as 0 days. The acknowledgement
  constraint is written with `#1 hour#` and has only dates to compare.
- **A constraint as a thing that can be referred to.** A hypothesis names
  its constraint by a text id and a policy name. Nothing resolves either,
  and no filter can ask for "hypotheses about a constraint in the detect
  group". Outcomes, hypotheses and general claims are all statements about
  constraints, and constraints are not entities of any world.
- **Outcome history.** Value, since, lead and what a replay showed are
  fields filled by hand. They are one constraint evaluated over a range of
  dates. The format for that is in the corpus since 2026-12-30; the
  reading of a hypothesis from two histories is not.
- **Not a deadline form.** A sentence with one end, "no later than", was
  considered and declined by the rule of two: no anchored sentence in
  either profile names an event that can precede its anchor (decision 16
  of the corpus README).

## 8. Next

1. Verify a deploy: wait for health after starting the containers and
   fail the step otherwise. The one constraint violated in two incidents.
   Written into the workflow template on 2026-12-29; it holds for a
   project once that project's workflow is regenerated.
2. Take alerts with the tool, so the acknowledgement constraint has a
   history. The mail has been cut and the noisy rule fixed.
3. Done in the profile: the detector's bound is 40 GB (§5). The live
   alert is a projection of free space with this measure as a note, and
   was not changed.
4. Done: the restart loop of 2026-10-24 was the same failure (§4). What
   ended it is open.
5. Regenerate the nine projects without the per-build cap, after checking
   their remotes.
6. Restrict egress, and finish the third upstream template.
7. Repeat the hand replay with an implementation, for the constraints that
   need only the repository, and compare.
8. Done on 2026-12-29: three cases accepted into the evaluate corpus.
   `overdue` on a sequencing violation, an event on the anchor's date
   counting as inside the window, and an obligation not offending while
   its window is open.
9. Run one two-armed experiment. The exploit against the old and the new
   image is the cheapest clean one.
