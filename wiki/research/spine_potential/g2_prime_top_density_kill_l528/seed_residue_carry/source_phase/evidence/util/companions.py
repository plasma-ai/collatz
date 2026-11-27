"""First test of a whole-source repair of the local run-trimming rewrite.

Keep m=(3n-b)/4 fixed and transduce its parity stream from that of n.
The state A*x-B*y=C is exact; no local change of ordinary source is used.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


HERE = Path(__file__).resolve().parents[1]


from .checks import require as need


def T(n, a=3, b=1):
    return (a*n+b)//2 if n % 2 else n//2


def apply(n, word, a=3, b=1):
    for bit in word:
        need(n % 2 == bit, "word parity")
        n = T(n,a,b)
    return n


def first_depth(n,b):
    z = n+b
    if z == 0:
        return None
    return (abs(z) & -abs(z)).bit_length()-1


def trim_test():
    out = {}
    for b in (1,-1):
        count = 0
        for n in range(1, 2**14, 2):
            d = first_depth(n,b)
            if d is None or d < 2:
                continue
            x = apply(n,[1]*d,b=b)
            if x % 4:
                continue
            m = (3*n-b)//4
            need(4*m == 3*n-b and 0 < m < n, "trim source")
            z = apply(n,[1]*d+[0,0],b=b)
            zz = apply(m,[1]*(d-2)+[0,1],b=b)
            need(z == zz, "trim meeting")
            need(F(3**(d-1),2**d) / F(3**d,2**(d+2)) == F(4,3),
                 "trim potential price")
            count += 1
        out[str(b)] = count
    # A complete original prefix for which copying the local trim backwards
    # fails at its ternary guard.
    n = 411
    x = apply(n,[1,1,0])
    local = (3*x-1)//4
    pullback = F(8*local-5,9)
    need((x,local,pullback) == (463,347,F(2771,9)), "transport witness")
    z = apply(x,[1,1,1,1,0,0])
    need(z == apply(local,[1,1,0,1]) == 587, "local meeting")
    # Complete positive histories, not just their formal branches.
    lengths = {}
    for start in (411,463,347):
        x, length = start, 0
        while x != 1 and length < 10000:
            x = T(x)
            length += 1
        need(x == 1, "complete-history control")
        lengths[str(start)] = length
    return {"checked": out, "n": n, "x": 463, "local_m": local,
            "putative_original_m": str(pullback), "endpoint": z,
            "complete_stopping_lengths": lengths, "quinary_price_ratio": "4/5"}


def transduce(bits,b=1):
    need(bits[:2] == [1,1], "initial word must start 11")
    A,B,C = 1,3,2*b
    result, states = [], [(A,B,C)]
    for bit in bits[2:]:
        obit = (A*bit-C) % 2
        Ap, Bp = A*3**obit, B*3**bit
        Cp = F(3**(bit+obit)*C + b*Ap*bit - b*Bp*obit,2)
        need(Cp.denominator == 1, "integral transducer state")
        C = int(Cp)
        A,B = Ap,Bp
        while A % 3 == 0 and B % 3 == 0:
            need(C % 3 == 0, "primitive transducer state")
            A//=3; B//=3; C//=3
        result.append(obit)
        states.append((A,B,C))
    return result, states


def rational_orbit(n, length, b=1):
    out = []
    for _ in range(length):
        need(n.denominator % 2, "2-adic parity of rational")
        bit = n.numerator % 2
        out.append(bit)
        n = (3*n+b)/2 if bit else n/2
    return out, n


def controls():
    output = {}
    for d, n in ((2,F(-5)),(3,F(-19,11))):
        bits = ([1]*d+[0])*128
        m = (3*n-1)/4
        obits, states = transduce(bits)
        actual, last = rational_orbit(m,len(obits))
        need(obits == actual, "rational control parity")
        if d == 2:
            need(m == -4 and all(obits[i] == 1 for i in range(2,len(obits))),
                 "all-2 control output")
        else:
            need(m == F(-17,11), "all-3 companion")
            need(obits[6:18] == [0,0,1,1,0,0]*2, "all-3 output cycle")
        output[str(d)] = {"source": str(n), "companion": str(m),
                          "output_prefix": "".join(map(str,obits[:36])),
                          "final_A_bits": states[-1][0].bit_length(),
                          "final_B_bits": states[-1][1].bit_length(),
                          "final_C_bits": abs(states[-1][2]).bit_length()}
    return output


def fixtures():
    rows = json.loads((HERE/"assets/f_prefixes.json").read_text())
    out = []
    for row in rows:
        if "n" not in row:
            continue
        n = row["n"]
        word = [bit for d in row["word"] for bit in [1]*int(d)+[0]]
        m = (3*n-1)//4
        output, states = transduce(word)
        x,y = apply(n,[1,1]),m
        for i,(A,B,C) in enumerate(states):
            need(A*x-B*y == C, "actual companion relation")
            if i+2 < len(word):
                need(x % 2 == word[i+2] and y % 2 == output[i],
                     "actual companion parity")
                x,y = T(x),T(y)
        # The actual prefix price is retained at both clocks.
        original_p = F(3**sum(word),2**len(word))
        other_p = F(3**sum(output),2**len(output))
        out.append({"n": n, "m": m, "original_steps": len(word),
                    "companion_steps": len(output),
                    "output_odd": sum(output),
                    "companion_price": str(other_p),
                    "original_price": str(original_p),
                    "final_state": states[-1]})
    return out


def normalized_carry_test():
    """Test the proposed compact repair |C| <= 5(A+B) on all short F words."""
    best = (F(0), "", None)
    count = 0
    signs = {}
    for k in range(1,13):
        for ds in product((2,3),repeat=k):
            bits = [bit for d in ds for bit in [1]*d+[0]]
            _,states = transduce(bits)
            A,B,C = states[-1]
            q = F(abs(C),A+B)
            if q > best[0]:
                best = (q,"".join(map(str,ds)),states[-1])
            signs[(C>0)-(C<0)] = signs.get((C>0)-(C<0),0)+1
            count += 1
    need(best[0] > 5,"expected compact-carry counterexample")
    # Realize this entire formal word at one positive ordinary source and
    # verify its smaller companion and terminal state exactly.
    bits = [bit for d in best[1] for bit in [1]*int(d)+[0]]
    coef,offset = 1,0
    for t,bit in enumerate(bits):
        if bit:
            coef *= 3
            offset = 3*offset+2**t
    n = (-offset*pow(coef,-1,2**len(bits))) % 2**len(bits)
    m = (3*n-1)//4
    out,states = transduce(bits)
    x,y = apply(n,bits),apply(m,out)
    A,B,C = states[-1]
    need(A*x-B*y == C,"ordinary-source compact-carry failure")
    return {"words":count,"max_normalized_carry":str(best[0]),
            "word":best[1],"state":best[2],"end_sign_counts":signs,
            "positive_source":n,"companion":m,"endpoint":x,
            "companion_endpoint":y,"length":len(bits)}
