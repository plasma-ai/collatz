"""First test: shallow high-complexity tapes can have large alignment lag."""

import json
import random
from pathlib import Path
from flint import fmpz_mat
from .common import need

HERE = Path(__file__).resolve().parent


def bm_normals(bits, retain=False):
    C, B, L, wait, hist = (1, 1, 0, 1, 0)
    normals = []
    for N, bit in enumerate(bits):
        hist = hist << 1 | bit
        d = (C & hist).bit_count() % 2
        if d:
            old = C
            C ^= B << wait
            if 2 * L <= N:
                new = N + 1 - L
                normals.append(
                    dict(
                        order=new,
                        previous=L,
                        defect_index=N,
                        recurrence_bits=old if retain else None,
                    )
                )
                L = new
                B = old
                wait = 1
            else:
                wait += 1
        else:
            wait += 1
    return normals


def check_normal_algorithm():
    rng = random.Random(4360)
    checks = 0
    for _ in range(30):
        bits = [rng.randrange(2) for _ in range(45)]
        orders = {r["order"] for r in bm_normals(bits)}
        for h in range(1, 23):
            det = (
                int(fmpz_mat([[bits[i + j] for j in range(h)] for i in range(h)]).det())
                % 2
            )
            need(
                (h in orders) == bool(det),
                "normal-order algorithm versus exact determinant",
            )
            checks += 1
    return checks


def longest_repeat(word):
    n = len(word)
    sa = list(range(n))
    rank = list(word)
    k = 1
    while k < n:
        sa.sort(key=lambda i: (rank[i], rank[i + k] if i + k < n else -1))
        nr = [0] * n
        for j in range(1, n):
            a, b = (sa[j - 1], sa[j])
            nr[b] = nr[a] + (
                (rank[a], rank[a + k] if a + k < n else -1)
                != (rank[b], rank[b + k] if b + k < n else -1)
            )
        rank = nr
        if rank[sa[-1]] == n - 1:
            break
        k *= 2
    pos = [0] * n
    for j, i in enumerate(sa):
        pos[i] = j
    h, best, witness = (0, 0, None)
    for i in range(n):
        j = pos[i]
        if j == 0:
            h = 0
            continue
        t = sa[j - 1]
        while i + h < n and t + h < n and (word[i + h] == word[t + h]):
            h += 1
        if h > best:
            best, witness = (h, [i, t])
        if h:
            h -= 1
    return dict(length=best, starts=witness)


def run():
    checks = check_normal_algorithm()
    scout = random.Random(4362)
    for size in range(5, 41):
        word = [scout.randrange(2) for _ in range(size)]
        brute = 0
        for i in range(size):
            for j in range(i + 1, size):
                h = 0
                while j + h < size and word[i + h] == word[j + h]:
                    h += 1
                brute = max(brute, h)
        need(
            longest_repeat(word)["length"] == brute,
            "suffix array versus exhaustive repeat comparison",
        )
    retained = json.loads((HERE.parent / "assets/lag_word.json").read_text())
    depth_input = retained["depth_bits"]
    need(
        len(depth_input) == 2 * (32 + 512 + 8192) and set(depth_input) == {"0", "1"},
        "retained depth word domain",
    )
    depth_iter = iter(map(int, depth_input))
    depth_bits = []
    phase_rows = []
    parity = []
    for count in (32, 512, 8192):
        for prob_numerator in (1, 3):
            start = len(parity)
            a = [next(depth_iter) for _ in range(count)]
            depth_bits.extend(a)
            for bit in a:
                parity.extend([1] * (2 + bit) + [0])
            phase_rows.append(
                dict(
                    count=count,
                    probability_numerator=prob_numerator,
                    start=start,
                    end=len(parity),
                    ones=sum(a),
                )
            )
    for d in (2, 3):
        for nxt in (2, 3):
            need(3 * nxt - 2 * (d + 1) <= 3 * d, "shallow pd at next block")
    pref = [0]
    for bit in parity:
        pref.append(pref[-1] + bit)
    normals = bm_normals(parity, retain=True)
    cases = []
    for row in phase_rows:
        if row["probability_numerator"] != 1:
            continue
        target = 2 * row["end"] // 3
        eligible = [
            r
            for r in normals
            if abs(r["order"] - 1 - target) <= 32
            and (3 * (r["order"] - 1) + 1) // 2 + (r["order"] - 1) + 1 < len(parity)
        ]
        need(eligible, "nearby leading normal order in first test")
        rec = min(eligible, key=lambda r: abs(r["order"] - 1 - target))
        m = rec["order"] - 1
        n = (3 * m + 1) // 2
        counts = [pref[i + m] - pref[i] for i in range(n + 1)]
        lag = max(counts) - min(counts)
        active_lag = max(
            (max(counts) - counts[i] for i in range(n + 1) if parity[i + m - 1] == 0)
        )
        prefix = parity[: n + m + 1]
        repeated = longest_repeat(prefix)
        old = rec["recurrence_bits"]
        h = rec["previous"]
        N = rec["defect_index"]
        hist = 0
        for j, bit in enumerate(parity[: N + 1]):
            hist = hist << 1 | bit
            if j >= h and j < N:
                need(
                    (hist & old).bit_count() % 2 == 0,
                    "normal witness earlier recurrence",
                )
            if j == N:
                need((hist & old).bit_count() % 2 == 1, "normal witness first defect")
        need(
            N + 1 - h == m + 1 and N >= 2 * h,
            "first-defect determinant identity applies",
        )
        datum = dict(
            m=m,
            n=n,
            phase_boundary=row["end"],
            target=target,
            lag_at_column_m=lag,
            lag_rate=lag / m,
            active_deposit_lag=active_lag,
            initial_odd=pref[m],
            last_row_odd=pref[n + m] - pref[n],
            longest_parity_repeat=repeated,
            all_length_m_windows_distinct=repeated["length"] < m,
            normal_witness={
                **rec,
                "recurrence_bits": bin(old)[2:],
                "recurrence_encoding": "binary, constant term at right",
            },
        )
        cases.append(datum)
    out = dict(
        normal_checks=checks,
        phase_rows=phase_rows,
        depth_bits="".join(map(str, depth_bits)),
        parity_length=len(parity),
        cases=cases,
        longest_depth_repeat=longest_repeat(depth_bits),
    )
    for actual, expected in zip(cases, retained["cases"], strict=True):
        for key in (
            "m",
            "n",
            "lag_at_column_m",
            "active_deposit_lag",
            "longest_parity_repeat",
            "normal_witness",
        ):
            need(actual[key] == expected[key], "retained lag witness: " + key)
    return out
