"""Tiny complete checks of the leastness-to-large-kernel converse controls."""

from itertools import combinations
from collections import Counter

from .cuts import candidate, determinant, need


def words(k, a):
    for cuts in combinations(range(1, a), k - 1):
        ends = (0,) + cuts + (a,)
        yield tuple(ends[i + 1] - ends[i] for i in range(k))


def census(m, d, kmax):
    found = {}
    for k in range(1, kmax + 1):
        a = k
        # Positive odd integers satisfy each m+d/x <= m+d. Thus these
        # totals include every positive integer cycle of the given period.
        while 2**a <= (m + d)**k:
            for w in words(k, a):
                if determinant(w, m) <= 0:
                    continue
                row = candidate(w, m, d)
                if row["integer"] and row["positive"]:
                    found[row["word"]] = row
            a += 1
    return found


def subgroup(modulus, m):
    seen, todo = {1}, [1]
    while todo:
        x = todo.pop()
        for g in (2, m):
            y = g*x % modulus
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return len(seen)



def main():
    five = census(5, 1, 2)
    need(set(five) == {(1, 4)}, five)
    need(subgroup(7, 5) == 6, "N=6")
    forcing = census(3, 5, 3)
    need(set(forcing) == {(2,), (3,), (1, 1, 3), (1, 2, 2)}, forcing)
    need(forcing[(1, 2, 2)]["maximum"] == "37", forcing)
    need(forcing[(1, 1, 3)]["maximum"] == "49", forcing)
    need(subgroup(5, 3) == 4, "N=4")
    def multiset(w, m, modulus):
        total = 0
        points = []
        for i, e in enumerate(w):
            points.append(pow(2, total, modulus)*pow(m, -i, modulus) % modulus)
            total += e
        return Counter(points)
    need(multiset((1,1,5), 5, 3) == multiset((1,3,3), 5, 3), "same-count kernel exchange")
    print("5x+1 through K=2:", five)
    print("3x+5 through K=3:", forcing)
    print("leastness does not force N>4K^2 on these controls")
    return {"five_periods": sorted(len(w) for w in five), "forcing_periods": sorted(len(w) for w in forcing)}
