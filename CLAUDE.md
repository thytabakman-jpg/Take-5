# Claude Code guide: Take-5

**Status:** Canonical working ICC until independently verified cutover.

Start at [README.md](README.md) and [Knowledge Web.md](Knowledge%20Web.md). Follow the linked governing documents, read only relevant source, and preserve the existing owners rather than creating duplicate instructions.

## Contextual navigation rule

For every actionable reference to a source file, procedure, test, owner, or evidence register, link directly to its canonical file or exact section where the reference appears. Repeated verified links are welcome; duplicated governing rules are not. Preserve the repository's current authority and privacy boundaries. Validate links and anchors before declaring navigation work complete.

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
- **Computing authorization:** For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task. References: [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [GitHub-hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners), [Self-hosted runners](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners). Check workflow triggers, `runs-on`, permissions and side effects before execution; protect private files and secrets.
- This file does not import past ChatGPT conversations. Recover decisions from maintained source or request a focused handoff. Never copy private source into a public repository.
