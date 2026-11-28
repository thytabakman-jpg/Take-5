"""Synchronous before-return semantic gate for configured MT.

A black box does not have to be fully solved. The gate performs one finite
configured resolution pass, admits any material progress, re-runs MT when that
progress can change MT's result, and preserves unresolved residue as OPEN for
future encounters.
"""
from __future__ import annotations
from copy import deepcopy
from dataclasses import dataclass
from typing import Any, Callable, Iterable

from semantic_resolution_pipeline import plan_black_box_resolution, unexplained_residuals

# I. Stage and result contracts.
# Compatibility candidate (retained pending external consumer verification):
# TERMINAL_NON_SUCCESS has no local consumer.
TERMINAL_NON_SUCCESS={"OPEN","BLOCKED","CONFLICT"}
# Native result carriers use these basis-relative success dispositions.
SEMANTIC_STAGE_SUCCESS={"CLOSED","CLOSED_RELATIVE","RELATIVE_CLOSE","ACCEPT"}

@dataclass(frozen=True)
class StageReceipt:
    object_id:str
    tool_id:str
    status:str
    material:bool

@dataclass(frozen=True)
class SemanticGateResult:
    state:Any
    receipts:tuple[StageReceipt,...]
    open_objects:tuple[str,...]
    material:bool
    stop_reason:str
    unresolved_residuals:tuple[tuple[str,str],...]=()

@dataclass(frozen=True)
class MTReturnResult:
    state:Any
    mt_result:Any
    semantic_receipts:tuple[StageReceipt,...]
    open_objects:tuple[str,...]
    rounds:int
    status:str
    unresolved_residuals:tuple[tuple[str,str],...]=()

# II. One semantic resolution pass.
def run_semantic_pass(
    state:Any,
    black_box_ids:Iterable[str],
    *,
    execute_stage:Callable[[str,str,Any],tuple[Any,str,bool]],
    detect_residuals:Callable[[Any,str],Iterable[str]]|None=None,
)->SemanticGateResult:
    current=state
    receipts=[]
    open_objects=[]
    any_material=False
    unresolved_residuals=[]

    for object_id in tuple(dict.fromkeys(str(x) for x in black_box_ids)):
        plan=plan_black_box_resolution(object_id)
        object_open=False
        stages=list(plan.stages)
        index=0
        while index<len(stages):
            stage=stages[index]
            index+=1
            # A failed stage must not mutate the admitted predecessor in place.
            next_state,status,material=execute_stage(stage.tool_id,object_id,deepcopy(current))
            status=str(status)
            if material is not True and material is not False:
                receipts.append(StageReceipt(object_id,stage.tool_id,"INVALID_MATERIAL_EVIDENCE",False))
                object_open=True
                if stage.conditional_on is not None:
                    unresolved_residuals.extend((object_id,s.conditional_on) for s in stages[index-1:] if s.conditional_on is not None)
                break
            # Failed or unrecognized stages cannot admit a successor. OPEN
            # may still carry evidenced partial progress for an MT recheck.
            admitted_material=material and (status in SEMANTIC_STAGE_SUCCESS or status=="OPEN")
            receipts.append(StageReceipt(object_id,stage.tool_id,status,admitted_material))
            if admitted_material:
                current=next_state
                any_material=True
            if status not in SEMANTIC_STAGE_SUCCESS:
                object_open=True
                if stage.conditional_on is not None:
                    unresolved_residuals.extend((object_id,s.conditional_on) for s in stages[index-1:] if s.conditional_on is not None)
                break
            if index==len(plan.stages) and detect_residuals is not None:
                residuals=detect_residuals(deepcopy(current),object_id)
                if isinstance(residuals,(str,bytes)):
                    raise ValueError("MT_RESIDUAL_SEQUENCE_REQUIRED")
                residuals=tuple(residuals)
                if any(not isinstance(r,str) or not r.strip() for r in residuals):
                    raise ValueError("MT_RESIDUAL_ID_REQUIRED")
                extended=plan_black_box_resolution(object_id,residuals)
                unknown=unexplained_residuals(extended)
                if unknown:
                    object_open=True
                    unresolved_residuals.extend((object_id,r) for r in unknown)
                stages.extend(s for s in extended.stages if s.conditional_on is not None)
        if object_open:
            open_objects.append(object_id)

    return SemanticGateResult(
        current,
        tuple(receipts),
        tuple(dict.fromkeys(open_objects)),
        any_material,
        "MATERIAL_PROGRESS" if any_material else ("OPEN_PRESERVED" if open_objects else "NO_MATERIAL_DELTA"),
        tuple(dict.fromkeys(unresolved_residuals)),
    )

# III. MT re-entry and return boundary.
# Compatibility candidate: result_equivalent is retained in the public signature
# pending caller verification; it is not an admission or closure witness.
def run_mt_with_before_return_gate(
    initial_state:Any,
    *,
    run_mt:Callable[[Any],tuple[Any,Any]],
    detect_black_boxes:Callable[[Any,Any],Iterable[str]],
    execute_stage:Callable[[str,str,Any],tuple[Any,str,bool]],
    result_equivalent:Callable[[Any,Any],bool]=lambda a,b:a==b,
    max_rounds:int=4,
    detect_residuals:Callable[[Any,Any,str],Iterable[str]]|None=None,
)->MTReturnResult:
    """Run MT, enrich black boxes synchronously, and re-run MT on material deltas.

    This does not require semantic closure. OPEN residue is returned and may be
    revisited on a later MT encounter. The result_equivalent argument is kept
    for caller compatibility; prior-result equivalence cannot certify a newly
    changed semantic state.
    """
    if max_rounds < 1:
        raise ValueError("max_rounds must be >= 1")

    state=initial_state
    all_receipts=[]
    last_result=None
    open_objects=()

    for round_index in range(1,max_rounds+1):
        mt_state,mt_result=run_mt(state)
        boxes=tuple(dict.fromkeys(str(x) for x in detect_black_boxes(mt_state,mt_result)))
        if not boxes:
            return MTReturnResult(mt_state,mt_result,tuple(all_receipts),(),round_index,"CLOSED_RELATIVE")

        residual_probe=None if detect_residuals is None else lambda st,obj:detect_residuals(st,mt_result,obj)
        semantic=run_semantic_pass(mt_state,boxes,execute_stage=execute_stage,detect_residuals=residual_probe)
        all_receipts.extend(semantic.receipts)
        open_objects=semantic.open_objects

        if not semantic.material:
            return MTReturnResult(
                semantic.state,mt_result,tuple(all_receipts),open_objects,round_index,
                "OPEN" if open_objects else "CLOSED_RELATIVE", semantic.unresolved_residuals
            )

        state=semantic.state
        last_result=mt_result

    # The latest admitted material change has not received a new MT observation.
    # Retain the affected objects even if their last finite stage returned success.
    return MTReturnResult(state,last_result,tuple(all_receipts),tuple(dict.fromkeys((*open_objects,*boxes))),max_rounds,"OPEN",semantic.unresolved_residuals)
