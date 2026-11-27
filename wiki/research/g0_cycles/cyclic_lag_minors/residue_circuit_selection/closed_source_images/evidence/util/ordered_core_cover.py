"""Exact prefix-order core parsing, then a charged height first test.

A core from i to j has fixed point <=F0 precisely when
R_j <= R_i, where R_i=(S_i-F0*2^B_i)/3^i. This turns the
fixed-cut parsing problem into suffix-minimum queries. It checks a
specified cut, and makes no assertion that it is the best cyclic cut.
"""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import math
import json
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import first_tests as ft

F0 = F(43289, 1909)
FBAR = F0 + 1


def coordinates(w):
    S = B = 0
    three = 1
    values = [F(-43289)]
    for a in w:
        S = 3 * S + 2 ** B
        B += a
        three *= 3
        values.append(F(1909 * S - 43289 * 2 ** B, three))
    # The common positive factor 1909 is omitted from all coordinates.
    order = sorted(range(len(values)), key=values.__getitem__)
    ranks = [0] * len(values)
    lower = [0] * len(values)
    first = 0
    for rank, i in enumerate(order):
        if rank and values[i] != values[order[rank - 1]]:
            first = rank
        ranks[i] = rank
        lower[i] = first
    return values, ranks, lower


class MinimumTree:
    def __init__(self, n):
        self.n = 1 << (n - 1).bit_length()
        self.tree = [None] * (2 * self.n)

    @staticmethod
    def choose(a, b):
        return b if a is None else a if b is None else min(a, b)

    def put(self, i, value):
        i += self.n
        self.tree[i] = value
        while i > 1:
            i //= 2
            self.tree[i] = self.choose(self.tree[2 * i], self.tree[2 * i + 1])

    def suffix(self, i):
        a, b, answer = i + self.n, 2 * self.n, None
        while a < b:
            if a & 1:
                answer = self.choose(answer, self.tree[a])
                a += 1
            if b & 1:
                b -= 1
                answer = self.choose(answer, self.tree[b])
            a //= 2
            b //= 2
        return answer


def parse(w, h, coords):
    K = len(w)
    values, ranks, lower = coords
    candidates = []
    for initial in (0, 1):
        dp = [[None, None] for _ in range(K + 1)]
        parent = [[None, None] for _ in range(K + 1)]
        dp[0][initial] = (0, 0, 0)
        tree = MinimumTree(K + 1)
        tree.put(ranks[0], (0, 0, 0, 0, initial))
        for j in range(1, K + 1):
            if j - h - 1 >= 0:
                tree.put(ranks[j - h - 1], None)
            best = tree.suffix(lower[j])
            if best is not None:
                r, L, M, i, prev = best
                dp[j][0] = (r, L, M + 1)
                parent[j][0] = (i, prev, "core")
            if w[j - 1] == 1:
                opts = []
                for prev in (0, 1):
                    if dp[j - 1][prev] is not None:
                        r, L, M = dp[j - 1][prev]
                        opts.append(((r + (prev == 0), L + 1, M), prev))
                if opts:
                    cost, prev = min(opts)
                    dp[j][1] = cost
                    parent[j][1] = (j - 1, prev, "one")
            possible = [(v + (j, state)) for state, v in enumerate(dp[j]) if v is not None]
            tree.put(ranks[j], min(possible) if possible else None)
        cost = dp[K][initial]
        if cost is None:
            continue
        tokens = []
        j, state = K, initial
        while j:
            i, prev, kind = parent[j][state]
            tokens.append([i, j, kind])
            j, state = i, prev
        tokens.reverse()
        require((state == initial), 'exact obligation at line 115')
        candidates.append((cost, tokens, initial))
    cost, tokens, initial = min(candidates)
    r, L, M = cost
    previous = initial
    check_r = check_L = check_M = 0
    for i, j, kind in tokens:
        if kind == "one":
            require((j == i + 1 and w[i] == 1), 'exact obligation at line 123')
            check_r += previous == 0
            check_L += 1
            previous = 1
        else:
            B = sum(w[i:j])
            S = ft.sum_word(w[i:j])
            D = 2 ** B - 3 ** (j - i)
            require((j - i <= h and D > 0 and F(S, D) <= F0), 'exact obligation at line 131')
            require((values[j] <= values[i]), 'exact obligation at line 132')
            check_M += 1
            previous = 0
    require((previous == initial and (check_r, check_L, check_M) == cost), 'exact obligation at line 135')
    return {"h": h, "cut": 0, "initial_and_final_state": initial,
            "r": r, "L": L, "M": M, "tokens": tokens}


def brute_fixed_cut(w, h):
    best = None
    K = len(w)
    for initial in (0, 1):
        dp = [[None, None] for _ in range(K + 1)]
        dp[0][initial] = (0, 0, 0)
        for i in range(K):
            for state in (0, 1):
                if dp[i][state] is None:
                    continue
                r, L, M = dp[i][state]
                if w[i] == 1:
                    c = (r + (state == 0), L + 1, M)
                    if dp[i + 1][1] is None or c < dp[i + 1][1]:
                        dp[i + 1][1] = c
                for j in range(i + 1, min(K, i + h) + 1):
                    d = 2 ** sum(w[i:j]) - 3 ** (j - i)
                    if d > 0 and F(ft.sum_word(w[i:j]), d) <= F0:
                        c = (r, L, M + 1)
                        if dp[j][0] is None or c < dp[j][0]:
                            dp[j][0] = c
        if dp[K][initial] is not None:
            best = dp[K][initial] if best is None else min(best, dp[K][initial])
    return best


def allowed_run_count(h, lower, upper, minimum_rooted=False):
    # Uniform over all lengths: for k>=8, the minimal possible carry is
    # 3^k-2^k and F0<24*(1-(2/3)^8). Handle k<=7 exactly.
    require((F0 < 24 * (1 - F(2, 3) ** 8)), 'exact obligation at line 169')
    for k in range(1, 8):
        a = (3 ** k).bit_length()
        while F(3 ** k - 2 ** k, 2 ** a - 3 ** k) > F0:
            a += 1
        require((F(3 ** k, 2 ** a) < F(24, 25)), 'exact obligation at line 174')
    alpha = F(24, 25)
    eta = (33 - F0) / 34
    require((F(3, 2) * alpha ** 10 < 1 and alpha ** 30 < eta), 'exact obligation at line 177')
    a, b = 10 * h + 1, 30 * h
    C = F(158497, 100000)
    D_r = F(0)
    last = None
    for r in range(1, 100):
        D_r += C ** (r - 1)
        k = 1
        height_constant = 18433 + (0 if minimum_rooted else h)
        while not (2 ** k > a * D_r * (height_constant + 6 * k) + b * r - h and
                   2 ** k > 9 * a * D_r):
            k += 1
        N = 2 ** k - 1
        while True:
            power = ft.delta_power(N, lower, upper)
            next_N = min(N, math.ceil(a * D_r * (ft.ceil_log2(r * FBAR / 2) + power) + b * r - h) - 1)
            if next_N == N:
                break
            N = next_N
        height = r * FBAR * 2 ** power - 1
        rec = {"h": h, "r": r, "K_bound": str(N), "delta_power": power,
               "height_upper": str(height), "below_published_range": height < 2 ** 71}
        if height < 2 ** 71:
            last = rec
        else:
            return last, rec
    raise AssertionError("test range did not reach a failed estimate")


def main():
    import itertools
    tested = 0
    for w in itertools.product((1, 2, 3), repeat=5):
        if all(a == 1 for a in w):
            continue
        w = list(w)
        coords = coordinates(w)
        for h in (1, 2, 5):
            row = parse(w, h, coords)
            require(((row["r"], row["L"], row["M"]) == brute_fixed_cut(w, h)), 'exact obligation at line 216')
            tested += 1
    old_bounds = json.loads((OUT / "macro_first_test.json").read_text())
    p, Q = int(old_bounds["log2_3_outward_numerator"]), 2 ** old_bounds["denominator_power"]
    bounds = []
    hs = [32, 128, 512, 2048]
    for h in hs:
        good, bad = allowed_run_count(h, F(p, Q), F(p + 1, Q))
        bounds.append({"h": h, "last_success": good, "next_failed_estimate": bad})
        print("charged larger-core bound", good, flush=True)
    data = json.loads(ft.old.ASSET.read_text())
    output = []
    for source in data["long"]:
        w = source["word"]
        started = time.monotonic()
        coords = coordinates(w)
        print("built prefix order", source["trial"], "seconds", time.monotonic() - started, flush=True)
        for h in hs:
            row = parse(w, h, coords)
            row["name"] = "long " + str(source["trial"])
            row["eligible_by_this_paid_height_test"] = row["r"] <= bounds[hs.index(h)]["last_success"]["r"]
            output.append(row)
            print(row["name"], "h", h, "r", row["r"], "L", row["L"], "M", row["M"],
                  "height test covers", row["eligible_by_this_paid_height_test"], flush=True)
    (OUT / "ordered_core_cover.json").write_text(json.dumps({
        "small_fixed_cut_crosschecks": tested, "conditional_bounds": bounds,
        "fixed_cut_parsings": output}, indent=1) + "\n")


def rooted_test():
    old_bounds = json.loads((OUT / "macro_first_test.json").read_text())
    p, Q = int(old_bounds["log2_3_outward_numerator"]), 2 ** old_bounds["denominator_power"]
    good, bad = allowed_run_count(2048, F(p, Q), F(p + 1, Q), minimum_rooted=True)
    data = json.loads(ft.old.ASSET.read_text())
    output = []
    for item in data["long"]:
        w = item["word"]
        D, labels = ft.old.source(w)
        cut = min(range(len(w)), key=labels.__getitem__)
        require((F(labels[cut], D) > F0), 'exact obligation at line 255')
        w = w[cut:] + w[:cut]
        require((w[0] == 1 and w[-1] >= 2), 'exact obligation at line 257')
        coords = coordinates(w)
        require((all(v > coords[0][0] for v in coords[0][1:])), 'exact obligation at line 259')
        row = parse(w, 2048, coords)
        require((row["initial_and_final_state"] == 0), 'exact obligation at line 261')
        require((row["tokens"][0] == [0, 1, "one"] and row["tokens"][-1][-1] == "core"), 'exact obligation at line 262')
        row.update({"name": "long " + str(item["trial"]), "source_rotation": cut,
                    "minimum_is_a_run_start": True, "root_height_transfer_factor": 1,
                    "covered": row["r"] <= good["r"]})
        output.append(row)
        print("minimum-rooted", row["name"], "cut", cut, "r", row["r"],
              "L", row["L"], "M", row["M"], "covered", row["covered"], flush=True)
    (OUT / "ordered_core_rooted.json").write_text(json.dumps({
        "conditional_bound": good, "next_failed_estimate": bad,
        "rooted_parsings": output}, indent=1) + "\n")


def short_test():
    data = json.loads(ft.old.ASSET.read_text())
    output = []
    for name, w, mu, c in data["sources"]:
        if len(w) != 306:
            continue
        D, labels = ft.old.source(w)
        cut = min(range(len(w)), key=labels.__getitem__)
        w = w[cut:] + w[:cut]
        require((F(labels[cut], D) > F0 and w[0] == 1 and w[-1] >= 2), 'exact obligation at line 283')
        row = parse(w, 32, coordinates(w))
        require((row["initial_and_final_state"] == 0 and row["r"] <= 64), 'exact obligation at line 285')
        row.update({"name": name, "source_rotation": cut,
                    "minimum_is_a_run_start": True, "root_height_transfer_factor": 1})
        output.append(row)
        print("minimum-rooted", name, "h32", "r", row["r"], "L", row["L"], "M", row["M"], flush=True)
    require((len(output) == 3), 'exact obligation at line 290')
    (OUT / "ordered_core_short.json").write_text(json.dumps(output, indent=1) + "\n")


if __name__ == "__main__":
    if "--rooted" in sys.argv:
        rooted_test()
    elif "--short" in sys.argv:
        short_test()
    else:
        main()
