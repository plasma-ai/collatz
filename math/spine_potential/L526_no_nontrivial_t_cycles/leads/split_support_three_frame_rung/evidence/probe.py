#!/usr/bin/env python3
"""Exact bounded census for non-adjacent three-unit seam support."""
from __future__ import annotations
import argparse, itertools, json, math, signal, time
from collections import Counter
from pathlib import Path

CF=[1,1,1,2,2,3,1,5,2,23,2,2,1,1,55]

def convergents():
    out=[]; pm2,pm1=0,1; qm2,qm1=1,0
    for a in CF:
        p=a*pm1+pm2; q=a*qm1+qm2; out.append((p,q)); pm2,pm1=pm1,p; qm2,qm1=qm1,q
    return out
CONV=convergents()
WORDS=[(1,),(2,)]
for j in range(2,len(CF)): WORDS.append(WORDS[j-1]*CF[j]+WORDS[j-2])

def rho(w):
    a=0; t=1
    for e in w: a=3*a+t; t<<=e
    return a

def strip(c):
    v2=v3=0
    while c and c%2==0: c//=2;v2+=1
    while c and c%3==0: c//=3;v3+=1
    return c,v2,v3

def valid(w,seams,signs):
    delta={}
    for s,d in zip(seams,signs):
        delta[s-1]=delta.get(s-1,0)+d;delta[s]=delta.get(s,0)-d
    return all(w[i]+x>0 for i,x in delta.items())
def moved(w,seams,signs):
    z=list(w)
    for s,d in zip(seams,signs):z[s-1]+=d;z[s]-=d
    return z

def term_single(E,q,s,d):
    return ((1 if d>0 else -1), E[s] if d>0 else E[s]-1, q-1-s)

def value(term):
    c,v,b=term
    return c*(1<<v)*3**b

def normalized_certificate(p,q,pp,qp,D,U,terms):
    # fix the base lattice shift at zero; relative shifts -1,0,1 are complete
    # for this pre-registered finite sharpening.
    raw=[(((-1)**(CONV.index((p,q)))),p+pp-2,0)]
    raw += [(c*U,v,b) for c,v,b in terms]
    best=None
    for ks in itertools.product((-1,0,1),repeat=len(terms)):
        sh=[raw[0]]+[(co,v+k*p,b-k*q) for (co,v,b),k in zip(raw[1:],ks)]
        m2=min(v for _,v,_ in sh);m3=min(b for _,_,b in sh)
        cp=sum(co*(1<<(v-m2))*3**(b-m3) for co,v,b in sh)
        if 0<abs(cp)<abs(D):
            cand=(abs(cp),ks,m2,m3)
            if best is None or cand<best:best=cand
    return best

def census(j, deadline, skip_f2=False):
    if time.monotonic()>deadline: raise TimeoutError('pre-level timeout')
    p,q=CONV[j];pp,qp=CONV[j-1];w=WORDS[j]
    assert len(w)==q and sum(w)==p
    E=[0]
    for x in w:E.append(E[-1]+x)
    D=(1<<p)-3**q;U=(1<<pp)-3**qp;M=abs(D);base=rho(w)
    assert (base*U-rho(WORDS[j-1])*D)==(-1)**j*(1<<(p+pp-2))
    stats={
      'j':j,'p':p,'q':q,'D_sign':1 if D>0 else -1,
      'F1_formal':0,'F1_valid':0,'F1_identity_fail':0,'F1_hits':0,
      'F1_dominance_ge2':0,'F1_dominance_budget':0,'F1_transport_closed':0,
      'F1_dominance_transport_closed':0,'F1_resisting':0,
      'F2_formal':0,'F2_valid':0,'F2_identity_fail':0,'F2_hits':0,
      'F2_near_sites':0,'F2_near_pairs':0,
    }
    coeff=Counter(); valgaps=Counter(); near_gaps=Counter(); shift_patterns=Counter(); hit_rows=[]
    sterm={(s,d):term_single(E,q,s,d) for s in range(1,q) for d in (1,-1)}
    sval={(s,d):value(sterm[(s,d)]) for s in range(1,q) for d in (1,-1)}
    allowed={s:tuple(d for d in (1,-1) if valid(w,(s,),(d,))) for s in range(1,q)}
    direct_checks={'F1':0,'F2':0}
    # F1: the unique adjacent pair r,r+1 plus an isolated singleton t.
    for r in range(1,q-2):
      for t in range(1,q):
        if t in (r-1,r,r+1,r+2):continue
        for signs in itertools.product((1,-1),repeat=3):
          stats['F1_formal']+=1
          seams=(r,r+1,t)
          if not valid(w,seams,signs):continue
          stats['F1_valid']+=1
          d0,d1,dt=signs
          a=2 if d0>0 else -1; b=2 if d1>0 else -1
          c=3*a+(1<<w[r])*b
          cs,v2,v3=strip(c)
          pair=(cs,E[r]-1+v2,q-r-2+v3)
          single=sterm[(t,dt)]
          terms=(pair,single)
          defect=sum(value(x) for x in terms)
          # independent direct changed-summand computation from the moved heights.
          direct=0
          for s,d in zip(seams,signs):
            direct += ((1 if d>0 else -1)*(1<<(E[s] if d>0 else E[s]-1))*3**(q-1-s))
          if defect!=direct:stats['F1_identity_fail']+=1
          if direct_checks['F1']<64:
            if rho(moved(w,seams,signs))-base!=direct:stats['F1_identity_fail']+=1
            direct_checks['F1']+=1
          if (base+direct)%M==0:
            stats['F1_hits']+=1
            if len(hit_rows)<20:hit_rows.append({'family':'F1','j':j,'seams':seams,'signs':signs,'rho':base+direct})
          v1=abs(value(pair));v2abs=abs(value(single));hi=max(v1,v2abs);lo=min(v1,v2abs)
          dom=hi>=2*lo
          if dom:stats['F1_dominance_ge2']+=1
          dominant=pair if v1>=v2abs else single
          budget=abs(dominant[0]*U)<3**qp
          if dom and budget:stats['F1_dominance_budget']+=1
          cert=normalized_certificate(p,q,pp,qp,D,U,list(terms))
          if cert:
            stats['F1_transport_closed']+=1
            shift_patterns[(('L' if t<r else 'R'),tuple(cert[1]),dom)]+=1
          if dom and budget and cert:stats['F1_dominance_transport_closed']+=1
          if not dom:stats['F1_resisting']+=1
          coeff[(pair[0],single[0])]+=1
          valgaps[(pair[1]-single[1],pair[2]-single[2])]+=1
      if r%64==0 and time.monotonic()>deadline:raise TimeoutError(f'F1 timeout r={r}')
    # F2: no adjacent seams in the fixed-cut interior convention.
    if not skip_f2:
     for s1 in range(1,q-4):
       for s2 in range(s1+2,q-2):
        for s3 in range(s2+2,q):
         seams=(s1,s2,s3)
         for signs in itertools.product((1,-1),repeat=3):
           stats['F2_formal']+=1
           if not valid(w,seams,signs):continue
           stats['F2_valid']+=1
           terms=[sterm[(s,d)] for s,d in zip(seams,signs)]
           vals=[sval[(s,d)] for s,d in zip(seams,signs)]
           defect=sum(vals);direct=defect
           if direct_checks['F2']<64:
             if rho(moved(w,seams,signs))-base!=direct:stats['F2_identity_fail']+=1
             direct_checks['F2']+=1
           if (base+direct)%M==0:
             stats['F2_hits']+=1
             if len(hit_rows)<20:hit_rows.append({'family':'F2','j':j,'seams':seams,'signs':signs,'rho':base+direct})
           near=False
           for a,b in itertools.combinations(range(3),2):
             if terms[a][0]*terms[b][0]>=0:continue
             va,vb=abs(vals[a]),abs(vals[b])
             if va<=2*vb and vb<=2*va:
               near=True;stats['F2_near_pairs']+=1
               near_gaps[(seams[b]-seams[a],)]+=1
           if near:stats['F2_near_sites']+=1
         if (stats['F2_formal']&((1<<18)-1))==0 and time.monotonic()>deadline:raise TimeoutError(f'F2 timeout formal={stats["F2_formal"]}')
    stats['direct_word_identity_checks']=direct_checks
    stats['F1_dominance_fraction']=[stats['F1_dominance_ge2'],stats['F1_valid']]
    stats['F1_transport_fraction']=[stats['F1_transport_closed'],stats['F1_valid']]
    stats['F1_dominance_transport_fraction']=[stats['F1_dominance_transport_closed'],stats['F1_valid']]
    stats['F2_near_fraction']=[stats['F2_near_sites'],stats['F2_valid']]
    stats['F1_shift_patterns']=[{'singleton_side':k[0],'shifts':list(k[1]),'dominant':k[2],'count':v} for k,v in shift_patterns.most_common()]
    stats['pair_coefficients']=[{'pair_c':k[0],'singleton_c':k[1],'count':v} for k,v in sorted(coeff.items())]
    stats['top_valuation_gaps']=[{'dV':k[0],'dB':k[1],'count':v} for k,v in valgaps.most_common(20)]
    stats['top_near_position_gaps']=[{'gap':k[0],'count':v,'equals_qprev':k[0]==qp} for k,v in near_gaps.most_common(20)]
    stats['hits']=hit_rows
    return stats

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--min-j',type=int,default=5);ap.add_argument('--max-j',type=int,default=5);ap.add_argument('--timeout-seconds',type=int,default=180);ap.add_argument('--skip-f2',action='store_true');ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
 if not(5<=a.min_j<=a.max_j<=8):raise SystemExit('range must be within 5..8')
 signal.signal(signal.SIGALRM,lambda *_:(_ for _ in()).throw(TimeoutError('alarm')));signal.alarm(a.timeout_seconds)
 a.out.mkdir(parents=True,exist_ok=True);deadline=time.monotonic()+a.timeout_seconds
 rows=[]
 for j in range(a.min_j,a.max_j+1):
  r=census(j,deadline,a.skip_f2);rows.append(r);(a.out/f'j{j}.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({k:r[k] for k in r if isinstance(r[k],(int,str))},sort_keys=True),flush=True)
 out={'arithmetic':'Python arbitrary-precision integers; no float decisions','range':[a.min_j,a.max_j],'rows':rows}
 (a.out/'result.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
