"""Exact range, different-place, one-run and component-overlap witnesses."""

from fractions import Fraction
from math import gcd, prod

from depth_audit import S, depths, poly, primitive, sp, z
from matched_components import hom_cyclo, matched
from support import ASSETS, label_numerators, read, require


def main():
    word = tuple(read(ASSETS / "range_word.json")["word"])
    word, exponents = depths(word)
    require((len(word), sum(word)) == (94, 149) and primitive(word), "range witness domain")
    d, labels = label_numerators(word)
    ratio = Fraction(max(labels), min(labels))
    norm = abs(int(sp.resultant(z**94 - 2, poly(exponents, 94, 2), z)))
    require(ratio == Fraction(5309060136367339914058132314385174012249313089,
                             2035332451395613728127066927084748274318786875), "exact range")
    require(ratio < 3 and max(e // 94 for e in exponents) == 1, "small range and depth")
    require(norm == 14844298876376083469555539104258982466879129543 > 3**94, "range-to-norm counterexample")
    word, es = depths((4, 3, 1, 1, 2))
    d, labels = label_numerators(word)
    require([Fraction(n, d) for n in labels] == [Fraction(n, 19) for n in (31, 7, 5, 17, 35)], "anchor below maximum")

    word, es = depths((2, 3, 3, 2, 1, 2, 1, 1))
    d = 2**sum(word) - 3**len(word)
    n2 = abs(int(sp.resultant(z**8 - 2, poly(es, 8, 2), z)))
    n3 = abs(int(sp.resultant(z**15 - 3, poly(es, 15, 3), z)))
    require((d, S(word), n2, n3) == (26207, 120655, 82271, 5473837840), "different-place witness")
    f = lambda v: sum(pow(v, e, 73) for e in es) % 73
    roots2 = [v for v in range(73) if pow(v, 8, 73) == 2 and f(v) == 0]
    roots3 = [v for v in range(73) if pow(v, 15, 73) == 3 and f(v) == 0]
    roots = [v for v in range(73) if pow(v, 8, 73) == 2 and pow(v, 15, 73) == 3]
    require((roots2, roots3, roots, f(50)) == ([37], [35], [50], 29), "distinguished place differs")

    count = 0
    maximum = Fraction(0)
    for k in range(2, 81):
        for t in range(1, 2*k + 1):
            d = 2**(k + t) - 3**k
            if gcd(k, t) != 1 or d <= 0:
                continue
            n2 = (2**t - 1)**(k - 1)
            n3 = (3**(k*t) - 1) // (3**t - 1)
            require(gcd(n2, n3) < d, "finite one-run bound")
            maximum = max(maximum, Fraction(gcd(n2, n3), d))
            if k <= 6:
                _, es = depths((t + 1,) + (1,)*(k - 1))
                require(abs(int(sp.resultant(z**k - 2, poly(es, k, 2), z))) == n2, "one-run beta formula")
                require(abs(int(sp.resultant(z**(k+t) - 3, poly(es, k+t, 3), z))) == n3, "one-run alpha formula")
            count += 1
    require(count == 2781 and maximum == Fraction(7, 23), "one-run finite coverage")

    records = read(ASSETS / "offset_cycles.json")
    require(len(records) == 245, "retained offset-cycle coverage")
    seen = set()
    checked = 0
    for record in records:
        c, minimum, word = record["forcing"], record["minimum"], tuple(record["word"])
        require(c > 0 and gcd(c, 6) == 1 and primitive(word), "native primitive offset source")
        d, labels = label_numerators(word, 3, c)
        require(all(n % d == 0 for n in labels), "ordinary offset labels")
        actual = [n // d for n in labels]
        require(actual[0] == min(actual) == minimum and len(set(actual)) == len(word), "minimum-rooted primitive cycle")
        k, a = len(word), sum(word)
        g = gcd(a, k)
        components = [abs(int(hom_cyclo(divisor, 2**(a//g), 3**(k//g)))) for divisor in sp.divisors(g)]
        require(prod(components) == d, "full matched closing denominator")
        s = S(word)
        q = d // gcd(d, s)
        require(q == c // gcd(c, minimum), "reduced rational denominator")
        require(q == 1 or any(s % value for value in components), "no overlap-only fake among retained cycles")
        if q == 1 or word in seen:
            continue
        seen.add(word)
        result = matched(word)
        require(result["excluded_by_divisibility"], "matched defect on retained rational source")
        checked += 1
    require(checked == 109, "distinct nonordinary primitive input coverage")
    print("range and place counterexamples; 2781 one-run pairs; 245 offset cycles and 109 matched tests", flush=True)


if __name__ == "__main__":
    main()
