# Investigation knowledge as structured data

## Concept

USM Tools treats services as structured data rather than documents, making the same service knowledge reusable by human and non-human users. Apply the same principle to root cause analysis (RCA): **model the knowledge gained through investigations, rather than documenting investigations in reports or diagrams.**

Extend [Deontic](https://github.com/mikko-ahonen/deontic), the controlled language underlying USM compliance, into a family of languages for formalized organizational knowledge. Preserve its existing normative semantics, typed vocabulary, machine-readable representation and implementation-independent interpretation.

## Three complementary knowledge domains

| Knowledge | Question | Representation |
|---|---|---|
| Service design | How should the organization work? | USM service model |
| Compliance | What is required, permitted or prohibited? | Deontic statements |
| Investigation | What happened, why, and how do we know? | Descriptive, causal and evidential statements |

All three reference the same domain entities: services, routines, actions, profiles, agreements, resources and, where available, risks and controls.

## Language extension

Reuse the controlled natural language and domain dictionary infrastructure for additional statement types.

| Type | Illustrative statement |
|---|---|
| Normative | Every onboarding request must have an assigned approver. |
| Descriptive | Onboarding request 217 had no assigned approver. |
| Temporal | Equipment ordering preceded approval. |
| Causal | The missing approver contributed to onboarding delay 217. |
| Evidential | The approval log supports finding F1. |
| Intervention | Improvement I1 addresses finding F1. |

These are conceptual examples, not a specification of current parser syntax.

Statements and their references are first-class data. A causal assertion has an identity, scope, relevant time, provenance, supporting and contradicting evidence, and a validation status (proposed, validated, rejected, inconclusive or superseded). The status is separate from the assertion itself. A finding can be revised without losing its history.

A root cause is a finding about the causal role of a factor within a particular investigation, not necessarily a distinct entity type. Multiple factors may contribute jointly to an outcome; shared causes can be represented without duplication.

## Information, not representation

Cause trees, causal graphs, timelines, evidence tables, RCA reports and corrective action plans are generated views of the same structured knowledge. An investigation can reuse previous findings and rejected hypotheses, while maintaining their context and evidence.

Across investigations, the data enables analysis of recurring causes, ineffective controls, shared routine deficiencies and successful interventions. This turns individual investigations into organizational memory.

## AI-native investigation

AI can propose statements from reports, interviews and operational data; explore alternative hypotheses; identify evidence gaps; retrieve comparable findings; and propose improvements to the service model.

The language parser and dictionary resolver check structural validity and reference resolution. They cannot establish factual or causal truth. AI-generated claims remain hypotheses until supported and validated; missing information is not evidence that something did not happen.

## Continuous improvement

Connect investigation knowledge to the version of the service model and relevant obligations in effect at the time of an event. Distinguish failures to follow a routine from deficiencies in the routine itself.

A compliance violation is an investigation signal, not proof of causation. Conversely, an incident may occur despite full compliance, potentially revealing insufficient requirements or controls.

Validated findings can motivate changes to routines, responsibilities, controls or deontic requirements. Record the intervention and assess its effectiveness, closing the feedback loop.

## Initial scope

1. Shared typed references to domain entities and assertions.
2. Descriptive, temporal, causal and evidential statement shapes.
3. Explicit provenance, context, evidence, uncertainty and revision history.
4. A conformance corpus and separate interpretation contracts for the new statement types.
5. Human and AI authoring, validation, querying and generated investigation views.

Keep the existing Deontic language compatible; do not extend the compliance evaluator to infer causality by default.

**The goal is not another RCA diagramming tool, but shared, machine-readable organizational knowledge connecting service design, compliance and continuous improvement.**
