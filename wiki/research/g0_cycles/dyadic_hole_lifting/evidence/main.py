"""Exact finite probes for the dyadic-hole representation and failed suppliers.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/evidence/main.py
Checks every annulus vertex and hole-return graph for H=0..12, the four
specified control cycles, the explicit old-forest witnesses, a pair-gap
control, all 256 words in the p=8 local richness construction, and the
306-step one-arc control. Also checks the explicit context words, absolute
transport, guarded boundary gates, minimum decoders and the finite stopping
test described on absolute_contexts.md. Also checks the three circuit
certificates, complete proper-support trap and failed anchors, circuit ideals,
deep minimum shadow, 48 adjacent deformations, noncoprime counterexample,
four context counts, the outside-bound rational control and the
20-case literal affine-lattice first test. Standard library and tools.Checker;
exact integers and Fractions; allow a minute. Reads assets/context_words.json
assets/circuit_deformations.json and the held L1057 evidence/assets/word.json,
resolving paths from this file,
and writes no data. The finite checks are not a uniform
acyclicity theorem; rational controls are labeled. L2285's larger witness has
its own separate evidence entry point.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser
from util import boundaries, circuits, contexts, lattice, minimum, shadows, structural

CHECKER = Checker(quiet=True)


def require(condition: bool, message: str) -> None:
    """Record an obligation and stop if a prerequisite fails."""
    CHECKER.check(message, condition)
    if not condition:
        raise RuntimeError(message)


def v2(n: int) -> int:
    """Return the two-adic valuation of a nonzero integer."""
    if not n:
        raise ValueError('zero valuation')
    return (abs(n) & -abs(n)).bit_length()-1


def S(x: int) -> int:
    """Take one ordinary accelerated odd Collatz step."""
    n = 3*x+1
    return n >> v2(n)


def place(x: int, H: int) -> int | None:
    """Place an odd integer in the annulus if it fits below its top."""
    return x << (H+1-x.bit_length()) if x.bit_length() <= H+1 else None


def normalized(u: int, H: int, q: int = 3, offset: int = 1) -> int | None:
    """Apply literal annulus normalization for the selected affine map."""
    n = q*u+offset*(u & -u)
    d = n.bit_length()-1-H
    if d < 0:
        return n << -d
    return n >> d if n % (1 << d) == 0 else None


def is_hole(x: int, H: int) -> bool:
    """Test the exact old-hole formula."""
    return (1 << H) <= x < (1 << (H+1)) and x % 4 == 3 and 3*x+1 >= (1 << (H+2))


def finite_cycles(mapping: dict[int, int | None]) -> list[list[int]]:
    """List all cycles of a finite partial functional graph."""
    seen, answer = set(), []
    for start in mapping:
        path, positions, x = [], {}, start
        while x is not None and x not in seen and x not in positions:
            positions[x] = len(path)
            path.append(x)
            x = mapping.get(x)
        if x in positions:
            answer.append(path[positions[x]:])
        seen.update(path)
    return answer


def return_path(h: int, H: int) -> tuple[str, list[int]]:
    """Follow a literal path to its first boundary or repeated interior state."""
    x, path, seen = S(h), [h], {h}
    while True:
        path.append(x)
        if x >= 1 << (H+2):
            return 'exit', path
        if x == 1:
            return 'one', path
        if is_hole(x, H):
            return 'return', path
        if x in seen:
            return 'internal_cycle', path
        seen.add(x)
        x = S(x)


def annuli() -> None:
    """Check the complete H<=12 first test and literal affine controls."""
    for H in range(13):
        b = 1 << H
        mapping = {}
        for u in range(b, 2*b):
            image = normalized(u, H)
            mapping[u] = image
            require(image == place(S(u >> v2(u)), H), 'annulus conjugacy')
            require((image is None) == is_hole(u, H), 'exact hole formula')
            expected = (3*u+1)//2 if image is None else 2*image
            require(normalized(2*u, H+1) == expected, 'literal lift law')
        require(finite_cycles(mapping) == [[b]], 'only trivial cycle in finite annulus')
        returns = {}
        for h in range(b, 2*b):
            if not is_hole(h, H):
                continue
            kind, path = return_path(h, H)
            require(kind != 'internal_cycle', 'finite path terminates at a boundary')
            if kind == 'return':
                returns[h] = path[-1]
        require(not finite_cycles(returns), 'finite hole-return graph acyclic')
    require(return_path(55, 5) == ('return', [55, 83, 125, 47]), 'descending return')
    for q, offset, orbit in (
        (3, -1, (5, 7)), (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)), (5, 1, (17, 43, 27)),
    ):
        for H in range(max(orbit).bit_length()-1, max(orbit).bit_length()+2):
            values = [place(x, H) for x in orbit]
            require(all(normalized(x, H, q, offset) == values[(i+1) % len(values)]
                        for i, x in enumerate(values)), 'literal normalized control cycle')


def component(h: int, H: int) -> set[int]:
    """Find every old odd start that reaches the selected hole."""
    answer = set()
    for start in range(1, 1 << (H+1), 2):
        seen, x = set(), start
        while x < 1 << (H+1) and x not in seen:
            if x == h:
                answer.add(start)
                break
            seen.add(x)
            x = S(x)
    return answer


def forest_and_pair() -> None:
    """Check complete forest components and the literal rational pair control."""
    for H, h, expected in (
        (4, 27, {27}), (4, 31, {31}), (5, 55, {55}),
        (5, 47, {27, 31, 41, 47}), (6, 91, {91, 121}),
        (6, 103, {103}), (9, 859, {859}), (9, 967, {967}),
    ):
        require(component(h, H) == expected, 'complete old predecessor component')
    for H, path in ((4, [27, 41, 31]), (6, [91, 137, 103]),
                    (9, [859, 1289, 967]), (8, [347, 521, 391]),
                    (8, [379, 569, 427]), (8, [467, 701, 263, 395])):
        require(return_path(path[0], H) == ('return', path), 'literal forest-rank witness')
    U = [Fraction(x, 13) for x in (503, 761, 574, 874, 662)]
    V = [Fraction(x, 13) for x in (581, 878, 665, 1004, 766)]
    ds = (1, 2, 1, 2, 2)
    for values, forcing in ((U, (1, 1, 2, 2, 2)), (V, (1, 2, 1, 4, 2))):
        for i, (x, f, d) in enumerate(zip(values, forcing, ds)):
            require(1 << v2(x.numerator) == f, 'literal rational lowbit')
            require((3*x+f)/(1 << d) == values[(i+1) % 5], 'rational gap-control row')
    require([y-x for x, y in zip(U, V)] == [6, 9, 7, 10, 8], 'positive periodic integer gaps')
    require(max(U+V) < 2*min(U+V) and min(U+V) < 64 < max(U+V),
            'common ratio-two interval but no common dyadic annulus')


def affine(word: tuple[int, ...]) -> tuple[int, int]:
    """Compose the exponent sum and carry of an odd-step word."""
    carry = E = 0
    for e in word:
        carry = 3*carry+(1 << E)
        E += e
    return E, carry


def local_richness() -> None:
    """Check every path in the 256-word ordinary integer construction."""
    p, H = 8, 84
    base = 3*(1 << H)//2
    starts, layers, carries, residues = [], set(), set(), set()
    for tail in product((1, 2), repeat=p):
        word = (2,)*p+tail
        E, carry = affine(word)
        modulus = 1 << (E+1)
        residue = ((1 << E)-carry)*pow(3**len(word), -1, modulus) % modulus
        x = base+(residue-base) % modulus
        starts.append(x)
        residues.add(x % (1 << (2*p)))
        blocks, ds = [x.bit_length()], []
        for e in word:
            n = 3*x+1
            require(v2(n) == e, 'prescribed local integer exponent')
            ds.append(n.bit_length()-x.bit_length())
            x = n >> e
            blocks.append(x.bit_length())
        layers.add(tuple(blocks))
        carries.add(tuple(ds))
    require(residues == {1} and len(layers) == 256 and len(carries) == 1,
            'one residue and carry word but 256 layer words')
    require((min(starts), max(starts)) ==
            (29014219670751100192948225, 29014219670751103279955969), 'local input extrema')
    require(Fraction(max(starts)-min(starts), 1 << H) ==
            Fraction(23, 144115188075855872), 'exact normalized arc width')


def bitlength_rational(x: Fraction) -> int:
    """Compute floor(log2(x))+1 with exact rational comparisons."""
    n, d = x.numerator, x.denominator
    h = n.bit_length()-d.bit_length()
    if (n < d << h) if h >= 0 else (n << -h < d):
        h -= 1
    return h+1


def level_arc() -> None:
    """Check the primitive rational one-arc control and its context count."""
    K, E = 306, 485
    b = [0 if 200 <= E*i % K < 250 else 1 for i in range(K)]
    word = tuple(E*(i+1)//K-E*i//K+b[i]-b[(i+1) % K] for i in range(K))
    total, carry = affine(word)
    require(min(word) > 0 and total == E, 'positive one-arc exponent word')
    D = (1 << E)-3**K
    require(D > 0, 'positive one-arc conductor')
    x, values = Fraction(carry, D), []
    for e in word:
        values.append(x)
        n = 3*x+1
        require(n.denominator % 2 == 1 and v2(n.numerator) == e, 'literal one-arc valuation')
        x = n/(1 << e)
    require(x == values[0] and len(set(values)) == K, 'primitive rational one-arc cycle')
    beta = [bitlength_rational(x) for x in values]
    require(sum(b[i] != b[(i+1) % K] for i in range(K)) == 100, 'temporal decoration transitions')
    require(sum(beta[i] != beta[(i+1) % K] for i in range(K)) == 128
            and set(beta) == {16, 17, 18}, 'actual rational block transitions')
    contexts = {tuple(word[(i+j) % K] for j in range(10)) for i in range(K)}
    require(len(contexts) == 33, 'one-arc direct complexity bound attained')


def main() -> int:
    """Run all retained representation and failed-supplier probes."""
    evidence_parser(__doc__).parse_args()
    annuli()
    forest_and_pair()
    local_richness()
    level_arc()
    require(3**92 > 2**143, 'explicit-measure limiting entropy coefficient exceeds one')
    require(3**2029 < 2**3231, 'hypothetical 8.616 limiting coefficient is below one')
    context_data = contexts.run()
    require(context_data['short_word_gluing'] ==
            {'words_checked': 1924, 'integer_words_preserved': 25},
            'complete declared short gluing sample')
    expected_pairs = ((10, 29), (21, 28), (0, 0), (10, 13), (8, 17))
    for i, expected in enumerate(expected_pairs):
        data = context_data['generic'][f'seed_{i}']['pair_tests']
        require((data['context_bad'], data['full_two_prime_bad']) == expected,
                'exact context-countercontrol pair counts')
    require(context_data['generic']['seed_2']['four_sum']['negative'] == (142, 178)
            and context_data['generic']['seed_2']['four_sum']['positive'] == (236, 255),
            'explicit four-value witness positions')
    for key, position, H, length, E, residue, modulus in (
        ('seed_2', 91, 35, 20, 36, 128473923595, 137438953472),
        ('L2171', 57, 40, 21, 41, 2411816634039, 4398046511104),
    ):
        group = context_data['generic'] if key == 'seed_2' else context_data['comparison']
        data = group[key]['hole_prefixes']
        cut = data['cuts'][0]['annulus']
        require(data['H'] == H and data['indices'] == [position]
                and (cut['f'], cut['E'], cut['r'], cut['modulus']) ==
                (length, E, residue, modulus), 'explicit proper-prefix obstruction')
    boundary_data = boundaries.run()
    expected_boundaries = (
        ('seed_0', 29, 6, 17, 0), ('seed_1', 28, 3, 17, 0),
        ('seed_2', 35, 1, 21, 0), ('seed_3', 28, 1, 17, 0),
        ('seed_4', 34, 1, 20, 0),
        ('sparse', 14, 105, 8, 4), ('dense', 14, 105, 8, 4),
        ('L2171', 40, 1, 24, 0), ('shadow', 10, 1, 5, 0),
        ('changing_drop', 18, 2, 10, 0),
    )
    for key, H, count, sufficient, first_empty in expected_boundaries:
        data = boundary_data['boundaries'][key]
        require((data['H'], data['holes'], data['sufficient_past_depth'],
                 data['first_failing_depth']) == (H, count, sufficient, first_empty),
                'exact generic guarded boundary test')
    for key, source, target in (('sparse', 22427, 25231), ('dense', 22619, 25447)):
        level = boundary_data['boundaries'][key]['levels'][3]
        require(level['empty'] == 0 and level['candidates'][0] == source
                and level['endpoints'][0] == target and level['candidates'][1] == 21883,
                'three-step contexts do not join')
        require(not boundary_data['boundaries'][key]['levels'][0]['ordered_matching'],
                'ordered depth-zero matching rejects the 105-hole control')
    require(boundary_data['transport_cases'] == 2433, 'complete stated transport sample')
    minimum_data = minimum.run()
    require(len(minimum_data['minimum_decoder']) == 12, 'minimum decoder sample coverage')
    require(minimum_data['first_crossing_finite_test']['odd_starts'] == 99999,
            'all odd starts from 3 through 199999')
    require(contexts.CHECKER.passed, 'all context, boundary and minimum obligations')
    circuits.run()
    shadows.run()
    lattice.run()
    structural.run()
    require(circuits.CHECKER.passed and shadows.CHECKER.passed,
            'all circuit, minimum-shadow and literal-lattice obligations')
    print('Absolute transport, boundary tests and minimum tests passed; uniform exclusion remains open.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
