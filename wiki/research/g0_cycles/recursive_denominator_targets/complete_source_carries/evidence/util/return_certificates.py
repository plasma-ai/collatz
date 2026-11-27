"""Exact replay of the new uniform return dictionary and its original charges."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import gcd
import json
import sys

HERE = Path(__file__).resolve().parents[1]/'output'
ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(Path(__file__).resolve().parent))
from return_dictionaries import data,decode,require,root,rank,values,rotations
from finite_atlases import S,merged_atlases,close_word

S1,S2,S4=S
Q=(1,1,1,3)
TAIL=(1,1,3,2)
P0=(1,1,1,3,2,1)
P1=(1,1,1,1,2,2,2,2,1)
V00=(1,1,1,4,1,2)
V10=(1,1,1,1,2,2,3,1,2)


def source(flag,r):
    return S1*flag+S2*r+S4


def target(flag,r):
    if r==0:
        return V10 if flag else V00
    return (P1 if flag else P0)+Q*(r-1)+TAIL


def certify(w,t):
    k,a,n,d=data(w)
    kt,at,nt,dt=data(t)
    require((kt,at,dt)==(k,a,d),'entire literal cell retained')
    require(486*nt==499*n+149*d,'complete-source numerator identity')
    gg=gcd(n,abs(d))
    gt=gcd(nt,abs(d))
    require(gt==gg*gcd(499,abs(d)//gg),'full gcd transport, no prime-power discarded')
    require(sum(e>1 for e in t)<sum(e>1 for e in w),'presented block charge')
    require(max(t)>2,'target is nontrivial')
    if d>0:
        require(rank(t)<rank(w),'original primitive rank')
        for h in (1,2,3):
            wh,th=w*h,t*h
            _,_,nh,dh=data(wh)
            nth=data(th)[2]
            require(486*nth==499*nh+149*dh,'full repeated divisor identity')
            gh=gcd(nh,dh)
            require(gcd(nth,dh)==gh*gcd(499,dh//gh),'full repeated gcd factor')
            require(rank(th)<rank(w),'repeat target charged to source root')
            rotations(wh,gh)
            rotations(th,gcd(nth,dh))


def uniform_checks():
    base=[]
    for flag in (0,1):
        for r in range(34):
            w,t=source(flag,r),target(flag,r)
            certify(w,t)
            if r<3:
                base.append({'flag':flag,'r':r,'source':w,'target':t,'source_data':data(w),'target_data':data(t)})
        # Both numerator families have characteristic roots 81 and 64 for r>=1.
        for r in range(1,9):
            sd=[data(source(flag,j)) for j in (r,r+1,r+2)]
            td=[data(target(flag,j)) for j in (r,r+1,r+2)]
            for coords in (sd,td):
                for col in (2,3):
                    require(coords[2][col]==145*coords[1][col]-5184*coords[0][col], 'two-exponential recurrence')
    tested=positive=0
    choices=list(product((0,1),range(4)))
    for m in range(1,4):
        for spec in product(choices,repeat=m):
            w=sum((source(*z) for z in spec),())
            t=sum((target(*z) for z in spec),())
            certify(w,t)
            tested+=1
            positive+=data(w)[3]>0
    return {'base_cases':base,'return_exponents_checked':list(range(34)),
            'complete_concatenations_checked':tested,'positive_concatenations':positive}


def retained_classes():
    path=ROOT/'wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json'
    rows=[]
    repeats=0
    for cell in json.loads(path.read_text()):
        for row in cell['classes']:
            presented=tuple(row['source'])
            w=root(presented)
            h=len(presented)//len(w)
            repeats+=h>1
            hits=[]
            for j in range(len(w)):
                u=w[j:]+w[:j]
                k,a,n,d=data(u)
                t=decode(F(499*n+149*d,486),k,a)
                if t is None or max(t)<=2:
                    continue
                certify(u,t)
                uh,th=u*h,t*h
                nh,dh=data(uh)[2:]
                nth=data(th)[2]
                g=gcd(nh,dh)
                gt=gcd(nth,dh)
                require(gt==g*gcd(499,dh//g),'original retained presentation full gcd')
                require(rank(th)<rank(w),'original retained primitive charge')
                rotations(uh,g)
                rotations(th,gt)
                hits.append({'rotation':j,'target':t,'source_gcd':g,'target_gcd':gt,
                             'source_rank':list(map(str,rank(w))),'target_rank':list(map(str,rank(t)))})
            rows.append({'source':presented,'multiplicity':h,'hits':hits})
    require(len(rows)==206 and repeats==38,'entire retained L2445 first test')
    return {'classes':len(rows),'repeated_presentations':repeats,
            'admitted_classes':sum(bool(r['hits']) for r in rows),
            'exact_gcd_classes':sum(any(t['source_gcd']==t['target_gcd'] for t in r['hits']) for r in rows),
            'rows':rows}


def controls():
    controls=[(3,1,(2,)),(3,1,(2,2)),(3,-1,(1,)),(3,-1,(1,2)),
              (3,-1,(1,1,1,2,1,1,4)),(3,1,(1,)),(3,1,(1,2)),
              (3,1,(1,1,1,2,1,1,4)),(5,1,(1,4)),(5,1,(1,1,5)),(5,1,(1,3,3))]
    out=[]
    for q,c,w in controls:
        k,a,n,d=data(w,q,c)
        x=F(n,d)
        require(x.denominator==1,'native integral control')
        xs=[]
        for e in w:
            xs.append(int(x))
            z=q*x+c
            require(z.denominator==1 and z!=0,'native nonzero numerator')
            zz=abs(int(z));v=(zz & -zz).bit_length()-1
            require(v==e,'native exact valuation')
            x=z/2**e
        require(x==xs[0],'native complete closure')
        out.append({'multiplier':q,'forcing':c,'word':w,'states':xs})
    require(data((2,2))[2:]==(7,7),'excluded word22 boundary')
    require(all(data(w)[2]%7 for w in ((1,3),(3,1))),'word22 has no nonbinary full-gcd same-cell target')
    residue=486*data(V00,5)[2]-499*data(S4,5)[2]-149*data(S4,5)[3]
    require(residue!=0,'unit-three coefficient identity fails in multiplier-five control')
    return {'native_cycles':out,'multiplier_five_identity_residue':residue}


def balanced_sources():
    seeds=json.load(open(HERE/'return_dictionaries.json'))['solutions']
    atlases=merged_atlases(seeds)
    out=[]
    for m,b in ((17,48),(61,172),(105,296)):
        n1=2;n2=(4*m-b-3*n1)//2;n4=m-n1-n2
        left=[n1,n2,n4];rho=F(1);tokens=[]
        while sum(left):
            opts=[]
            for j in range(3):
                if left[j]:
                    k,a,_,_=data(S[j]);v=rho*F(2**a,3**k)
                    opts.append((max(v,1/v),j,v))
            _,j,rho=min(opts);tokens.append(j);left[j]-=1
        w=sum((S[j] for j in tokens),())
        require(root(w)==w,'primitive balanced first-test source')
        k,a,n,d=data(w);g=gcd(n,d);delta=d//g
        require(d>0,'positive complete balanced source')
        xs=values(w);idx=0;vs=[]
        for j,symbol in enumerate(tokens):
            prev_n=len(S[tokens[j-1]])-2
            x=xs[idx]
            t=(x-1)/(2*3**prev_n);h=(x+1)/8
            tt,hh=t*delta,h*delta
            require(tt.denominator==hh.denominator==1 and int(tt)%2 and int(hh)%2,'same-source integer quotients')
            vs.append({'index':idx,'previous_n':prev_n,'T':int(tt),'H':int(hh)})
            idx+=len(S[symbol])
        for j,v in enumerate(vs):
            nxt=vs[(j+1)%len(vs)]
            require(4*v['H']-3**v['previous_n']*v['T']==delta,'same-source first coupled row')
            require(9*v['H']-4**nxt['previous_n']*nxt['T']==delta,'same-source second coupled row')
        hits=[]
        for pp,atlas in atlases.items():
            answer=close_word(tuple(tokens),atlas)
            if answer is not None:
                state,t=answer;al,be=atlas[0][state]
                require(data(t)[:2]==(k,a) and data(t)[2]==al*n+be*d,'whole balanced source atlas identity')
                require(rank(t)<rank(w),'balanced original primitive charge')
                require(gcd(data(t)[2],d)==g*gcd(al.numerator,delta),'balanced full gcd factor')
                hits.append({'slope_class':pp,'state':state,'target':t})
        strong=all(v['T']>=5*delta and v['H']>=delta for v in vs)
        require(bool(hits),'balanced source has a first-tested atlas branch')
        if m>=61:
            require(strong,'large balanced controls satisfy the strong real source screen')
        rotations(w,g)
        require(all(tokens[j-1]==2 for j,c in enumerate(tokens) if c==0),'uniform enlarged return language')
        cut=(tokens.index(2)+1)%len(tokens)
        toks=tokens[cut:]+tokens[:cut]
        pp=0;parsed_source=();parsed_target=()
        while pp<len(toks):
            flag=int(toks[pp]==0)
            pp+=flag
            rr=0
            while pp<len(toks) and toks[pp]==1:
                rr+=1;pp+=1
            require(pp<len(toks) and toks[pp]==2,'unique enlarged-return parsing')
            pp+=1
            parsed_source+=source(flag,rr)
            parsed_target+=target(flag,rr)
        certify(parsed_source,parsed_target)
        out.append({'macro_counts':[n1,n2,n4],'tokens':tokens,'source':w,'K':k,'A':a,'N':n,'D':d,'G':g,'delta':delta,
                    'minimum':str(min(xs)),'minimum_t':str(F(min(v['T'] for v in vs),delta)),
                    'minimum_h':str(F(min(v['H'] for v in vs),delta)),
                    'strong_size':strong,'quotients':vs,'hits':hits,
                    'uniform_cut_macro_index':cut,'uniform_target':parsed_target})
    return out


def main():
    out={'uniform_dictionary':uniform_checks(),'retained':retained_classes(),
         'controls':controls(),'balanced':balanced_sources()}
    (HERE/'return_certificates.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'uniform_checks':{k:v for k,v in out['uniform_dictionary'].items() if k!='base_cases'},
                      'retained':{k:v for k,v in out['retained'].items() if k!='rows'},
                      'native_controls':len(out['controls']['native_cycles']),
                      'balanced':[{'K':r['K'],'A':r['A'],'G':r['G'],'strong_size':r['strong_size'],'atlas_hits':len(r['hits'])} for r in out['balanced']]},indent=2))


if __name__=='__main__':
    main()
