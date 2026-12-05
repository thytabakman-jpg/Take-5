# Compile Prompt

## Objective

Reduce unnecessary independent files. Improve information organisation, coherence and accessibility. Preserve all unique information, research, provenance, structural relationships and functionality. Map redundant occurrences to surviving representations. Retain historical material through an authenticated immutable witness only where its responsibility is historical and current content remains adequate. Removal of distinct protected material requires specific user authorization beyond ordinary consolidation authority; record it as an exception to preservation, not as preservation itself.

Do the following steps. The instructions tell you what to do. The tools help you do it. Do not substitute running a tool, reporting its results or making recommendations for doing the actual job.

Execute directly on the intended GitHub branch (main by default). Do not create a working branch or pull request unless the user explicitly requests one. Start each group as soon as you identify it, prepare its edits in memory or locally as needed, and commit each independently verified improvement directly to the intended branch during the same execution. Do not wait for other groups or leave completed work unpublished.

## 1. Identify pairs

Identify files that are ripe for consolidation. Decide which file to keep.

**Tools that help:**
- [Discovery (discover)](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_decompiler.mjs)
- [GOAL](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/goal.py)
- [Knowledge Web Explorer](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/build-graph.mjs)
- [Discriminator](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/discriminator.py)

## 2. Copy everything

Copy the entire contents of one file into the other. Do not change anything. If there are more than two files in the group, copy each additional file in full into the file you are keeping. Keep the original contents of the surviving file once. Check that everything was copied.

**Tools that help:**
- Available file-reading and file-editing tools.
- [Decompiler (consolidated text view)](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_decompiler.mjs)

<a id="3-delete-the-original"></a>

## 3. Remove original paths from the working state

Remove each copied original path from the mutable working state only; do not physically delete it on GitHub at this stage. Include physical retirement, surviving content and necessary dependency repairs in the same direct commit at Step 11 once verified. Do not create another archival copy of the original file, a redirect placeholder, a working branch or a pull request.

**Tools that help:**
- Available local or in-memory working-state editing tools.

### Deal with the old links

Find and fix every inbound link pointing to a path proposed for retirement. Find the affected references for all files being deleted in the group together, then apply the changes. Preserve the original section destinations and fix transferred relative links only if moving them changes their destinations. Check indexes, registries, graphs and code that use the old files. Record unresolved references and keep working on everything that can be done independently.

**Tools that help:**
- [Dependency Repair (index, prepare and audit)](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_dependencies.mjs)
- [Dependency Closure](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/dependency-closure.mjs)
- [Source Path Resolver](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/source-path-resolver.mjs)

## 4. Decompile

Decompose the surviving file's combined information into independently identifiable units. Separate compound units without changing meaning. Register each unit against its original source; use the frozen-source computational registry for preservation verification. Identify load-bearing terms, definitions, predicates, quantifiers, qualifications, premises, assumptions and logical relationships.

**Tools and resources:**
- [Decompiler (decompose)](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_decompiler.mjs)
- [PD Semantic Preflight Candidate](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROMPT_SEMANTIC_PREFLIGHT_CANDIDATE.md)
- [MT Semantic Resolution](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/mt_semantic_return_gate.py)

## 5. Layer

Classify every unit by information type. Group units of the same type. Create additional layers where necessary. Assign understood material that fits no existing category to Other; keep unresolved classifications separate.

**Tools and resources:**
- [Layering (layerByUnit, working.layered)](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_decompiler.mjs)
- [Discriminator](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/discriminator.py)
- [Architecture](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/architecture_analysis.py)

## 6. Deduplicate

Compare units within and across layers. Distinguish equivalence, subsumption, partial overlap, contradiction and independence. Remove redundant information; retain every distinct proposition, qualification, argument, evidence item, relationship and attribution. Map each removed unit to its surviving representation. Similarity alone is not equivalence.

**Tools and resources:**
- [Comparison (exactGroups, similar, layerComparisons)](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_decompiler.mjs)
- [PD](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/pd.py)
- [PDAudit](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/pd_audit.py)
- [Discriminator](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/discriminator.py)

## 7. Synthesize

Combine complementary information into coherent representations. Reconcile compatible accounts, resolve contradictions when evidence permits, and distinguish conflicting positions and historical, superseded, current and exploratory findings. Preserve every distinct contribution.

**Tools and resources:**
- [Reconciler](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/reconcile.py)
- [ASSERT](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/assert_compound.py)
- [Currentness Audit](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/currentness_audit.py)

## 8. Architect

Reconstruct the surviving file around actual information responsibilities, ownership, relationships, section hierarchy and logical sequence. Remove responsibility overlap and improve readability without losing substantive content. Finalise file destinations and section anchors; justify any independently necessary file.

**Tools and resources:**
- [Architecture](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/architecture_analysis.py)
- [GOAL](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/goal.py)
- [Prose](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/prose.py)

## 9. Verify Dependencies

Audit the Step 3 changes against the frozen originals and final file/anchor mappings. Repair references affected by subsequent reorganisation, including induced downstream consequences. Independently inspect unsupported reference forms and native consumers; run applicable tests. Confirm necessary relationships, navigation and functions remain intact.

**Tools and resources:**
- [Dependency Repair (prepare and audit)](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_dependencies.mjs)
- [Dependency Closure](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/dependency-closure.mjs)
- [Architecture](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/architecture_analysis.py)
- [TRC](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/tool_run_closure.py)

## 10. Verify and Adjudicate

Compare the reconstructed state directly against the original state across every relevant dimension.

- **GO:** At least one meaningful dimension improves and none deteriorates. Accept the improvement.
- **TWEAK:** Repair a regression or missed gain and reassess.
- **NO-GO:** No meaningful gain or an unresolvable regression. Restore the better arrangement.
- **OPEN:** Obtain missing evidence and reassess; withhold only affected publication.

Verify preservation of unique current and historical information, attribution, provenance, logical integrity, structural relationships and functionality. Record any specifically authorized elimination of distinct protected material separately from preservation evidence. Recover missing historical contributions at their rightful homes rather than retaining redundant files. Run the verifier with actual decomposition and independent dependency-audit receipts.

**Tools and resources:**
- [Compilation Verifier](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_verify.mjs)
- [RTC](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/raise_the_ceiling.py)
- [Diagnosis](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/diagnosis.py)
- [PDAudit](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/pd_audit.py)
- [PD Integrity Protocol](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md)

## 11. Publish and Confirm

Immediately commit every independently verified GO change set directly to the intended GitHub branch (main by default), including physical deletions. Do not create a branch or pull request as a substitute for direct publication. If direct writes are prohibited, report the exact restriction and continue independent permitted work; do not silently switch to a branch or pull request. Guard against intervening revisions and preserve concurrent changes. Store the required provenance durably; do not create redirect placeholders instead of eliminating redundant files. Independently retrieve the published state and run publication verification. Confirm retired paths are absent, actual content matches and applicable downstream tests remain valid.

**Tools and resources:**
- [Publication Verifier](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_verify.mjs)
- [Currentness Audit](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/currentness_audit.py)
- [TRC](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/tool_run_closure.py)
 
## Execution Requirements

Freeze the authorised scope and Git revisions. Use the [mathematical foundations and operator contracts](#compile-mathematics) and [technical execution contract](#execution-contract) below for technical procedures and verification; both are part of this prompt. Verify the three standalone executables and run the [Compile Test Suite](https://github.com/thytabakman-jpg/Take-5/blob/main/tests/test_compile.mjs) before relying on native operator results. Run required computational checks at their applicable stages; do not import Repair's mandatory tool battery or treat a tool result as a substitute for making the requested change. If a tool is unavailable, perform independently executable actions using available file operations and record the outstanding tool obligation. Do not publish changes whose required verification is incomplete.

### Optional bounded ICC integration (pilot)

The [Compile group adapter](runtime/compile_group_adapter.py) is a candidate mechanical working-map binding, not a new controller, complete Compile execution or registered full-HF2 invocation. It imports the existing ProjectManager frontier and TRC consequence executor and invokes the three existing Node operators. It accepts JSON on stdin and returns JSON on stdout.

Keep the standalone path authoritative. Do not activate this pilot until `python tests/test_compile_group_adapter.py`, the existing JavaScript fixture suite and an actual target-specific trial have passed at the same revision.

- `mode:frontier`: provide admitted groups, authority, dependencies and authenticated completion IDs; the result identifies ready and blocked stages without executing them.
- `mode:prepare`: provide frozen before-map, moves, survivor, authority, revision and applicable anchors/history; retain exact source boundaries, provisional working map, dependency report and scoped TRC receipt. OPEN dependency obligations and semantic reconstruction remain host-owned.
- `mode:verify`: provide the reconstructed candidate, source revisions, decomposition, allowed changes, moves, anchors, applicable dispositions and independent scope/provenance evidence. The adapter invokes a fresh audit and verifier; it cannot authorize publication.

Invoke with `python runtime/compile_group_adapter.py < packet.json`. Retain actual receipt identities and all independent verification and guarded publication obligations. The pilot is optional and unavailable until qualified.

### Stage admission and exit evidence

| Stage | Required actual exit evidence |
|---|---|
| 1 | Frozen source identities, authorized group, provisional survivor and dependency obligations |
| 2 | Actual working survivor containing every original source block, exact-transfer verification |
| 3 | Retired paths absent in the working map; prepared inbound and transferred-reference changes applied; OPEN mappings recorded |
| 4–6 | Original unit registry, classified actual working units and explicit reduction dispositions |
| 7–8 | Reconstructed working file, final owner and anchor maps, retained unique information |
| 9 | Fresh candidate-bound dependency audit and independent functional/scope evidence |
| 10 | Actual verifier result plus candidate-specific semantic GO adjudication |
| 11 | Guarded commit, re-fetched surviving content, absent retired paths and publication verification for GO change sets; evidenced no-write disposition when no consolidation is justified |

A stage may proceed only with its actual prerequisites; independent groups advance without waiting on unrelated obligations. A completed computational invocation is not a completed transformation.

Maintain the actual proposed contents and deletions for each group in memory or local files only as needed for verification. Do not substitute operator views for actual edits. Commit the verified group directly to the intended branch as soon as its own requirements are met. Never make a temporary GitHub branch, pull request, or staged candidate the deliverable of an execution request.

Complete and directly publish each independently verified group as its inputs become available. Do not accumulate completed groups awaiting a portfolio-wide publication step. Coordinate coupled edits. Apply each gate only to the operation it protects. Continue independent work while resolving affected publication requirements. Reuse frozen inputs and actual receipts; do not simulate tools or substitute discovery, reports or recommendations for execution. Follow authorised discovery-only or recommendations-only scope when requested. Recover failed operations and retain a compact continuation record. Stop only at verified completion or an evidenced execution limit/exhaustion of independent work; report exact remaining obligations.

Measure successful consolidation by actual information improvements, preserved functionality and eliminated unnecessary files. If complete authorized discovery and assessment establish that no consolidation is justified, record VERIFIED_NO_CHANGE, with evidence for each rejection or exclusion, no affected OPEN obligations and verification that the targets remain unchanged. Report zero retirements; do not invent a publication receipt or describe this as completed physical consolidation. Incomplete discovery or blocked verification does not qualify.

## Further Resources and Navigation

- [Mathematical foundations and operator contracts](#compile-mathematics) · [Execution contract](#execution-contract)
- [Computational Test Suite](https://github.com/thytabakman-jpg/Take-5/blob/main/tests/test_compile.mjs)
- [Authoritative Take-5 Repository](https://github.com/thytabakman-jpg/Take-5)
- [Semantic Worker Contract](https://github.com/thytabakman-jpg/Take-5/blob/main/architecture/Semantic%20Worker%20Contract.md) (applicable host/operator principles)

### Additional technical resources

Use these resources for their actual functions. The registered Repair runtime is not a prerequisite for standalone Compile.

### Mathematical and semantic integrity

- [PD Semantic Preflight Candidate](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROMPT_SEMANTIC_PREFLIGHT_CANDIDATE.md)
- [PD Audit and Integrity Protocol](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md)
- [Mathematical Object Integrity Gate](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MATHEMATICAL_OBJECT_INTEGRITY_GATE_001_2026-10-06.yaml)
- [Mathematical Prerequisite Integrity Gate](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MATHEMATICAL_PREREQUISITE_INTEGRITY_GATE_001_2026-10-06.yaml)

### Dependency and repository operations

- [Research Sorter](https://github.com/thytabakman-jpg/Reaserch/blob/main/.github/skills/research-sorter/scripts/sort_research.py)
- [Knowledge Web Graph Builder](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/build-graph.mjs)
- [Dependency Closure](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/dependency-closure.mjs)
- [Source Path Resolver](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/source-path-resolver.mjs)
- [Canonical Authority Cross-Repository Link Validator](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Philosophy/Jewish%20Philosophy/tools-and-validation/tools/check_canonical_authority_cross_repo_links.py)
- [Canonical Authority Markdown Link Validator](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Philosophy/Jewish%20Philosophy/tools-and-validation/tools/check_canonical_authority_markdown_links.py)

### Tool execution and runtime recovery

- [Repair Prompt](https://github.com/thytabakman-jpg/Take-5/blob/main/Repair%20Prompt.md)
- [Tool Manifest](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/tool_manifest.py)
- [Tool Run Registry](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/tool_run_registry.py)
- [Tool Execution Guide](https://github.com/thytabakman-jpg/Take-5/blob/main/integration/Tool%20Execution%20Guide.md)
- [Tool Execution Architecture](https://github.com/thytabakman-jpg/Take-5/blob/main/architecture/Tool%20Execution%20Architecture.md)
- [Configured Invocation Gateway](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/direct_tool_command_gateway.py)
- [Runtime Bootstrap and Recovery](https://github.com/thytabakman-jpg/Take-5/blob/chatgpt-runtime-bootstrap/chatgpt-integration/README.md)
- [Source Transfer Helper](https://github.com/thytabakman-jpg/Take-5/blob/chatgpt-runtime-bootstrap/chatgpt-integration/connector_source_transfer.py)
- [GitHub-only Connector Transfer](https://github.com/thytabakman-jpg/Take-5/blob/chatgpt-runtime-bootstrap/chatgpt-integration/README.md#github-only-connector-to-local-transfer)
- [Read-Only Analysis Bindings](https://github.com/thytabakman-jpg/Take-5/blob/chatgpt-runtime-bootstrap/chatgpt-integration/README.md#read-only-document-analysis-bindings)
- [Runtime Source Cache](https://api.github.com/repos/thytabakman-jpg/Take-5/actions/artifacts/15104764333/zip)
- [Runtime Artifact Discovery](https://api.github.com/repos/thytabakman-jpg/Take-5/actions/runs?branch=chatgpt-runtime-bootstrap&status=success)

---

## Compile mathematics

### Objective and identity
Compile is a methodology, not a monolithic mathematical tool. Minimize unnecessary file count, informational redundancy and responsibility overlap subject to preservation of distinct protected material, attribution, logical integrity, functional responsibilities and dependencies. Preservation protects every distinct contribution, qualification, attribution, historical finding, relationship and functional responsibility within scope. An exact or semantic representation preserves material only when its meaning, context and provenance remain available. An immutable historical witness may retain material whose legitimate responsibility is historical, provided its accessibility and provenance are verified; it is not a substitute for required current content. Elimination of redundant occurrences requires a surviving representation. Elimination of distinct protected material requires specific user authorization beyond ordinary Compile authorization, and must be recorded as an authorized exception to preservation, not as preservation itself. Optimization is a constrained reviewer decision, not a numerical global-optimum certificate. Three independent finite operators perform bounded computational jobs; the host owns semantic judgments.

### Common representation
A snapshot is a complete admitted map from repository-qualified file IDs `owner/repo:path/to/file.md` to UTF-8 text, plus independently recorded Git revision(s). SHA-256 of the JSON array of lexically sorted [ID,text] pairs binds operator inputs. Source spans use JavaScript UTF-16 code-unit offsets, half-open [start,end). Binary files, external repositories and unscanned scope are not silently certified.

### D: decompiler
For each admitted source, a deterministic structural partition U=(u1,...,uk) satisfies concat(U)=source text, preserving original occurrence, source, offsets, kind and historical flag. Historical revisions enter as separately identified exact texts. An explicit target set permits decomposition of selected files only while the full dependency snapshot remains digest-bound. Unchanged non-target files need no semantic decomposition. Each unit ID is SHA-256 of [source,start,end,historical]. Exact content grouping uses literal equality within structural kind. Candidate semantic overlap is Jaccard similarity |A intersection B|/|A union B| on case-folded Unicode alphanumeric token sets. A finite pair budget bounds work; incomplete comparison is explicitly reported. Similarity is never equivalence. The host classifies actual information types, assigns ownership, and decides semantic equivalence/subsumption under common scope, preserving provenance. The structural units may contain multiple semantic objects and are not automatically truth-apt.

### R: dependency transformation
Let V be admitted repository/file/section IDs and E the supported references extracted from text. A direct many-to-one file map M and explicit section map H induce the target mapping: H takes priority for referenced anchors; otherwise M applies to file targets, with explicit anchor mapping required for moved anchored targets. A reference in source s is rebased relative to M(s) or written as a cross-repository GitHub URL. Preparation computes rewritten original texts against the frozen pre-consolidation snapshot; the host applies these edits to the copied source blocks in Step 3, before semantic reorganisation. Audit extracts references from proposed final texts and checks every previously admitted target relationship remains represented. Multiple duplicate occurrences may collapse to one edge. Audit checks retired paths and candidate anchors, newly introduced unresolved internal references, and emits conservative literal residuals. A benign residual can be reviewed only with its exact source ID, retired target ID, candidate text digest and rationale; a reviewed literal never waives an actual dangling supported link. Supported parser scope: common inline Markdown links, reference definitions, quoted HTML href/src and unpinned main-branch GitHub URLs; ATX headings and explicit HTML anchors. This is not a complete Markdown parser or GitHub slug emulator. Unsupported constructs, branch-pinned URLs, dynamic imports, code/config references, comments, external targets and repository scope require separate review. No automatic code/config rewrite is licensed. Many-to-one file mappings are supported; split files or intentionally removed relationships need an explicit separately reviewed transformation, not a false pass.

### V: verification
For every nonseparator original unit (including admitted history), retain a trace to exact candidate span, a reviewed semantic representation, authorized removal (subject to the preservation boundary above), or reviewed immutable historical witness. Exact verification requires literal equality. When no explicit disposition exists, a unique exact occurrence in the same surviving file or its declared survivor generates an automatic span receipt. Non-target collateral files may avoid decomposition only if their complete candidate text exactly matches the dependency preparation output. Neither shortcut establishes semantic identity across contexts; the host reviews attribution and scope. Semantic review is recorded separately, not computational proof. Source partition coverage and identities are rechecked. Retirement requires absence of all authorized retired IDs and no unauthorized deletion; every edit/addition requires authorization. A dependency audit bound to exact snapshots plus independently evidenced scope/unsupported-reference review is required. Publication check compares independently retrieved published text against the candidate and records commit identity. This verifies admitted snapshots and declared mappings, not universal semantic or operational equivalence.

### Discovery, working views and history
Discovery mode constructs exact file groups (hash then literal equality), token posting lists, budgeted candidate pairs, Jaccard informational similarity, directional token containment and optional role/dependency Jaccard values. The weighted mean uses weights 6/2/2 only over available dimensions; missing dimensions remain null. Candidate clusters are graph connected components, not equivalence classes. Common tokens above the posting limit and exhausted pair budgets explicitly mark comparison incomplete. Residual counts are lexical indicators, not substantive residual proofs.

Decomposition emits a reversible structural registry plus optional readable consolidated and layered working views. Only the original source spans and registry are authoritative for exact reconstruction. Configurable textual indicators suggest multilabel semantic categories; unclassified units are unresolved. Layer comparisons filter the bounded comparison output; they are neither exhaustive nor semantic proof. Historical records may carry file and integer order coordinates; adjacent revisions and current admitted file are compared by exact unit-text membership, and historical units absent from current selected material are flagged. No network retrieval occurs in operators.

### Reusable reference index and relationship dispositions
The index records each supported reference occurrence, source offsets, kind, raw destination, parsed target and anchor, SHA-256 identity, and incoming/outgoing adjacency. Index mode emits reachability for requested roots. Preparation and audit may reuse actual version-1 operator output for content-identical records, checking source digests, edge digest, parsed targets, reference identities and literal spans; changed records are reparsed. Cache integrity checks are not a proof of extraction completeness: use only receipts from the same verified operator version, and perform final independent audit without an externally supplied index. Cache reuse does not eliminate snapshot hashing or residual scanning. Index mode emits the full index; preparation and audit omit its duplicate payload by default (includeIndex:true explicitly returns it).

Missing affected relationships may be admitted only through reviewed, authorized dispositions bound to edge ID, both snapshot digests and mapping digest. Internalise is limited to a formerly cross-file unanchored relationship whose mapped source and target coincide; subsumed requires an observed replacement destination; eliminate requires explicit nonoperative judgment. Unchanged relationships are not silently waived. Actual dangling links and anchor failures remain OPEN. The host establishes semantic/operational legitimacy and source-located evidence; a review flag is not a proof.

Typed inventory mode supports explicitly declared JSON object schemas with an entry array, repository-qualified path field and entry count field. Rewrite declared paths, deduplicate only identical full records after mapping, preserve all distinct metadata, recompute entry count and compare exact candidate output and target existence. Unsupported or stale schemas remain OPEN; arbitrary Markdown tables, custom manifests and live graph updates require their actual format-specific controls. The verifier may admit an undecomposed collateral inventory edit only with a matching actual inventory audit receipt and authorization.

### Provenance and benchmarking
The verifier returns a provenance manifest with frozen source identities, supplied repository revisions, source spans, accepted dispositions, mechanical edits and relationship reviews. Production verification uses requireProvenance=true and independently resolved sourceRevisions; after publication require independently retrieved exact manifest text and a durable reference. Keep receipts in an authorized surviving record or durable compilation ledger, not an unapproved new document. Manifest verification does not authenticate the host's storage locator or semantic judgments. Inventory reports, when supplied, must match the admitted before/after snapshots, mappings and output digests.

Measure elapsed time, connector requests and transferred bytes, repeated reads, operator work counters, host interventions and verified coverage on comparable real tasks; no measured speed claim follows from synthetic fixtures. Prefer actual observed baseline; PD is a simplicity reference rather than a same-job throughput baseline.

### Efficiency and execution
Three tools use only Node.js standard library at the CLI boundary. No general Take-5 runtime, mandatory tool battery, external model, API key or paid runner. Reuse snapshots and prepared edits. Host performs classification, layering, semantic deduplication, synthesis, architecture and functional review. Continue reversible working operations when coverage or dependencies remain OPEN; withhold affected publication until clearance. No tool mutates repository files or publishes commits.

### Existing resources
- [Folder Refinery](runtime/folder_refinery.py), [PD](runtime/pd.py), [Architecture](runtime/architecture_analysis.py), [Recursive Compiler](runtime/recursive_compiler.py)
- [Research Sorter](https://github.com/thytabakman-jpg/Reaserch/blob/main/.github/skills/research-sorter/scripts/sort_research.py)
- [Knowledge Web dependency closure](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/dependency-closure.mjs)

The operators reconstruct relevant capabilities rather than importing or replacing the original tools. Existing mathematical identities remain authoritative in their own packages. Supplemental Repair tools require their actual admitted inputs and configured invocation if used; missing supplemental capabilities do not become universal Compile prerequisites. No raw tool function, fixture or catalogue link establishes semantic execution.

### Execution contract

This contract is normative for the [Compile Prompt](Compile%20Prompt.md). It owns technical invocation, coverage and verification requirements, not a competing execution sequence. Use the prompt's eleven numbered steps as the sole dependency ordering within each compilation group. Each operation consumes the actual outputs it needs; there is no global barrier between groups. Retain provisional source context until final assignments and dependency transformations are complete.

#### Preservation and progression

A compilation group comprises a proposed coordinated change set and its affected sources, histories, destinations and consumers. Establish independence by actual information and dependency coupling, not lexical similarity or retrieval batch boundaries. Shared read-only inputs do not require a single group; shared edits, destinations or necessary relationships require coordination unless serial updates can each be independently verified against the current baseline. Unknown coupling permits reversible analysis but not independent publication clearance.

Preserve originals and their source identities; keep uncertain distinctions intact. Treat missing evidence as an obligation attached to the specific operation that needs it. Record provisional results as provisional, carry forward unresolved obligations, and rerun affected checks when new evidence changes their inputs. Use the existing execution ledger for group-level readiness and recovery rather than creating another reporting system.

| Requirement | Progress with incomplete evidence | Evidence needed for clearance |
| --- | --- | --- |
| Candidate identification | Discover and process identified authorised groups | Exact affected targets for publication; complete population for exhaustive claims |
| Information and historical conservation | Consolidate and decompose admitted texts losslessly; classify and retain unresolved material | Complete applicable source and historical coverage and verified preservation dispositions |
| Semantic equivalence | Keep uncertain units separate; perform supported reductions in reversible working material | Verified equivalence, attribution and context for every accepted reduction |
| Structural and functional integrity | Propose architecture and collect dependency evidence | Complete affected dependency review, mappings and applicable functional validation |
| Execution and retrieval | Split failed batches, reuse verified results and advance independent operations | Actual required operator receipts and complete evidence for the decision being made |

Continue ready work after a local failure. Directly publish independently cleared groups as they become ready; never defer publication until the entire portfolio is processed. Publication requires the existing full authorization, conservation, provenance, dependency and functional gates for the affected change set; partial receipts never certify completeness. Stop only when no independently executable authorised operation remains or an actual run-wide limit is reached.

#### Scope and preflight

Verify repository identities, branches, commit SHAs and authorized targets. Distinguish candidate discovery from permission to delete. Inventory all potentially affected repositories, files, references, history and functional entry points. Record binary/unavailable/unsupported content and scope gaps. Recommendations-only requests do not write. Never modify unrelated files. Freeze the exact admitted snapshot for each invocation and record any scope gaps; establish the complete affected source and dependency snapshot and authorization for each proposed retired file and affected write before final verification.

Resolve the goal, target, referents, requested operation, selectors, protected constraints, authority and success condition before acting. Distinguish candidate discovery, recommendations and execution. An explicit request to compile identified files authorizes validated consolidation and necessary, verified reference-only collateral edits within the established repository scope; it does not authorize unrelated improvements, uncertain retirements, or writes to additional repositories. Record the basis for each retirement and edit; obtain further authority only where genuinely absent. A folder is not blanket permission to delete every file. Preserve material ambiguity as OPEN and proceed with independent authorized work. Use the preflight principles in [Semantic Preflight Candidate](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROMPT_SEMANTIC_PREFLIGHT_CANDIDATE.md) as design guidance, not as a promoted mandatory PD run.

For a discovery-only request, finish Step 1 without writing; for recommendations-only requests, complete applicable analysis and candidate verification without publication. No-write modes do not claim physical retirement. Use the user's approved scope and distinguish computational evidence from semantic review. Reapply affected checks when revisions, dependencies or mappings change.

#### Standalone runtime and receipts

Use this prompt's embedded [mathematical specification](#compile-mathematics) and retrieve the standalone operator files and [executable fixture tests](https://github.com/thytabakman-jpg/Take-5/blob/main/tests/test_compile.mjs) from the [authoritative Take-5 repository](https://github.com/thytabakman-jpg/Take-5) at one independently resolved current revision; record the prompt, operator and test paths and Git blob identities. Read the mathematics and inspect the exact tool input/output contracts. Cache verified bytes and successful fixture evidence for the same revision and execution environment. Do not retrieve unrelated Take-5 files.

Prefer Node.js 18+ with no third-party packages. Preserve the relative `runtime/` and `tests/` paths. Run:

```sh
node tests/test_compile.mjs
node runtime/compile_decompiler.mjs < decompile-input.json > decomposition.json
node runtime/compile_dependencies.mjs < dependency-input.json > dependency-report.json
node runtime/compile_verify.mjs < verifier-input.json > verification.json
```

Each operator consumes one JSON input and emits one JSON output. Retain exact input/output identities, tool revision, runtime, command or function, result and error status. Use the dependency executable for both preparation and audit; use the verifier again for publication. Do not infer a target-specific result from successful fixtures.

If an authenticated checkout is unavailable, retrieve the exact file bytes via the connected GitHub API at the frozen revision; use base64 or exact UTF-8 transport, verify Git blob SHA-1 (hash of `blob <byte-length>\0<bytes>`), and stage only the required files locally. If connector requests or output are limited, split retrieval into smaller batches or individual requests, retain verified source identities across batches, and use numbered base64 chunks where needed; use [Connector-to-local source transfer helper](https://github.com/thytabakman-jpg/Take-5/blob/chatgpt-runtime-bootstrap/chatgpt-integration/connector_source_transfer.py) or equivalent local hash-checked transfer. [GitHub-only retrieval and recovery reference](https://github.com/thytabakman-jpg/Take-5/blob/chatgpt-runtime-bootstrap/chatgpt-integration/README.md#github-only-connector-to-local-transfer) provides recovery principles only; its full-runtime assembly, integration manifest, archive and regression obligations do not apply to these standalone operators. Do not route data through Google Drive, email or unrelated services, dispatch Actions runners or require an API key.

If the Node CLI is unavailable but an actual JavaScript execution environment can run the exact retrieved operator function bodies and all current fixture assertions without altering their computational logic, the direct-function route is admissible for these operators only. Verify source identity, record the exact extraction (omit only CLI/module import/export wrappers), run the complete fixture suite against those bodies, execute the real target JSON-equivalent inputs, and retain the actual results. Label this DIRECT_FUNCTION_EXECUTED, never NODE_CLI_VERIFIED. No hand-translated or simulated implementation qualifies. If source identity, complete fixture execution or actual target execution cannot be established, record the precise missing prerequisite as OPEN/BLOCKED. Continue independent authorized work without claiming computational completion.

#### Step 1: Discovery

Use document purpose, responsibilities, informational overlap, history and dependencies. Exact duplicates are candidates, not automatically redundant files. Retain functional navigation or compatibility surfaces where genuinely needed. Designate the provisional surviving path in Step 1; finalise architecture and mappings in Step 8. Investigate material history; record immutable revision and source IDs. Enqueue identified authorised groups while remaining candidate discovery and history retrieval proceed.

Run C02 in discovery mode before selecting survivors: `{"mode":"discover","files":FILES,"targets":IDS,"metadata":{},"threshold":0.25,"maxPairs":50000,"maxPosting":250}` (replace placeholders with admitted JSON). Optional metadata per file supplies roles and dependencies arrays grounded in source evidence. Rank candidates, exact file groups and lexical residuals; flag skipped postings and budget limits, and review clusters rather than treating similarity or transitivity as equivalence. Return candidate groups, content/responsibility overlap, distinct information, historical residuals, relevant dependencies and proposed survivor(s). Classify groups as candidates, excluded or unresolved; discovery is not retirement clearance. Investigate material historical versions by exact Git revision and preserve useful evidence without indiscriminately copying superseded conclusions. 

#### Step 2: Consolidation

Prepare the actual proposed changes in local files or a repository-qualified path-to-text map as needed for direct publication; do not create a temporary GitHub branch or pull request. Copy the current survivor text once and append every other selected current source in full, with source boundaries and an exact source-span transfer check. Do not reorganise, filter or deduplicate. Do not count a tool's generated working view as the materialised surviving file. Historical source retrieval may continue independently; unique historical material required by the governing scope must be recovered before publication.

#### Step 3: Elimination and redirection

After exact transfer, remove the other selected paths from the mutable working version only. This is working-state removal, not physical retirement on the repository branch; physical retirement occurs only through the verified Step 11 commit. The immutable frozen Git versions provide the original source texts; no separate archival duplicate file is required. Use the original dependency snapshot, provisional many-to-one file map and explicit provisional anchor map. Invoke `prepare` as specified below, then apply its returned edited originals to the corresponding copied blocks in the survivor and apply collateral edits to incoming consumers. Never resolve transferred relative links against the new path before identifying their original targets. Preserve or explicitly distinguish colliding section anchors. Reconcile affected inventories, graph nodes and native references; track unresolved mappings without treating provisional work as publication clearance. Keep the working deletions in place during later semantic operations; restore a path only if adjudication establishes a distinct necessary function or unresolved regression. Include verified deletions, replacement content and dependency repairs together in a direct commit to the intended branch. Do not create a temporary branch or pull request.

Run Dependency with `{"mode":"prepare","before":FILES,"moves":{"owner/repo:old.md":"owner/repo:survivor.md"},"anchors":{"owner/repo:old.md#old-heading":"owner/repo:survivor.md#provisional-heading"}}`. Use `edits` keyed by original source, or the unchanged original text when no edit is returned. Record actual edits and working path absence; an intermediate audit may identify unresolved issues. Final audit occurs in Step 9.

#### Step 4: Decomposition

Supply the complete admitted text snapshot as `{"files":{"owner/repo:path":"text"},"targets":["owner/repo:target.md"],"history":[{"id":"immutable source identity","text":"historical text"}],"maxPairs":50000,"threshold":0.7}`. Omit targets only for intentional whole-snapshot decomposition. Select all files being substantively changed or retired, not every unchanged dependency file. Run Decompiler. Keep the raw source occurrences, exact groups, candidate overlaps, and source spans. Do not interpret truncated candidate comparisons as exhaustive. A partial inventory or unsupported file is an explicit scope limitation. Execute decomposition on the frozen admitted group snapshot for provenance, and semantically decompose the actual consolidated surviving working file using the source-block/span correspondence (including Step 3 reference edits). Mark incomplete wider coverage provisional. Incorporate newly retrieved material and rerun affected operators before final verification.

Use the actual [Decompiler](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_decompiler.mjs) result as the source-unit registry. Use working.consolidated to cross-check exact copied source blocks, and working.layered plus layerByUnit/layerComparisons as suggestions; review the taxonomy and unresolved layer. One decompose invocation yields these outputs; reuse it across Steps 4–6. For historical comparison, supply historical records with optional file and integer order fields from actual Git history; inspect historicResidual and historicalChanges. Use includeWorking:false if large views would duplicate expensive transfers; reconstruct from exact registry when needed. Preserve every source occurrence until its disposition is verified. Retain source locators, original ordering and exact bytes where protected.

The executable's consolidated view is a lossless computational representation, not a repository mutation or a replacement for original source offsets. The executable partitions the originals and produces the view in the same invocation. Perform semantic decomposition on the concrete surviving working file, retaining the original registry for verification. Check the complete affected source corpus and relevant histories before final conservation clearance; follow rename and predecessor paths where the governing scope requires it. History retrieval need not precede lossless working analysis of already admitted sources.

#### Step 5: Layering

Group information by definitions, claims, evidence, inferences, mathematics, methods, architecture, historical information, unresolved questions and additional actual responsibilities. Classify each semantic unit within its structural source span; preserve attribution, qualifications and cross-layer relationships. Defer permanent section and anchor mapping until Step 8. Use temporary holding sections for unresolved information. Publish each independently verified group directly once its applicable verification is complete; do not wait for other groups.

For load-bearing formal research, assess symbol/object identity, types, domains and codomains, quantifier scope, composition, proof prerequisites and evidence integrity using the applicable controls in [PD integrity protocol](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Mathematics%20and%20Formal%20Methods/PD/protocol/PROTOCOL.md)–[Mathematical prerequisite-integrity gate](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Tool%20and%20System%20Research/ImprovementCore/tool-ecosystem/MATHEMATICAL_PREREQUISITE_INTEGRITY_GATE_001_2026-10-06.yaml); preserve unsupported or unresolved objects without treating them as stable mathematical primitives. These are conditional integrity controls, not permission to claim a native PDAudit run or require the historical experimental campaign.

The current executable supplies structural tags and a semantic unresolved tag, not an automatic Other category. Assign Other at the host level only for understood material outside existing categories; do not hide unknown classifications there. Every unit, including code and structural material, remains accounted for. The layer taxonomy is extensible.

#### Steps 6–8: Deduplication, synthesis and architecture

Host resolves exact and semantic equivalence, subsumption, partial overlap and contradictions within layers, preserving all distinct material and source identity. Never infer semantic equivalence from similarity. Synthesize after layering; reorganize by actual responsibilities, not by original file. Preserve conflicting views as attributed positions. Historical material stays separate from current conclusions. Produce synthesised material and per-unit preservation mappings; Step 8 establishes final architecture and file/anchor assignments; Step 9 verifies and repairs changes induced after Step 3. Step 10 adjudicates the final candidate and restores any arrangement that cannot be improved.

Remove exact redundancy only when context, provenance and responsibility are preserved. Semantic similarity is not equivalence. Distinguish equivalent material, subsumption, partial overlap, contradiction and independence; keep unresolved distinctions. Establish the authoritative home for each information type and preserve legitimately distinct navigation, operational and historical roles. Host judgments must be source-located and explicitly distinguished from computational receipts.

Review information type, scope, attribution and operational responsibilities before accepting exact or semantic reduction. Assess every transformation using the original state as baseline. For relevant dimensions d, require evidence that each protected or relevant dimension does not regress and that at least one meaningful dimension improves; this is a qualitative Pareto-improvement rule, not a global optimum or numerical certificate. Unknown evidence is OPEN, not GO. TWEAK repairs specific regressions and missed gains, then reassesses; record justified GO, NO-GO or an unresolved blocker for the affected decision and continue other ready decisions. Do not treat tentative grouping as authority. Prefer existing homes and require a justified independent responsibility for a new file. Use the provisional mappings for Step 3 reference transformation; finalise mappings in Step 8 and reapply affected transformations in Step 9.

#### Step 9: Final dependency repair and audit

Run Dependency with `{"mode":"prepare","before":FILES,"moves":{"owner/repo:old.md":"owner/repo:survivor.md"},"anchors":{"owner/repo:old.md#old-heading":"owner/repo:survivor.md#new-heading"}}`. Use returned `edits` as rebased original texts (keys are original sources); unchanged text comes from the frozen snapshot. Resolve OPEN mappings; restore a working source only if the final arrangement requires it. This prevents losing relative-link context. Reconcile provisional and final mapped destinations. No writes occur in the operator.

Execute [Dependency preparation and audit](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_dependencies.mjs). Build a revision-bound reference index via `{"mode":"index","before":FILES,"roots":IDS}` before discovery where needed; reuse its actual index as referenceIndex for preparation and intermediate audits with the same verified operator version. Reparse changed records and retain indexStats; keep the full frozen snapshot and run the final candidate audit without an externally supplied cache. After final destinations are chosen, prepare again against the frozen originals when mappings changed, and integrate affected transformed reference spans into the candidate. Do not overwrite subsequent semantic edits with whole original blocks. Preserve relative reference context and explicitly map renamed section anchors. When a subsequent correction changes a destination or anchor, refresh the mapping, rerun affected preparation and audit, and invalidate affected receipts.

Integrate prepared references into final texts; apply coordinated changes to incoming references, indexes, inventories, registries and manifests. Run Dependency in audit mode with the same before, moves and anchors, plus `after` candidate. Resolve reported issues and explicitly inspect unchecked references. Supply `repositoryRefs` (repository to independently frozen branch/ref) when a snapshot is not on main; each repository ID represents exactly one admitted ref. References to other refs remain unsupported rather than being rewritten against the wrong snapshot. The reference index is bound to this ref basis. New recognised but unsupported reference occurrences block audit unless independently verified and bound to an `unsupportedReviews` receipt with the exact issue's source, raw, referenceId, contentDigest, beforeDigest, afterDigest, refBasis, reviewed:true, rationale and source-located evidence. A review cannot waive a supported dangling link. The literal scan distinguishes resolved full paths and local basename identity; independently investigate ambiguous and unparsed references. A benign retired-path literal may be dispositioned with `literalReviews:[{source,target,contentDigest,reviewed:true,rationale}]`, using the exact issue digest and source-located evidence; do not use this for an operative or dangling reference. Independently search retired paths, filenames, encoded paths, section anchors, code/config references and cross-repository links not supported by the operator. Verify actual functional dependencies and run relevant tests. Do not ignore residuals merely because the destination exists. If scope or unsupported-reference coverage cannot be established, remain OPEN.

Run [Dependency preparation and audit](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_dependencies.mjs) against the exact candidate and recorded mappings. When an affected reference no longer has a distinct job, review the actual missing-edge receipt; provide relationshipReviews entries with edgeId, beforeDigest, afterDigest, mappingDigest, kind (internalise, subsumed or eliminate), reviewed:true, source-located rationale and authorization. Subsumed requires replacementTarget and replacementAnchor; eliminate requires nonoperative:true. Internalise applies only to a formerly cross-file unanchored reference now within one survivor. Never waive actual dangling links or functional dependencies. For explicitly declared JSON inventories, run C03 mode inventory with before, moves, specs (source, entriesKey, pathKey, countKey); integrate returned edits and rerun with after. Review unsupported inventories manually; distinct metadata is not redundant. Pass verified inventoryReports to C04. The operator is bounded: supported reference syntax is not the complete dependency universe. Use [Research Sorter](https://github.com/thytabakman-jpg/Reaserch/blob/main/.github/skills/research-sorter/scripts/sort_research.py)–[Knowledge Web source path resolver](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/source-path-resolver.mjs) when the relevant paths, graph or relationship coverage requires them; use [Canonical Authority cross-repository validator](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Philosophy/Jewish%20Philosophy/tools-and-validation/tools/check_canonical_authority_cross_repo_links.py)–[Canonical Authority Markdown validator](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Philosophy/Jewish%20Philosophy/tools-and-validation/tools/check_canonical_authority_markdown_links.py) only for their actual Canonical Authority scope. Inspect each selected resource's current contract and prerequisites; do not treat a link in this catalogue as evidence that a tool ran. Where a dependency cannot be resolved within scope, withhold the affected retirement or publication; do not force a reference to a merely existing destination.

#### Step 10: Candidate verification and adjudication

Apply GO/NO-GO/TWEAK/OPEN to the actual reconstructed working state. GO requires a meaningful gain without regression; TWEAK repairs a deficiency and repeats affected checks; NO-GO restores the better arrangement; OPEN identifies missing evidence and withholds affected publication. The independently cleared groups may advance.

Run Verifier with `before,after,decomposition,dependencyReport,history,dispositions,retire,allowedChanges,scopeReview`. The disposition map is keyed by unit ID. Exact: `{kind:"exact",target,start,end}`; semantic: same span with `kind:"semantic",reviewed:true,rationale`, plus a separate source-bound `semanticEvidence` entry keyed by unit ID. Each entry contains `beforeDigest,afterDigest,sourceDigest,targetDigest,target,start,end,finding:"PRESERVED",reviewer,independentReviewer,reviewReference,segments`. Source and target digests hash the exact source unit and proposed target span respectively. `reviewReference` identifies the independently acquired review, not a self-attestation. Each ordered segment contains `sourceStart,sourceEnd,sourceQuote,targetStart,targetEnd,targetQuote,correspondence`; source offsets are relative to the source unit, target offsets absolute in the target file. Segments must cover every non-whitespace source character and match exact nonempty source and target quotations. The verifier admits evidence structure, not semantic truth or reviewer identity; independently authenticate and evaluate the review before publication. A flag, rationale or missing independent evidence cannot clear a nonexact mapping; historical: `{kind:"historical",reference:immutableGitHubBlobURL,reviewed:true,rationale}`; authorized removal: `{kind:"authorized-removal",reviewed:true,authorization,rationale}`. An authorized-removal disposition records a permitted elimination, not proof of preservation. Ordinary consolidation authorization does not authorize loss of distinct protected material; any such removal requires the specific authorization defined under Objective and identity. Map redundant occurrences to their surviving representations rather than using authorized-removal to conceal an unverified reduction. All offsets are UTF-16 code units. Unique literal spans in the same survivor or declared mapped survivor can be automatically matched; exact mechanical reference-only changes are checked against preparation output. Review these receipts for changed meaning or attribution; provide explicit dispositions where exact spans are not adequate. `scopeReview:{complete:true,evidence:"source-located coverage and functional test evidence"}` is allowed only after actual independent review of scope and unsupported references. A reported semantic review is not a proof. Maintain source provenance even for exact duplicates. Require READY_FOR_PUBLICATION plus actual semantic/functional evidence and no affected OPEN obligations.

Execute [Preservation and publication verifier](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/compile_verify.mjs) and retain its actual output. Set requireProvenance:true and sourceRevisions to independently resolved repository-to-commit mappings. Preserve the returned provenance manifest (JSON.stringify(provenance)) and digest in an authorized durable compilation record before retiring files; record the storage location. Avoid self-referential candidate digests: do not insert the generated manifest into any file in its own hashed candidate snapshot. Prepare the exact manifest as part of the guarded commit message where practical, or use a separately authorized durable ledger outside that snapshot. In a commit-message route the manifest becomes durable atomically with the commit; verify its exact bytes from the independently retrieved commit message. Do not alter the frozen branch separately to store the record. Withhold deletion if no durable route is available. During publication verification supply provenanceStorage with the independently retrieved exact text and durable reference; do not merely echo the calculated manifest. Assess candidate-specific semantic preservation, responsibility fulfilment, historical evidence and operational regressions independently of automatic exact-span matches. A computational pass does not prove semantic equivalence, authorize a mutation, or certify unscanned dependencies. Apply the scope, evidence, authority and continuation principles of [Semantic Worker Contract](https://github.com/thytabakman-jpg/Take-5/blob/main/architecture/Semantic%20Worker%20Contract.md) at the host/operator boundary; its registered-tool ABI is not required for Compile. Recheck all changed inputs before relying on a receipt.

#### Step 11: Guarded publication and confirmation

Recheck frozen Git revisions and source identities. Immediately use a guarded direct commit to the intended branch (main by default) per independently cleared change set in each affected repository. Do not create an isolated branch or pull request unless explicitly requested by the user. If branch rules prohibit direct publication, record the precise restriction and continue independent permitted work; coordinate coupled groups and revalidate affected receipts against intervening revisions; never overwrite intervening changes. Cross-repository publication is not atomic: coordinate ordering, avoid transient broken live paths, record partial publication and recover explicitly. Only delete approved files once replacement content and dependencies are ready. In execution mode implement validated GO consolidations, including physical deletion; do not stop at a recommendation or substitute a redirect stub. If authorization, verified preservation or dependency closure is incomplete, withhold affected writes. Record commit and blob identities or the legitimate reason for no write.

##### Post-publication verification

Re-fetch each committed snapshot from the intended branch and compare exact content. Re-run verifier with `publication:{revision,baseDigest,files}` for a single verified snapshot; record per-repository commit identities for multi-repository runs. Verify retired paths are absent, surviving destinations and intended relationships are current, concurrent work is preserved, and applicable functional checks remain valid. Re-run affected dependency or preservation checks when the published state differs from the candidate. A commit alone is not completion.

#### Continuation and closure

Maintain one compact execution ledger, reusing the operator outputs rather than duplicating their contents.

| Record | Minimum required evidence |
| --- | --- |
| Run | Scope, mode, target revisions, authorization, current stage |
| Stage | Group ID, stage ID, inputs, prerequisite evidence, provisional/complete status, output or affected blocker |
| Operator | Exact version, execution route, input/output identity, fixture evidence, actual result |
| Candidate | Retired/survivor paths, GO/NO-GO/TWEAK, source and dependency mappings, preservation evidence |
| Publication | Commits, verified state, actual deletions, residuals |
| Continuation | Last verified checkpoint, outstanding obligations, next operation, storage location if available |

Persist a recoverable checkpoint in authorized storage when needed, without creating unnecessary repository reports or inventing durable state. After a blocker, record the exact unmet requirement, recovery attempts and affected work; continue independent authorized stages or groups. Do not repeatedly ask for authorization already granted. Resume only for the same authorized scope and current revisions; invalidate stale evidence and reconcile intervening changes. Continue until applicable obligations close, all independently executable work is exhausted after recovery attempts, or an actual run-wide limit prevents further progress. Report incomplete execution explicitly, including affected retirements withheld and precise remaining work.

For an execution producing GO consolidations, completion requires actual authorized retirements, preserved information and provenance (with any specifically authorized exceptions identified), coherent ownership, repaired dependencies within admitted scope, independently verified functional consequences, and verified publication. A fully assessed execution with no justified consolidation may instead close as VERIFIED_NO_CHANGE: complete authorized discovery coverage, evidence-supported rejection or exclusion of every candidate, no affected OPEN obligations, and verification that no target mutation was made. This is a completed evaluation with zero retirements, not a completed physical consolidation. Record that disposition in the existing ledger; do not fabricate a commit, deletion or publication receipt. A blocked or partially assessed run cannot use this disposition. The three operators never independently authorize destructive edits. Their finite outputs are evidence, not a substitute for semantic or operational review. No tool count, similarity score or partial result constitutes completion.

Measure actual elapsed time, GitHub requests and bytes, repeated reads, operator comparison and index counters, host interventions, and preservation/dependency outcomes when available. Compare against a genuinely comparable prior compilation, not a fabricated baseline; PD is a simplicity reference. Report the actual before/after file counts, surviving and retired paths, semantic and dependency residuals, verified operator dispositions, tests and commit links; distinguish discovery-only, recommendations-only, verified execution, partial and blocked outcomes. For no-write modes report only the authorized deliverable, never completed physical compilation.

Do not substitute a plan for execution.

#### Prompt-design rationale (non-normative)

- Khot et al. (2023), [Decomposed Prompting: A Modular Approach for Solving Complex Tasks](https://openreview.net/forum?id=_nGgzQjzaRy), ICLR: delegate specialised subtasks rather than duplicate implementation details.
- Zhou et al. (2023), [Least-to-Most Prompting Enables Complex Reasoning in Large Language Models](https://mlanthology.org/iclr/2023/zhou2023iclr-leasttomost/), ICLR: order manageable dependent subtasks.
- Liu et al. (2024), [Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9/), TACL: long-context retrieval can depend on position; foreground essential instructions and retrieve detail at use.
- Shen et al. (2024), [TaskBench: Benchmarking Large Language Models for Task Automation](https://proceedings.nips.cc/paper_files/paper/2024/hash/085185ea97db31ae6dcac7497616fd3e-Abstract-Datasets_and_Benchmarks_Track.html), NeurIPS: distinguish task decomposition, tool selection and parameter prediction.

These studies motivate the design; they do not establish the relative performance of the old and new Compile prompts. Compare on equivalent actual tasks before asserting a performance gain.

**Execute, verify and publish.**
