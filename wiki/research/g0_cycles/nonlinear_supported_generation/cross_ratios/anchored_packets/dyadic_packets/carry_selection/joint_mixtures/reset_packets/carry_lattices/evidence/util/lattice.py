"""Finite local algebra for a binary source's two-letter packet matrix."""
from itertools import combinations
from math import gcd
from pathlib import Path
import json
from primitive import determinant, factor, a
from fractions import Fraction as F
from itertools import product

vertices = ((1,1),(1,2),(2,1),(2,2))
# A state that is an affine function of (2^(a+b),3+2^a) has these
# coordinates, since 2 and 4 are units at every conductor prime.
f = ((1,0,0),(1,1,0),(1,1,1),(1,3,1))
edges = [(i,j) for i,(a,b) in enumerate(vertices) for j,(c,d) in enumerate(vertices) if b == c]


def rank_mod(M,p):
    M = [[int(t)%p for t in row] for row in M]
    r = 0
    for j in range(len(M[0])):
        h = next((i for i in range(r,len(M)) if M[i][j]),None)
        if h is None:continue
        M[h],M[r]=M[r],M[h]
        z=pow(M[r][j],-1,p)
        M[r]=[(t*z)%p for t in M[r]]
        for i in range(len(M)):
            if i != r:
                z=M[i][j]
                M[i]=[(t-z*u)%p for t,u in zip(M[i],M[r])]
        r+=1
        if r == len(M):break
    return r


def strongly_connected(E):
    V={x for e in E for x in e}
    if not V:return False
    for start in V:
        seen={start}
        for _ in V:
            seen |= {j for i,j in E if i in seen}
        if seen != V:return False
    return True


def main():
    masks=[]
    for mask in range(1,256):
        E=[e for i,e in enumerate(edges) if mask>>i&1]
        if strongly_connected(E) and any(sum(i==v for i,j in E)>1 for v in range(4)):
            masks.append(mask)
    minimal=[m for m in masks if not any(k != m and k&m == k for k in masks)]
    out=[]
    for mask in minimal:
        E=[e for i,e in enumerate(edges) if mask>>i&1]
        M=[[2**vertices[i][0]*f[j][s]-3*f[i][s] for s in range(3)]+[-1] for i,j in E]
        g=0
        for rows in combinations(M,4):g=gcd(g,int(determinant(rows)))
        possible=[]
        if g:
            for p in factor(abs(g)):
                if p>=5 and rank_mod(M,p)==rank_mod([row[:3] for row in M],p):possible.append(p)
        a.need(g>0 and g&(g-1)==0,'each minimal branched graph forces k=0 at every odd prime')
        a.need(not possible,'no exceptional odd prime')
        types=sorted({i for i,j in E}|{j for i,j in E})
        base_gcd=0
        for ii in combinations(types,3):
            base_gcd=gcd(base_gcd,int(determinant([[1,2**sum(vertices[i]),3+2**vertices[i][0]] for i in ii])))
        a.need(base_gcd>0 and base_gcd&(base_gcd-1)==0,'three independent moment/carry rows at every odd prime')
        out.append(dict(edges=[vertices[i]+(vertices[j][1],) for i,j in E],matrix=M,
                        gcd_augmented_minors=g,base_gcd=base_gcd,possible_primes=possible))
    a.need(len(masks)==21 and len(minimal)==8,'complete binary pair-graph enumeration')
    patterns=[(1,1,1,2),(1,1,2,1),(1,1,2,2),(2,1,1,1)]
    matrix3=[]
    for pat in patterns:
        u,v=pat[:3],pat[1:]
        matrix3.append([2**pat[0]-3,2**pat[0]*2**sum(v)-3*2**sum(u),2**pat[0]*a.carry(v)-3*a.carry(u),-1])
    a.need(determinant(matrix3)==-512,'three-letter local saturation certificate')
    # Ordinary integer open realization, kept explicitly distinct from closure.
    word=tuple(map(int,'211121122'));A=sum(word)
    x=((2**A-a.carry(word))*pow(3**len(word),-1,2**(A+1)))%2**(A+1)
    states=[F(x)]
    for e in word:states.append((3*states[-1]+1)/2**e)
    a.need(all(z.denominator==1 and z.numerator%2 for z in states),'ordinary open states')
    columns=[[1,2**sum(word[i:i+3]),a.carry(word[i:i+3]),int(states[i])] for i in range(len(word)-2)]
    gg=0
    for rows in combinations(columns,4):gg=gcd(gg,int(determinant(rows)))
    a.need(gg>0 and gg&(gg-1)==0,'open-window primitive lattice saturation')
    a.need(states[-1]!=states[0],'open witness is not a cycle')
    pair_columns=[[1,2**sum(word[i:i+2]),a.carry(word[i:i+2]),int(states[i])] for i in range(len(word)-1)]
    pair_gcd=0
    for rows in combinations(pair_columns,4):pair_gcd=gcd(pair_gcd,int(determinant(rows)))
    pair_face=[int(states[i]) for i in range(len(word)-1) if word[i:i+2]==(2,1)]
    a.need(pair_gcd==64 and pair_face==[10217,25865],'full lattice and exposed-face witness')
    a.need(pair_face[0]<10219<pair_face[1] and (10219-pair_face[0])%3!=0 and (pair_face[1]-pair_face[0])%3==0,'no positive dyadic representation on this face')
    # Strictly positive dyadic points in the projected three-letter hull.
    types=list(product((1,2),repeat=3))
    generated=[]
    for target,nums in [((1,2,1),(12,142,1,1,97,1,1,1)),((1,3,1),(4,4,4,4,4,156,71,9))]:
        al=[F(n,256) for n in nums]
        a.need(min(al)>0 and sum(al)==1,'all eight donor types positive')
        a.need(sum(z*2**sum(t) for z,t in zip(al,types))==2**sum(target),'three-letter power moment')
        a.need(sum(z*a.carry(t) for z,t in zip(al,types))==a.carry(target),'three-letter literal carry')
        generated.append(dict(target=target,types=types,alpha=al))
    E=tuple(map(int,'12211121122'));Fword=tuple(map(int,'1222'))
    native_word=Fword*3+E+Fword*2+E;native_class=a.cls(native_word)
    native_states=a.orbit(native_word,k=native_class)
    donor_phases=[min((i for i in range(len(native_word)) if a.block(native_word,i,0,3)==t),key=lambda i:native_states[i]) for t in types]
    for record in generated:
        weights=record['alpha'];target=record['target']
        y=sum(t*native_states[i] for t,i in zip(weights,donor_phases));path=[y]
        for e in target:path.append((3*path[-1]+native_class)/2**e)
        beta=[t*F(2**sum(u),2**sum(target)) for t,u in zip(weights,types)]
        a.need(sum(beta)==1 and sum(t*native_states[(i+3)%len(native_word)] for t,i in zip(beta,donor_phases))==path[-1],'actual one-source local packet endpoint')
        a.need(max(path)<max(native_states),'local complete native peaks')
        record['native_test']=dict(word=native_word,k=native_class,phases=donor_phases,anchor=y,path=path,source_max=max(native_states))
    a.need([r['native_test']['anchor'].denominator for r in generated]==[2,4],'these dyadic native anchors do not supply closure')
    result=dict(strong_branched_graphs=len(masks),minimal_graphs=len(minimal),graphs=out,
                three_letter=dict(patterns=patterns,matrix=matrix3,det=-512),
                ordinary_open=dict(word=word,states=states,gcd_maximal_minors=gg),
                face_failure=dict(pair_gcd=pair_gcd,face_states=pair_face,target=10219),projected_interior=generated)
    a.write_json("lattice", result)
    print('Eight minimal pair graphs, three-letter determinant, ordinary open window, and both interior packets checked exactly.')


if __name__ == '__main__':main()
