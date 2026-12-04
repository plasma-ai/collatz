"""Exact source-ledger, signed-cut, and cancellation counterexamples."""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE = Path(__file__).parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.set_int_max_str_digits(0)
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)


def need(p, msg):
    if not p:
        raise ArithmeticError(msg)


def out(n, q=3):
    n = abs(n)
    need(n > 0, "nonzero outside part")
    for p in (2, q):
        while n % p == 0:
            n //= p
    return n


def norm(coords, q=3):
    g = math.gcd(*coords)
    c = [x // g for x in coords]
    return F(max(map(abs, c)), math.prod(out(x, q) for x in c))


def b1():
    count = 0
    for K in range(2, 9):
        for ell in range(K - 1):
            mask = (1 << (K - ell)) - 1
            upper = (1 << (K - ell - 1)) - 1
            for N in range(1 << (K + 1)):
                # Test every congruent corrected value, avoiding a cubic scan.
                for Y in range(max(0, N - (1 << ell) + 1), N + (1 << ell)):
                    if ((Y >> ell) & mask) != mask:
                        continue
                    need(N.bit_length() >= K, "B1 height")
                    need(((N >> (ell + 1)) & upper) in (0, upper), "B1 high run")
                    count += 1
    return count


def facts():
    # A multiplier-square fallback has a boundary defect at P=1.
    x, z, q, P, U = 3, 2, 3, 1, 1
    h = (q - 1) * q ** (P - 1) * U
    fallback = F(q*q - 1, q) * U
    need(h == z and fallback.denominator != 1, "multiplier-square fallback fails")
    h_repaired = x // q
    need(h_repaired not in (0, x, z), "complementary split is admissible")
    need(norm((x, -h_repaired, h_repaired - x)) == q, "same reward after repair")
    # The norm is not equal to summed toll luck up to a source term alone.
    u0, A0, A1, K = 5455, 1, 63, 14
    coords = [3**4 * u0, 9 * A0, 8 * A1, -(2**K) * 27]
    need(sum(coords) == 0, "seed21819 complete source")
    ratio = norm(coords) * u0 * A0 * A1 / (2**K)
    need(ratio == 27, "missing valuation ledger in luck equivalence")
    need(out(9 + 8 * 63) == 19 < 8*out(63) == 56, "grouping control")
    need(F(9*(7-7), 4096) == 0, "Delta(7)")
    # Free smooth residual corrections are not free at positive height price.
    fixtures = json.loads((HERE.parent / "assets/fixtures.json").read_text())
    replay = {}
    for name, records in fixtures.items():
        q = 5 if "q5" in name else 3
        sign = -1 if "s-1" in name else 1
        rows = [{k: int(v) if isinstance(v, str) and v.lstrip("-").isdigit() else v
                 for k,v in row.items()} for row in records]
        phase = clock = carry = 0
        terms = []
        source = rows[0]["u"]
        for i,row in enumerate(rows):
            C = row.get("C", row.get("A"))
            need(C is not None, "complete toll available")
            need(q**row["D"]*row["u"]+sign*C == (1<<row["k"])*row["v"], "complete row replay")
            if i:
                need(row["u"] == rows[i-1]["v"], "no source restart")
            terms = [q**row["D"]*x for x in terms] + [sign*C*(1<<clock)]
            carry = q**row["D"]*carry+sign*C*(1<<clock)
            phase += row["D"]
            clock += row["k"]
            need(q**phase*source+carry == (1<<clock)*row["v"], "original prefix replay")
            need(sum(terms)==carry, "ungrouped original tolls")
            if q == 5:
                d=row.get("depth", row.get("d"))
                dp=row.get("next_depth", row.get("dp"))
                need((row["u"]<<d)%3 == 1 and (row["v"]<<dp)%3 == 1, "five source charts")
            if sign == 1:
                cs=[q**phase*source]+terms+[-(1<<clock)*row["v"]]
                lower=F(1<<clock, out(source,q)*math.prod(out(r.get("C",r.get("A")),q) for r in rows[:i+1]))
                need(norm(cs,q)>=lower, "full gcd and endpoint in the norm lower bound")
                g=math.gcd(*cs)
                q_part=lambda n: abs(n)//out(n,q)  # all these quantities are odd
                exact=lower*F(q_part(row['v']),q_part(g))*out(g,q)**(i+2)
                need(norm(cs,q)==exact,"exact norm valuation ledger")
        replay[name]=dict(rows=len(rows), K=clock, phase=phase, source_bits=source.bit_length())
    # B1 explicitly needs retained length at least two. The cut-priced
    # enlargement without a length threshold is infinite at s=0 and harmonic weights.
    N=2
    for ell in range(2,66):
        R=(1<<ell)-N
        need(R.bit_length()==ell and abs(R)<1<<ell,"fully discarded correction below the cut")
        need(N+R==1<<ell,"one-bit corrected interval above the finite source")
        need(N.bit_length()<ell+1,"length-one phase bound fails at length one")
    harmonic=sum((F(1,r) for r in range(1,65)),F(0))
    # A nonzero formal cancellation vector can evaluate to the zero pair.
    c=[F(2,3)**(j*j//4) for j in range(6)]
    Q=list(map(F,[-216,339,-12,-172,72]))
    P=list(map(F,[-216,123,183,-54]))
    z=F(8,9)
    conv=lambda s:sum((Q[j]*c[s-j] for j in range(min(s,4)+1)),F(0))
    need([conv(s) for s in range(4)]==P,"zero witness low numerator")
    need(conv(4)==conv(5)==0,"zero witness requested cancellations")
    need(sum((x*z**j for j,x in enumerate(Q)),F(0))==0,"zero evaluated Q")
    need(sum((x*z**j for j,x in enumerate(P)),F(0))==0,"zero evaluated P")
    for x in (F(1),F(3,2),F(3),F(6)):
        for y in (F(1,10),F(1,2),F(2,3),F(9,10)):
            numerator=(x+y)**2-2*y
            denominator=x*x+y*y/(1-y)
            certificate=(x-5*y)**2+2*y*(15*y*y-17*y+5)/(1-y)
            need(6*denominator-5*numerator==certificate>0,"counting exponent certificate")
    return dict(b1_cases=b1(), fallback=str(fallback), repaired_h=h_repaired,
                luck_ratio=str(ratio), grouping=[19, 56], delta7="0", replay=replay,
                signed_unit_intervals=dict(source_M=3,phase=0,threshold=0,count=64,value=str(harmonic)),
                counting_zero_witness=dict(Q=list(map(str,Q)),P=list(map(str,P)),z=str(z)),
                exponent_certificate_checked=True)


if __name__ == "__main__":
    data = facts()
    (OUTPUT / "ledger_checks.json").write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data))
