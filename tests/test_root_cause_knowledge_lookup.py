"""Regression controls for read-only historical RootCause consultation."""
from pathlib import Path

from root_cause_knowledge_lookup import SUBJECTS, BASE, LEGACY_BASE, consult_root_cause_knowledge
from root_cause_managed import run_root_cause_child


def _fixture(tmp_path: Path) -> Path:
    base = tmp_path / BASE
    base.mkdir(parents=True)
    for name in SUBJECTS:
        (base / name).write_text(
            "# " + name + "\n## Bounded historical research\n"
            "No new cause is admitted merely because a document was found.\n",
            encoding="utf-8",
        )
    (base / "WORK_FRONTIER_AND_CLOSURE.md").write_text(
        "# Work frontiers and closure\n"
        "## Premature parent campaign closure\n"
        "A child repair can complete while parent campaign obligations remain OPEN. "
        "A premature parent closure requires a live obligation check. "
        "[D3](evidence/EXECUTION_AND_CLOSURE_SOURCES.md#d3)\n",
        encoding="utf-8",
    )
    (base / "EVIDENCE_STATUS_AND_TESTS.md").write_text(
        "# Evidence and tests\n"
        "## Runner failure contrasted with validator passes\n"
        "A workflow runner allocation failure occurs before steps, but a direct "
        "validator pass tests a different boundary. These remain rival explanations. "
        "[H4](evidence/CI_OBSERVATION_AND_PARENT_RETURN_FINDINGS.md#h4) "
        "[H5](evidence/CI_OBSERVATION_AND_PARENT_RETURN_FINDINGS.md#h5)\n",
        encoding="utf-8",
    )
    (base / "CAUSAL_INFERENCE_AND_ROOTNESS.md").write_text(
        "# Causal inquiry\n## Library evidence and private originals\n"
        "The G11 private Library original is a locator; historical confirmation "
        "cannot be inferred without access. "
        "[G11](evidence/LIBRARY_ROOT_CAUSE_SOURCE_REGISTER.md#g11)\n",
        encoding="utf-8",
    )
    return tmp_path


def test_moved_source_layout_and_legacy_checkout_routing(tmp_path):
    root = _fixture(tmp_path)
    assert BASE == Path("Projects/Tool and System Research/ImprovementCore/research/consolidations/knowledge")
    query = ["premature parent campaign closure"]
    current = consult_root_cause_knowledge(observed_failure=query, research_root=root)
    assert current["status"] == "CANDIDATES"
    assert current["candidates"][0]["source_path"] == str(BASE / "WORK_FRONTIER_AND_CLOSURE.md")
    legacy = root / LEGACY_BASE
    legacy.parent.mkdir(parents=True)
    (root / BASE).rename(legacy)
    old = consult_root_cause_knowledge(observed_failure=query, research_root=root)
    assert old["status"] == "CANDIDATES"
    assert old["candidates"][0]["source_path"] == str(LEGACY_BASE / "WORK_FRONTIER_AND_CLOSURE.md")
    assert old["candidates"][0]["source_refs"][0]["path"].startswith(str(LEGACY_BASE))
    # Incomplete current corpus does not authorize using the legacy copy.
    (root / BASE).mkdir(parents=True)
    blocked = consult_root_cause_knowledge(observed_failure=query, research_root=root)
    assert blocked["status"] == "NO_ACCESS"


def test_real_source_style_match_stays_read_only_and_open(tmp_path):
    root = _fixture(tmp_path)
    result = consult_root_cause_knowledge(
        observed_failure=["premature parent campaign closure"], research_root=root
    )
    assert result["status"] == "CANDIDATES"
    assert result["candidates"][0]["subject"] == "WORK_FRONTIER_AND_CLOSURE.md"
    assert result["admission"] == "NOT_ADMITTED"
    assert result["candidates"][0]["source_refs"][0]["anchor"] == "d3"
    assert result["candidates"][0]["source_sha256"]
    assert result["required_next_step"].startswith("CHECK_ORIGINAL")


def test_false_friend_and_private_boundary(tmp_path):
    root = _fixture(tmp_path)
    runner = consult_root_cause_knowledge(
        observed_failure=["runner allocation failed but direct validator passed"],
        research_root=root,
    )
    assert runner["status"] == "CANDIDATES"
    assert runner["candidates"][0]["subject"] == "EVIDENCE_STATUS_AND_TESTS.md"
    assert runner["admission"] == "NOT_ADMITTED"
    assert {r["anchor"] for r in runner["candidates"][0]["source_refs"]} == {"h4", "h5"}
    private = consult_root_cause_knowledge(
        observed_failure=["private Library original access"], research_root=root
    )
    assert private["status"] == "CANDIDATES"
    matching = next(x for x in private["candidates"]
                    if x["subject"] == "CAUSAL_INFERENCE_AND_ROOTNESS.md")
    assert matching["source_refs"][0]["access"] == "PRIVATE_LIBRARY_ORIGINAL_UNVERIFIED"


def test_unknown_scope_and_no_match(tmp_path):
    root = _fixture(tmp_path)
    assert consult_root_cause_knowledge(
        observed_failure=["recipe pumpkin bread"], research_root=root
    )["status"] == "NO_MATCH"
    assert consult_root_cause_knowledge(
        observed_failure=["parent closure"], research_root=None
    )["status"] == "NO_ACCESS"
    assert consult_root_cause_knowledge(
        observed_failure=[], research_root=root
    )["status"] == "SKIPPED_NO_OBSERVATION"
    (root / BASE / SUBJECTS[0]).unlink()
    assert consult_root_cause_knowledge(
        observed_failure=["parent closure"], research_root=root
    )["status"] == "NO_ACCESS"


def test_native_root_cause_remains_independent_of_historical_candidates(tmp_path):
    root = _fixture(tmp_path)
    args = dict(
        job_id="knowledge-independent",
        child_id="rootcause",
        failure_class=["premature parent campaign closure"],
        candidates=(),
        basis_id="exact-observed-failure",
    )
    prior = run_root_cause_child(**args)
    consulted = run_root_cause_child(**args, research_root=root)
    assert "historical_knowledge" not in prior.result
    assert prior.result["local_status"] == consulted.result["local_status"] == "OPEN"
    assert prior.result["root_candidates"] == consulted.result["root_candidates"] == ()
    assert prior.result["parent_handoff"] == consulted.result["parent_handoff"]
    assert consulted.result["historical_knowledge"]["status"] == "CANDIDATES"


def test_command_interface_is_data_only_and_fails_closed(tmp_path, capsys):
    from root_cause_knowledge_lookup import main
    root = _fixture(tmp_path)
    assert main(["--research-root", str(root), "premature parent campaign closure"]) == 0
    data = capsys.readouterr().out
    assert '"status": "CANDIDATES"' in data
    assert '"admission": "NOT_ADMITTED"' in data
    assert main(["--research-root", str(root / "absent"), "parent closure"]) == 2
    assert '"status": "NO_ACCESS"' in capsys.readouterr().out


def test_verified_outcome_capture_uses_existing_ledgers_and_guardrails():
    from types import SimpleNamespace
    from root_cause_knowledge_lookup import record_verified_root_cause_outcome

    class MaterialLedger:
        def __init__(self):
            self.events = []
        def record(self, **event):
            self.events.append(event)
            return SimpleNamespace(knowledge_id="K-CHECK")

    class NegativeMemory:
        def __init__(self):
            self.events = []
        def record(self, **event):
            self.events.append(event)

    material, negative = MaterialLedger(), NegativeMemory()
    context = dict(
        owner_admitted=True,
        verification_refs=["current-effect-receipt"],
        source_episode="ep1",
        basis_id="frozen-basis",
        route_id="repair-case",
        consultation={"candidates": [{"subject": "WORK_FRONTIER_AND_CLOSURE.md"}]},
        dependency_footprint=["owner"],
    )
    assert record_verified_root_cause_outcome(
        **{**context, "owner_admitted": False}, outcome="VERIFIED_GAIN",
        knowledge_ledger=material,
    )["written"] is False
    assert record_verified_root_cause_outcome(
        **{**context, "verification_refs": []}, outcome="VERIFIED_GAIN",
        knowledge_ledger=material,
    )["written"] is False
    assert not material.events
    gain = record_verified_root_cause_outcome(
        **context, outcome="VERIFIED_GAIN", knowledge_ledger=material,
    )
    assert gain["knowledge_id"] == "K-CHECK"
    assert material.events[0]["disposition"] == "CAPTURED"
    assert material.events[0]["metadata"]["consulted_subjects"] == (
        "WORK_FRONTIER_AND_CLOSURE.md",
    )
    loss = record_verified_root_cause_outcome(
        **context, outcome="FAILED", negative_learning_memory=negative,
    )
    assert loss["status"] == "NEGATIVE_ROUTE_RECORDED"
    assert negative.events[0]["disposition"] == "FAILED"
    assert record_verified_root_cause_outcome(
        **context, outcome="OPEN", negative_learning_memory=negative,
    )["written"] is False
    assert len(material.events) == len(negative.events) == 1


def test_private_source_not_hidden_after_many_public_references(tmp_path):
    root = _fixture(tmp_path)
    path = root / BASE / "CAUSAL_INFERENCE_AND_ROOTNESS.md"
    original = path.read_text(encoding="utf-8")
    noisy = " ".join(
        f"[F{i}](evidence/ARTIFACT_AND_AUTHORING_SOURCES.md#f{i})"
        for i in range(1, 16)
    )
    path.write_text(original.replace("[G11](", noisy + " [G11]("), encoding="utf-8")
    result = consult_root_cause_knowledge(
        observed_failure=["private Library original access"], research_root=root
    )
    case = next(x for x in result["candidates"]
                if x["subject"] == "CAUSAL_INFERENCE_AND_ROOTNESS.md")
    assert case["reference_scope"] == "ALL_SUBJECT_REFERENCES_NOT_CASE_ADMITTED"
    assert any(r["anchor"] == "g11" and
               r["access"] == "PRIVATE_LIBRARY_ORIGINAL_UNVERIFIED"
               for r in case["source_refs"])


def test_one_word_and_its_stem_do_not_create_a_false_historical_match(tmp_path):
    root = _fixture(tmp_path)
    path = root / BASE / "ARTIFACT_AUTHORITY_AND_FIDELITY.md"
    path.write_text(
        "# Unrelated example\n## Unrelated conditions\n"
        "This historical source contains unrelated issues only. "
        "[D3](evidence/EXECUTION_AND_CLOSURE_SOURCES.md#d3)\n",
        encoding="utf-8",
    )
    # Previously "unrelated" and the generated "unrelat" stem counted as
    # two hits, even though the query supplied only one relevant word.
    assert consult_root_cause_knowledge(
        observed_failure=["an unrelated recipe for pumpkin bread"],
        research_root=root,
    )["status"] == "NO_MATCH"
    assert consult_root_cause_knowledge(
        observed_failure=["unrelated"], research_root=root,
    )["status"] == "NO_MATCH"
    # Rejecting one-word collisions must not lose a genuine multi-word case.
    retained = consult_root_cause_knowledge(
        observed_failure=["premature parent campaign closure"], research_root=root,
    )
    assert retained["status"] == "CANDIDATES"
    assert retained["candidates"][0]["subject"] == "WORK_FRONTIER_AND_CLOSURE.md"


def test_duplicate_inflection_families_cannot_fabricate_two_observations(tmp_path):
    root = _fixture(tmp_path)
    assert consult_root_cause_knowledge(
        observed_failure=["closure closures"], research_root=root,
    )["status"] == "NO_MATCH"
    assert consult_root_cause_knowledge(
        observed_failure=["closures closure closure"], research_root=root,
    )["status"] == "NO_MATCH"
    assert consult_root_cause_knowledge(
        observed_failure=["premature parent campaign closure"], research_root=root,
    )["status"] == "CANDIDATES"


def test_supplementary_source_register_is_retrievable_without_promoting_history(tmp_path):
    root = _fixture(tmp_path)
    subject = root / BASE / "CONTINUATION_AND_LIVENESS.md"
    subject.write_text(
        "# Continuation and liveness\n"
        "## Causal event transport needs correspondence and independent swaps\n"
        "The experiment with causal event transport found protected continuation "
        "refinement and independence tests remain OPEN. "
        "[S04](evidence/ADDITIONAL_ROOT_CAUSE_SOURCE_REGISTER.md#s04)\n",
        encoding="utf-8",
    )
    result = consult_root_cause_knowledge(
        observed_failure=["causal event transport independence"], research_root=root
    )
    assert result["status"] == "CANDIDATES"
    record = next(x for x in result["candidates"]
                  if x["subject"] == "CONTINUATION_AND_LIVENESS.md")
    assert record["source_refs"] == [{
        "path": str(BASE / "evidence/ADDITIONAL_ROOT_CAUSE_SOURCE_REGISTER.md"),
        "anchor": "s04",
        "access": "SUPPLEMENTARY_REGISTER_PIN_NOT_REVALIDATED",
    }]
    assert result["admission"] == "NOT_ADMITTED"


def test_repair_regression_consultation_to_explicit_owner_admitted_learning(tmp_path):
    # A representative S20 recurrence; this does not fabricate live host
    # authorization or replace checking the current original and rivals.
    from types import SimpleNamespace
    from root_cause_knowledge_lookup import record_verified_root_cause_outcome
    root = _fixture(tmp_path)
    subject = root / BASE / "EXECUTION_AND_TRANSITION_INTEGRITY.md"
    subject.write_text(
        "# Execution and transition integrity\n"
        "## Repair campaign regression after protocol changes\n"
        "A repair campaign stopped during blocked-file continuation after repair "
        "protocol changes. Old working source repairs must remain reachable; "
        "a result requires native validator evidence and a durable work cursor. "
        "[S20](evidence/ADDITIONAL_ROOT_CAUSE_SOURCE_REGISTER.md#s20)\n",
        encoding="utf-8",
    )
    consultation = consult_root_cause_knowledge(
        observed_failure=["repair campaign regression blocked-file continuation"],
        research_root=root,
    )
    assert consultation["status"] == "CANDIDATES"
    assert consultation["admission"] == "NOT_ADMITTED"
    case = next(row for row in consultation["candidates"]
                if row["subject"] == "EXECUTION_AND_TRANSITION_INTEGRITY.md")
    assert any(x["anchor"] == "s20" for x in case["source_refs"])

    class Ledger:
        def __init__(self):
            self.events = []
        def record(self, **event):
            self.events.append(event)
            return SimpleNamespace(knowledge_id="fixture-gain")

    class Negative:
        def __init__(self):
            self.events = []
        def record(self, **event):
            self.events.append(event)

    good, negative = Ledger(), Negative()
    context = dict(
        source_episode="synthetic-repair-episode",
        basis_id="frozen-repair-failure",
        route_id="repair-level3-blocked-continuation",
        consultation=consultation,
        verification_refs=["synthetic:verified-readback-and-validator"],
        dependency_footprint=["repair-controller"],
    )
    denied = record_verified_root_cause_outcome(
        **context, owner_admitted=False,
        outcome="VERIFIED_GAIN", knowledge_ledger=good,
    )
    assert denied["written"] is False and not good.events
    failed_evidence = record_verified_root_cause_outcome(
        **{**context, "verification_refs": []},
        owner_admitted=True, outcome="VERIFIED_GAIN", knowledge_ledger=good,
    )
    assert failed_evidence["written"] is False and not good.events
    recorded = record_verified_root_cause_outcome(
        **context, owner_admitted=True,
        outcome="VERIFIED_GAIN", knowledge_ledger=good,
    )
    assert recorded["status"] == "CAPTURED"
    assert good.events[0]["metadata"]["consulted_subjects"]
    assert "EXECUTION_AND_TRANSITION_INTEGRITY.md" in (
        good.events[0]["metadata"]["consulted_subjects"]
    )
    bad = record_verified_root_cause_outcome(
        **context, owner_admitted=True, outcome="FAILED",
        negative_learning_memory=negative,
    )
    assert bad["status"] == "NEGATIVE_ROUTE_RECORDED"
    assert negative.events[0]["disposition"] == "FAILED"
    assert len(good.events) == len(negative.events) == 1
