"""Exact positive families, their full ranks/clocks and native guard failures.

The infinite-family proofs are on the L10056 and L10057 claim pages. Finite lifts here are
only checks of their exact construction, not infinite positive survivors.
"""
from itertools import product
from .cells import T, rank_data, word
from .common import need


def affine(bits):
    o, c = 0, 0
    for i, b in enumerate(map(int, bits)):
        if b:
            o += 1
            c = 3*c+(1 << i)
    return o, c


def native_residue(bits):
    o, c = affine(bits)
    return (-c*pow(3**o, -1, 1 << len(bits))) % (1 << len(bits))


def kappa(a):
    while a % 3 == 0:
        a = a//3*2
    return a


def f1(z):
    v = 0
    a = z+1
    while a % 3 == 0:
        a //= 3
        v += 1
    q = 2**v*a-1
    base = q+1 if z % 2 or v else None
    s, b = 0, 2*q+1
    while b % 3 == 0:
        b //= 3
        s += 1
    incoming = 2**s*b if s else None
    vals = [r for r in (base, incoming) if r is not None]
    return min(vals) if vals else None


FAMILIES = [
    dict(label='B', n0=807, stride=128*59049, m0=447, donor_stride=1 << 22,
         t=5, q=20, donor_word='11111101110010111100'),
    dict(label='A', n0=4699, stride=128*2187, m0=4399, donor_stride=1 << 18,
         t=0, q=11, donor_word='11110101010'),
]
BLOCKS = dict(A='1101110', B='1110110')
def run():
    results = []
    for spec in FAMILIES:
        checks = 0
        def check(z, expected=None):
            nonlocal checks
            n = spec['n0']+spec['stride']*z
            m = spec['m0']+spec['donor_stride']*z
            R, Q = rank_data(n)['rank'], rank_data(m)['rank']
            need(R == n+1 and Q <= m+1 < R, 'full divisor and unchanged original price')
            sw, dw = word(n, spec['t']), word(m, spec['q'])
            need(dw.bits == spec['donor_word'] and sw.value(n) == dw.value(m),
                 'whole positive native merger at independent physical clocks')
            need(word(n, 7).bits == BLOCKS[spec['label']], 'actual first GE block')
            x = n
            for t in range(spec['t']+1):
                need(rank_data(x)['rank'] >= R, 'payment precedes every forward rank decrease')
                x = T(x)
            if expected is not None:
                need(word(n, len(expected)).bits == expected, 'same original has the full finite GE word')
            checks += 1
            return dict(n=n, m=m, R=R, Q=Q)
        for z in list(range(1024))+[2**k for k in range(1, 33)]+[3**k for k in range(1, 21)]:
            check(z)
        lift_count = 0
        for length in range(1, 9):
            for tail in product('AB', repeat=length-1):
                code = spec['label']+''.join(tail)
                bits = ''.join(BLOCKS[c] for c in code)
                r = native_residue(bits)
                modulus = 1 << (len(bits)-7)
                z = ((r-spec['n0'])//128*pow(spec['stride']//128, -1, modulus)) % modulus
                check(z, bits)
                lift_count += 1
        control = []
        for a, b in ((3, -1), (5, 1)):
            actual = word(spec['m0'], spec['q'], a, b).bits
            mismatch = next(i for i, (u,v) in enumerate(zip(actual, spec['donor_word'])) if u != v)
            control.append(dict(a=a, b=b, first_donor_bit_mismatch=mismatch))
        results.append(dict(**spec, sample=check(0), checks=checks,
                            finite_same_original_ge_lifts=lift_count,
                            donor_affine=affine(spec['donor_word']), controls=control))

    # Two complete blocks erase the initial value modulo both relevant 3-powers.
    tails = {}
    for modulus, target in ((2187, 325), (59049, 807)):
        residues = {phase:set() for phase in range(7)}
        for letters in product('AB', repeat=3):
            bits = ''.join(BLOCKS[c] for c in letters)
            for phase in range(7):
                prefix = bits[:14+phase]
                o, c = affine(prefix)
                need(3**o % modulus == 0, 'initial ternary residue has been erased exactly')
                residues[phase].add(c*pow(2**len(prefix), -1, modulus) % modulus)
        need(all(target not in values for values in residues.values()),
             'the fixed guard misses every later phase of every persistent GE word')
        tails[str(modulus)] = dict(target=target,
                                  residues={str(k):sorted(v) for k,v in residues.items()})

    # F_1 stays fixed during the O run and returns only the preceding burst rank
    # after its isolated E. Test the exact all-clock statement on finite native
    # prefixes with one extra block, so the last boundary is known to be odd.
    f1_checks = 0
    for length in range(1, 6):
        for letters in product('AB', repeat=length+1):
            bits = ''.join(BLOCKS[c] for c in letters)
            r = native_residue(bits)
            for h in range(9):
                n = r+(1 << len(bits))*h
                R = rank_data(n)['rank']
                initial = f1(n)
                if initial < R:
                    continue
                x = n
                for t in range(7*length+1):
                    need(f1(x) >= R, 'one-doubling minimum cannot beat the original rank in GE')
                    need(rank_data(x)['rank'] >= R, 'no forward rank decrease before the known isolated E exits')
                    f1_checks += 1
                    x = T(x)

    out = dict(families=results, stable_native_ternary_phases=tails,
               one_doubling_all_clock_checks=f1_checks)

    # Repair the pre-exit policy at the actual exit, with a fixed original family.
    # This does not replace the source603 certificate: that source pays by its own
    # rank drop at14. Source2139 supplies a different exact exit guard that pays
    # earlier than its first forward rank drop.
    exit_checks = 0
    for u in list(range(1024))+[2**k for k in range(1, 33)]+[3**k for k in range(1, 21)]:
        n, h = 2139+98304*u, 2031+93312*u
        R, Q = rank_data(n)['rank'], rank_data(h)['rank']
        sw, dw = word(n, 14), word(h, 6)
        need(sw.bits == '11011101111100' and dw.bits == '111101', 'both full exit words are native')
        need(R == n+1 and Q == h+1 < R, 'complete original exit-family price')
        need(sw.value(n) == dw.value(h) == 7715+354294*u, 'exact exit-family merger clocks')
        x = n
        ranks = []
        for t in range(15):
            rank = rank_data(x)['rank']
            need(rank >= R, 'no prior or simultaneous source rank decrease')
            ranks.append(rank)
            x = T(x)
        need(set(ranks) == {R, 2408+110592*u, 4064+186624*u, 5144+236196*u},
             'entire rank profile is symbolic, not an even-endpoint shortcut')
        exit_checks += 1
    out['actual_exit_repair'] = dict(n0=2139, source_stride=98304, donor0=2031,
                                    donor_stride=93312, R0=2140, Q0=2032,
                                    t=14, q=6, source_word='11011101111100',
                                    donor_word='111101', native_ge_exit=10,
                                    source_affine=affine('11011101111100'),
                                    donor_affine=affine('111101'), checks=exit_checks)
    exit_controls = []
    for a, b in ((3, -1), (5, 1)):
        actual = word(2031, 6, a, b).bits
        mismatch = next(i for i, (u,v) in enumerate(zip(actual, '111101')) if u != v)
        exit_controls.append(dict(a=a, b=b, first_donor_bit_mismatch=mismatch))
    out['actual_exit_repair']['controls'] = exit_controls
    need(out["one_doubling_all_clock_checks"] == 28151,
         "full stated isolated-even continuation test")
    need(set().union(*(set(v) for v in out["stable_native_ternary_phases"]["2187"]["residues"].values()))
         == {263,395,593,719,992,1079,1291,1390,1453,1633,1937,2177,2180},
         "complete stable ternary suffix overapproximation")
    need(all(c["first_donor_bit_mismatch"] == 1
             for family in results for c in family["controls"])
         and all(c["first_donor_bit_mismatch"] == 1 for c in exit_controls),
         "all three guard donor words fail at the second bit in both controls")
    need([r["donor_affine"] for r in results] == [(14, 6350777), (7, 2939)]
         and affine('11011101111100') == (10, 96749)
         and affine('111101') == (5, 227), "exact displayed whole-word constants")
    return out
