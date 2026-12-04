# ImproveCore Self-Study 104 Receipt

Date: 2026-09-26
Status: EXECUTED / VERIFIED / RELATIVE_CLOSE_WITH_STRICT_GAIN_CANDIDATES
Repository: thytabakman-jpg/Take-5
Controller: IC-028
Regime: 087
Mode: EXPAND_OBSERVE_DECOUPLED

## Execution evidence

Self-study workflow:
- workflow: ImproveCore Self Study 104
- run id: 36225561523
- conclusion: success
- head commit: b3949216eb620528882bf0d0312516d4640e2bfb

Repository validation:
- workflow: Take-5 Validation
- run id: 36225561339
- conclusion: success

Input:
integration/IMPROVECORE_SELF_STUDY_INPUT_104_2026-09-26.md

External research:
research/IMPROVECORE_EXTERNAL_ARCHITECTURE_RESEARCH_104_2026-09-26.md

Executable self-study:
runtime/improvement_core_self_study.py

## Reconstructed current architecture

Current execution chain:

user invocation
-> improvement_core_dispatch
-> zero-request upstream discovery when coordinates are absent
-> improvement_core_regime
-> external-acquisition preflight
-> improvement_core_manager / IC-028
-> recursive parent-child management when continuation remains live
-> basis-relative learning memory
-> verification / relative close

Verified present:
- basis-relative route learning;
- recursive parent-child management;
- CapabilityFoundry;
- structured in-memory operator receipts and manager traces;
- host-injected external adapters;
- OPEN/BLOCKED/CONFLICT preservation;
- observer-first mode geometry.

## Material gaps / candidates

### IC-TRACE-EXPORT
Classification: STRICT_GAIN_CANDIDATE
Disposition: ADMISSION_READY_CANDIDATE
Risk: LOW

Current runtime already emits typed receipts and recursive traces but has no first-class normalized durable trace-export surface.

Minimal candidate:
pure projection from existing receipts into a stable structured trace schema.

### IC-DURABLE-RUN-JOURNAL
Classification: STRICT_GAIN_CANDIDATE
Disposition: OPEN_DESIGN_REQUIRED
Risk: MEDIUM

Current core runtime does not expose durable execution checkpoints/event history/replay.

LearningMemory records route outcomes, not the execution cursor.

Minimal candidate:
append-only run event journal plus checkpoint cursor, kept separate from learning memory.

### IC-HOST-CAPABILITY-DISCOVERY
Classification: STRICT_GAIN_CANDIDATE
Disposition: OPEN_HOST_BOUNDARY
Risk: MEDIUM

External acquisition accepts host-injected adapters but does not automatically discover available host capabilities.

Minimal candidate:
typed adapter registry/discovery contract without self-authorizing use.

### IC-RUNTIME-LIFECYCLE-FAILURE-SEMANTICS
Classification: STRICT_GAIN_CANDIDATE
Disposition: OPEN_DESIGN_REQUIRED
Risk: MEDIUM_HIGH

Recursive child management validates returns and no-progress, but has no explicit retry, cancellation, or resume policy.

Minimal candidate:
typed child execution lifecycle policy composed with durable run journaling.

### IC-INTERFACE-QUALITY-BENCHMARK
Classification: STRICT_GAIN_CANDIDATE
Disposition: EXPERIMENT_READY
Risk: LOW_MEDIUM

No standardized matched ablation of alternative tool/adapter interfaces was found in the core runtime.

Minimal candidate:
matched benchmark of equivalent tasks across alternative tool/adapter interfaces.

### IC-REFLECTION-EVIDENCE-SCHEMA
Classification: COMPOSE_EXISTING_FIRST

LearningMemory already stores arbitrary evidence, so a new memory layer is not justified.

Minimal candidate:
test richer reflective evidence conventions inside the existing memory object first.

### IC-CAPABILITY-SKILL-PROMOTION
Classification: PARTIAL_EXISTING
Disposition: EXPERIMENT_BEFORE_ARCHITECTURE

CapabilityFoundry and ToolManifest already cover typed capability creation/admission.

Minimal candidate:
test whether repeated successful child routes can be promoted through existing foundry/manifest machinery before adding a new skill-library architecture.

## Architecture decision

No new master controller or memory layer was admitted.

Execution checkpointing remains distinct from learning memory.

IC-TRACE-EXPORT is the only candidate admitted for the next implementation experiment.

Larger runtime changes remain OPEN pending design evidence.


# ImproveCore Run 107 Receipt

Date: 2026-09-26
Status: EXECUTED / RELATIVE CLOSE
Canonical repository: thytabakman-jpg/Take-5

## Invocation

User request:
"Improve core run it."

Trigger commit:
d9057ff30d2a6f9f04005be8daae7f29a9861083

GitHub Actions run:
36227811160

Workflow:
ImproveCore Self Study 104

Workflow conclusion:
SUCCESS

Companion Take-5 Validation run:
36227811301
Conclusion: SUCCESS

## Runtime identity

Controller:
IC-028

Regime:
088

Entrypoint:
runtime.improvement_core_regime.run_improvement_core_regime

Mode:
EXPAND_OBSERVE_DECOUPLED

Terminal:
true

Terminal disposition:
RELATIVE_CLOSE_WITH_STRICT_GAIN_CANDIDATES

## Executed stage trace

OBSERVE
OBSERVE_RECONCILE
OBSERVE_TRC
RECOVER_GOAL
CURIOSITY_PD
FORMALIZE
PLAN_ORDER
OBJECTIFY
GENERATE_WORK
SELECT
BIND
EXECUTE
ADMIT
RECONCILE
PROPAGATE_AFFECTED_CONE
PERSIST
VERIFY
COMPLETE

## Run result

The run reconstructed the current architecture and generated seven candidate improvements.

Selected admission-ready experiment:
IC-TRACE-EXPORT

Proposed minimal form:
pure projection from existing receipts to a stable structured trace schema

Risk:
LOW

Run architecture decision:
No new master controller or memory layer.
Keep checkpointing distinct from learning memory.
Test trace export first.
Keep larger runtime changes OPEN.

Verified present:
- basis-relative route learning
- recursive parent/child management
- CapabilityFoundry
- structured in-memory receipts
- host adapter injection

Observed absent/partial in the self-study runtime:
- durable execution checkpoint/replay
- normalized durable trace export
- automatic host-adapter discovery
- recursive retry policy
- recursive cancellation semantics
- recursive resume semantics

## Admission caveat discovered during consumption

The self-study runtime still contains hardcoded candidate-generation text inherited from run 104.

One candidate rationale says the current recovery anchor leaves universal host interception OPEN.

That premise is stale under regime 088.

Current canonical disposition:
UNIVERSAL_HOST_INTERCEPTION = EXTERNAL_NOT_OWNED.

Therefore the seven generated candidate records are evidence, not automatically current truth.
IC-TRACE-EXPORT remains the run's selected low-risk experiment because its stated basis does not depend on that stale host-interception premise.

The host-capability-discovery candidate requires re-evaluation under the current authority-boundary contract before admission.

## Artifact

Ephemeral workflow artifact:
improvecore-self-study-104
artifact id 10901590061

The artifact was uploaded successfully by run 36227811160.
This durable receipt preserves the material result beyond artifact expiry.
