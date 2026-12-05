# CURRENT SHOW ME THE MATH — Recovery Anchor 002

Date: 2026-09-26
Status: TAKE-5 CURRENT REQUEST CONTRACT / HISTORICAL SELF-HOSTING REGRESSION WITNESS; GENERAL SEMANTIC CERTIFICATION OPEN
Canonical repository: thytabakman-jpg/Take-5

## Meaning

"Show me the math" means:

Recover and display the complete portable reconstructive mathematics of the target
formal object so that its protected behavior can be reconstructed in a fresh environment
without hidden conversation history or repository knowledge.

It is a request/job contract, not a configured tool.

The governing mathematics is defined below; the implementation and validation sections identify the scope of its realized evidence. The historical research appendices retain the recovery lineage and are not additional current definitions. In particular, their earlier tool-shaped package requirements apply only when the target's kind and protected behavior require them.

The output contains the actual equations, relations, state or transition structure of the target, their recursively expanded definitions, explicitly typed external primitives and unresolved residuals. An equation-only request is a narrower projection, not a full reconstruction certificate.

## Generic object mathematics

For target object X, package P and environment E, let J be the protected job and K the admitted evidence, assumptions, observation contexts and comparison basis. Roots(P,X) contains the load-bearing symbols required by the target claim; Dependencies_P(s) is the set of immediate dependencies declared for symbol s. For finite declared dependency graphs the least fixed point below is the set reachable from the roots. Reachability proves closure of the declared graph, not completeness or semantic validity of its declarations.

```text

LB(P,X)
=
mu S .
(
Roots(P,X)
union
Union_(s in S) Dependencies_P(s)
).
```

DefinitionClosed(P,X,E)
iff every symbol in LB(P,X) is either package-defined or an explicitly typed primitive
whose provider is available in E.

A definition must supply its meaning and applicable assumptions, not merely its name. A primitive requires a type, contract and evidence of availability in E. A recursive dependency requires justified recursive semantics when relevant; the existence of a cycle is neither a proof of invalidity nor proof of closure.

Let Req(Kind(X)) be the obligations required by the mathematical species of X for the protected claim. The adequacy of this requirement set is itself evidence-sensitive. FullMath and RunSpec are not universal coordinates; initialization, execution and persistence apply where required by the target kind.

ObligationClosed(P,Kind(X))
iff every required obligation is either SATISFIED or NOT_APPLICABLE with a typed witness.

Then:

ShowMathComplete_(J,K)(P,X;E)
iff
DefinitionClosed(P,X,E)
and
ObligationClosed(P,Kind(X))
and
RealizerAvailable(P,E)
and
PortableEquivalent_(J,K)(Instantiate(P,E),X).

RealizerAvailable requires an effective instantiation witness in the declared environment; PortableEquivalent compares the realized target with X over the admitted protected observations and contexts. For deterministic targets this requires agreement on all contexts covered by the equivalence claim; nondeterministic or probabilistic targets require their own comparison semantics. A finite regression establishes only its tested scope unless a separate proof justifies extrapolation. Missing evidence is OPEN, not proof of inequivalence. The fail-closed display can remain RED for both disproven and unresolved claims, with residuals distinguishing them.

The user-visible operator is:

SMTM_(J,K)(P,X,E)
=
GREEN

when ShowMathComplete holds, and

SMTM_(J,K)(P,X,E)
=
RED(Residuals(P,X,E))

otherwise.

## Self application

Let S = SHOW_ME_THE_MATH.

Kind(S)=REQUEST_CONTRACT.

Req(REQUEST_CONTRACT)
=
{Recognition,Evaluation,Projection}.

Therefore S is not required to possess a configured-tool RunSpec or persistent controller
memory. Those coordinates are NOT_APPLICABLE only with explicit witnesses.

The standalone realization is:

runtime/show_me_the_math_portable.py

Its external environment contract is:

CPython 3.12+ standard library.

Repository access required: false.
Conversation history required: false.

The self-hosting success criterion is:

SMTM(P_S,S,E_python)=GREEN.

This is the target criterion. The self-test witnesses the standalone checker's execution and selected regression behaviors, not arbitrary semantic equivalence or automatic host recognition.

## Effective fresh-environment test

tests/test_show_me_the_math_self_hosting.py copies only
runtime/show_me_the_math_portable.py into an isolated temporary directory and executes
it as a new Python process.

The same regression also:
- runs the current MT semantic return gate on the repaired self-package and requires
  CLOSED_RELATIVE with no open objects;
- runs the current ToolConductor across the complete registered MATERIAL_TOOLS repertoire
  and requires exactly one conductor-level disposition per tool;
- preserves fail-closed RED behavior when a hidden dependency or required request-contract
  obligation is removed.

The current standalone `assess` implementation checks declared symbol membership, provider flags, obligation statuses, realizer metadata and presence of protected-behavior/equivalence-test fields. It does not execute the equivalence tests named in an arbitrary package, validate every definition's semantic content, or independently authenticate provider or obligation assertions. Its GREEN/complete values and surface components therefore report structural assessment on supplied inputs. They cannot independently establish all four mathematical completion predicates. General semantic and behavioral certification remains OPEN unless additional appropriate evidence establishes it.

## Color rule

For this exact job:

GREEN_(showmath)(s)

iff s lies in a recursively closed dependency cone terminating only in supplied
definitions or explicitly typed available primitives and all kind-relevant portability
obligations are closed.

Otherwise:

RED_(showmath)(s).

A repository pointer, familiar name, remembered conversation meaning, or prose label
cannot promote a symbol.

## Canonical files

Generic portability contract:
architecture/PORTABLE_MATHEMATICAL_OBJECT_CONTRACT_001_2026-09-26.md

Tool specialization:
architecture/FULL_TOOL_MATHEMATICAL_IDENTITY_CONTRACT_002_2026-09-26.md

MT self-hosting repair:
[Original self-hosting repair](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/research/MT_SHOW_ME_THE_MATH_SELF_HOSTING_002_2026-09-26.md); reproduced in the historical appendix below.

Standalone realization:
runtime/show_me_the_math_portable.py

Compatibility checker:
runtime/show_me_the_math_contract.py

Self-hosting regression:
tests/test_show_me_the_math_self_hosting.py

Color integration:
integration/CURRENT_MATHEMATICAL_COLORING.md

## Host boundary

The historical isolated-process regression witnesses the standalone realization's execution in a fresh Python environment under its declared interpreter requirement. This result is scoped to the tested realization and does not establish unrestricted portability of every package assessed by it.

Automatic interpretation of the phrase in a chat host that never loads the Take-5
contract remains an external host-routing boundary. That host boundary is not part of
the portability proof of the mathematical object itself.


## Validation evidence

Self-hosting implementation head:
ab4d53953add08e21797d4ca7f293ae0e49edc3f

Take-5 Validation:
workflow run 36256766753
conclusion: SUCCESS

Capability Preservation:
workflow run 36256766706
conclusion: SUCCESS

The recorded historical validation covers the standalone fresh-environment self-test, MT closure test, exhaustive ToolConductor traversal, hidden-dependency negative test, and the Take-5 regression suite at the recorded revision. Traversal means one disposition per registered tool, not successful execution of every tool. The MT test uses the self-assessment and supplied callbacks. No new execution or current-revision equivalence certificate is asserted by this document edit.


## Canonical equation-only display normal form

The full portable semantics and the user-visible one-line equation are distinct projections
of the same mathematical object.

When the user explicitly asks for only the equation, especially with no English words
and no variables, emit the closed surface normal form:

Σ=𝟙_{Δ∩Ω∩Φ∩Ξ}

These glyphs denote the named characteristic map and four regions, not free variables:

Σ = the SHOW_ME_THE_MATH characteristic map.
Δ = the definition-closed region.
Ω = the obligation-closed region.
Φ = the realizer-available region.
Ξ = the portable-equivalent region.

Let z denote an assessment instance (J,K,X,P,E). The regions Δ, Ω, Φ and Ξ are subsets of the common instance domain, corresponding respectively to DefinitionClosed, ObligationClosed, RealizerAvailable and PortableEquivalent. The characteristic map is defined on that domain; its value at z is Σ(z)=1 exactly when z belongs to all four regions, and 0 otherwise. This is the ideal mathematical predicate, not an assertion of a total effective decision procedure. An evaluator lacking sufficient evidence must retain the unresolved residual rather than claim it has verified the ideal value. The current structural checker computes a weaker, input-relative indicator as explained above.

This surface must never replace the full portable package when portability or recursive
reconstruction is the requested output. It is the canonical compact display projection.

Forbidden collapse examples include:

1
1=1
1=(1∧1∧1∧1)

because they erase the structure whose satisfaction makes the result true.

---

## Historical research appendices

These dated audits document the recovery and repair of the current contract. Their execution classifications and open boundaries remain historical; no new verification is claimed. This consolidation retains the existing recovery anchor path and preserves each source at its original pinned revision.

### Source 1: MT_SHOW_ME_THE_MATH_PORTABILITY_AUDIT_001_2026-09-26.md

[Original source](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/research/MT_SHOW_ME_THE_MATH_PORTABILITY_AUDIT_001_2026-09-26.md) — blob `bc5b6a3ed911f7da05c86bac143d787993eabe63`

# MT — SHOW ME THE MATH portability audit 001

Date: 2026-09-26
Status: MATERIAL_YIELD
Canonical repository: thytabakman-jpg/Take-5
Target: the recovered user meaning of "show me the math"
Execution truth: HOST_BOUND_CONFIGURED / SEMANTICALLY_APPLIED
Configured tool: MT
Mode: OBSERVER
Geometry: D36_C = 6 scopes x 6 mode faces = 36 cells
Wrapper: canonical math-first configured MT wrapper

## Input claim

The target interpretation is stronger than displaying equations.

When the user says "show me the math", the intended job is:

Recover and display the complete load-bearing mathematical object such that a fresh
environment with no conversation history and no repository access can reconstruct the
same protected tool behavior from the supplied mathematical package plus explicitly
typed external primitives.

## 36-cell quotient

The 36 configured MT cells collapse to eight non-equivalent distinctions.

1. DISPLAYED_EQUATION != RECONSTRUCTIBLE_MATHEMATICAL_OBJECT
2. NAMED_SYMBOL != DEFINED_SYMBOL
3. SOURCE_RECOVERABLE != PACKAGE_SELF_CONTAINED
4. INTERFACE_SUFFICIENT != PORTABLE_IMPLEMENTATION_COMPLETE
5. HIDDEN_DEPENDENCY != TYPED_EXTERNAL_PRIMITIVE
6. SYNTACTIC_EQUALITY != PROTECTED_BEHAVIOR_EQUIVALENCE
7. SEMANTIC_RECOVERY != FRESH_ENVIRONMENT_INSTANTIABILITY\n8. PROVENANCE_REFERENCE != RUNTIME_DEPENDENCY

No cell supplies grounds for weakening any of these distinctions.

## Required new objects

ShowMathJob_(J,K)(T)
PortableMath_(J,K)(T;E0)
LoadBearingClosure_(J,K)(T)
FreshEnvironment E0
DefinitionClosure
Initialization witness
Runtime/primitive witness
ProtectedBehaviorEquivalence witness
HiddenDependency witness

## Core reconstruction

Base configured-tool identity remains:

FullMath_(J,K)(T)
=
<N_T,W_T,G_T,P_T,L_T>.

Concrete execution remains:

RunSpec_K(T)
=
<T,W_T,G_T,R_T,C_T,H_T>.

For the show-math job, define the load-bearing symbol closure as the least fixed set
containing every symbol used by FullMath and RunSpec and every symbol used recursively
by their definitions:

LB_(J,K)(T)
=
mu S . (
Symbols(FullMath_(J,K)(T),RunSpec_K(T))
union
Union_{s in S} Dependencies(s)
).

Let Package define symbols and let E0 expose explicitly typed external primitives.

DefinitionClosed_(J,K)(Package,E0,T)
iff
for every s in LB_(J,K)(T),
Defined_Package(s)
or
TypedPrimitive_E0(s).

A primitive is not licensed merely because a host happens to know it. Its type,
contract, and availability assumptions must be explicit.

Define the portable mathematical package:

PortableMath_(J,K)(T;E0)
=
<
FullMath_(J,K)(T),
RunSpec_K(T),
Definitions,
Initialization,
RuntimePrimitives,
Persistence,
ProtectedBehavior,
EquivalenceTests
>.

Instantiation target:

Instantiate(PortableMath_(J,K)(T;E0),E0)
=
T'.

The portability proof obligation is behavioral:

T' equiv_(J,K,Protected) T.

Therefore:

ShowMathComplete_(J,K)(Package,T;E0)
iff
T' = Instantiate(Package,E0)
and DefinitionClosed_(J,K)(Package,E0,T)
and InitializationExecutable(Package,E0,T)
and RuntimePrimitivesAvailable(Package,E0)
and PersistenceSpecified(Package,T)
and PortableEquivalent_(J,K)(T',T).

## Color consequence

For the exact job SHOW_ME_THE_MATH:

GREEN_(J,showmath)(s)
iff
s is recursively closed relative to Package + typed E0 primitives and every
claim-relevant portability obligation is satisfied.

Otherwise RED_(J,showmath)(s).

A familiar name, repository pointer, prose role, confidence judgment, or historical
memory cannot promote a red symbol.

## Output consequence

"Show me the math" defaults to the actual mathematical object, not an explanatory essay.

The response must:
- emit the equations/relations/state/transition structure;
- recursively expose load-bearing definitions;
- expose external primitives as typed primitives;
- expose unresolved or hidden dependencies as RED/OPEN;
- not substitute labels for mathematics;
- not silently borrow conversation or repository memory;
- distinguish formal reconstruction from executable runtime availability.

## MT disposition

MATERIAL_YIELD.

The previous Take-5 contracts partially support this meaning:
- configured FullMath distinguishes native semantics, wrapper, geometry, proof, lineage;
- current coloring is job-relative and fail-closed;
- configured execution distinguishes selected, executed, captured, consumed.

Material missing pieces before this change:
- no canonical Take-5 "show me the math" request contract;
- no fresh-environment criterion;
- no recursive symbol-closure rule;
- no runtime enforcement surface for hidden dependencies;
- the historical Full Tool Mathematical Identity contract was not present at the expected Take-5 current path.

These are the repair targets of this change.


## Validation-discovered distinction

Take-5 Validation initially failed on the pre-existing takeover-independence test because
the explicit ICC128 Legacy bridge records the historical Reaserch repository name as
provenance.

Inspection showed:
- the Legacy loader executes the local Take-5 frozen snapshot;
- it does not fetch or execute Reaserch;
- the learning reporter records source_repository as provenance metadata;
- the Legacy manifest forbids source mutation and writes to Reaserch.

Therefore the validator was repaired to preserve the actual invariant:

Take-5 runtime must not depend on the predecessor repository.

A provenance-only historical identifier is not itself a runtime dependency.

---

### Source 2: MT_SHOW_ME_THE_MATH_SELF_HOSTING_002_2026-09-26.md

[Original source](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/research/MT_SHOW_ME_THE_MATH_SELF_HOSTING_002_2026-09-26.md) — blob `8f2451f401976b20ed9c94f21284db7639622701`

# MT — SHOW_ME_THE_MATH self-hosting repair 002

Date: 2026-09-26
Status: MATERIAL_YIELD / REPAIR SPECIFIED
Configured tool: MT
Mode: OBSERVER
Geometry: D36_C
Target: SHOW_ME_THE_MATH applied to SHOW_ME_THE_MATH
Multi-tool coverage: ToolConductor current exhaustive repertoire

## Input failure

The first self-application returned RED because the checker made these universal:

RunSpec,
Initialization,
Execution,
Persistence.

That assumption is false for a request contract.

## D36_C quotient

The 36 MT cells collapse to five material invariants.

1. OBJECT_KIND precedes obligation selection.
2. UNIVERSAL portability coordinates must be separated from KIND-SPECIFIC coordinates.
3. NOT_APPLICABLE requires a typed witness; absence is not non-applicability.
4. A fresh-machine proof needs an EFFECTIVE REALIZER witness, not only semantic prose.
5. Self-application requires an anti-regress realization that does not depend on the
   repository whose portability is being tested.

## Tool Conductor result

ToolConductor was used as exhaustive repertoire coverage rather than as a selector.

Its current portable mathematics is:

TC_I(x,c)=(T~_i(x,c))_(i in I).

Every registered tool receives one conductor-level disposition. OPEN/BLOCKED remain
first-class.

For this repair, ToolConductor contributes two material checks:

A. SHOW_ME_THE_MATH must not invent itself as a configured tool merely to satisfy a
   tool-shaped checker.

B. Cross-machine portability of this one target depends only on its transitive
   load-bearing dependency cone, not on portable closure of every tool in MATERIAL_TOOLS.

Therefore ToolConductor's own global portability OPEN set does not block the local
SHOW_ME_THE_MATH self-hosting proof.

## Reconstructed generic math

For object X with kind kappa and package P:

LB(P,X)=mu S.(Roots(P,X) union Union_(s in S) Dependencies_P(s)).

DefinitionClosed(P,X,E)
iff every s in LB(P,X) is package-defined or a typed available primitive.

ObligationClosed(P,kappa)
iff every o in Req(kappa) is SATISFIED or NOT_APPLICABLE with witness.

ShowMathComplete_(J,K)(P,X;E)
iff
DefinitionClosed(P,X,E)
and ObligationClosed(P,Kind(X))
and RealizerAvailable(P,E)
and ProtectedEquivalent_(J,K)(Instantiate(P,E),X).

SMTM_(J,K)(P,X,E)
=
GREEN when ShowMathComplete_(J,K)(P,X;E),
RED(Residuals(P,X,E)) otherwise.

## REQUEST_CONTRACT specialization

Req(REQUEST_CONTRACT)
=
{Recognition,Evaluation,Projection}.

Persistence and configured-tool RunSpec are not constitutive requirements for this kind.
When mentioned, their non-applicability must have witnesses.

## Effective fresh-environment witness

runtime/show_me_the_math_portable.py

is a standalone standard-library-only realization.

The validation witness copies exactly this file to a new temporary directory and runs it
as a new Python process.

Required external primitive:

CPython 3.12+ standard library.

Repository access: false.
Conversation history: false.

## MT disposition

The previous RED self-application is explained by an over-broad obligation type.

The repaired mathematics has a concrete path to GREEN self-application without weakening
fail-closed recursive dependency closure.
