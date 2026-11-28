# Semantic Worker Contract

**Contract revision:** 1.1. This contract governs the controller–worker boundary; it does not replace individual tool mathematics, the registered invocation profile, or the host-specific binding ABI.

## Ownership and authority

The controller selects and reselects work. The worker performs substantive capability work within the selected scope. The worker cannot expand its authority, select unrelated work, promote its own result, or treat a proposed state delta as an authorized mutation. The controller retains admission, promotion and continuation decisions. A read-only grant permits analysis and proposals, not durable writes.

## Required input

Each worker invocation must identify the following semantic fields, whether conveyed as explicit keys or by a documented equivalent typed representation:

| Field | Required content |
| --- | --- |
| Frozen target | Stable object identity, exact revision or immutable snapshot, scope and relevant content |
| Typed state | Current admitted state and its schema or representation |
| Selected capability or package | Exact registered identity, applicable tool contract, intended operation |
| Corpus references | Evidence locators, source revisions and source-access limitations; explicit absence where relevant |
| Authority grant | Permitted operations, protected constraints and excluded mutations |
| Continuation basis | Prior admitted results, affected dependencies, unresolved obligations and stop conditions |
| Provider identity | Binding identity/version, input requirements and declared semantic coverage |

Missing material input remains OPEN; invalid or contradictory input is BLOCKED or CONFLICT as appropriate. A binding is not evidence that all semantic inputs are available. Do not fill missing evidence with invented labels or infer authorization from tool selection.

## Required output

| Field | Required content |
| --- | --- |
| Result | Typed findings tied to the target and the tool's actual job |
| Evidence and provenance | Source locators, input and provider identity, method, and grounds for each material finding |
| Execution truth | What actually ran and the extent to which the selected capability was applied |
| Target effect | Material findings or changes, affected objects and dependency footprint |
| Open obligations | Missing inputs, conflicts, coverage exclusions, failed prerequisites and blockers |
| Proposed state delta | Explicit candidate change or no change; never implicit promotion |
| Verification hooks | Testable expected consequences, non-regression obligations and applicable verification method |
| Continuation signal | Material successor, local frontier, affected scope, or grounds for stopping |

Preserve the native tool's own result vocabulary and the host's documented envelope; mapping between them must preserve unresolved obligations and cannot upgrade success. Follow the [current invocation guide](../integration/Tool%20Execution%20Guide.md) for configured execution. Binding alone does not establish worker availability or semantic adequacy.

## Execution evidence and coverage

- Implementation executed: the actual native entrypoint was invoked on identified inputs. This alone does not establish semantic correctness.
- Semantically applied: evidence establishes the selected capability was substantively applied to the declared target and scope; any exclusions remain explicit.
- Full match: all applicable tool-specific requirements and configured semantic coverage have been evidenced. A complete plan or bounded result is insufficient.
- OPEN, BLOCKED and CONFLICT remain distinct dispositions. An unresolved material obligation prevents closure of its affected claim. Independent work may retain its own valid result.

Configured HF2 recurrence belongs to the shared execution boundary, not to a replacement worker loop. A worker must expose material successors and unresolved affected-scope obligations rather than claiming a fixed point prematurely.

Independent verification requires an actually independent method or evaluator with an identified basis. Repeated same-context judgment, self-reported success, synthetic interface tests and source availability alone do not establish it.

## Compatibility and admission

This semantic contract does not impose a universal Python signature, replace existing result schemas, or certify providers by declaration. Existing bindings may retain their ABI through documented mappings. New or changed providers must declare supported inputs and outputs, scope, failure behavior and evidence limits; verify the affected consumers before changing an existing interface. Explicitly distinguish missing binding, missing input, invalid input and execution failure. No generic worker is silently substituted for a tool-specific provider.

## Raise the Ceiling: research applications

When RTC/C48 is selected to improve a research argument, dossier or manuscript, the semantic worker must use `review_profile: research_ceiling_v1` and retain the review evidence in the existing research owners. The generic C48 Boolean interface remains available to existing callers but is not sufficient evidence of semantic application of this research profile.

1. Recover the relevant prior versions, conversation decisions, dossier findings, and supersession history. Freeze the strongest jointly defensible and currently authorized baseline, not merely the latest wording. Record superseded or unresolved historical claims separately with reasons; do not revive unsupported claims.
2. Identify every protected proposition, dependency, evidentiary qualification, author-approved decision and consequential implication by stable identity and source. Preserve philosophical force, not just vocabulary or validity; proposed weakening or removal requires an explicit evidence-based correction and separate authorization.
3. Integrate relevant cross-object findings, recording scope and dependency limits. Engage the closest scholarship at argument level: state its actual claim, compare the present contribution, test the strongest objection and distinguish extension from overlap. A bibliography or name-drop is not engagement. Unavailable essential evidence remains OPEN.
4. Recursively derive further consequences from the established premises and commitments, including implications for the object's foundations; test inferential validity, countermodels, evidence and scope at each step. Stop on documented no-gain, not an arbitrary quota. Distinguish new results from expression improvements.
5. Maximize intellectual substance per paragraph; remove repetition and defensive phrasing only where it adds no valid qualification. Retain all materially necessary uncertainty, scope and inferential limits. Keep locked material unchanged.
6. Compare each candidate proposition by proposition with the protected baseline. Record the preserved counterpart or the regression, evidence of distinct gain, affected dependencies and residual OPEN questions. Repeat through the existing continuation boundary when a material successor exists.

Profile input: `target_revision` (immutable snapshot locator); `protected_baseline` (nonempty rows with unique `id`, `claim`, `source`); `baseline_reviews` (one row per historical_reconstruction, strongest_baseline, cross_object_research, scholarship, with `id`, `status`, nonempty textual `evidence` list). Each candidate retains the native `strict_gain` and `preserves` fields and adds `preservation_review` (exact protected IDs, `status` PRESERVED/REGRESSED/OPEN, evidence), `gain_review` (unique IDs, `claim`, `baseline_comparison`, evidence) and `candidate_reviews` (consequence_recursion, validity, intellectual_density, anti_defensiveness; status REVIEWED and evidence). Only cross_object_research may be NOT_APPLICABLE with a concrete reason. A NOOP in this profile requires documented `no_gain_evidence`, not an empty inventory alone. The worker must identify relevant missing inputs; structural admission is not independent verification of evidence or completeness of the protected inventory. Native acceptance remains separate from mutation authority, semantic coverage, and TRC/HF2 closure.

