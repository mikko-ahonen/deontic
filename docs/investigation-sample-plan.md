# Plan: a real sample investigation

The aim is to record two real incidents against
[`examples/investigation/dictionary.json`](../examples/investigation/dictionary.json),
and to produce a list of where the dictionary, the profile or the language
failed. That list is the deliverable; the investigations are the means.
Background is in [investigation.md](investigation.md).

## 1. Pick the incidents (about an hour)

List every incident you can find in brain, Telamon and infra, including
thinly recorded ones. Score each yes or no on six properties:

1. A first explanation was rejected or revised.
2. A check, rule or alert already existed in the area.
3. The cause spans more than one kind of thing (deploy, config, runbook,
   person, design).
4. Ordering within a single day mattered.
5. A fix was made and its effect is knowable.
6. Evidence still exists and can be pointed at.

Choose two:

- **Incident A:** the highest score, with properties 1 and 6 mandatory.
- **Incident B:** shares a suspected cause with A, even if it is poorly
  recorded. If none shares a cause, take the worst-recorded one instead.

## 2. Collect evidence before writing any claims (A first)

- **Gather the evidence items.** Logs, commits, alerts, chat threads,
  tickets and the brain entry. Record where each is kept and when you
  collected it.
- **Write the timeline as plain prose with full timestamps.** Keep the
  timestamps even though the dictionary only holds dates.
- **Write down every explanation anyone held, in order.** Include the wrong
  ones and who held them.

Do this from the sources, not from memory. Where you only have memory,
record it as an evidence item of kind `interview` with yourself as the
source.

## 3. Record incident A

Copy `examples/investigation/onboarding-217.json` to a new file and replace
the world. Work in this order, since each step references the previous one:

1. One `investigation` and its outcome `occurrence`.
2. The remaining occurrences, each tagged `event`, `state`, `omission` or
   `design`.
3. The `evidence item` records and the `evidence link` records for the
   occurrences.
4. The `causal claim` records, including the rejected and superseded ones,
   with their evidence links.
5. The attestations, with you as `Investigation Lead`.
6. The `intervention`, if there was one.

Two rules while doing this:

- **Do not bend the incident to fit.** When something has no place in the
  dictionary, put it in a `gaps.md` note with the sentence or record you
  wanted to write, then use the nearest workaround.
- **Do not add occurrences to satisfy the profile.** If something has no
  evidence, leave it without.

## 4. Check it

- **Structure:** point `tests/test_examples.py` at the new file (the `CASE`
  path) and run the suite. This catches undeclared fields, tags and
  dangling references.
- **Outcomes:** run the profile's constraints through the private
  evaluator with `as_of` set to today. Leave the `outcomes` in the file
  empty until then; do not hand-derive them.
- **Read each violation and classify it:** the record is incomplete, the
  investigation really was deficient, or the rule is wrong. The third kind
  goes in `gaps.md`.

## 5. Record incident B, faster

Same steps, time-boxed to half of what A took. Reuse occurrences' wording
where the cause is shared. Then write, in prose, the one general sentence
both incidents support, such as "unreviewed config changes contribute to
outages". List which claims in A and B are its instances and which rejected
claims are counter-instances.

This is the first real test case for the sibling language's causal shape.

## 6. Generate one view

Write a throwaway script that prints the cause tree and the timeline for A
from the JSON alone. If the output is not something you would show someone
in place of the postmortem, note what is missing from the record.

## 7. Report back

Four things:

- The two case files, with identifying details changed, since this
  repository is public.
- `gaps.md`.
- The evaluator's outcomes with a classification of each violation.
- The general sentence with its instances.

From those: revise the dictionary, update §6 of
[investigation.md](investigation.md) with the gaps met in practice, and
draft the first `evaluate/` cases for the sibling.

## What is expected to break

These are predictions to check, not conclusions:

- **Calendar dates will be insufficient** for any infra incident.
- **The `entity` text id will be awkward** as soon as a cause involves a
  commit and a config value together.
- **The five-year attestation window will look wrong** the moment a real
  validation is written.
- **Joint causes will come up**, and the dictionary has no answer for
  whether two causes were needed together.

If none of these bite on real data, they come out of the gap list.
