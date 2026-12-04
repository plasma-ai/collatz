"""Original-conductor source arithmetic and deterministic complete words."""
from itertools import product
from pathlib import Path
import json
import time
import gmpy2
from gmpy2 import mpz, mpq

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / 'output'
OUT.mkdir(exist_ok=True)
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
GT = HERE.parent.parent
OLD = GT / 'evidence/assets/near_critical_word.json'
NEW = GT / 'mixed_fibres/evidence/assets/complete_word.json'
ASSETS = HERE / 'assets'


def rearrangements():
    # Frozen actual windows of the retained two-fibre certificates. These
    # parameters avoid reading disposable regenerated cylinder output.
    result=[]
    for name,path,anchor,back,forward in (
        ('source15601',OLD,164,21,21),
        ('source190537',NEW,2,304,205),
    ):
        w=json.loads(path.read_text());K=len(w)
        protected={(anchor+j)%K for j in range(-back,forward)}
        h=w.index(1);protected|={h,(h+1)%K}
        free=[(anchor+j)%K for j in range(K) if (anchor+j)%K not in protected]
        for order in ('ascending','descending'):
            word=list(w)
            for j,e in zip(free,sorted((w[j] for j in free),reverse=order=='descending')):
                word[j]=e
            result.append((f'{name}_{order}',word))
        for fraction in (2,3,4,5):
            start=K//fraction
            j=next((start+k)%K for k in range(K)
                if (start+k)%K not in protected and (start+k+1)%K not in protected
                and w[(start+k)%K]!=w[(start+k+1)%K])
            word=list(w);word[j],word[(j+1)%K]=word[(j+1)%K],word[j]
            result.append((f'{name}_swap{fraction}',word))
    return result


def need(p, message):
    if not p:
        raise ArithmeticError(message)


def source_seed(w, p=3, c=1):
    # Horner has no per-step exponentiation of p and works on large words.
    D = (mpz(1) << sum(w)) - mpz(p) ** len(w)
    E = 0
    n = mpz(0)
    for e in w:
        n = p*n + (mpz(1) << E)
        E += e
    return D, c*n


def stream(w, D, n, p=3, c=1):
    n0 = n
    for i,e in enumerate(w):
        yield i,n
        z = p*n+c*D
        need(z % (mpz(1)<<e) == 0, 'nonintegral numerator transfer')
        n=z>>e
    need(n == n0, 'source did not close')


def exact_records(w, p=3):
    K=len(w)
    ans=[]
    for i in range(K):
        E=0
        pp=1
        for j in range(1,K):
            E+=w[(i-j)%K]
            pp*=p
            if (mpz(1)<<E) <= pp:
                break
        else:
            ans.append(i)
    return ans


def primitive(w):
    K=len(w)
    return all(K%d or list(w)!=list(w[:d])*(K//d) for d in range(1,K))


def record_census():
    rows=[]
    tested=0
    first_multiple=None
    first_nonminimum=None
    first_closeness_counterexample=None
    for K in range(2,10):
        for wt in product((1,2,3),repeat=K):
            if wt!=min(wt[i:]+wt[:i] for i in range(K)) or not primitive(wt):
                continue
            w=list(wt)
            D,n=source_seed(w)
            if D<=0:
                continue
            ns=[n for i,n in stream(w,D,n)]
            if min(ns)<=D or 4*sum(w)>=7*K:
                continue
            rec=exact_records(w)
            need(bool(rec),'no record')
            need(ns.index(min(ns)) in rec,'minimum is not record')
            # Every record has the sharper rational word-only cap.
            for i in rec:
                need(3*ns[i]<K*(mpz(1)<<sum(w)), 'record cap failed')
                theta=mpz(1)
                while 3*D*theta<=K*(mpz(1)<<sum(w)):
                    theta*=2
                precision=sum(w)+(K-1).bit_length()
                modulus=mpz(1)<<precision
                r=ns[i]*gmpy2.invert(D,modulus)%modulus
                need((r<theta)==(ns[i]%D==0),'finite precision detector')
            tested+=1
            row=dict(word=w,D=int(D),numerators=list(map(int,ns)),records=rec,minimum=ns.index(min(ns)))
            if len(rec)>1 and first_multiple is None:
                first_multiple=row
            if ns[rec[0]]!=min(ns) and first_nonminimum is None:
                first_nonminimum=row
            # False unwrapped record-closeness claim checked exactly via ratio.
            for i in rec:
                for j in rec:
                    if i>=j: continue
                    E=sum(w[i:j]); J=j-i
                    # S_j-S_i = log2(3^J/2^E).  Need magnitude < delta.
                    if not (mpz(3)**J*(mpz(1)<<sum(w)) > (mpz(1)<<E)*mpz(3)**K and mpz(3)**(J+K)<(mpz(1)<<(E+sum(w)))):
                        if first_closeness_counterexample is None:
                            first_closeness_counterexample=row
    rows=dict(tested=tested,first_multiple=first_multiple,first_nonminimum=first_nonminimum,
              unwrapped_closeness_counterexample=first_closeness_counterexample)
    print(json.dumps(rows),flush=True)
    (OUT/'records.json').write_text(json.dumps(rows,indent=2))


def blocks(w,ns,D,p,c):
    K=len(w);out=[]
    for s in range(K):
        if w[(s-1)%K]==1:continue
        k=1
        while w[(s+k-1)%K]==1:k+=1
        v=(p-2)*ns[s]+c*D
        need(v%(mpz(1)<<k)==0,'block numerator division')
        out.append(v>>k)
    return out
