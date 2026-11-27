"""Exact cyclic gap automata with a charged absolute-phase anchor.

For a fixed finite alphabet of odd words with common totals (a,k), a
closed source with integral adjacent block gaps is represented by a
finite directed graph. The graph respects consecutive block overlaps.
The extra anchor modulo |2^a-mu^k| distinguishes integral gaps from an
ordinary source. No upper bound on the number of concatenated blocks.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
import affine_guard as ag
from controls import from_bits


def numerator(w,mu=3):
    B=S=0
    for e in w:
        S=mu*S+(1<<B); B+=e
    return S


def ballot_words(a,k):
    # The fixed 12/7 class was already tested for a pair of blocks.
    # Here it is the alphabet of arbitrarily long actual concatenations.
    caps=[(3**t).bit_length()-1 for t in range(k)]
    def visit(w,B):
        t=len(w)
        if t==k-1:
            if a>B:
                yield w+[a-B]
        else:
            for e in range(1,caps[t+1]-B+1):
                yield from visit(w+[e],B+e)
    yield from visit([],0)


def components(vertices,edges):
    index={}; low={}; stack=[]; on=set(); result=[]
    def visit(v):
        index[v]=low[v]=len(index); stack.append(v); on.add(v)
        for w in edges[v]:
            if w not in index:
                visit(w); low[v]=min(low[v],low[w])
            elif w in on:
                low[v]=min(low[v],index[w])
        if low[v]==index[v]:
            group=[]
            while True:
                w=stack.pop(); on.remove(w); group.append(w)
                if w==v:
                    break
            result.append(group)
    for v in vertices:
        if v not in index:
            visit(v)
    return result


def graph(words,mu=3,c=1):
    a,k=sum(words[0]),len(words[0]); b,u=2**a,mu**k; d=b-u
    ag.require(d!=0,'nonunit block multiplier')
    digits=[numerator(w,mu) for w in words]
    ag.require(len(set(digits))==len(digits),'different words have different numerators')
    ag.require(all(sum(w)==a and len(w)==k for w in words),'fixed block totals')
    fixed=[F(c*S,d) for S in digits]
    lo,hi=min(fixed),max(fixed); G=math.floor(hi-lo)
    vertices=[]; xs={}; anchors={}
    for i,S in enumerate(digits):
        for z in range(-G,G+1):
            x=F(c*S-b*z,d)
            if lo<=x<=hi and lo<=x+z<=hi and x>0 and x+z>0:
                v=(i,z); vertices.append(v); xs[v]=x
                anchors[v]=(c*S-b*z)%abs(d)
    vertex_set=set(vertices); edges={v:[] for v in vertices}
    for i,z in vertices:
        for j,T in enumerate(digits):
            val=u*z+c*(T-digits[i])
            if val%b:
                continue
            nxt=(j,val//b)
            if nxt in vertex_set:
                ag.require(xs[nxt]==xs[(i,z)]+z,'actual endpoint overlap')
                ag.require(anchors[nxt]==anchors[(i,z)],'anchor is invariant')
                edges[(i,z)].append(nxt)
    cyclic=[]
    for group in components(vertices,edges):
        if len(group)==1 and group[0] not in edges[group[0]]:
            continue
        residues={anchors[v] for v in group}
        ag.require(len(residues)==1,'constant anchor on component')
        cyclic.append({'states':[[i,z] for i,z in sorted(group)],
                       'anchor':next(iter(residues)),
                       'phases':[str(xs[v]) for v in sorted(group)]})
    return {'a':a,'k':k,'mu':mu,'c':c,'d':d,'alphabet':words,'digits':digits,
            'endpoint_interval':[str(lo),str(hi)],'integer_gap_bound':G,
            'vertices':len(vertices),'edges':sum(map(len,edges.values())),
            'cyclic_components':cyclic,
            'ordinary_cycle_components':sum(comp['anchor']==0 for comp in cyclic)}


def control(name,word,mu,c):
    ns,bs,D=ag.source(word,mu,c)
    xs=[F(n,D) for n in ns]
    q=math.lcm(*(x.denominator for x in xs))
    xs=[q*x for x in xs]; c*=q
    a,k=sum(word),len(word); d=2**a-mu**k
    S=numerator(word,mu)
    # Sample by its whole native word: a legitimate zero-gap loop.
    ag.require(F(c*S,d)==xs[0],'native constant block source')
    ag.require((c*S)%abs(d)==0,'native anchor vanishes')
    ag.require(xs[0].denominator==1 and xs[0].numerator%2,'native odd phase')
    return {'name':name,'mu':mu,'c':c,'start':str(xs[0]),'anchor':0}


def main():
    P=[3,3,1,1,1,1,2]; Q=[1,1,1,3,2,1,3]
    pair=graph([P,Q]); ballot=graph(list(ballot_words(12,7)))
    small=graph(list(ballot_words(8,5)))
    ag.require(pair['ordinary_cycle_components']==ballot['ordinary_cycle_components']==small['ordinary_cycle_components']==0,
               'all-length ordinary cycle exclusions on these declared alphabets')
    # The positive rational gap-two source is a nonzero graph cycle.
    two=[x for x in pair['cyclic_components'] if len(x['states'])==2]
    ag.require(len(two)==1 and two[0]['anchor']==349,'gap-two component keeps its absolute anchor')
    # The full fixed-total 12/7 alphabet, including nonballot words, is not
    # required or searched. The counterexample is the given two-word one.
    clear=[]
    d=pair['d']; c=d
    ns,bs,D=ag.source(P+Q,3,c)
    x,y=F(ns[0],D),F(ns[12],D)
    for i,(S,z,val) in enumerate([(numerator(P),y-x,x),(numerator(Q),x-y,y)]):
        ag.require(z.denominator==val.denominator==1,'literal cleared gap and source')
        ag.require((c*S-(1<<12)*z.numerator)%d==0,'cleared anchor zero')
        clear.append({'block':i,'x':str(val),'gap':str(z),'anchor':0})
    data=json.loads((ag.ASSETS/'sources.json').read_text()); controls=[]
    for name,w,mu,c in data['sources']:
        if len(w)<=10:
            controls.append(control(name,w,mu,c))
    for i,bits in enumerate(data['controls']['short_interleaved_words']):
        positions=[j for j,b in enumerate(bits) if b=='1']
        w=[v-u for u,v in zip(positions,positions[1:]+[len(bits)])]
        controls.append(control('interleaving '+str(i+1),w,3,1))
    high=data['controls']['high_control']; bs=high['word']
    pos=[i for i,b in enumerate(bs) if b=='1']
    w=[v-u for u,v in zip(pos,pos[1:]+[len(bs)])]
    controls.append(control('offset 5077565',w,3,high['c']))
    out={'two_word_alphabet':pair,'ballot_12_7':ballot,'ballot_8_5':small,
         'literal_c1909_pair':clear,'native_controls':controls}
    (HERE/'gap_automaton.json').write_text(json.dumps(out,indent=2))
    for name,rec in [('two words',pair),('ballot 12/7',ballot),('ballot 8/5',small)]:
        print(name,{k:v for k,v in rec.items() if k not in ['alphabet','digits','cyclic_components']},flush=True)
        print('cyclic components',rec['cyclic_components'],flush=True)
    print('literal c1909',clear,'native controls',len(controls),flush=True)


if __name__=='__main__':
    main()
