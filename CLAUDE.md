# Claude Code guide: Take-5

**Status:** Canonical working ICC until independently verified cutover.

Start at [README.md](README.md) and [Knowledge Web.md](Knowledge%20Web.md). Follow the linked governing documents, read only relevant source, and preserve the existing owners rather than creating duplicate instructions.

## Task entry
- [MIGRATION_STATE.yaml](MIGRATION_STATE.yaml): Working authority and rollback.
- [GITHUB_GOVERNANCE.md](GITHUB_GOVERNANCE.md): Branch, PR, validation and admission.
- [KERNEL.yaml](KERNEL.yaml): Kernel configuration.
- [integration/CURRENT_ICC128_CONVERSATION_CONTROL.md](integration/CURRENT_ICC128_CONVERSATION_CONTROL.md): ICC128 controller boundary.
- [runtime/icc_entry.py](runtime/icc_entry.py): Current executable ICC controller.

## Working constraints
- Follow branch → PR → validation → review/admission → merge. Do not change runtime, promote candidate architecture, or infer certification from documentation.
- Inspect the current branch, files, consumers and tests before edits. Verify changes and clearly report unrun checks.
- Never confuse Git commits with production deployment or release qualification.
- Runner options: use suitable local checks or a verified self-hosted runner, including the owner's computer when available. Standard GitHub-hosted runners in public repositories are free for Actions compute; private hosted runners draw from included usage and may incur charges, while larger runners and storage may cost extra. GitHub-hosted runner minutes require explicit permission for the specific task. Before a push, pull request or dispatch, inspect workflow triggers, `runs-on`, permissions, side effects and applicable costs. For an authorized manual run, open Actions, select a workflow with `workflow_dispatch`, choose the branch and inputs, run it, then inspect the actual job and logs. Do not expose private files or secrets to public repositories. See https://docs.github.com/en/actions/concepts/billing-and-usage and https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow.
- This file does not import past ChatGPT conversations. Recover decisions from maintained source or request a focused handoff. Never copy private source into a public repository.
