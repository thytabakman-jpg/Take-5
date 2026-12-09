# Current ICC128 Conversation Control

Date: 2026-10-02
Status: VALIDATED CURRENT REPOSITORY STATE

## Contents

- [Current controller](#current-controller)
- [Jane handoff](#jane-handoff)
- [Conversation response selection](#conversation-response-selection)
- [Host ingress identity](#host-ingress-identity)
- [Historical recovery guard](#historical-recovery-guard)
- [Validation](#validation)
- [External boundary](#external-boundary)
- [Kernel 053 canonical promotion](#kernel-053-canonical-promotion)

## Persistent host boundary

The conversation controller operates on admitted requests and actual host bindings. ChatGPT provides semantic design, management, supervision, exception resolution and bounded work when invoked. Neither the conversation controller, a Jane continuity packet, a host relay, resumable state nor a scheduled prompt proves continuous host liveness. An independently qualified persistent execution host owns durable job identities, queue admission, dispatch, leases, monitoring, recovery and durable receipts; it can invoke the existing controller within admitted bounded sessions. Verify the real host handoff and actual receipt before claiming unattended execution. This clarification does not amend controller mathematics, configured authority or the migration state. See the [capability boundary](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Capability%20Knowledge%20Base.md#persistent-engine-and-semantic-supervision).

## Current controller

ICC128 is again a registered current configured tool in Take-5.

Active runtime:
- runtime/icc_entry.py
- runtime/icc128_entry_binding.py
- runtime/icc_entry_053_candidate.py
- runtime/icc128_episode_adapter.py
- runtime/icc128_autonomous_controller.py
- runtime/icc128_semantic_generator_adapter.py
- runtime/rho128_policy.py
- runtime/kernel053_packetize.py
- runtime/kernel053_child_result.py
- runtime/kernel053_durable_execution.py

The frozen ICC128 Legacy snapshot remains separate and unchanged.

## Jane handoff

Jane owns continuity/currentness supervision, not substantive action selection.

Active bridge:
- runtime/jane_icc128_bridge.py

A READY Jane continuity packet becomes explicit ICC128 controller state and memory.
Missing continuity fails OPEN rather than silently inventing state.

## Conversation response selection

Active response gate:
- runtime/adaptive_response_selector.py

Admissible responses must match requested artifact identity and requested format, be exact and complete, contain no unsupported claims or abstraction drift, and not reproduce rejected candidates.

Among admissible responses, choose minimum extra output.

AFFIRMATIVE_FIRST is also a hard admissibility coordinate. A response candidate marked negative-first is rejected before ranking, so brevity cannot outrank the protected prose order.

User rejection updates durable episode state and forces reselection.

## Host ingress identity

Host-facing repository-backed ICC execution is now gated by:

- runtime/icc_host_ingress.py
- runtime/icc_host_gateway.py
- architecture/ICC_HOST_INGRESS_CONTRACT_001_2026-09-27.md

The prefix ICC expresses routing intent. It does not establish that ICC ran.

A host may claim repository-backed ICC identity only with a structurally admitted ingress receipt bound to the exact request and canonical Take-5/main commit **and** a fresh independently issued trusted attestation. The hosted gateway fails closed if the trusted verifier key is not configured, the attestation is absent or expired, or its signature does not match the exact receipt.
Admission also requires explicit evidence-receipt identifiers for repository
verification, currentness verification, entry binding, the complete ASSERT then
GOAL observer bootstrap, and current ICC128 registration.

**Evidence boundary for host ingress:** `runtime/icc_host_ingress.py::admit_icc_host_ingress` checks canonical repository/ref labels, a minimally shaped commit SHA, and nonempty evidence-receipt identifiers, then binds those supplied values into an ingress receipt. It does **not** independently authenticate the submitted identifiers, validate their provenance, or prove that the underlying ASSERT and GOAL runs occurred. The separate `runtime/icc_bootstrap.py::run_icc_bootstrap` checks order and execution/capture/consumption flags on supplied tool receipts; those flags alone do not establish independent host execution evidence. A syntactically admitted ingress receipt is not sufficient for an externally verified current-run or host-identity claim. Preserve the distinction between trusted source/execution verification and mere receipt presence; report missing independent proof as OPEN.

**Current repair boundary:** The gateway now authenticates a time-limited HMAC attestation from a separately trusted verifier before executing ICC or displaying repository-backed identity. The trusted issuer must first verify real canonical source/currentness, ASSERT→GOAL results and controller execution; a valid MAC proves only that the configured issuer signed that exact receipt, not that the issuer performed those substantive checks. No signing authority is exposed through a user-facing ingress argument. Deployment with no trusted issuer/key remains fail-closed and cannot establish verified external-host execution. The attestation has a five-minute maximum validity, but this is not a single-use anti-replay guarantee.

Hosted ICC emission requires both the structural receipt and trusted attestation and projects the formal ICC128 and
Take-5 identities through the mathematical color gate.

## Historical recovery guard

Active recovery gate:
- runtime/exact_equation_recovery.py

Exact historical recovery requires an external source receipt.
Derived reconstruction is not exact recovery.
Rejected candidates cannot silently return unless explicitly reopened.

The invented four-family big-union recovery was retracted in:
- provenance/EXACT_FOUR_FAMILY_36_UNION_RECOVERY_REPORT_001_2026-09-27.md

The 36x4 configured-run expression is retained only as a source-backed prior-assistant candidate, not as user-confirmed historical identity:
- provenance/RECOVERED_36X4_IMPROVEMENT_CORE_EQUATION_001_2026-09-27.md

## Validation

Take-5 Validation run 36298980965: SUCCESS.

Host-ingress PR #159 validation before final documentation delta:
- Take-5 Validation run 36300397075: SUCCESS.
- Capability Preservation run 36300397054: SUCCESS.

The active repository path now covers:
Jane continuity -> ICC128 state-relative selection -> execution/reselection -> exact recovery gate -> minimal response selection.

## External boundary

Repository code cannot force a ChatGPT host to display a separate ICC128 UI identity or green presence dot and cannot universally intercept a host that bypasses Take-5.

Do not claim that external host state from repository evidence alone.


## Kernel 053 canonical promotion

On 2026-10-02, PR #198 promoted the Kernel 053 ICC128 control path to main.

Current merge commit:
- b5bd2ba25bdde8c947a70e9d234b7a41f9dde563

Canonical control ownership:
- ICC128 owns top-level substantive question/work selection and continuation.
- ImprovementCore owns controller decisions only inside an ICC128-delegated improvement episode.
- Jane owns continuity/currentness supervision and does not select substantive work.
- D_exec owns durability/execution infrastructure and does not own rho_128 selection.

Canonical run_icc:
- constructs ICC128 internally from typed ICC128RuntimeBindings;
- accepts no arbitrary ic_fn or caller-supplied parent controller;
- anchors its operational goal to the configured bootstrap GOAL receipt;
- applies Packetize as a non-selecting evidence/dependency boundary;
- blocks TARGET_TRANSFORM until a typed Commit_sigma execution adapter exists.

The former arbitrary injected-controller wrapper survives only as:
- runtime/icc_entry.py::run_icc_debug_injected

That debug surface is not evidence of canonical repository-backed ICC128 execution.

Promotion validation:
- Take-5 Validation: PASS
- Capability Preservation: PASS
- Tool System Every-Tool Sweep: PASS
- Kernel 053 Durable Backend Bakeoff: PASS
- ImproveCore Legacy Restoration 130: PASS
- ImproveCore Legacy Semantic Holdouts 132: PASS
