import sys
sys.path.insert(0,"runtime")

from bias_perturbation import run_bias_perturbation
from diagnosis import diagnose
from discriminator import run_discriminator
from gdos import run_gdos
from raise_the_ceiling import raise_the_ceiling


def test_discriminator_preserves_unique_plural_and_open():
    assert run_discriminator((1,2,3),lambda x:x==2)["status"]=="UNIQUE"
    assert run_discriminator((1,2,3),lambda x:x>1)["status"]=="PLURAL"
    assert run_discriminator((1,2,3),lambda x:x>9)["status"]=="OPEN"


def test_diagnosis_is_c17_failure_mechanism_specialization():
    ok=diagnose({"failures":[{"id":"f","mechanism":"stale binding"}]})
    assert ok["status"]=="ACCEPT"
    open_result=diagnose({"failures":[{"id":"f"}]})
    assert open_result["status"]=="OPEN"


def test_raise_the_ceiling_is_c48_strict_gain_specialization():
    out=raise_the_ceiling({
        "candidates":[
            {"id":"x","strict_gain":True,"preserves":True},
            {"id":"y","strict_gain":False,"preserves":True},
        ]
    })
    assert out["status"]=="ACCEPT"
    assert [x["id"] for x in out["strict_gain_or_failure"]]==["x"]


def test_bias_perturbation_never_calls_unlicensed_difference_bias():
    out=run_bias_perturbation(
        {"meaning":"same","cue":"A"},
        (
            {"meaning":"same","cue":"B"},
            {"meaning":"different","cue":"A"},
        ),
        runner=lambda x:x["cue"],
        semantics_equivalent=lambda a,b:a["meaning"]==b["meaning"],
        result_equivalent=lambda a,b:a==b,
    )
    assert out["status"]=="OPEN"
    assert len(out["bias_sensitive"])==1
    assert len(out["unlicensed_or_unresolved"])==1


def test_gdos_freezes_and_isolates_observers_before_reconcile():
    target={"x":[1]}
    def first(x):
        x["x"].append(2)
        return {"first":tuple(x["x"])}
    def second(x):
        return {"second":tuple(x["x"])}
    out=run_gdos(
        target,
        observers=(first,second),
        reconcile_fn=lambda rows:rows,
    )
    assert out["status"]=="EXECUTED"
    assert target=={"x":[1]}
    assert out["observations"][0]["first"]==(1,2)
    assert out["observations"][1]["second"]==(1,)


def test_pd_audit_preserves_one_shot_cases_for_secondary_audit():
    from pd_audit import run_pd_audit
    out=run_pd_audit(
        iter((1,2)),rho=lambda x:x,approx=lambda a,b:a==b,
        representations={"identity":lambda x:(x,)},
        kappa_cases=lambda cases:tuple(cases),
    )
    assert out["status"]=="RELATIVE_CLOSE"
    assert out["result"]["kappa_A"]==(1,2)


def test_diagnosis_distinguishes_missing_empty_and_unresolved_inventory():
    assert diagnose({})["status"]=="OPEN"
    assert diagnose({"failures":[]})["status"]=="ACCEPT"
    for mechanism in ("UNKNOWN"," OPEN ","FAILED","",None,False):
        row={"id":"f","mechanism":mechanism}
        out=diagnose({"failures":[row]})
        assert out["status"]=="OPEN" and out["unresolved"]==[row]
    assert diagnose({"failures":[{"mechanism":"stale binding"}]})["status"]=="ACCEPT"


def test_rtc_requires_boolean_gain_and_preservation():
    assert raise_the_ceiling({})["status"]=="OPEN"
    assert raise_the_ceiling({"candidates":[]})["status"]=="NOOP"
    for gain,preserves in (("OPEN","FALSE"),("TRUE",True),(True,"FALSE"),(1,True),(True,None)):
        out=raise_the_ceiling({"candidates":[{"strict_gain":gain,"preserves":preserves}]})
        assert out["status"]=="OPEN"
    assert raise_the_ceiling({"candidates":[{"strict_gain":False,"preserves":True}]})["status"]=="NOOP"
    out=raise_the_ceiling({"candidates":[{"strict_gain":True,"preserves":True},{"strict_gain":"OPEN","preserves":True}]})
    assert out["status"]=="ACCEPT" and len(out["unresolved"])==1


def test_bias_perturbation_snapshots_reused_runner_buffer():
    shared={}
    def runner(value):
        shared["value"]=value
        return shared
    out=run_bias_perturbation(0,[1,2],runner=runner,
        semantics_equivalent=lambda a,b:True,result_equivalent=lambda a,b:a==b)
    assert out["baseline_result"]=={"value":0}
    assert out["bias_sensitive"]==(1,2)
    assert [r.result for r in out["results"]]==[{"value":1},{"value":2}]


def test_pd_wide_representation_does_not_require_coordinate_powerset():
    from pd import run_pd
    result=run_pd((0,1,2),rho=lambda x:x!=0,approx=lambda a,b:a==b,
        representations={"wide":lambda x:tuple(int(x==1 and i==0 or x==2 and i in (0,1)) for i in range(64))})
    assert result["status"]=="RELATIVE_CLOSE"
    assert result["result"]["minimal_sensitive"]["wide"]==((0,),)


def test_pd_rejects_colliding_representation_identities():
    from pd import run_pd
    out=run_pd((0,1),rho=lambda x:x,approx=lambda a,b:a==b,
        representations={1:lambda x:(x,),"1":lambda x:(0,)})
    assert out["status"]=="OPEN"
    assert out["blocker"]=="PD_REPRESENTATION_ID_COLLISION:1"


def test_gdos_failed_reconciliation_preserves_observations():
    def fail(rows):
        raise ValueError("reconciliation failed")
    out=run_gdos(1,observers=(lambda x:x+1,lambda x:x+2),reconcile_fn=fail)
    assert out["status"]=="BLOCKED"
    assert out["observations"]==(2,3)
    assert out["blocker"]=="GDOS_RECONCILIATION_FAILED"


def test_architecture_unit_identity_is_not_coerced_to_text():
    from architecture_analysis import run_architecture_analysis, REQUIRED_OUTPUTS, UNIT_JOB_PURITY
    result={key:() for key in REQUIRED_OUTPUTS}
    result.update(UnitJobState={1:("job",)}, UnitJobEvidence=("evidence",))
    out=run_architecture_analysis({}, {"ExpectedUnitIds":("1",)},
        analyze_architecture=lambda *_:result, protected_constraints=(UNIT_JOB_PURITY,))
    assert out["status"]=="OPEN"
    assert out["blocker"]=="ARCHITECTURE_UNIT_JOB_IDS_INVALID"


def test_bias_perturbation_requires_explicit_boolean_equivalence():
    for unknown in (None, "OPEN", 1):
        calls=[]
        def runner(value):
            calls.append(value)
            return value
        out=run_bias_perturbation(0,[1],runner=runner,
            semantics_equivalent=lambda *_:unknown,result_equivalent=lambda a,b:a==b)
        assert out["status"]=="OPEN" and not out["bias_sensitive"] and calls==[0]
        out=run_bias_perturbation(0,[1],runner=lambda x:x,
            semantics_equivalent=lambda *_:True,result_equivalent=lambda *_:unknown)
        assert out["status"]=="OPEN" and not out["bias_sensitive"]
        assert out["results"][0].result_changed is None


def test_bias_perturbation_empty_inventory_remains_open():
    out=run_bias_perturbation(0,[],runner=lambda x:x,
        semantics_equivalent=lambda *_:True,result_equivalent=lambda a,b:a==b)
    assert out["status"]=="OPEN"
    assert out["blocker"]=="BIAS_PERTURBATION_INVENTORY_REQUIRED"

def test_rtc_research_profile_requires_evidence_and_complete_preservation():
    from copy import deepcopy
    def reviews(ids):
        return [{"id": i, "status": "REVIEWED", "evidence": ["source and specific analysis"]} for i in ids]
    candidate = {"id":"stronger","strict_gain":True,"preserves":True,
                 "preservation_review":[{"id":"K1","status":"PRESERVED","evidence":["same proposition"]}],
                 "gain_review":[{"id":"G1","claim":"new consequence","baseline_comparison":"not in baseline","evidence":["derivation"]}],
                 "candidate_reviews":reviews(("consequence_recursion","validity","intellectual_density","anti_defensiveness"))}
    payload = {"review_profile":"research_ceiling_v1","target_revision":"snapshot",
               "protected_baseline":[{"id":"K1","claim":"prior result","source":"prior approved revision"}],
               "baseline_reviews":reviews(("historical_reconstruction","strongest_baseline","cross_object_research","scholarship")),
               "candidates":[candidate]}
    out = raise_the_ceiling(payload)
    assert out["status"] == "ACCEPT" and out["evidence_status"] == "STRUCTURAL_ADMISSION_ONLY"
    for field in ("preservation_review","gain_review","candidate_reviews"):
        broken = deepcopy(payload)
        del broken["candidates"][0][field]
        assert raise_the_ceiling(broken)["status"] == "OPEN"
    broken = deepcopy(payload)
    broken["protected_baseline"].append({"id":"K2","claim":"another result","source":"prior revision"})
    assert raise_the_ceiling(broken)["status"] == "OPEN"
    broken = deepcopy(payload)
    broken["candidates"][0]["preservation_review"][0]["status"] = "REGRESSED"
    assert raise_the_ceiling(broken)["status"] == "OPEN"
    broken["no_gain_evidence"] = ["documented rejected alternative search"]
    assert raise_the_ceiling(broken)["status"] == "NOOP"
    broken = deepcopy(payload)
    broken["baseline_reviews"].pop()
    assert raise_the_ceiling(broken)["status"] == "OPEN"
    broken = deepcopy(payload)
    broken["candidates"] = []
    assert raise_the_ceiling(broken)["status"] == "OPEN"
    broken["no_gain_evidence"] = ["reviewed candidates and exhausted documented search"]
    assert raise_the_ceiling(broken)["status"] == "NOOP"
    assert raise_the_ceiling({"review_profile":"unknown","candidates":[]})["status"] == "OPEN"

