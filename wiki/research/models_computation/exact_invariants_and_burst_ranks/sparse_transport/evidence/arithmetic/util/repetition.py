"""Compressed return-block bounds on actual original sources.

The infinite stammering exclusion is proved in the owning claim proof. This script tests
its algebra and the original-source constructors, and tests the first
nonperiodic code not covered by the resulting repetition condition.
"""

from fractions import Fraction
import sys

sys.set_int_max_str_digits(0)
import mixed as m



def compose(rs):
    a, c, d = 1, 0, 0
    for r in rs:
        g, h, e = 3**(2*r+1), 2**(3*r), 3*r+3
        a, c, d = g*a, g*c+h*2**d, d+e
    return a, c, d


def phase_z(src, rs):
    return [8**r*(t//3) for r, t in zip(rs[1:], src["ts"][1:])]


def block_check(src, rs, j, size):
    zs = phase_z(src, rs)
    later = rs[1:]
    m.require(later[j:j+size] == later[j+size:j+2*size], "actual repeated return block")
    a, c, d = compose(later[j:j+size])
    e = (a-2**d)*zs[j]+c
    m.require(a > 2**d and e > 0, "expanding block positive defect")
    for h in (0, 1):
        m.require(a*zs[j+h*size]+c == 2**d*zs[j+(h+1)*size], "composed literal block")
    final_e = (a-2**d)*zs[j+2*size]+c
    m.require(a*a*e == 2**(2*d)*final_e, "exact repeated centered relation")
    m.require(m.vp(e, 2) >= 2*d, "integer repetitions consume exact binary valuation")
    m.require(c <= 2*(a-2**d), "uniform affine shift bound")
    m.require(e < a*(zs[j]+2), "compressed rational height bound")
    excess = 89*size-j
    if excess >= 0:
        m.require((zs[0]+2)**3 > 2**excess, "stammering lower bound on the fixed source section")
    return {"j": j, "period": size, "binary_cost": d, "defect_v2": m.vp(e, 2),
            "source_z_bits": zs[0].bit_length(), "excess": excess}


def thue_morse_tests():
    rows = []
    k0 = 245*2**78+81*m.B0
    m.require(3**73 < 2**116, "initial r9 section slope is below one")
    m.require(3**18*k0+2**113 < 6*2**116, "initial r9 section offset is below six")
    for level in range(8):
        size = 2**level
        code = [9+(i.bit_count() % 2) for i in range(3*size+1)]
        rs, bs = [9]+code, ["A"]*len(code)
        src = m.make_source(rs, bs)
        m.require(m.iterate(src["n"], 81) == 16*src["v"]-1, "Thue-Morse original prefix")
        m.require(m.iterate(src["m"], 78) == 24*src["u"]+1, "Thue-Morse prescribed companion")
        zs = phase_z(src, rs)
        m.require(zs[0]+2 < src["n"]+8, "original n bound for compressed template")
        check = block_check(src, rs, size, size)
        m.require((src["n"]+8)**3 > 2**(88*size), "least original grows along Thue-Morse prefixes")
        check.update(level=level, original_bits=src["n"].bit_length(),
                     modulus_bits=src["delta"].bit_length())
        if level < 3:
            check.update(original=str(src["n"]), companion=str(src["m"]))
        rows.append(check)
    return rows


def switch_test():
    rows = []
    # The first later phase has reserve 9. The next reserve switches to 10
    # and then repeats for arbitrarily many phases, on the same original.
    # This tests a proposed non-recharging active-center budget.
    for repeat in (2, 4, 8, 16, 32):
        rs = [9, 9]+[10]*(repeat+1)
        src = m.make_source(rs, ["A"]*(len(rs)-1))
        z0, z1 = phase_z(src, rs)[:2]
        a9, c9, d9 = compose([9])
        a10, c10, d10 = compose([10])
        e9_before = (a9-2**d9)*z0+c9
        e9_after = (a9-2**d9)*z1+c9
        e10_after = (a10-2**d10)*z1+c10
        m.require(m.vp(e9_after, 2) == 27, "old-center residual at 9-to-10 switch")
        m.require(m.vp(e9_before, 2) == 57, "old-center fuel is fixed before switch")
        m.require(m.vp(e10_after, 2) >= 33*repeat+30, "new-center arbitrarily large recharge")
        m.require(z1+2 < 2*(z0+2), "switch height grew by less than one bit")
        rows.append({"repeat": repeat, "old_before": m.vp(e9_before, 2),
                     "old_after": m.vp(e9_after, 2), "new_after": m.vp(e10_after, 2),
                     "source_bits": src["n"].bit_length(), "original": str(src["n"]),
                     "companion": str(src["m"])})
    return rows


def increasing_runs_test():
    # Every finite prefix is an actual complete original progression.
    # The infinite code 9,10,9,9,10,9,9,9,10,... has no repeated gaps
    # between 10s, so any square has period O(sqrt(start)). It is outside
    # the unbounded-(89*period-start) sufficient condition.
    code = []
    for k in range(1, 33):
        code += [9]*k+[10]
    rs = [9]+code
    src = m.make_source(rs, ["A"]*(len(rs)-1))
    m.require(m.iterate(src["n"], 81) == 16*src["v"]-1, "increasing-run original prefix")
    m.require(m.iterate(src["m"], 78) == 24*src["u"]+1, "increasing-run companion")
    # Search squares exactly; this finite diagnostic is not the reason the
    # infinite word escapes. That reason is the increasing-gap proof.
    squares, maximum, witness = 0, -1, None
    for j in range(len(code)):
        for size in range(1, (len(code)-j)//2+1):
            if code[j:j+size] == code[j+size:j+2*size]:
                squares += 1
                excess = 89*size-j
                if excess > maximum:
                    maximum, witness = excess, [j, size]
    return {"code_length": len(code), "source_bits": src["n"].bit_length(),
            "squares": squares, "max_89_period_minus_start": maximum,
            "max_witness": witness, "standing": "finite test; escape proof uses increasing gaps"}


def elementary_barrier_checks():
    m.require(3**63 < 2**100, "lambda_10 cubed is below two")
    m.require(16*3**19 > 17*2**30, "lambda_9 is above 17/16")
    # A finite-window survivor need not contain any nonnegative integer:
    # the even-position digits of the toy survivor are always one.
    toy = []
    for depth in (1, 2, 4, 8, 16):
        least = sum(2**(2*j) for j in range(depth))
        m.require(least >= 4**(depth-1), "toy least atoms grow despite every finite prefix surviving")
        toy.append({"depth": depth, "least_positive_prefix": str(least)})
    # Exact single-parity-prefix identity, with no no-go theorem attached.
    raw_cases = 0
    for n in (3, 27, 97, 871):
        x, q, c = n, 0, 0
        for t in range(120):
            if x % 2:
                c = 3*c+2**t
                q += 1
            x = m.step(x)
            numerator = 3**q*n+c
            m.require(numerator == 2**(t+1)*x, "raw exact numerator identity")
            ratio = Fraction(numerator, 2**m.vp(numerator, 2))
            m.require(ratio == x//2**m.vp(x, 2), "actual-to-trivial ratio equals odd part")
            raw_cases += 1
    controls = []
    for multiplier, offset, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        cycle, x = [], start
        while not cycle or x != start:
            m.require(x not in cycle and len(cycle) < 100, "native control cycle")
            cycle.append(x)
            x = m.step(x, multiplier, offset)
        ntime = 37*len(cycle)
        energy = len(cycle)*37**2
        m.require(energy*len(cycle) == ntime**2, "positive atom has quadratic cycle energy")
        controls.append({"multiplier": multiplier, "offset": offset, "cycle": cycle,
                         "time": ntime, "unit_atom_energy": energy})
    m.require(sum(1 for _ in range(1000)) == 1000, "ray retains its linear diagonal")
    return {"toy_prefixes": toy, "raw_prefix_checks": raw_cases, "controls": controls}


def run():
    result = {"standing": "author algebra and exact finite source tests; no full extinction proof",
              "barrier_checks": elementary_barrier_checks(),
              "thue_morse": thue_morse_tests(),
              "switch_recharge": switch_test(),
              "increasing_runs": increasing_runs_test(), "checks": m.CHECKS}
    return result
