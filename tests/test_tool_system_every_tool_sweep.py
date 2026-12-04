import re
import sys
from pathlib import Path
sys.path.insert(0,"runtime")

from project_manager import CORE_COORDINATES
from tool_run_registry import MATERIAL_TOOLS
from tool_system_every_tool_sweep import (
    actual_project_manager_input,
    capability_inputs,
    development_audits,
    learning_inputs,
    project_summary,
    run,
)


def test_sweep_inputs_cover_all_atomic_capabilities_and_learning_tools():
    summary=project_summary()
    caps=capability_inputs(summary)
    assert set(caps)=={f"C{i:02d}" for i in range(1,50)}
    learning=learning_inputs(summary)
    assert len(learning)==11


def test_actual_project_manager_input_covers_all_native_project_coordinates_after_repair():
    project=actual_project_manager_input()
    assert set(project["coordinates"])==set(CORE_COORDINATES)
    assert set(project["authority_registry"])==set(CORE_COORDINATES)


def test_every_tool_sweep_emits_exactly_one_disposition_per_registered_tool():
    receipt=run()
    rows=receipt["tool_conductor"]["results"]
    assert len(rows)==len(MATERIAL_TOOLS)
    assert tuple(row["tool_id"] for row in rows)==tuple(MATERIAL_TOOLS)
    assert receipt["registered_tool_count"]==len(MATERIAL_TOOLS)
    assert receipt["campaign_status"]=="CLOSED_RELATIVE"
    assert receipt["tool_conductor"]["open_tools"]==()
    assert receipt["tool_conductor"]["status_counts"]=={
        "EXECUTED":len(MATERIAL_TOOLS)-1,
        "EXECUTED_SELF_WITNESS":1,
    }


def test_development_audits_are_live():
    dev=development_audits()
    assert dev["current_portfolio_identity"]["status"]=="CLOSED_RELATIVE"
    assert dev["full_invocation_portfolio"]["status"]=="CLOSED_RELATIVE"
    assert dev["protected_transition_portfolio"]["status"] in {"PASS","CLOSED_RELATIVE"}
    assert dev["tool_project_package_audit"]["registry_parity"] is True


def test_human_tool_index_is_exactly_in_registry_parity():
    root=Path(__file__).resolve().parents[1]
    text=(root/"projects"/"tool-system"/"TOOL_INDEX.md").read_text(encoding="utf-8")
    listed=tuple(re.findall(r"^- \[([^\]]+)\]\(current-tools/",text,flags=re.MULTILINE))
    assert len(listed)==len(MATERIAL_TOOLS)
    assert set(listed)==set(MATERIAL_TOOLS)
    assert f"Current configured tools: {len(MATERIAL_TOOLS)}" in text


def test_every_tool_sweep_keeps_open_conductor_open_despite_green_other_audits(monkeypatch):
    import tool_system_every_tool_sweep as owner
    original=owner.run_tool_conductor
    def sabotage(*args,**kwargs):
        result=dict(original(*args,**kwargs))
        result["status"]="OPEN"
        result["open_tools"]=("MT",)
        return result
    monkeypatch.setattr(owner,"run_tool_conductor",sabotage)
    receipt=owner.run()
    assert receipt["campaign_status"]=="OPEN"
    assert "tool_conductor:INCOMPLETE_OR_IDENTITY_DRIFT" in receipt["structural_failures"]


def test_every_tool_sweep_requires_live_manifest_and_reality_checks(monkeypatch):
    import tool_system_every_tool_sweep as owner
    prior=owner.development_audits
    def fake():
        current=prior()
        current["tool_manifest_audit"]["status"]="OPEN"
        current["tool_reality_audit"]["status"]="OPEN"
        return current
    monkeypatch.setattr(owner,"development_audits",fake)
    receipt=owner.run()
    assert receipt["campaign_status"]=="OPEN"
    assert "tool_manifest_audit:OPEN" in receipt["structural_failures"]
    assert "tool_reality_audit:OPEN" in receipt["structural_failures"]


def test_every_tool_sweep_cli_exit_code_reflects_campaign_closure(monkeypatch,capsys):
    import pytest
    import tool_system_every_tool_sweep as owner
    monkeypatch.setattr(sys,"argv",["tool_system_every_tool_sweep.py"])
    fixture={
        "campaign_id":"adversarial-cli",
        "registered_tool_count":1,
        "tool_conductor":{"status_counts":{"OPEN":1},"open_tools":("MT",)},
        "project_manager_actual_project_assessment":{"status":"OPEN","result":{}},
        "structural_failures":["tool_conductor:INCOMPLETE"],
        "development_audits":{},
    }
    for status,exit_code in (("OPEN",1),("CLOSED_RELATIVE",0)):
        monkeypatch.setattr(owner,"run",lambda status=status:{**fixture,"campaign_status":status})
        with pytest.raises(SystemExit) as stopped:
            owner.main()
        assert stopped.value.code==exit_code
    out=capsys.readouterr().out
    assert "EVERY_TOOL_SWEEP=" in out


def test_goal_development_adapter_requires_actual_configured_mt_preflight(monkeypatch):
    import tool_system_every_tool_sweep as owner
    packet={"project_summary": {"package_audit": {"status":"CLOSED_RELATIVE"}}}
    executed=owner._goal_adapter(packet)
    assert executed["status"]=="EXECUTED"
    assert executed["result"]["status"]=="CLOSED_RELATIVE"
    assert "MT_PREFLIGHT:CLOSED_RELATIVE" in executed["result"]["evidence"]
    assert "development:MT_CONFIGURED_HF2" in executed["result"]["evidence"]

    monkeypatch.setattr(owner,"_mt_adapter",lambda packet:{
        "status":"OPEN","execution_truth":"OPEN",
        "result":{"status":"OPEN"},"material_delta":False,
    })
    blocked=owner._goal_adapter(packet)
    assert blocked["status"]=="OPEN"
    assert blocked["result"]["blocker"]=="MT_PREREQUISITE_REQUIRED"


def test_architecture_development_coverage_uses_current_registry():
    import tool_system_every_tool_sweep as owner
    result=owner._architecture_adapter({})
    assert result["result"]["result"]["Coverage"].startswith(f"{len(MATERIAL_TOOLS)} current tools")
