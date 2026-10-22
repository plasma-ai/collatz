"""Exact finite controls for the fixed-endpoint defect transfer.

Run from the repository root with the local environment:
uv run --no-sync python
wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/
post_floor_residual/fixed_endpoint_defect_transfer/evidence/main.py
(Join that displayed path onto one command line.) Expected runtime: seconds.

Domain: fixed-count slices of actual seeds 3, 7, 13, 27 at lengths 2..8;
the first 20 shortcut steps of 27; six odd steps of 27 and explicitly
constructed ancestors; periodic 110/1110 controls; 1024 quadratic blocks.
All arithmetic is integer or Fraction. Every prefix slice is enumerated
completely in its stated finite domain; no unbounded inverse tree is
enumerated. Tail enclosures are proved in the accompanying account.

The finite 27 remainder terminates at zero. Its periodic-tail version is
an explicitly formal continuation, not the actual infinite orbit of 27.
Quadratic and periodic infinite words are formal only. These checks prove
neither a strict renewal law nor the existence/exclusion of a residual
source. Negative controls reject missing completion, missing source
conditioning, and use of the original word at a rounded endpoint.
"""

from fractions import Fraction as F
from itertools import combinations
from math import comb, prod

from tools import Checker, evidence_parser


def words(length, count):
    for places in combinations(range(length), count):
        selected = set(places)
        yield tuple(int(i in selected) for i in range(length))


def affine(word):
    carry, count = 0, 0
    for i, bit in enumerate(word):
        carry = (3 if bit else 1) * carry + bit * 2**i
        count += bit
    return count, carry


def literal(seed, length):
    values, word = [seed], []
    for _ in range(length):
        bit = seed % 2
        word.append(bit)
        seed = (3 * seed + 1) // 2 if bit else seed // 2
        values.append(seed)
    return values, tuple(word)


def v2(n):
    if n <= 0:
        raise ValueError("v2 needs a positive integer")
    return (n & -n).bit_length() - 1


def odd_path(seed, count):
    values, exponents = [seed], []
    if seed <= 0 or seed % 2 != 1:
        raise ValueError("odd path needs a positive odd source")
    for _ in range(count):
        exponent = v2(3 * seed + 1)
        seed = (3 * seed + 1) // 2**exponent
        values.append(seed)
        exponents.append(exponent)
    return values, exponents


def tail(word, terminal):
    result = [F(terminal)]
    for bit in reversed(word):
        result.append((2 * result[-1] + bit) / (3 if bit else 1))
    return list(reversed(result))


def rounding(word, remainder):
    floors = [value.numerator // value.denominator for value in remainder]
    defects = [2 * floors[i + 1] - 3**bit * floors[i] + bit
               for i, bit in enumerate(word)]
    return floors, defects


def weight(p, count, length):
    return (3 * p)**count * (1 - p)**(length - count)


def marked(word):
    _, defects = rounding(word, tail(word, F(19, 11)))
    return int(any(defects))


def finite_slices(check):
    cells = 0
    completion_witness = False
    singleton_witness = False
    parity_rejections = 0
    for seed in (3, 7, 13, 27):
        for length in range(2, 9):
            values, source = literal(seed, length)
            count, source_carry = affine(source)
            if not 0 < count < length:
                continue
            endpoint = values[-1]
            total = comb(length, count)
            p = F(count, length)
            source_words = []
            for word in words(length, count):
                _, carry = affine(word)
                if 3**count * seed + carry == 2**length * endpoint:
                    source_words.append(word)
            check.check("fixed integer selects its actual word", source_words == [source])
            for m in range(1, count + 1):
                direct = F(3**m * marked(source), total)
                cut = F(0)
                for b in range(m, length - count + m + 1):
                    a, k = length - b, count - m
                    prefix_size = comb(a, k)
                    coefficient = F(prefix_size, total)
                    denominator = F(comb(length, count)) * p**count * (1-p)**(length-count)
                    numerator = F(prefix_size) * p**k * (1-p)**(a-k)
                    check.check("exact original binomial coefficient",
                                coefficient == p**m * (1-p)**(b-m) * numerator / denominator)
                    check.check("binomial mode bound",
                                coefficient <= (length + 1) * p**m * (1-p)**(b-m))
                    for suffix in words(b, m):
                        if suffix[0] != 1:
                            continue
                        _, carry_v = affine(suffix)
                        cleared = 2**b * endpoint - carry_v
                        if cleared % 3**m:
                            parity_rejections += 1
                            continue
                        predecessor = cleared // 3**m
                        actual, itinerary = literal(predecessor, b)
                        check.check("full endpoint guard gives positive literal suffix",
                                    predecessor > 0 and itinerary == suffix and actual[-1] == endpoint)
                        hits = 0
                        for prefix in words(a, k):
                            _, carry_u = affine(prefix)
                            if 3**k * seed + carry_u == 2**a * predecessor:
                                hits += marked(prefix + suffix)
                        cut += 3**m * coefficient * F(hits, prefix_size)
                        e = v2(endpoint)
                        completed = suffix + (0,) * e
                        finish, itinerary = literal(predecessor, b + e)
                        p_test = F(5, 8)
                        completed_weight = weight(p_test, m, b + e)
                        raw_weight = 3**m * p_test**m * (1-p_test)**(b-m)
                        check.check("literal even-endpoint completion",
                                    finish[-1] == endpoint // 2**e and itinerary == completed)
                        check.check("compulsory completion factor",
                                    raw_weight == completed_weight / (1-p_test)**e)
                        completion_witness |= e > 0 and raw_weight != completed_weight
                        _, exponents = odd_path(predecessor, m)
                        check.check("block and literal geometric weights agree",
                                    sum(exponents) == b+e and
                                    completed_weight ==
                                    prod((3*p_test*(1-p_test)**(exponent-1)
                                          for exponent in exponents), start=F(1)))
                check.check("literal source-conditioned cut identity", cut == direct)
                singleton_witness |= marked(source) == 1 and total > 1 and direct / 3**m != 1
                check.check("source conditioning cancels original denominator",
                            direct * total / 3**m == marked(source))
                cells += 1
            check.check("independent carry summation", source_carry == sum(
                2**i * 3**sum(source[i+1:]) for i, bit in enumerate(source) if bit))
    check.check("complete declared slice domain", cells == 76 and parity_rejections > 0)
    check.check("missing completion factor mutation is detected", completion_witness)
    check.check("unpaid source conditioning mutation is detected", singleton_witness)
    print(f"Exact fixed-count slice cells: {cells}")


def actual_tail_controls(check):
    values, word = literal(27, 20)
    count, carry = affine(word)
    for terminal in (F(0), F(19, 11)):
        remainder = tail(word, terminal)
        floors, defects = rounding(word, remainder)
        rounded = [x + q for x, q in zip(values, floors)]
        completion = 27 + remainder[0]
        for i in range(21):
            clock = F(3**sum(word[:i]), 2**i)
            check.check("actual finite prefix with specified real remainder",
                        completion * clock == values[i] + remainder[i])
        for start in range(20):
            for end in range(start + 1, 21):
                window = word[start:end]
                m, ordinary_carry = affine(window)
                defect_carry = sum(2**i * 3**sum(window[i+1:]) * defects[start+i]
                                   for i in range(end-start))
                check.check("finite rounded window identity",
                            2**(end-start)*rounded[end] == 3**m*rounded[start]+defect_carry and
                            defect_carry == ordinary_carry + 2**(end-start)*floors[end] - 3**m*floors[start])
        check.check("rounding defect range", set(defects) <= {-1, 0, 1, 2})
        if terminal:
            period_count = 64
            omitted = F(19, 11) * F(16, 27)**period_count
            lo = tail(word, terminal - omitted)
            hi = tail(word, terminal)
            check.check("rigorous periodic remainder enclosure",
                        all(a <= value <= b for a, value, b in zip(lo, remainder, hi)))
            check.check("periodic enclosure certifies every displayed floor",
                        all(a.numerator//a.denominator == b.numerator//b.denominator
                            for a, b in zip(lo, hi)))
            check.check("rounded endpoint loses the original full conductor",
                        0 < floors[-1] < 3**count and
                        (2**20 * rounded[-1] - carry) % 3**count != 0)
            print(f"Actual 27 prefix: {''.join(map(str, word))}; endpoint {values[-1]}; "
                  f"formal terminal 19/11; defects {defects}")
    trajectory, _ = literal(27, 100)
    check.check("27 control does not supply an infinite F orbit", 1 in trajectory)


def ancestor_controls(check):
    seed = 27
    values, exponents = odd_path(seed, 6)
    atoms = {seed: 0}
    first_join = []
    previous_mass = {F(5, 8): F(1), F(3, 4): F(1)}
    for j in range(1, 7):
        length = sum(exponents[:j])
        source_values, source_word = literal(seed, length)
        count, carry = affine(source_word)
        check.check("odd endpoint agrees with ordinary source prefix",
                    count == j and source_values[-1] == values[j])
        h = 2 * 3**(j-1)
        new_source = (2**(length+h) * values[j] - carry) // 3**j
        actual_values, actual_exponents = odd_path(new_source, j)
        check.check("first synchronized coalescence is literal",
                    actual_values[-1] == values[j] and
                    actual_values[-2] != values[j-1] and
                    actual_exponents == exponents[:j-1] + [exponents[j-1]+h])
        check.check("minimal positive trailing-padding guard",
                    pow(2, h, 3**j) == 1 and
                    all(pow(2, small, 3**j) != 1 for small in range(1, h)))
        check.check("first-coalescence atoms are distinct", new_source not in atoms)
        atoms[new_source] = h
        first_join.append(new_source)
        for p in previous_mass:
            normalized = F(0)
            for ancestor, excess in atoms.items():
                ancestor_values, ancestor_exponents = odd_path(ancestor, j)
                path_length = sum(ancestor_exponents)
                check.check("unchanged ancestor atom after common-tail extension",
                            ancestor_values[-1] == values[j] and path_length-length == excess)
                ratio = weight(p, j, path_length) / weight(p, j, length)
                check.check("exact normalized geometric path factor", ratio == (1-p)**excess)
                finite_completion = F(2**length * values[j], 3**j)
                theta = F(2**length, 2**path_length)
                check.check("original-source height bounds every selected ancestor",
                            theta * ancestor < finite_completion)
                if p == F(3, 4):
                    check.check("quadratic Green and geometric weights agree",
                                weight(p, j, path_length) == F(3**j, 2**path_length)**2 and
                                ratio == theta**2)
                normalized += ratio
            check.check("new synchronized mass has its exact diluted price",
                        normalized - previous_mass[p] == (1-p)**h)
            check.check("selected inverse branch probability telescope",
                        previous_mass[p] / normalized > 0 and normalized >= 1)
            previous_mass[p] = normalized
    print(f"Constructed first synchronized joins: {len(first_join)}; "
          "padding exponents 2, 6, 18, 54, 162, 486")


def periodic_controls(check):
    fixtures = [((1, 1, 0), F(5), [5, 7, 10], [0, 0, 0]),
                ((1, 1, 1, 0), F(19, 11),
                 [F(19, 11), F(23, 11), F(29, 11), F(38, 11)], [2, -1, 1, -1])]
    for period, start, expected_remainders, expected_defects in fixtures:
        count, carry = affine(period)
        denominator = 3**count - 2**len(period)
        check.check("expanding periodic real completion", denominator > 0 and start == F(carry, denominator))
        remainder = tail(period, start)
        _, defects = rounding(period, remainder)
        check.check("periodic exact remainders and defects",
                    remainder[:-1] == expected_remainders and defects == expected_defects)
        for repeat in range(1, 9):
            word = period * repeat
            m, total_carry = affine(word)
            length = len(word)
            binary_source = (-total_carry * pow(3**m, -1, 2**length)) % 2**length
            if binary_source == 0:
                binary_source = 2**length
            _, actual_word = literal(binary_source, length)
            check.check("finite positive periodic prefix, not one infinite source", actual_word == word)
            residue = (total_carry * pow(2**length, -1, 3**m)) % 3**m
            check.check("periodic natural endpoint lift",
                        (denominator * residue + carry) % 3**m == 0 and
                        denominator * residue >= 3**m - carry)
            if 3**m >= 2 * carry:
                check.check("periodic lift misses bounded original completion",
                            F(2**length * residue, 3**m) >= F(2**length, 2*denominator))
            check.check("periodic density is outside the subcritical transfer", 3**m > 2**length)
            if period == (1, 1, 0):
                check.check("zero defects spend the finite binary reserve",
                            (binary_source + 5) % 2**length == 0)


def count_offset_control(check):
    # s=3, p=7/8 gives Lambda=7/9 exactly. This tests the algebra,
    # outside the subcritical theorem; s=2 would hide the factor at Lambda=1.
    values, exponents = odd_path(27, 3)
    j, length = 3, sum(exponents)
    candidate, candidate_exponents = odd_path(values[1], 2)
    k, candidate_length = 2, sum(candidate_exponents)
    p, critical = F(7, 8), F(7, 9)
    theta = F(3**k, 2**candidate_length) / F(3**j, 2**length)
    ratio = weight(p, k, candidate_length) / weight(p, j, length)
    check.check("unequal-count paths have the same actual positive endpoint",
                candidate[-1] == values[-1])
    check.check("original geometric ratio keeps the count offset",
                ratio == critical**(k-j) * theta**3)
    check.check("dropping the count-offset factor is detected", ratio != theta**3)
    for discount in (F(1), critical):
        discounted_ratio = ratio * discount**(j-k)
        check.check("discounted ratio retains the exact offset cost",
                    discounted_ratio == (critical/discount)**(k-j) * theta**3)
    check.check("critical discount cancels precisely that cost",
                ratio * critical**(j-k) == theta**3)


def quadratic_control(check):
    block_count = 1024
    power_three, power_two = 1, 1
    depths = []
    for j in range(block_count):
        if j >= 74:
            check.check("quadratic band in the declared finite domain",
                        (j+2)**2 * power_two < 2*power_three < 4*(j+2)**2*power_two)
        depth = 2 if j < 74 or power_three < (j+2)**2 * power_two else 1
        depths.append(depth)
        power_three *= 3**depth
        power_two *= 2**(depth+1)
    check.check("terminal quadratic band", F((block_count+2)**2, 2) < F(power_three, power_two) < 2*(block_count+2)**2)
    # The infinite continuation is the same greedy rule. The account proves
    # the band inductively, then uses integral bounds on its remaining tail.
    terminal_low = F(block_count + 2, 12)
    terminal_high = F(20*(block_count + 2)**2, 9*(block_count + 1))
    word = tuple(bit for depth in depths for bit in (1,)*depth + (0,))
    low, high = tail(word, terminal_low), tail(word, terminal_high)
    check.check("quadratic terminal enclosure is ordered", all(a <= b for a, b in zip(low, high)))
    qlo, clo = rounding(word, low)
    qhi, chi = rounding(word, high)
    check.check("quadratic initial floors are rigorously fixed", qlo[:21] == qhi[:21])
    check.check("quadratic initial defect truncations agree", clo[:20] == chi[:20])
    position = sum(depth + 1 for depth in depths[:74])
    check.check("quadratic late remainder lower bound is unbounded in the formula",
                low[position] >= F(76, 12))
    check.check("quadratic prefix is supercritical", 3**sum(depths[:74]) > 2**position)
    # All future run depths are at most two. A last-one position is pd:
    # next depth is zero; at distance >=2, 3*2 <= 3*1 + 2*distance.
    check.check("full formal H2 cone from the bounded block alphabet",
                set(depths) == {1, 2} and 3*2 <= 3 + 2*2)
    for block_end in (74, 128, 256):
        length = sum(depth + 1 for depth in depths[:block_end])
        prefix = word[:length]
        count, carry = affine(prefix)
        seed = (-carry * pow(3**count, -1, 2**length)) % 2**length
        values, actual_word = literal(seed, length)
        residue = (carry * pow(2**length, -1, 3**count)) % 3**count
        check.check("quadratic finite CRT source retains actual endpoint residue",
                    seed > 0 and actual_word == prefix and values[-1] % 3**count == residue)
        completion_zeros = v2(values[-1])
        _, actual_exponents = odd_path(seed, count)
        p = F(5, 8)
        check.check("quadratic finite endpoint retains completion and path weights",
                    sum(actual_exponents) == length + completion_zeros and
                    weight(p, count, length) ==
                    prod((3*p*(1-p)**(a-1) for a in actual_exponents), start=F(1)) /
                    (1-p)**completion_zeros)
        check.check("quadratic reanchored prefix is outside subcritical range",
                    3**count > 2**length)
    print("Quadratic control: 1024 blocks; certified first 20 defects "
          f"{clo[:20]}; block-74 remainder lies between "
          f"{low[position].numerator // low[position].denominator} and "
          f"{high[position].numerator // high[position].denominator + 1}")


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()
    checker = Checker(quiet=args.quiet)
    finite_slices(checker)
    actual_tail_controls(checker)
    ancestor_controls(checker)
    count_offset_control(checker)
    periodic_controls(checker)
    quadratic_control(checker)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
