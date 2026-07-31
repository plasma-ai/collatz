"""Sub-octave (1, (X*+1)/T] occupancy at analogue cells, integer-only comparison."""
from itertools import combinations

TOP_NUM, TOP_DEN = 153391691602650261472, 10**20  # (X*+1)/T at Decimal prec 400


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for cuts in combinations(range(1, total), parts - 1):
        prev, row = 0, []
        for cut in cuts + (total,):
            row.append(cut - prev)
            prev = cut
        yield tuple(row)


for (k_total, a_total, m) in ((41, 65, 3), (306, 485, 2)):
    delta = (1 << a_total) - 3**k_total
    three_k = 3**k_total
    e_total = a_total - k_total
    pow3 = [3**i for i in range(k_total + 1)]
    hit, points, words = set(), 0, 0
    for ks in compositions(k_total, m):
        for es in compositions(e_total, m):
            # carry S = sum_j 3^{K-1-j} 2^{p_j} over odd positions p_j
            s = 0
            pos = 0
            j = 0
            for k, e in zip(ks, es):
                for _ in range(k):
                    s += pow3[k_total - 1 - j] << pos
                    pos += 1
                    j += 1
                pos += e
            v = s + delta
            words += 1
            if three_k < v and v * TOP_DEN <= TOP_NUM * three_k:
                points += 1
                hit.add((v - three_k) // (4 * delta))
    cells = ((TOP_NUM * three_k) // TOP_DEN - three_k) // (4 * delta) + 1
    print(f"cell ({k_total},{a_total}) m={m}: words={words} in-suboctave={points} "
          f"({100 * points / words:.1f}%) cells hit={len(hit)}/{cells} "
          f"occupancy={100 * len(hit) / cells:.2f}%", flush=True)
