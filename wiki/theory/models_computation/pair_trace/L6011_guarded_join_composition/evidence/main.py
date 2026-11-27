"""Exact guarded joins, periodic composition, and fractional-carry fixtures.

Run from the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6011_guarded_join_composition/evidence/main.py

Both modes run the full check. Candidate orbits 1..1363 are completed;
a 10000-step orbit cap or 200000-state policy cap fails, never certifies.
The formal-zero screen enumerates binary words through length 14.
All arithmetic is integer/rational; standard library and tools only.
Normally below one minute with no output files. The infinite composition
and valuation statements require the written proofs. Exact witnesses in
assets/joins.json are inputs to compare with recomputed trajectories,
not cached success or an independent review record.
"""
from collections import deque
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent

def require(p, label):
    if not p:
        raise AssertionError(label)


def T(x, q=3, b=1):
    return (q*x+b)//2 if x & 1 else x//2


def affine(w):
    o, c = 0, 0
    for t, bit in enumerate(w):
        if bit:
            o += 1
            c = 3*c + 2**t
    return len(w), o, c


def replay(y, w):
    x = y
    for bit in w:
        require(x & 1 == bit, 'integer parity realization')
        x = T(x)
    return x


def full_orbit(n):
    ans, seen, x, o = [], set(), n, 0
    while x not in seen:
        require(len(ans) < 10000, 'finite orbit cap')
        seen.add(x)
        ans.append((x, o))
        o += x & 1
        x = T(x)
    return ans


def valuation(x, p):
    require(x != 0, "finite valuation input")
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def first_edge_fixture(n):
    x = (3*n+1)//2
    rows = []
    for y in range(1, n+1):
        orbit = full_orbit(y)
        require(any(z == 1 for z, _ in orbit), "the full candidate orbit reaches the trivial cycle")
        for m, (z, p) in enumerate(orbit):
            if z == n:
                require(F(3**p, 2**m) <= 1, "the backbone source has kappa one")
            if z == x and F(3**p, 2**m) > F(3, 2):
                v = ''.join(str(a % 2) for a, _ in orbit[:m])
                rows.append(dict(y=y, M=m, P=p, word=v,
                                 theta=str(F(3**(p-1), 2**(m-1)))))
    require(rows, "fixture has improving sources")
    return dict(n=n, endpoint=x, source_cap=str(F(2*x, 3)),
                min_P=min(r['P'] for r in rows),
                min_M=min(r['M'] for r in rows), improvements=rows)


def family_data(n, y, word):
    m, p, c = affine(tuple(map(int, word)))
    require(replay(n, (1,)) == replay(y, tuple(map(int, word))), "first edge join")
    pp, qq = 3**(p-1), 2**(m-1)
    d = pp*y-qq*n
    require(d == (qq-c)//3 and (qq-c) % 3 == 0, "source affine identity")
    require(pp > qq and d < 0, "positive contraction towards a negative fixed point")
    a = F(-d, pp-qq)
    numerator, denominator = a.numerator, a.denominator
    samples = []
    for j in range(1, 5):
        mod = pp**j
        residue = (-numerator*pow(denominator, -1, mod)) % mod
        n0 = residue if residue % 2 else residue+mod
        # This is the least positive odd representative of the congruence.
        value = F(n0)
        for _ in range(j):
            previous = value
            value = (qq*value+d)/pp
            require(value.denominator == 1 and value > 0, "each iterated source is positive integral")
            require(replay(int(previous), (1,)) == replay(int(value), tuple(map(int, word))),
                    "each repeated pair retains its actual full word guard")
        require(value == (F(qq, pp)**j)*(n0+a)-a, "closed iterate")
        require(value >= F(qq**j, denominator)-a, "pumping height lower bound")
        samples.append(dict(repetitions=j, source=n0, final_source=int(value),
                            lower_bound=str(F(qq**j, denominator)-a)))
    return dict(n=n, y=y, word=word, p=pp, q=qq, d=d,
                negative_fixed_point=str(-a), samples=samples)


def inverse_policy(n, skips, state_cap=200000):
    """Fully finish a finite greedy-with-skips tree, or label it truncated.

    At an eligible odd inverse, choosing doubling spends one skip. At an
    ineligible nonzero residue, doubling is forced. Multiples of three
    cannot subsequently use odd inverses. Repeated states with no better
    clock are dominated, including repetitions of positive cycles.
    """
    x = (3*n+1)//2
    queue = deque([(x, F(1), 0, '')])
    best = {}
    wins = []
    processed = 0
    while queue:
        z, clock, used, reverse_word = queue.popleft()
        key = (z, used)
        if best.get(key, F(0)) >= clock:
            continue
        best[key] = clock
        processed += 1
        if processed > state_cap:
            return dict(n=n, skips=skips, status='truncated', states=processed)
        if clock > F(3, 2):
            word = reverse_word[::-1]
            require(0 < z <= n and replay(z, tuple(map(int, word))) == x,
                    "policy returned a guarded positive improvement")
            wins.append(dict(source=z, theta=str(clock/F(3, 2)), word=word,
                             used_skips=used))
            # A first strict crossing suffices for this existence screen.
            return dict(n=n, skips=skips, status='success', states=processed, witness=wins[0])
        if z % 3 == 0:
            continue
        if z % 3 == 2:
            queue.append(((2*z-1)//3, clock*F(3, 2), used, reverse_word+'1'))
            if used < skips:
                queue.append((2*z, clock/2, used+1, reverse_word+'0'))
        else:
            queue.append((2*z, clock/2, used, reverse_word+'0'))
    return dict(n=n, skips=skips, status='exhausted', states=processed)


def exact_kappa(x):
    """An all-length certificate only because this entire finite pool closes."""
    best = (F(1), x, 0, 0)
    for y in range(1, x+1):
        orbit = full_orbit(y)
        require(any(z == 1 for z, _ in orbit), "complete kappa candidate pool")
        for m, (z, p) in enumerate(orbit):
            if z == x and F(3**p, 2**m) > best[0]:
                best = (F(3**p, 2**m), y, m, p)
    return best


def verify():
    out = {}
    fixtures = {n:first_edge_fixture(n) for n in (81, 511)}
    require(fixtures[511]['min_P'] == 15 and fixtures[511]['min_M'] == 23,
            "all-length 511 fixture")
    out['fixtures'] = fixtures
    f81 = next(r for r in fixtures[81]['improvements'] if r['y'] == 71)
    f511 = next(r for r in fixtures[511]['improvements'] if r['y'] == 447)
    out['pumping'] = [family_data(81, 71, f81['word']), family_data(511, 447, f511['word'])]

    # One long certificate, followed by two one-odd ancestors and by 110.
    pp, qq = 3**31, 2**49
    word71 = tuple(map(int, f81['word']))
    word27 = (1, 1, 0, 1, 1)+word71
    require(affine(word27)[:2] == (55, 36), "composed word counts")
    composition = []
    for parameter in (0, 1, 3, 9, 81, 162):
        n = 81+2*pp*parameter
        y = 71+2**50*parameter
        require(replay(n, (1,)) == replay(y, word71), "base family retains the source")
        chain = [y]
        for p, q, c in ((3, 2, 1), (3, 2, 1), (9, 8, 5)):
            numer = q*chain[-1]-c
            if numer % p:
                break
            chain.append(numer//p)
        require((len(chain) == 4) == (parameter % 81 == 0), "full conductor of mixed composition")
        if len(chain) == 4:
            require(replay(chain[-1], word27) == replay(n, (1,)), "composed complete word")
            require(chain[-1] == 27+2**55*(parameter//81), "mixed-family source")
        composition.append(dict(parameter=parameter, source=n, chain=chain))
    out['mixed_composition'] = composition

    # Numerator-one pumps are a real exception to a denominator-growth
    # argument: 100 versus 1 maps n to (n-1)/4. Its repetitions merely
    # lengthen the halving tail, leaving the competitor word fixed.
    halving = []
    for r in range(1, 9):
        n = (4**(r+1)-1)//3
        word = (1,)+(0,)*(2*r)
        require(replay(n, word) == replay(1, (1,)) == 2, "numerator-one halving pump")
        require(F(3, 2)/F(3, 2**len(word)) == 4**r, "halving pump gain")
        halving.append(dict(repetitions=r, source=n, final_source=1,
                            source_word=''.join(map(str, word))))
    out['numerator_one_exception'] = halving
    w39 = tuple(map(int, '110110110110110110110110101010110110101'))
    v39 = tuple(map(int, '1111111111111111111101011000100100'))
    require(replay(1065252552699, w39) == replay(33289142271, v39), "39-symbol guard")
    require(w39[:len(v39)] != v39, "the 39-symbol rule cannot compose with itself twice")
    orbit27 = full_orbit(27)
    require(orbit27[59][0] == replay(15, (1,)) == 23, "27 first-gain endpoint screen")
    require(F(3, 2)/F(3**orbit27[59][1], 2**59) == F(2**58, 3**36), "27 exact weighted gain")
    out['mandatory_fixtures'] = {'27': 'T^59(27)=23=T(15); Theta=2^58/3^36',
                                '39': 'same complete words and physical sources; no self-repeat'}

    # A positive fixed point is a real exception in the minus control.
    # The inverse 110 cycle is (8z+5)/9 and fixes 5 at every repetition.
    minus = F(5)
    for _ in range(20):
        minus = (8*minus+5)/9
        require(minus == 5, "positive minus-cycle fixed-point exception")
    plus5_cycle = [13, 33, 83, 208, 104, 52, 26]
    require(all(((5*z+1)//2 if z % 2 else z//2) == plus5_cycle[(i+1) % 7]
                for i, z in enumerate(plus5_cycle)), "multiplier-five positive cycle control")
    out['sign_controls'] = {'3x-1': 'inverse 110 fixes 5 with clock 9/8; excluded fixed-point case',
                             '5x+1': '13,33,83,208,104,52,26; clock 125/128; cycle obligation remains'}

    # Formal all-odd endpoints at source zero. Finite tests of the all-length
    # written source-zero argument: every admissible word has clock at most (3/2)^i.
    checks = 0
    for m in range(0, 15):
        for word in product((0, 1), repeat=m):
            _, p, c = affine(word)
            for i in range(1, 7):
                if 3**p*2**i <= 3**i*2**m:
                    continue
                numer = 2**m*(3**i-2**i)-2**i*c
                require(numer % 3**p != 0, "zero-source formal clock obstruction")
                checks += 1
    out['formal_zero_checks'] = checks

    crt = []
    for h, k in ((3, 2), (5, 4), (8, 6), (12, 8)):
        n = 3**k*((-pow(3**k, -1, 2**h)) % 2**h)
        require(n > 0 and n % 3**k == 0 and (n+1) % 2**h == 0, "CRT source")
        require(replay(n, (1,)*h) == (3**h*(n+1)-2**h)//2**h, "actual all-odd prefix")
        # These are actual positive starts; their physical heights escape.
        crt.append(dict(H=h, K=k, source=n, physical_height=str(n+1-F(2**h,3**h))))
    out['crt_sources'] = crt

    # Exhaustion of the source's ternary valuation along the 1,2 carry cycle.
    # This is only one attempted continuation, explicitly tested for failure.
    carry = []
    for n in (81, 511):
        k = valuation(n, 3)
        u = n//3**k
        b = 4**(k+1)*u
        r = valuation(b+2, 3)
        y = F(2**r*(b+2), 3**r)-1
        a = F(2**(2*(k+1)+r), 3**(k+r))
        require(y.denominator == 1 and y > 0, "legal carry-cycle escape")
        require(a >= 1, "named one-run policy does not improve")
        min_r = fixtures[n]['min_P']-(k+1)
        require(2**min_r-1 > F(3*n+1, 3), "all carry-exit-then-one-run words fail fixture")
        carry.append(dict(n=n, source_valuation=k, exit_state=b+1,
                          available_odd_run=r, resulting_source=int(y),
                          relative_inverse_coefficient=str(a),
                          necessary_last_run=min_r,
                          last_run_source_lower_bound=2**min_r-1))
    out['integer_carry_exit'] = carry
    offsets = []
    for family in out['pumping']:
        n = family['n']
        z, a, c = (3*n+1)//2, F(3, 2), F(1, 2)
        odds = used = 0
        fractional = negative = False
        critical = []
        for m, symbol in enumerate(family['word'][::-1], 1):
            b = int(symbol)
            used += int(not b and z % 3 == 2)
            z = 2*z if not b else (2*z-1)//3
            a = 2*a/(3 if b else 1)
            c = 2*c if not b else (2*c-1)/3
            odds += b
            require(z == a*n+c, "exact inverse affine state")
            require(a-c-1 >= 0, "all-odd coefficient invariant")
            first_fraction = c.denominator % 3 == 0 and not fractional
            first_negative = c < 0 and not negative
            if first_fraction or first_negative or a < 1:
                critical.append(dict(reverse_steps=m, inverse_odds=odds, source=z,
                                     a=str(a), c=str(c), skips=used,
                                     first_fraction=first_fraction, first_negative=first_negative))
            fractional |= c.denominator % 3 == 0
            negative |= c < 0
        require(critical[0]['inverse_odds'] == valuation(n, 3)+2, "first fractional carry threshold")
        require(F(critical[1]['a']) > 1 and critical[1]['first_negative'],
                "negative carry alone does not repay the multiplier cost")
        offsets.append(dict(n=n, critical=critical))
    out['fractional_carry_profiles'] = offsets
    z, a, c = 719, F(524288, 59049), F(-137, 729)
    for b in map(int, '1101101111'):
        require(b == int(z % 3 == 2), "specified greedy continuation")
        z = 2*z if not b else (2*z-1)//3
        a = 2*a/(3 if b else 1)
        c = 2*c if not b else (2*c-1)/3
        require(z == a*81+c, "negative carry continuation affine identity")
    require(z == 111 and a == F(2**29, 3**18) and c < 0,
            "a negative-carry state can enter a completely losing branch")
    out['negative_carry_counterexample'] = dict(source=z, a=str(a), c=str(c),
                                                continuation='1101101111')
    losses = []
    # These legal nonterminal odd choices look harmless modulo three, yet
    # the ENTIRE remaining inverse branch cannot repay its current cost.
    for original, wrong, cost in ((81, 769, F(256, 27)), (511, 1363, F(8, 3))):
        clock, source, m, p = exact_kappa(wrong)
        require(clock < cost, "all continuations of the wrong branch lose")
        require(wrong % 3 != 0, "merely avoiding multiples of three does not detect the loss")
        losses.append(dict(original=original, wrong_branch=wrong, inverse_coefficient=str(cost),
                           kappa=str(clock), attaining_source=source, M=m, P=p,
                           largest_possible_relative_gain=str(clock/cost)))
    out['legal_branch_losses'] = losses
    out['policies'] = []
    for n in (81, 511):
        for skips in range(0, 9):
            result = inverse_policy(n, skips)
            out['policies'].append(result)
            if result['status'] in ('success', 'truncated'):
                break
    require(all(r['status'] != 'truncated' for r in out['policies']), "all named policy searches finish")
    require([r['skips'] for r in out['policies'] if r['status'] == 'success'] == [4, 3],
            "minimal skipped-opportunity certificates for the two fixtures")

    expected = json.loads((HERE/'assets/joins.json').read_text())
    require({str(n): r for n, r in fixtures.items()} == expected['fixtures'],
            'complete improvement sets and retained literal words')
    require(offsets == expected['fractional_carry_profiles'], 'retained exact affine milestones')
    require(losses == expected['legal_branch_losses'], 'retained all-length losing-branch maxima')
    supporting_checks(out, fixtures)
    return out

def supporting_checks(out, fixtures):
    # Test the entire long-head family at several exact parameters; its
    # all-parameter warrant is the affine identity in the written argument.
    for n, y in ((81,71), (511,447)):
        row = next(r for r in fixtures[n]['improvements'] if r['y'] == y)
        word = tuple(map(int, row['word']))
        m, p, carry = affine(word)
        for j in (0,1,2,3,100,10**6):
            source = n+2*3**(p-1)*j
            other = y+2**m*j
            endpoint = (3*n+1)//2+3**p*j
            require(replay(source,(1,)) == replay(other,word) == endpoint, 'full family guard')
            require(0 < other < source, 'strict smaller source family')
    word71 = tuple(map(int, next(r for r in fixtures[81]['improvements'] if r['y']==71)['word']))
    require(replay(71,word71[:46]) == 650 and word71[46:] == (0,1,0,0), 'losing trimmed head')
    require(F(3,16)/F(3,2) == F(1,8) and 650 > F(244,3), 'trimmed source and clock')
    w, v = tuple(map(int,'111100')), tuple(map(int,'111101'))
    require(replay(143,w) == replay(47,v) == 182, 'length alone does not bound count')
    require(all(3**sum(w[:t]) > 2**t for t in range(1,7)), 'noncontracting original prefix')
    require(replay(71,tuple(map(int,'11101'))) == 182, 'same-count trimming repair')
    out['long_head_and_suffix_guards'] = True

    rows = full_orbit(27)
    clocks = {}
    for y in range(1,30):
        orbit = full_orbit(y)
        require(any(z == 1 for z,_ in orbit), 'the 27 candidate pool closes')
        for m,(x,p) in enumerate(orbit):
            clocks[x] = max(clocks.get(x,F(1)), F(3**p,2**m))
    for s in range(59):
        x,o = rows[s]
        require(F(x*2**s,3**o) < 30, 'bounded physical 27 pool')
        require(clocks.get(x,F(1)) == F(3**o,2**s), 'all-length 27 tightness')
    for s in (3,4,27,40,58,59):
        x,o = rows[s]
        word = tuple(z & 1 for z,_ in rows[:s])
        for j in (0,1,2,7):
            source, endpoint = 27+2**s*j, x+3**o*j
            require(replay(source,word) == endpoint, 'whole source lift')
            require(F(endpoint*2**s,3**o) == F(x*2**s,3**o)+2**s*j, 'physical lift height')
        if s >= 27:
            require(2**s > 30 and F(x*2**s,3**o) < 30, 'only zero lift stays positive below cap')
    out['27_all_length_tightness_and_lifts'] = True

    for n, prefix, target, cost in ((81,'001010101',769,F(256,27)),
                                    (511,'0011',1363,F(8,3))):
        z, a = (3*n+1)//2, F(3,2)
        for bit in map(int,prefix):
            if bit:
                require(z % 3 == 2, 'whole losing-branch guard')
                z, a = (2*z-1)//3, 2*a/3
            else:
                z, a = 2*z, 2*a
        require(z == target and a == cost, 'whole losing branch cost')
    out['losing_branch_prefixes'] = True

    for n,y in ((81,71),(511,447)):
        row = next(r for r in fixtures[n]['improvements'] if r['y']==y)
        p,q = 3**(row['P']-1),2**(row['M']-1)
        fixed = F(p*y-q*n,p-q)
        lower = F(q*q,fixed.denominator)+fixed
        require(lower > (2*10**16 if n==81 else 29000000), 'twofold physical height lower bound')
    out['twofold_height_comparisons'] = True

    count = 0
    for k in range(1,25):
        for c in range(1,400,2):
            if 3**k*c % 4 != 3:
                continue
            x = c*2**k-1
            target = (3**(k+1)*c-1)//4
            require(replay(x,(1,)*k+(0,1)) == replay(2*x+1,(1,)*(k+1)+(0,0)) == target,
                    'fixed-time run-sibling identity')
            count += 1
    require(count == 2400, 'run-sibling domain')
    # The dead-side identity is checked at a complete small-source pool.
    bound = 512
    maxima = [F(1)]*(bound+1)
    for y in range(1,bound+1):
        orbit = full_orbit(y)
        require(any(z==1 for z,_ in orbit), 'local identity pool closes')
        for m,(z,p) in enumerate(orbit):
            if z<=bound:
                maxima[z] = max(maxima[z],F(3**p,2**m))
    for z in range(7,bound//16+1,9):
        require(maxima[z] == max(F(1),maxima[16*z]/16,3*maxima[(16*z-1)//3]/16),
                'dead-side identity retains deeper branches')
    out['local_side_identities'] = True


def main():
    evidence_parser('Full exact guarded-source screens in both modes.').parse_args()
    checker = Checker()
    for name in verify():
        checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
