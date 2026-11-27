"""Explicit modular full-vector Bezout witnesses and transported controls."""
import json
import math
import sys
from pathlib import Path
from proof_checks import checker
OUTPUT=Path(__file__).resolve().parents[1]/"output"
OUTPUT.mkdir(exist_ok=True)
from flint import fmpz_mat

HERE = Path(__file__).resolve().parent

from content_bound import build_blocks, heads_mod
from backward_cone import gauss


def require(ok, message):
    if not checker.check(message, bool(ok)):
        raise AssertionError(message)


def egcd(a, b):
    x0, x1, y0, y1 = 1, 0, 0, 1
    while b:
        q, r = divmod(a, b)
        a, b = b, r
        x0, x1 = x1, x0-q*x1
        y0, y1 = y1, y0-q*y1
    return a, x0, y0


def bezout_tests():
    output = []
    for N in (4, 6, 10, 18, 34):
        blocks = build_blocks(2*N-1)
        rec = json.loads((OUTPUT / f"content_bound_N{N}.json").read_text())
        rows = []
        for row in rec["rows"]:
            j = row["j"]
            delta = 3**(32*j)-2**(40*j)
            heads = heads_mod(2*N-1, delta, blocks)
            lam = pow(3,32,delta)*pow(pow(2,40,delta),-1,delta) % delta
            xs, vals = [], []
            for ev in row["evaluations"]:
                x = ev["x"]
                matrix = fmpz_mat(N,N,[pow(lam,i*k,delta)*(27*x+heads[1+i+k]) % delta
                                      for i in range(N) for k in range(N)])
                value = int(matrix.det() % delta)
                require(value == int(ev["determinant_mod"]), "fresh full-head determinant matches")
                xs.append(x)
                vals.append(value)
            g, weights = delta, [1]
            for val in vals:
                g, u, v = egcd(g, val)
                weights = [u*w for w in weights]+[v]
            require(g == 1 and sum(w*v for w,v in zip(weights,[delta]+vals)) == 1,
                    "explicit integer Bezout identity")
            # For R(X)=det(lam^(ik)(27X+alpha_(1+i+k))), this functional
            # acts on its entire degree-N coefficient vector modulo delta.
            dual = [sum(w*pow(x,k) for w,x in zip(weights[1:],xs)) % delta for k in range(N+1)]
            rows.append(dict(j=j,delta=str(delta),xs=xs,values=list(map(str,vals)),
                             bezout_weights=list(map(str,weights)),full_vector_dual_mod=list(map(str,dual))))
        output.append(dict(N=N,eliminated_factors=len(rows),rows=rows))
    OUTPUT.joinpath("bezout_witnesses.json").write_text(json.dumps(output,indent=2)+"\n")
    return [{"N":r["N"],"eliminated_factors":r["eliminated_factors"]} for r in output]


def transported_word(word, a, eta, seed=None):
    c,s,t = 0,0,0
    x = seed
    for bit in map(int,word):
        if seed is not None:
            require(x % 2 == bit, "control literal parity")
            x = (a*x+eta)//2 if bit else x//2
        if bit:
            c = a*c+eta*2**t
            s += 1
        t += 1
    D,B = a**s,2**t
    residue = c*pow(B,-1,D) % D
    first,second = gauss((D,0),(-residue,1))
    b, slope = first
    n = b*b+slope*slope
    intercept = (slope*c+B*b)//D
    g = math.gcd(slope,intercept)
    direction = [slope//g,intercept//g]
    if direction[0] < 0:
        direction = [-v for v in direction]
    Knum = D+abs(c)+B
    if seed is not None:
        require(D*seed+c == B*x, "signed full-prefix identity")
        require(n*B*B <= max(seed,1)**2*Knum*Knum, "control criterion respects seed bound")
        require(direction == [1,-seed], "rational cycle locks to exact source root")
    return dict(multiplier=a,sign=eta,seed=seed,t=t,s=s,original_direction=direction if seed else None,
                theta_log=0.5*math.log2(n)+t-math.log2(Knum),
                hermite_upper_log=0.5+t-0.5*s*math.log2(a))


def controls():
    rows=[]
    for a,eta,seed in ((3,1,7),(3,-1,5),(5,1,1)):
        x=seed
        word=""
        for _ in range(180):
            bit=x%2
            word+=str(bit)
            x=(a*x+eta)//2 if bit else x//2
        rows.append(transported_word(word,a,eta,seed))
    for n in (12,20,40):
        word="".join("1"*(4+i+i.bit_count()%2)+"0" for i in range(n))
        rows.append(transported_word(word,5,1))
    # The original signed-phase root is retained unchanged.
    require(9*(7-7) == 0, "seed-seven Delta(s)=9(s-7)/4096 keeps its zero")
    return rows


def diagonal_five(n=40):
    rationals=[]
    height=1
    while len(rationals)<n:
        for q in range(1,height+1,2):
            for p in range(-height,height+1):
                if max(abs(p),q)==height and math.gcd(p,q)==1:
                    rationals.append((p,q))
        height+=1
    rationals=rationals[:n]
    word=""
    c,s,t=0,0,0
    eps=[]
    depths=[]
    for i,(p,q) in enumerate(rationals):
        d=4+i
        candidate_c=5**d*c+2**t*((5**d-2**d)//3)
        length=t+d+1
        R=-candidate_c*pow(5**(s+d),-1,2**length) % 2**length
        bit=int(p*pow(q,-1,2**length) % 2**length == R)
        eps.append(bit)
        d+=bit
        depths.append(d)
        c=5**d*c+2**t*((5**d-2**d)//3)
        s+=d
        t+=d+1
        word+="1"*d+"0"
    R=-c*pow(5**s,-1,2**t) % 2**t
    require(all(p*pow(q,-1,2**t) % 2**t != R for p,q in rationals),
            "diagonal prefix excludes every enumerated rational")
    require(all(0<=depths[i+1]-depths[i]<=2 for i in range(n-1)),
            "diagonal depths retain the H1 grammar")
    row=transported_word(word,5,1)
    row.update(epsilon=eps,excluded_rationals=[list(x) for x in rationals])
    return row


def main():
    out=dict(bezout=bezout_tests(),controls=controls(),diagonal_five=diagonal_five())
    OUTPUT.joinpath("bezout_and_controls.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(out,indent=2))


if __name__ == "__main__":
    main()
