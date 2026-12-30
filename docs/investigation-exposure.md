# From one investigation to everything of the same kind

An investigation ends with validated causes: conditions that were true of
one thing before one outcome. This document describes the step after that:
finding every other thing the same condition could be true of, and saying
for each whether it is. It is the method only. A binding to a concrete
estate (which sources exist, how to read them) is separate, and the first
one is described in §8.

It continues [investigation.md](investigation.md) §10 (continuous
improvement) and uses the conditions of
[investigation-constraints.md](investigation-constraints.md).

## 1. Why a separate step

A cause recorded in an investigation points at an instance: this host had
no swap, this data store ran with a default setting, this change was never
applied. The fix that follows usually goes to the same instance. Whether
anything else is in the same state is a different question, and nothing in
the investigation record asks it.

In the estate the samples come from, a condition established for one
member did not reach its siblings three times in four months, and each
time a sibling was later found in the state the condition forbids, twice
during an incident (§7). The question "what else is of this kind, and is
the same true there" would have named the sibling weeks earlier. The step
makes that question a routine part of closing an investigation instead of
something a careful person remembers.

It has two halves that must stay apart, because they fail differently:

- **Reconcile**: establish what exists. Its findings are about the model.
- **Evaluate**: check the condition for each thing that exists. Its
  findings are about the things.

Done together, "this member violates the condition" and "nobody can tell
whether this member exists or what state it is in" come out as the same
blank, and need opposite actions.

## 2. Terms

| Term | Meaning |
|---|---|
| Kind | A type of thing a condition can be about: a host, a service, a routine, a role assignment. |
| Member | One thing of a kind. |
| Source | Anything that claims to list members of a kind: a register, a configuration file, a catalogue, what is observed running. |
| Scope of a source | The part of the kind the source is meant to cover. A register of production services is not wrong for omitting a test service. |
| Reference source | The one source whose list is taken as the population for evaluating conditions. |
| Expectation | A sentence saying two sources must agree: every member of one must be in the other. |
| Exception | A member that breaks an expectation on purpose, recorded with its reason. |
| Condition | A constraint over a kind, taken from an investigation's validated causes. |
| Binding | For one organisation: its kinds, its sources and how each is read. The method does not change with it. |

## 3. Reconcile the population

1. **Name the sources of the kind, and what each is for.** A source's
   purpose gives its scope. "What gets configured", "what the operating
   tools can reach", "what work is placed on", "what was observed in the
   last day" are four different claims about the same kind.
2. **Choose the reference.** This is a judgement and is recorded as one.
   The usual choice is the source that things are created from, because a
   member missing there does not get the treatment every member gets.
3. **State agreement as expectations.** They are ordinary constraints and
   are evaluated like any other:

   ```
   Every $host$ in $Inventory$ must be in $Operations Index$.
   Every $host$ in $Inventory$ must @send@ a $log row$ within #1 day#.
   Every $service$ that @runs@ must be in $Declared Services$.
   ```

   Both directions are separate sentences. "Everything declared is
   observed" finds what is missing; "everything observed is declared" finds
   what nobody listed.
4. **Evaluate them before any condition.** An offender here is a defect of
   the model: a member one source knows and another, which should, does
   not.
5. **Record deliberate disagreement as an exception with a reason.** An
   exception without a reason is the same as silence. Exceptions are
   counted and shown; they are where a model quietly drifts.
6. **A source that cannot be read yields "not evaluable", never an empty
   set.** An unreachable source that reads as empty turns every member into
   an offender, or worse, every expectation into a pass.

Two things this half needs that are easy to skip:

- **Identity across sources.** The same member has different names in
  different sources (a machine name here, a role name there). The mapping
  is part of the binding and should be visible, because a wrong mapping
  produces confident wrong offenders.
- **Scope is not disagreement.** A member absent from a source whose scope
  excludes it is not a finding. Only the expectations say which absences
  matter. Listing "members not known to every source" produces noise.

## 4. Generalise the condition

A condition written during an investigation is often bound to the
instance:

```
$Analytics Store$ must @have@ a $setting$ where name is "…" and value is "…".
```

That sentence can be evaluated and can never spread. To ask the question
elsewhere it has to be restated over a kind:

```
Every $data store$ where engine is "…" must @have@ a $setting$ where …
```

The restatement is a claim of its own: that the mechanism depends on what
the members of this kind share and not on what was particular to the
instance. Three bases for it have appeared so far, from narrow to wide:

| Shared thing | The condition spreads to |
|---|---|
| The same component (same software, same version) | Every instance of that component |
| The same template or configuration source | Everything generated from it |
| The same routine | Every service the routine is performed for |

The third is the one that matters for management models. "The change was
not applied on this host" spreads nowhere. "The change routine has no step
that confirms the change is applied" is true of every service that routine
serves, whether or not it has had an incident.

The basis is recorded with the generalised condition, so a reader can
disagree with it.

## 5. Evaluate over the population

The generalised condition is evaluated for each member of the reference
population. Each member gets one of three values, and the third is not a
weak form of the second:

- **holds**
- **violated**, with what was found
- **not evaluable**, with the reason: the source the check needs does not
  cover this member, or could not be reached

The result is always reported with its denominator: **of N known, M
evaluable, K violating**. A count of violations alone hides the two ways a
check can look better than it is: members nobody listed and members nobody
could check.

## 6. Read a violating sibling

A sibling that violates the condition is exposed. That is a hypothesis
about the future, not a finding about the past. Three readings have
occurred, and they call for different things:

| Reading | Example | What follows |
|---|---|---|
| The mechanism is live | Same setting, same limits, the same counter already rising | Treat as the original |
| The context blocks the mechanism | Same setting, but no limit for the counter to reach | Record why; revisit when the context changes |
| The member is inactive | A suspended service whose configuration predates the fix | Record; check on reactivation |

Which reading applies is a judgement and is attested like a causal claim.
Without it, the step turns one incident into a list of alarms most of
which are harmless, and the list stops being read.

## 7. Test the step against the past

The step makes a testable promise: run when the first member was fixed, it
would have named the member that failed later. For every past case where a
fix reached one member and a sibling later had the incident, two dates give
its value:

- the date the condition was first established on any member,
- the date of the sibling's incident.

The difference is the warning the step would have given. Cases where the
sibling violated the condition and nothing happened belong in the same
table: they are the denominator, and without them the step's precision is
unknown.

### The three past cases

Dated from the repository's history on 2026-12-30.

| Condition | Established on one member | Sibling found violating | Warning | How it was found |
|---|---|---|---|---|
| Every host has swap | 2026-09-08, one host | 2026-10-20, a second host | 42 days | During an incident on that host |
| Every deployed image is in the currency check | 2026-05-11, the check's first scope | 2026-09-25, an image moved to another host on 2026-09-10 | 15 days | During an incident in that image |
| Every cleanup job is bounded by size | 2026-10-07, the cloud hosts' job | 2026-12-10, a development host holding 40 GB of build cache | 64 days | Found by inspection, no outage |

What the dates add to the account:

- **The swap case is the clean one.** The second host was created on the
  day the condition was written for the first, by a different
  configuration, and nothing compared the two for six weeks.
- **A third host was in the same state and nothing happened to it.** It
  got swap on 2026-10-20 as well, on the strength of the second host's
  incident. It is the one counted member of the denominator: exposed, no
  outcome. That fix is itself an instance of this step, done by hand.
- **The image case belongs to reconciliation, not evaluation.** The image
  was inside the check's scope until its service moved to another host;
  the check's list of sources did not follow. No condition changed. An
  expectation of §3 ("every deployed image is in the check's sources")
  would have had an offender from the day of the move.
- **The third condition is still violated on the sibling.** The
  development hosts' job gained a second cleanup command on 2026-12-10 and
  still has no size bound.

Three cases are too few for a rate. They do show both halves earning their
place, and that the warning is measured in weeks.

## 8. First run

Done on 2026-12-30 against one estate, with a read-only script as the
binding. Three kinds, thirteen expectations, four conditions.

**Reconcile.**

| Kind | Sources | Expectations | Offenders | Exceptions |
|---|---|---|---|---|
| Host | 5 | 7 | 1 | 2 |
| Service | 3 | 3 | 0 | 8 |
| Virtual host | 3 | 3 | 1 | 1 |

The two offenders were a host that the configuration source lists and the
operating tools' index does not, and a virtual host present in the
repository and absent from the running proxy. Neither was known before.
The eleven exceptions all have reasons (operator machines recorded as
hosts for linking; services of suspended applications; a site published
elsewhere).

**Evaluate.**

| Condition | Known | Evaluable | Violating |
|---|---|---|---|
| Every host has swap | 6 | 6 | 0 |
| Egress is restricted | 6 | 3 | 3 |
| Every service has a health check | 57 | 57 | 26 |
| Upstreams are resolved per request | 27 | 27 | 0 |

**What it corrected.** The same four questions had been answered by hand
an hour earlier, and the hand answers were wrong in both directions. For
upstream resolution the hand count was 9 violating; the rule gave 0,
because eight matches were comment lines in suspended applications and one
upstream was an address. For swap, three hosts had been "unknown" because
the tool used did not cover them; all six hold. The step is worth having
for this alone: an exposure list assembled by searching is not reliable
enough to act on.

**One generalisation by hand.** A condition bound to one data store was
restated over every instance of the same engine (§4, first row). The
second instance has the same two settings at their defaults and no limit
the counter could reach: the second reading of §6.

## 9. Outside infrastructure

Nothing above depends on hosts and containers. In a service management
model the kinds are services, routines, role assignments, agreements and
requirements, and the sources are the service catalogue, the routine
descriptions, the responsibility matrix, the agreements, and the records
of work actually done. The same two halves apply:

```
Every $service$ in $Catalogue$ must @have@ an $owner$ for every $routine$ it @uses@.
Every $routine$ that @is performed@ must be in $Routine Descriptions$.
Every $change$ must @be confirmed applied@ within #1 day# after $Approval$.
```

The first two are expectations: they say whether the model describes the
organisation. The third is a condition: evaluated per service, it says
where a weakness found in one investigation also exists. A tool that holds
the relations between services, routines and responsibilities already has
the sources; what the method adds is that their agreement is checked first
and reported apart.

## 10. Limits

- **The expectations and conditions are printed as sentences and checked
  by code.** In the first binding each one is a function; the sentence
  beside it is documentation. Until the evaluator runs them from collected
  records, nothing guarantees the sentence and the check mean the same.
- **Scope lives in code.** That a source covers only part of a kind is
  expressed by how its collector filters, not by anything a reader can see
  in the sentence.
- **Identity mapping is ad hoc**, one rule per pair of sources.
- **Today only.** The run evaluates the present. §7 needs each source's
  state on a past date, which only some sources can give.
- **The denominator of §7 has one member.** The three past cases are dated
  from history, but they were found by reading comments that mention them.
  Nobody has searched for the cases where a sibling was exposed and
  nothing happened, apart from the one that turned up.
- **The reference source is one person's choice**, and so is every reading
  in §6.
