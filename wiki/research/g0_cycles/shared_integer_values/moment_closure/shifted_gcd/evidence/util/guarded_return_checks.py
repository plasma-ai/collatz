"""Replay the retained guarded-return arguments and their exact limitations.

All inputs are ordinary-clone assets. The partial graph is checked as a partial
graph: its frontier is not rejection. No producer or external service is used.
"""

from . import first_boundary_checks, forced_return_replay
from . import return_obstruction_checks, signed_return_checks as paired
from .return_inputs import load_asset
from .support import require


def boundary_consumers():
    graph={tuple(r['state']):r for r in load_asset('boundary_transition_graph.json.gz')['states']}
    good=set()
    changed=True
    while changed:
        changed=False
        for state,record in graph.items():
            if state in good:
                continue
            if all(z['kind'] in {'reject','known','terminal','shadow','known_cross','bounded','merge'}
                   or z['kind']=='boundary' and tuple(z['target']) in good for z in record['leaves']):
                good.add(state)
                changed=True
    require(len(good)==155,'complete finite induction domain of bounded coalescing boundaries')
    return good


def graph_interfaces():
    data=load_asset('signed_shadow_graph.json.gz')
    require(len(data['shadows'])==1056,'all requested signed shadows in the retained graph')
    good=boundary_consumers()
    require(good==set(map(tuple,data['preproved_boundary_states'])),'registered boundary consumers have proved induction')
    nodes={tuple(r['state']):r for r in data['nodes']}
    require(len(nodes)==len(data['nodes'])==1500,'distinct retained graph domain')
    targets=set()
    for state,record in nodes.items():
        kind=record.get('consumer')
        if kind:
            l,a=state
            reduced=paired.reduce(l,a)
            can=paired.normal(l,a)
            if kind=='known':
                valid=any(s in paired.KNOWN for s in reduced)
            elif kind=='terminal':
                valid=any(paired.terminal(*s) for s in reduced)
            elif kind=='high_shadow':
                valid=paired.shadow_reject(*can)
            elif kind=='boundary_cover':
                valid=can in good
            elif kind=='small_cross':
                valid=paired.strict(*can) and can[0]<=4
            elif kind=='new_cross_cover':
                valid=can in {(6,92583),(6,89738)}
            elif kind=='bounded_component':
                valid=can in {(1,-56),(2,-88)}
            elif kind=='coalescence':
                valid=21*a==5*(8**l-1)
            else:
                valid=False
            require(valid,'declared consumer matches its established interface')
            require(not record['edges'],'consumers are leaves of this partial graph')
        else:
            targets.update(tuple(z['target']) for z in record['edges'])
    require(targets-set(nodes)==set(map(tuple,data['remaining'])),'explicit unexpanded target frontier')
    require(len(data['remaining'])==270,'retained graph remains open at 270 targets')

    # The circuit rank only excludes walks confined to these particular edges.
    record=load_asset('contracting_circuit.json')[0]
    comp=record['component']
    for edge in comp['edges']:
        source=tuple(edge['source'])
        require(source in nodes and any(
            z['target']==edge['target'] and z['low_map']==edge['low_map']
            and z['exponents']==edge['exponents'] and z['bits']==edge['bits']
            and z['residue']==edge['residue'] for z in nodes[source]['edges']),
            'circuit edge belongs to the replayed one-row graph')
    for circuit in record['circuits']:
        current=circuit['start']
        visited=[]
        for index in circuit['edge_ids']:
            edge=comp['edges'][index]
            require(edge['source']==current,'circuit is connected in recorded order')
            visited.append(current)
            current=edge['target']
        require(current==circuit['start'] and sorted(visited)==sorted(comp['states']),
                'one closed traversal of all circuit states')


def new_crossing_interfaces():
    graph={tuple(z['state']):z for z in load_asset('small_boundary_graph.json')['states']}
    for state,targets in [((1,7),{(0,-1)}),((0,-1),{(1,4)})]:
        record=graph[state]
        exits=[z for z in record['leaves'] if z['kind']!='reject']
        require(exits and all(tuple(z['target']) in targets for z in exits),
                'new crossing exclusion ends in the strong S(1,4) consumer')
    covers=load_asset('additional_crossing_covers.json')
    require([z['state'] for z in covers]==[[6,92583],[6,89738]],'two complete higher crossing inputs')
    require([len(z['leaves']) for z in covers]==[4,17],'four and seventeen exhaustive leaves')
    for record,target in zip(covers,[(1,4),(1,7)]):
        exits=[z for z in record['leaves'] if z['kind']!='reject']
        require(len(exits)==1 and tuple(exits[0]['target'])==target,'only nonrejecting exit has the stated target')


def split_shadows():
    # A split can occur with a remaining positive multiple-of-three valuation.
    # Here h=8, v=3, t=E=0; it does not require E=v.
    require(paired.val(21*113-5)==6 and paired.val(21*121-5)==3,
            'unequal allowed split retains valuation three in the input difference')
    require((21*121-5)//8==8*((21*113-5)//64)+21,
            'odd split carry after removing the remaining power of two')
    data=load_asset('split_shadow_samples.json')
    parameters=set()
    for key,record in data['differences'].items():
        h=int(key)
        v=paired.val(h)
        d=h//2**v
        expected=[3**t*d for t in range(v+1) if (v-t)%3==0]
        require(record==expected,'complete split-parameter list for the given ordinary difference')
        parameters.update(expected)
    require(parameters==set(map(int,data['shadows'])),'every required split shadow retained')
    require(len(data['differences'])==73 and len(parameters)==40,'declared split-shadow sample domain')
    for key,record in data['shadows'].items():
        for sign,name in [(1,'positive'),(-1,'negative')]:
            paired.exact_shadow(sign*21*int(key),record[name])
            require(record[name]['exponent_sum']<=13,'stated finite split-shadow horizon')


def run():
    forced_return_replay.main()
    return_obstruction_checks.main()
    first_boundary_checks.main()
    paired.main()
    new_crossing_interfaces()
    graph_interfaces()
    split_shadows()
    require(paired.val(3*(-5)+5)==1 and (3*(-5)+5)//2==-5,
            'negative permitted fixed shadow is not a rejection')
    print('guarded returns: complete local replays; global return graph remains open')
