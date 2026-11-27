"""Complete positive 3x+13 cycle census through primitive period fourteen.

An exact minimum-coordinate bound supplies the entire finite input range.
This is the native prime control's lower-target class, not a claim on L526.
"""


from .cuts import candidate, canon, need
from .batches import next_odd


def minimum_bound(k, d):
    a = k
    while 2**a <= 3**k:
        a += 1
    def possible(n):
        return 2**a * n**k <= (3*n + d)**k
    low, high = 0, 1
    while possible(high):
        high *= 2
    while high - low > 1:
        mid = (low + high) // 2
        if possible(mid):
            low = mid
        else:
            high = mid
    need(possible(low) and not possible(low + 1), (k, d, low))
    return a, low


def complete_lower_class():
    p = 186793
    need(all(p % q for q in range(2, 433)), "prime")
    need(3 + 13*p < 2**22, "native exponent bound")
    for k in range(1, 15):
        for a in range(1, 22*k):
            need((pow(2, a, p) - pow(3, k, p)) % p != 0,
                 ("p-retaining smaller cycle", k, a))
    found, bounds = {}, []
    for k in range(1, 15):
        a, bound = minimum_bound(k, 13)
        bounds.append({"period": k, "minimum_exponent_sum": a, "maximum_minimum": bound})
        for seed in range(1, bound + 1, 2):
            x, word = seed, []
            for _ in range(k):
                x, e = next_odd(x, 13)
                word.append(e)
                if x == seed:
                    w = canon(tuple(word))
                    found[w] = candidate(w, 3, 13)
                    break
    nonconstant = {w: row for w, row in found.items() if row["nonconstant"]}
    need(len(nonconstant) == 7 and all(row["period"] == 5 for row in nonconstant.values()), nonconstant)
    need({w for w, row in found.items() if not row["nonconstant"]} == {(2,), (4,)}, found)
    need(sorted(int(row["maximum"]) for row in nonconstant.values()) == [557, 653, 665, 761, 797, 905, 1121], found)
    return bounds, found


def main():
    bounds, found = complete_lower_class()
    report = {"bounds": bounds, "cycles": {str(w): row for w, row in found.items()}}
    print("exact_minimum_bounds", bounds)
    print("nonconstant_cycles", [(w, row["maximum"]) for w, row in found.items() if row["nonconstant"]])
    return report
