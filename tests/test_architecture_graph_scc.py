import random
import sys
sys.path.insert(0,'runtime')
from architecture_analysis import cyclic_components, static_source_relationships


def reference(graph):
    reach={}
    for start in graph:
        visited=set()
        pending=[start]
        while pending:
            node=pending.pop()
            if node in visited or node not in graph:
                continue
            visited.add(node)
            pending.extend(graph[node])
        reach[start]=visited
    remaining=set(graph)
    out=[]
    while remaining:
        start=min(remaining)
        group=sorted(x for x in reach[start] if start in reach[x])
        remaining.difference_update(group)
        if len(group)>1 or start in graph[start]:
            out.append(group)
    return out


def test_scc_matches_prior_semantics_exhaustive_three_nodes():
    nodes=('a','b','c')
    edges=[(a,b) for a in nodes for b in nodes]
    for mask in range(1<<len(edges)):
        graph={a:[] for a in nodes}
        for i,(a,b) in enumerate(edges):
            if mask & (1<<i):
                graph[a].append(b)
        graph['a'].append('dangling')
        assert cyclic_components(graph)==reference(graph)


def test_scc_matches_reference_on_seeded_graphs():
    rng=random.Random(1024)
    for n in range(1,35):
        nodes=[str(i) for i in range(n)]
        graph={a:[b for b in nodes if rng.random()<0.12] for a in nodes}
        assert cyclic_components(graph)==reference(graph)
        assert cyclic_components(dict(reversed(tuple(graph.items()))))==reference(graph)


def test_scc_long_chain_and_cycle_without_recursion_or_quadratic_reachability():
    n=5000
    graph={i:[i+1] for i in range(n-1)}
    graph[n-1]=[n]
    assert cyclic_components(graph)==[]
    graph[n-1]=[0]
    assert cyclic_components(graph)==[list(range(n))]


def test_relative_import_and_package_reference():
    sources={'pkg/main.py':'from . import helper\nfrom .sub import Thing\nfrom ..outside import Nope\nfrom pkg import Symbol\n',
             'pkg/helper.py':'','pkg/sub/__init__.py':'','pkg/__init__.py':''}
    result=static_source_relationships(sources)
    assert {(x['line'],x['target']) for x in result['references']}=={(1,'pkg/helper.py'),(2,'pkg/sub/__init__.py'),(4,'pkg/__init__.py')}
    assert [(x['line'],x['reason']) for x in result['unresolved']]==[(3,'RELATIVE_IMPORT_OUTSIDE_SELECTED_BASIS')]


def test_ambiguous_and_outside_imports_not_promoted():
    result=static_source_relationships({'pkg/main.py':'from . import helper\nimport missing\n',
                                        'pkg/helper.py':'','pkg/helper/__init__.py':''})
    assert result['references']==[]
    assert [x['reason'] for x in result['unresolved']]==['AMBIGUOUS_RELATIVE_IMPORT','IMPORT_OUTSIDE_SELECTED_BASIS']


def test_explicit_reference_links_and_missing_targets():
    result=static_source_relationships({'docs/a.md':'[B][ref]\n[Ref][]\n[missing][none]\n[C](missing.md)\n[ref]: b.md\n[unused]: c.md\n\x60\x60\x60\n[X][none]\n\x60\x60\x60\n    [X][none]\n','docs/b.md':'','docs/c.md':''})
    assert [(x['line'],x['target'],x['kind']) for x in result['references']]==[(1,'docs/b.md','MARKDOWN_REFERENCE_LINK'),(2,'docs/b.md','MARKDOWN_REFERENCE_LINK')]
    assert {x['reason'] for x in result['unresolved']}=={'MARKDOWN_DEFINITION_UNRESOLVED','MARKDOWN_TARGET_OUTSIDE_SELECTED_BASIS'}


def test_conflicting_reference_definitions_not_promoted():
    result=static_source_relationships({'a.md':'[B][ref]\n[ref]: b.md\n[REF]: c.md','b.md':'','c.md':''})
    assert result['references']==[]
    assert result['unresolved'][0]['reason']=='AMBIGUOUS_MARKDOWN_DEFINITION'


def test_existing_simple_links_preserved():
    result=static_source_relationships({'a.md':'[B](b.md) [C](c.md)','b.md':'[C](c.md)','c.md':'[A](a.md)'})
    assert len(result['references'])==4
    assert not result['unresolved']
