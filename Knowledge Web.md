# Take-5 Knowledge Web

**Scope:** Repository-level task navigation. **Status:** Canonical working ICC until independently verified cutover. This is a navigation index, not a replacement for governing specifications, a certified dependency graph or an execution controller.

## Find the owner

| Source | Responsibility |
| --- | --- |
| [README.md](README.md) | Runtime navigation and source precedence |
| [MIGRATION_STATE.yaml](MIGRATION_STATE.yaml) | Working authority and rollback |
| [GITHUB_GOVERNANCE.md](GITHUB_GOVERNANCE.md) | Branch, PR, validation and admission |
| [KERNEL.yaml](KERNEL.yaml) | Kernel configuration |
| [integration/CURRENT_ICC128_CONVERSATION_CONTROL.md](integration/CURRENT_ICC128_CONVERSATION_CONTROL.md) | ICC128 controller boundary |
| [runtime/icc_entry.py](runtime/icc_entry.py) | Current executable ICC controller |

## Source and change boundaries
- Follow branch → PR → validation → review/admission → merge. Do not change runtime, promote candidate architecture, or infer certification from documentation.
- [Research-System](https://github.com/thytabakman-jpg/Research-System) governs its approved research files. [Reaserch](https://github.com/thytabakman-jpg/Reaserch) retains legacy provenance; [Limits-of-Justification](https://github.com/thytabakman-jpg/Limits-of-Justification) owns admitted Authority and Truth and Is–Ought research.
- [Take-5](https://github.com/thytabakman-jpg/Take-5) remains the working ICC. [ICC-System](https://github.com/thytabakman-jpg/ICC-System) is a separate destination; its live Study Guide source uses a dedicated branch.
- [Personal-Tools Knowledge Web](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Knowledge%20Web.md) governs the separate portable tool system and Drawing Library.

## Evidence path
Use **task → owning file → affected references/consumers → applicable tests or receipts**. Verify actual source and branch, and distinguish historical, navigation, specification, runtime and verification relationships. No exhaustive semantic qualification is asserted by this index.
