"""Finite first test of the open initial bound L10335 and exact binary lifts.

The universal contraction is proved in L10328; no universal initial
inequality follows from this finite box. Equality in the ratio occurs
on a no-lift step, with strict improvement on a lift.
"""
from fractions import Fraction as F


def need(test,message):
    if not test:
        raise ValueError(message)


def check():
    amax, bmax, emax = 64, 256, 16
    powers=[3**j for j in range(5*bmax+10*amax+100)]
    best=F(0);arg=None;checked=0;failures=[];lifts=0;no_lifts=0
    samples=[]
    for a in range(1,amax+1):
        for b in range(1,bmax+1):
            c=max(1,2*a-b+1);d=b+c-2*a
            q=powers[a+b+2]
            for e in range(2,emax+1):
                for f in range(2,emax+1):
                    C=powers[b+1]*((1 << (e-1))-1)+((1 << (f-1))-1)*(1 << (b+e))
                    M=1 << (b+c+e+f)
                    v=-C*pow(q,-1,M) % M
                    w,rem=divmod(q*v+C,M)
                    need(v>0 and w>0 and rem==0,'positive source solution')
                    J=F(powers[5*d]*w**3,(1 << (5*d))*v**10)
                    checked+=1
                    if J>best:
                        best=J;arg=[a,b,c,e,f,v,w]
                    if J>1 and len(failures)<10:
                        failures.append([a,b,c,e,f,v,w,str(J)])
                    # Independent residue and exact ratio checks on a sparse,
                    # deterministic sample (not every parameter in the box).
                    if a in (1,2,7,16,32,64) and b in (1,3,7,31,127,256) and e in (2,3,emax) and f in (2,3,emax):
                        for shift in range(8):
                            vv=v+(M if w%2 else 0)
                            ww=(w+q*(w%2))//2
                            MM=2*M
                            need(vv == -C*pow(q,-1,MM) % MM,'binary lift')
                            JJ=F(powers[5*(d+1)]*ww**3,(1 << (5*(d+1)))*vv**10)
                            need(256*JJ<=243*J,'Lyapunov bound')
                            if w%2:
                                need(256*JJ<243*J,'strict at a lift')
                                lifts+=1
                            else:
                                need(256*JJ==243*J,'equality at no lift')
                                no_lifts+=1
                            v,w,M,J,d=vv,ww,MM,JJ,d+1
                        # d must not be carried into the next f.
                        d=b+c-2*a
    out=dict(initial_domain=dict(a=[1,amax],b=[1,bmax],e=[2,emax],f=[2,emax],
                                 c='max(1,2*a-b+1)'),checked=checked,
             maximum=str(best),argmax=arg,failures=failures,
             sampled_lifts=lifts,sampled_no_lifts=no_lifts)
    need(not failures, f'initial supplier counterexamples: {failures}')
    need(checked == 3686400, 'complete initial-energy box')
    need(best == F(646866, 41426511213649), 'initial-energy maximum')
    need(arg == [1,2,1,2,2,23,44], 'initial-energy maximizing tuple')
    need(lifts == 1293 and no_lifts == 1299, 'sampled extension coverage')
    return out
