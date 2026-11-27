"""First test: can an aperiodic tape avoid the odd source-period criterion?"""
from pathlib import Path
from evidence_paths import output_path
from itertools import product
import json
import source_precondition as sp


def scc(graph):
    index={};low={};stack=[];active=set();parts=[]
    def visit(v):
        index[v]=low[v]=len(index);stack.append(v);active.add(v)
        for w in graph[v]:
            if w not in index:
                visit(w);low[v]=min(low[v],low[w])
            elif w in active:
                low[v]=min(low[v],index[w])
        if low[v]==index[v]:
            part=[]
            while True:
                w=stack.pop();active.remove(w);part.append(w)
                if w==v:
                    break
            parts.append(part)
    for v in graph:
        if v not in index:
            visit(v)
    return parts


def main():
    rows=[]
    for n in (1,2,3):
        L=3*n-1;graph={v:[] for v in product(range(2),repeat=L-1)};bad=[]
        for bits in product(range(2),repeat=L):
            y=sp.realizer(bits);H=sp.ker.generalized_history(y,L+3,3,1,False)
            r=sp.analyze(y,H,0,n,construct=False)
            if r['binary_period_rank']<n:
                graph[bits[:-1]].append(bits[1:]);bad.append(bits)
        parts=scc(graph);cyclic=[]
        for part in parts:
            Q=set(part);edges=[(v,w) for v in part for w in graph[v] if w in Q]
            if len(part)==1 and not edges:
                continue
            cyclic.append(dict(vertices=part,edges=edges,branching=len(edges)>len(part)))
        row=dict(n=n,word_length=L,bad_words=len(bad),cyclic_components=cyclic)
        rows.append(row)
        print(json.dumps(dict(n=n,bad_words=len(bad),components=[dict(vertices=len(c['vertices']),
              edges=len(c['edges']),branching=c['branching'],example=c['vertices'][0]) for c in cyclic])),flush=True)
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(rows,indent=2)+'\n')


if __name__=='__main__':
    main()
