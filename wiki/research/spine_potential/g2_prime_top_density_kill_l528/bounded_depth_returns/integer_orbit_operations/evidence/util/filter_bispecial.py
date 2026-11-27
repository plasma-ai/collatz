"""Endpoint independence in the full image language, via a finite automaton."""

from collections import deque
from pathlib import Path
import json

BASE=Path(__file__).resolve().parents[1]
HERE=BASE/'output'
ASSETS=BASE/'assets'


def main():
    data=json.loads((ASSETS/'filter_graph.json').read_text())
    graph={int(k):v for k,v in data['core_edges'].items()}
    coefficients=data['coeffs']
    for at, recorded in graph.items():
        expected=[]
        prefix=[(at>>(7-i))&1 for i in range(8)]
        for bit in (0,1):
            nxt=((at<<1)&255)+bit
            value=sum(c*b for c,b in zip(coefficients,prefix+[bit]))
            if nxt in graph and value in (0,1):
                expected.append([nxt,bit,value])
        if sorted(recorded)!=sorted(expected):
            raise RuntimeError('graph edge is not the stated filter image')
        reach={at};todo=[at]
        while todo:
            vertex=todo.pop()
            for nxt,_,_ in graph[vertex]:
                if nxt not in reach:
                    reach.add(nxt);todo.append(nxt)
        if reach!=set(graph):
            raise RuntimeError('component is not strongly connected')
    vertices=sorted(graph)
    index={v:i for i,v in enumerate(vertices)}
    outgoing=[[0,0] for _ in vertices]
    initial=[0,0]
    endings=[0,0]
    for at,edges in graph.items():
        for nxt,_,label in edges:
            outgoing[index[at]][label] |= 1<<index[nxt]
            initial[label] |= 1<<index[nxt]
            endings[label] |= 1<<index[at]
    def step(mask,bit):
        result=0
        while mask:
            last=mask&-mask
            result |= outgoing[last.bit_length()-1][bit]
            mask -= last
        return result
    start=tuple(initial)
    states=[start]
    positions={start:0}
    queue=deque([start])
    edges=[]
    witnesses=['']
    while queue:
        at=queue.popleft()
        successors=[]
        for bit in (0,1):
            nxt=tuple(step(mask,bit) for mask in at)
            if nxt not in positions:
                positions[nxt]=len(states)
                states.append(nxt)
                witnesses.append(witnesses[positions[at]]+str(bit))
                queue.append(nxt)
            successors.append(positions[nxt])
        edges.append(successors)
        if len(states)>100000:
            raise RuntimeError('automaton bound reached')
    accepting=[i for i,s in enumerate(states) if all(mask&end for mask in s for end in endings)]
    current=frozenset([0])
    visited={}
    length_records=[]
    for length in range(10000):
        if current in visited:
            periodic_start=visited[current]
            period=length-periodic_start
            break
        visited[current]=length
        good=sorted(set(current)&set(accepting))
        length_records.append(dict(length=length,accepted=bool(good),reachable=len(current)))
        current=frozenset(nxt for at in current for nxt in edges[at])
    else:
        raise RuntimeError('reachable-set periodicity not detected')
    result=dict(vertices=vertices,states=states,edges=edges,accepting=accepting,
                state_first_words=witnesses,records=length_records,
                periodic_start=periodic_start,period=period,
                rejected_lengths=[r['length'] for r in length_records if not r['accepted']])
    if not (len(states)==78 and len(accepting)==9 and periodic_start==49 and
            period==1 and length_records[-1]['accepted'] and
            max(result['rejected_lengths'])==47):
        raise RuntimeError('stated all-degree endpoint bound failed')
    (HERE/'filter_bispecial.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(states=len(states),accepting=len(accepting),
                         periodic_start=periodic_start,period=period,
                         rejected_lengths=result['rejected_lengths'])),flush=True)


if __name__=='__main__':
    main()
