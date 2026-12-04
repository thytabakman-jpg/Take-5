from mt_semantic_return_gate import run_semantic_pass,run_mt_with_before_return_gate

def test_semantic_pass_stops_object_on_open_and_preserves_progress():
    calls=[]
    def exec_stage(tool,obj,state):
        calls.append(tool)
        if tool=="PD":
            return {**state,"pd":True},"CLOSED_RELATIVE",True
        return state,"OPEN",False
    r=run_semantic_pass({},["TERM:X"],execute_stage=exec_stage)
    assert calls==["PD","PDAudit"]
    assert r.state["pd"] is True
    assert r.open_objects==("TERM:X",)
    assert r.material is True

def test_mt_reruns_after_material_black_box_progress():
    mt_calls=[]
    def run_mt(state):
        mt_calls.append(dict(state))
        return dict(state),state.get("answer",0)
    def detect(state,result):
        return ("TERM:X",) if not state.get("resolved") else ()
    def exec_stage(tool,obj,state):
        if tool=="PD":
            return {**state,"resolved":True,"answer":1},"CLOSED_RELATIVE",True
        return state,"CLOSED_RELATIVE",False
    r=run_mt_with_before_return_gate(
        {"answer":0},
        run_mt=run_mt,
        detect_black_boxes=detect,
        execute_stage=exec_stage,
    )
    assert len(mt_calls)==2
    assert r.mt_result==1
    assert r.status=="CLOSED_RELATIVE"

def test_unresolved_black_box_can_return_open_without_full_solution():
    def run_mt(state):
        return state,"same"
    def detect(state,result):
        return ("TERM:HARD",)
    def exec_stage(tool,obj,state):
        return state,"OPEN",False
    r=run_mt_with_before_return_gate(
        {},
        run_mt=run_mt,
        detect_black_boxes=detect,
        execute_stage=exec_stage,
    )
    assert r.status=="OPEN"
    assert r.open_objects==("TERM:HARD",)
    assert r.rounds==1

def test_finite_round_budget_prevents_unbounded_resolution():
    n={"v":0}
    def run_mt(state):
        return state,n["v"]
    def detect(state,result):
        return ("TERM:X",)
    def exec_stage(tool,obj,state):
        n["v"]+=1
        return {**state,"v":n["v"]},"CLOSED_RELATIVE",True
    r=run_mt_with_before_return_gate(
        {},
        run_mt=run_mt,
        detect_black_boxes=detect,
        execute_stage=exec_stage,
        max_rounds=2,
        result_equivalent=lambda a,b:False,
    )
    assert r.rounds==2
    assert r.status=="OPEN"


def test_material_change_requires_mt_recheck_even_when_prior_answers_agree():
    calls=[]
    def run_mt(state):
        calls.append(state["phase"])
        return state,int(state["phase"]>=2)
    def detect(state,result):
        return ("TERM:X",) if state["phase"]<2 else ()
    def execute(tool,obj,state):
        if tool=="PD":
            return {"phase":state["phase"]+1},"CLOSED_RELATIVE",True
        return state,"CLOSED_RELATIVE",False
    out=run_mt_with_before_return_gate(
        {"phase":0},run_mt=run_mt,detect_black_boxes=detect,execute_stage=execute,
    )
    assert calls==[0,1,2]
    assert out.mt_result==1 and out.status=="CLOSED_RELATIVE"


def test_conflicting_semantic_stage_preserves_open_object():
    calls=[]
    def execute(tool,obj,state):
        calls.append(tool)
        return state,"CONFLICT",False
    out=run_semantic_pass({},["TERM:X"],execute_stage=execute)
    assert calls==["PD"]
    assert out.open_objects==("TERM:X",)
    assert out.receipts[0].status=="CONFLICT"


def test_mt_rejects_nonpositive_round_budget():
    import pytest
    with pytest.raises(ValueError,match="max_rounds"):
        run_mt_with_before_return_gate(
            {},run_mt=lambda state:(state,None),
            detect_black_boxes=lambda *args:(),
            execute_stage=lambda *args:None,max_rounds=0,
        )


def test_failed_and_unrecognized_semantic_stages_cannot_close():
    for status in ("FAILED","FAIL","UNKNOWN","UNRECOGNIZED"):
        calls=[]
        def execute(tool,obj,state):
            calls.append(tool)
            return state,status,False
        out=run_mt_with_before_return_gate(
            {},run_mt=lambda state:(state,"same"),
            detect_black_boxes=lambda *args:("TERM:X",),execute_stage=execute,
        )
        assert out.status=="OPEN"
        assert out.open_objects==("TERM:X",)
        assert out.semantic_receipts[0].status==status
        assert calls==["PD"]


def test_mt_nonboolean_material_evidence_cannot_authorize_progress_or_closure():
    for flag in (None,"false","OPEN",1,0):
        result=run_semantic_pass({"a":0},["TERM:X"],
            execute_stage=lambda *_:({"a":1},"CLOSED_RELATIVE",flag))
        assert result.state=={"a":0} and not result.material
        assert result.open_objects==("TERM:X",)
        assert result.receipts[0].status=="INVALID_MATERIAL_EVIDENCE"


def test_failed_stage_cannot_admit_successor_or_mutate_predecessor():
    for status in ("CONFLICT","BLOCKED","UNKNOWN","FAILED"):
        for material in (True,False,None):
            for in_place in (True,False):
                initial={"nested":{"resolved":False}}
                def execute(tool,obj,state):
                    if in_place:
                        state["nested"]["resolved"]=True
                        return state,status,material
                    return {"nested":{"resolved":True}},status,material
                out=run_mt_with_before_return_gate(initial,
                    run_mt=lambda state:(state,state["nested"]["resolved"]),
                    detect_black_boxes=lambda state,result:() if result else ("TERM:X",),
                    execute_stage=execute)
                assert out.status=="OPEN" and out.open_objects==("TERM:X",)
                assert out.rounds==1
                assert out.state==initial=={"nested":{"resolved":False}}
                assert out.semantic_receipts[0].material is False


def test_open_or_successful_stage_can_admit_real_partial_progress():
    for status in ("OPEN","CLOSED_RELATIVE"):
        for in_place in (True,False):
            initial={"nested":{"resolved":False}}
            def execute(tool,obj,state):
                if in_place:
                    state["nested"]["resolved"]=True
                    return state,status,True
                return {"nested":{"resolved":True}},status,True
            out=run_mt_with_before_return_gate(initial,
                run_mt=lambda state:(state,state["nested"]["resolved"]),
                detect_black_boxes=lambda state,result:() if result else ("TERM:X",),
                execute_stage=execute)
            assert out.status=="CLOSED_RELATIVE" and out.rounds==2
            assert out.mt_result is True
            assert initial=={"nested":{"resolved":False}}


from semantic_resolution_pipeline import MANDATORY_STAGES


def test_typed_residual_dispatch_and_unknown_open():
    calls=[]
    def execute(tool,obj,state):
        calls.append(tool)
        return state,'RELATIVE_CLOSE',False
    out=run_semantic_pass({},['x'],execute_stage=execute,
        detect_residuals=lambda state,obj:['STRUCTURE_OPEN','REALITY_OPEN','NOVELTY_OPEN'])
    assert calls==[x[0] for x in MANDATORY_STAGES]+['Architecture','C15']
    assert out.open_objects==('x',)
    assert out.unresolved_residuals==(('x','REALITY_OPEN'),)


def test_failed_conditional_preserves_later_residuals():
    calls=[]
    def execute(tool,obj,state):
        calls.append(tool)
        return state,'OPEN' if tool=='Architecture' else 'RELATIVE_CLOSE',False
    out=run_semantic_pass({},['x'],execute_stage=execute,
        detect_residuals=lambda state,obj:['STRUCTURE_OPEN','NOVELTY_OPEN'])
    assert calls==[x[0] for x in MANDATORY_STAGES]+['Architecture']
    assert out.unresolved_residuals==(('x','STRUCTURE_OPEN'),('x','NOVELTY_OPEN'))


def test_detect_residuals_after_mandatory_material_progress():
    def execute(tool,obj,state):
        if tool=='PD':
            return {'derived':True},'RELATIVE_CLOSE',True
        return state,'RELATIVE_CLOSE',False
    out=run_semantic_pass({},['x'],execute_stage=execute,
        detect_residuals=lambda state,obj:['STRUCTURE_OPEN'] if state['derived'] else [])
    assert out.receipts[-1].tool_id=='Architecture' and not out.open_objects


def test_round_exhaustion_preserves_unrechecked_objects():
    out=run_mt_with_before_return_gate({},run_mt=lambda s:(s,0),
        detect_black_boxes=lambda *_:['x'],execute_stage=lambda *args:({'changed':True},'RELATIVE_CLOSE',True),max_rounds=1)
    assert out.status=='OPEN' and out.open_objects==('x',)


def test_mt_passes_typed_residuals_to_native_pipeline():
    out=run_mt_with_before_return_gate({},run_mt=lambda s:(s,'observed'),
        detect_black_boxes=lambda *_:['x'],execute_stage=lambda t,o,s:(s,'RELATIVE_CLOSE',False),
        detect_residuals=lambda s,result,obj:['REALITY_OPEN'] if result=='observed' else [])
    assert out.status=='OPEN' and out.unresolved_residuals==(('x','REALITY_OPEN'),)
