import sys
sys.path.insert(0, "runtime")

from github_capability_reference import CATALOG, recommend_github_capabilities
from improvement_core_external_acquisition import acquire_external, merge_external_outputs


def test_catalog_unique_and_advisory():
    assert len({row[0] for row in CATALOG}) == len(CATALOG)
    assert all(row[3].startswith("https://docs.github.com/") for row in CATALOG)
    all_tags = [tag for row in CATALOG for tag in row[1]]
    candidates = recommend_github_capabilities({"github_capability_tags": all_tags})
    assert len(candidates) == len(CATALOG)
    assert all(c["status"] == "CANDIDATE" and not c["execution_authorized"] for c in candidates)


def test_queue_observation_and_parallel_work():
    rows = recommend_github_capabilities({"github_capability_tags": ["job_queued", "parallel_work"]})
    ids = {row["id"] for row in rows}
    assert {"runner_diagnostics", "runner_labels", "matrix_jobs", "concurrency", "actions_api_cli", "workflow_limits_billing"} <= ids
    assert "copilot_automations" not in ids


def test_ai_cost_and_platform_constraints():
    rows = recommend_github_capabilities({"github_capability_tags": ["ai_diagnosis"]})
    by_id = {row["id"]: row for row in rows}
    assert by_id["copilot_cli_local"]["action_class"] == "AI_COST_CHECK"
    assert "Windows compatibility not established" in by_id["agentic_workflows"]["boundary"]


def test_projection_is_advisory_and_preserves_unrelated_state():
    state = {"github_capability_tags": ["workflow_failure"], "preserve": 1}
    receipt = acquire_external(state, {})
    merged = merge_external_outputs(state, receipt)
    assert merged["github_capability_recommendations"]
    assert merged["preserve"] == 1 and "github_capability_recommendations" not in state
    assert receipt.used == ()
    assert "github_capability_recommendations" not in merge_external_outputs({}, acquire_external({}, {}))
    stale = {"github_capability_recommendations": ["old"]}
    assert merge_external_outputs(stale, acquire_external(stale, {}))["github_capability_recommendations"] == ()
    assert recommend_github_capabilities({"github_capability_tags": "workflow_failure"}) == ()
