#!/usr/bin/env python3
"""Exact one-defect baseline scan and fixed-K domain audit.

Exit 0 iff the baseline box holds no positive integral fixed point; exit 2
otherwise (the hits are printed and written to --output)."""
import argparse,json

def require(condition, message):
    if not condition:
        raise ValueError(message)

def rho(w):
    q=len(w);E=0;s=0
    for i,e in enumerate(w):
        s += 3**(q-1-i) * 2**E
        E += e
    return s

def circuit(k,h):
    require(k>=1 and h>=1, 'circuit parameters must be positive')
    return [1]*(k-1)+[h+1]

def cfg(m,k,h,kap,eta,b0):
    kp=k+kap;hp=h+eta
    if not (m>=2 and k>=1 and h>=1 and kp>=1 and hp>=1 and 1<=b0<=m and (kap,eta)!=(0,0)):
        return None
    C=circuit(k,h);Cp=circuit(kp,hp)
    w=C*(b0-1)+Cp+C*(m-b0)
    K=m*k+kap;A=m*(k+h)+kap+eta
    require(len(w)==K and sum(w)==A, 'word/cell mismatch')
    D=2**A-3**K;S=rho(w)
    # repaired display from filed route
    DC=2**(k+h)-3**k
    rhs=(3**k-2**k)*(2**((b0-1)*(k+h))*3**((m-b0+1)*k+kap)-3**(m*k+kap))
    rhs += DC*(3**(k+kap)-2**(k+kap))*2**((b0-1)*(k+h))*3**((m-b0)*k)
    rhs += (3**k-2**k)*2**((b0-1)*(k+h)+k+kap+h+eta)*(2**((m-b0)*(k+h))-3**((m-b0)*k))
    require(DC*S==rhs, 'six-monomial display mismatch')
    return dict(m=m,k=k,h=h,kappa=kap,eta=eta,b0=b0,K=K,A=A,Delta=D,S=S,integral=(D!=0 and S%D==0),n=(S//D if D and S%D==0 else None),word=w)

def main():
    ap=argparse.ArgumentParser();
    ap.add_argument('--baseline-m-max',type=int,choices=[8],required=True)
    ap.add_argument('--baseline-k-max',type=int,choices=[6],required=True)
    ap.add_argument('--baseline-h-max',type=int,choices=[6],required=True)
    ap.add_argument('--baseline-defect-max',type=int,choices=[4],required=True)
    ap.add_argument('--infinite-witness-h-max',type=int,choices=range(1,1001),required=True)
    ap.add_argument('--output',required=True)
    a=ap.parse_args();count=0;hits=[];display=0
    R=range(-a.baseline_defect_max,a.baseline_defect_max+1)
    for m in range(2,a.baseline_m_max+1):
      for k in range(1,a.baseline_k_max+1):
       for h in range(1,a.baseline_h_max+1):
        for kap in R:
         for eta in R:
          for b0 in range(1,m+1):
           z=cfg(m,k,h,kap,eta,b0)
           if z is None or z['Delta']<=0:continue
           count+=1;display+=1
           if z['integral'] and z['n']>0:hits.append(z)
    # Infinite valid family at fixed K=3: m=2,k=1,kappa=1,eta=0,b0=1,h arbitrary >=1.
    inf=[]
    for h in range(1,a.infinite_witness_h_max+1):
        z=cfg(2,1,h,1,0,1)
        require(z and z['K']==3 and z['Delta']>0, 'fixed-K family mismatch')
        inf.append(dict(h=h,K=z['K'],A=z['A'],Delta=str(z['Delta']),primitive=(len(z['word'])==3 and len(set(z['word']))>1)))
    twin=cfg(2,4,1,-1,2,2)
    require(twin['word']==[1,1,1,2,1,1,4] and twin['K']==7 and twin['A']==11 and twin['Delta']==-139 and twin['integral'] and twin['n']==-17, 'twin fixture mismatch')
    require(count==52921 and display==52921, 'baseline coverage mismatch')
    require(all(row['primitive'] for row in inf), 'fixed-K family not primitive')
    out=dict(baseline=dict(configs=count,repaired_display_exact=display,positive_integral_hits=len(hits),hits=hits[:10]),infinite_K3_family=dict(formula='m=2,k=1,kappa=1,eta=0,b0=1,h>=1; K=3,A=3+2h,Delta=2^(3+2h)-27>0',checked_h_1_through=a.infinite_witness_h_max,rows=inf),twin=dict(params=[2,4,1,-1,2,2],word=twin['word'],K=twin['K'],A=twin['A'],Delta=twin['Delta'],S=twin['S'],S_over_Delta=twin['n'],mirrored_minimum=-twin['n']))
    json.dump(out,open(a.output,'w'),indent=2)
    print(json.dumps({"baseline_configs":count,"positive_integral_hits":len(hits),"infinite_family_checked":len(inf),"twin":out['twin']}))
    # exit 0 only when the baseline box holds no positive integral fixed point
    return 0 if not hits else 2
if __name__=='__main__':raise SystemExit(main())
