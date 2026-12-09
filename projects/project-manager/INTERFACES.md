# Interfaces

Status: CURRENT

## Persistent host interface

ProjectManager identifies and reconciles the project work frontier; it does not establish external worker liveness or own durable dispatch. ChatGPT supplies semantic planning, management, supervision, exception resolution and bounded work when invoked. A separately qualified persistent host takes admitted work, maintains exact identities, leases/fencing, priority, dispatch, monitoring, recovery and receipts, and returns evidence to source owners and the verification boundary. Semantic exceptions return to a review queue without stopping independent eligible work. This is a clarified ownership boundary, not a newly qualified runtime or change to the existing ProjectManager tool contract.

ProjectManager -> project authority files
Read current truth, route bounded deltas, never overwrite unrelated owners.

ProjectManager -> configured tools
Select or hand off bounded work. Tool output returns as evidence.

ProjectManager <-> independently governed Repair systems
The project work frontier may request a bounded repair or expose typed OPEN/BLOCKED
repair debt, but ProjectManager coordinates rather than performs repairs.
Reaserch's [Repair network boundary](https://github.com/thytabakman-jpg/Reaserch/blob/main/projects/improvement-core/REPAIR_MACHINERY_INVENTORY.md#shared-tool-network-boundaries-and-change-propagation)
owns the discovered Repair interface, not a duplicate ProjectManager repair runtime.
The repair owner retains target mutation, Level 1–4 evaluation, native checks and
terminal repair evidence. On return, ProjectManager may consume the exact project
identity, target/generation, status, evidence and unresolved dependencies as
evidence-only input; project-state promotion still requires independent authority.
A static cross-repository link is not a tested running bridge. Any such consumer
binding remains OPEN until exercised and verified, including blocked-work reentry.

ProjectManager -> ImprovementCore
Emit project fingerprint plus executable evidence-only work frontier.
ImprovementCore does not acquire project authority from the handoff.

ImprovementCore -> ProjectManager
Return result, evidence, and consequence metadata.
ProjectManager routes any proposed project-state change through the owning authority.

ProjectManager -> TransferCore
Evidence candidate only while TransferCore full identity is OPEN.
No target mutation and no authority grant.

ProjectManager -> Git or repository
State-changing writes remain under repository change governance and validation.


ProjectManager -> ProjectDefinitionCandidate
Assess the compact nine-coordinate definition object before any full project package exists.

ProjectDefinitionCandidate -> ImprovementCore
Send blocking opens and research work as evidence-only. ImprovementCore gains no promotion authority.

ProjectDefinitionCandidate -> ManagedProject
A separate PROMOTE transition is available only after DEFINITION_READY plus explicit USER approval.
The native USER:-prefixed approval field is a syntactic readiness guard; a separate
owner-side operation must establish real authority and recheck the state fingerprint
before writing a ManagedProject. PROMOTION_READY alone grants no mutation.

ProjectManager -> known-failure integrity consumer
runtime/project_manager_integrity.py checks the 17 control classes and five root
invariants; an OPEN/CONFLICT assessment contributes bounded remediation work or
blocks relative closure. No integrity receipt automatically admits a project delta.

ProjectManager -> full-campaign verification
The development every-tool sweep is valuable route and regression evidence, but
it may use synthetic or fixture-level semantic witnesses. Exact full semantic
ICC128/RTC/ToolConductor coverage is an independently typed verification claim,
currently tracked as VERIFICATION.md V50 / OPEN_QUESTIONS.md Q5.
