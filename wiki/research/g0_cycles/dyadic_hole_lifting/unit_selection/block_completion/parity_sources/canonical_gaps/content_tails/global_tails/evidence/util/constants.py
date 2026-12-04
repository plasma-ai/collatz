"""First tests of global three-term constant and peak-reference bounds."""
import json
from itertools import product
from pathlib import Path
import gmpy2 as g
from gmpy2 import mpq, mpz
from window_probe import ASSETS, OUTPUT, build, need, lg


def constant_test():
    result=dict(words=0,zero_leading=0,nonzero_constants=0,max_log_constant=0,examples=[])
    # Complete finite domain: all 1..5-row words over exponents 1..4,
    # endpoint-supported two/three-term forms with all coefficients <=8.
    for length in range(1,6):
        for w in product(range(1,5),repeat=length):
            result['words']+=1
            P,C,A=[mpq(1)],[mpq(0)],[0]
            for a in w:
                P.append(3*P[-1]/(1<<a))
                C.append((3*C[-1]+1)/(1<<a))
                A.append(A[-1]+a)
            for j in range(length):
                for c0,cj in product(range(-8,9),repeat=2):
                    if not c0 or (j and not cj) or (not j and cj):
                        continue
                    cl=-(c0+cj*P[j])/P[-1]
                    if not cl or cl.denominator!=1 or abs(cl)>8:
                        continue
                    cl=int(cl)
                    coeffs=[c0,cl] if not j else [c0,cj,cl]
                    B=max(abs(c) for c in coeffs)
                    b=max(1,(B-1).bit_length())
                    if j:
                        need(A[-1]-A[j]<=b,'last gap forced short')
                        H=cj*(mpz(1)<<(A[-1]-A[j]))+cl*mpz(3)**(length-j)
                        need(H!=0,'zero leading cannot have zero terminal pair')
                        need(A[-1]<=abs(H).bit_length()-1,'first power of two divides terminal pair')
                        # Avoid floating-point bounds: 2^S <= 2B*3^b.
                        need(mpz(1)<<A[-1] <= 2*B*mpz(3)**b,'zero-leading span bound')
                    else:
                        need(A[-1]<=b,'two-term zero-leading span')
                    const=cj*C[j]+cl*C[-1]
                    need(const.denominator==1,'formal constant is an integer')
                    need(abs(const)<=mpz(1)<<(3*b+3),'global constant bound')
                    result['zero_leading']+=1
                    if const:
                        result['nonzero_constants']+=1
                        result['max_log_constant']=max(result['max_log_constant'],lg(const))
                        if len(result['examples'])<6:
                            result['examples'].append(dict(word=w,j=j,coefficients=coeffs,constant=str(const),b=b,S=A[-1]))
    return result


def peak_test(K,seed):
    w=json.loads((ASSETS/f'word_{K}_{seed}.json').read_text())
    D,n,hs=build(w)
    E=sum(w)
    ell=1 if K%2 else 2
    r=(E%6 or 6) if ell==1 else 2+(E-2)%6
    mc=(K-ell)//2-(E-r)//6
    peak=4*mc
    # Avoid cancellation of huge rational states: propagate affine offsets
    # directly backward through climb and forward through descent/closing.
    cs={peak:mpq(0)}
    ps={peak:mpq(1)}
    for t in range(peak-1,-1,-1):
        cs[t]=((1<<w[t])*cs[t+1]-1)/3
        ps[t]=(1<<w[t])*ps[t+1]/3
    for t in range(peak,K-1):
        cs[t+1]=(3*cs[t]+1)/(1<<w[t])
        ps[t+1]=3*ps[t]/(1<<w[t])
    need(all(mpq(n[t],D)==ps[t]*mpq(n[peak],D)+cs[t] for t in range(K)),'two-sided peak identity')
    need(all(abs(cs[t])<=64 for t in range(peak)),'climb backward uniform constant')
    need(all(abs(cs[t])<=4 for t in range(peak,K)),'descent forward uniform constant')
    bad16=next((t for t in range(peak) if abs(cs[t])>16),None)
    return dict(K=K,input=seed,rows=K,max_climb_offset=float(max(abs(cs[t]) for t in range(peak))),
                max_descent_offset=float(max(abs(cs[t]) for t in range(peak,K))),
                bound16_counterexample=None if bad16 is None else dict(row=bad16,offset=str(cs[bad16])))


if __name__=='__main__':
    report=dict(constants=constant_test(),peak=[peak_test(15601,1),peak_test(15601,29)])
    (OUTPUT/'constants.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report),flush=True)
