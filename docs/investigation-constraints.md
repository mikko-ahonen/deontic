# The incidents' causes as constraints

[investigation.md](investigation.md) §4 proposes explaining an incident from
constraints: write down what should have held, and ask what its value was
beforehand. This is that idea tried on the three recorded incidents, first
from their reports alone and then against recorded history.

- [`examples/infra/dictionary.json`](../examples/infra/dictionary.json): a
  small infrastructure lexicon, written for this.
- [`examples/infra/profile.json`](../examples/infra/profile.json): 28
  constraints, all formal and resolving in the strict setting. Three say
  what an incident is; 25 are conditions.
- [`examples/infra/coverage.json`](../examples/infra/coverage.json): each of
  the 52 causal claims, with what kind of thing its cause is.
- 29 `hypothesis` records in
  [`examples/investigation/incidents.json`](../examples/investigation/incidents.json).
- [`examples/infra/history/disk-september.json`](../examples/infra/history/disk-september.json):
  three constraints evaluated on each of twenty days (§5).

**Limits.** Every constraint here was written after the incident it is
cited for, by the same reader who recorded the incident. No constraint was
evaluated by an implementation. 25 of the 29 hypotheses were replayed by
hand against the alerting service's state history, the metric store, and
the history of the infrastructure, template and project repositories; the
other four have nothing to replay against. A replay checks the constraint's
value in the window. It does not test the theory that the value mattered.
The two claims added after the replay are the recorder's own and nobody has
judged them.

## 1. Coverage

What the cause of each claim is:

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
the two claims that an unattended alert contributed to an outcome are in
the record as proposed and unjudged.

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
expired, so whether it was the same failure is an open question. If it
was, the observer fix held 1.9 days, not the 5.6 its assessment records.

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
one host over twenty days, with real values. It is a proposed format for
the sibling of [investigation.md](investigation.md) §8, and the smallest
one that works.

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
  Two ways to get them: write the condition as a state ("no change is
  unapplied"), or have a sequencing violation say whether its offender is
  overdue or merely late. The second needs no new sentence and is the one
  to try.
- **A metric with no window never recovers either.** The profile's
  constraint has no `per day`. As of any date after 09-02 its highest
  reading is the one from 09-04. Constraints meant for histories need a
  window, and the profile's two metric constraints lack one.
- **Dates are too coarse here too.** The alert-rules change of the
  ingestion incident was applied 29 and a half hours after its commit, on
  the next calendar day. By dates it is satisfied.

## 6. What this needs from the language

- **Time of day.** Three leads are recorded as 0 days. The acknowledgement
  constraint is written with `#1 hour#` and has only dates to compare.
- **A constraint as a thing that can be referred to.** A hypothesis names
  its constraint by a text id and a policy name. Nothing resolves either,
  and no filter can ask for "hypotheses about a constraint in the detect
  group". Outcomes, hypotheses and general claims are all statements about
  constraints, and constraints are not entities of any world.
- **Outcome history.** Value, since, lead and what a replay showed are
  fields filled by hand. They are one constraint evaluated over a range of
  dates.

## 7. Next

1. Take alerts with the new tool, so the acknowledgement constraint has
   a history. Cut the mail: fewer repeats, and the one noisy rule fixed.
2. Establish what the restart loop of 2026-10-24 was.
3. Regenerate the nine projects without the per-build cap, after checking
   their remotes.
4. Restrict egress, and finish the third upstream template.
5. Repeat the hand replay with an implementation, for the constraints that
   need only the repository, and compare.
6. Add `per day` to the profile's two metric constraints, and try the
   overdue-or-late distinction on the sequencing constraint.
7. Run one two-armed experiment. The exploit against the old and the new
   image is the cheapest clean one.
