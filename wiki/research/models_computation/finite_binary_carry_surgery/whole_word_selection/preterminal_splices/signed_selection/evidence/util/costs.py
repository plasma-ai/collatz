"""Exact endpoint-cost tail bases, complete finite graphs and maximum-cut checks."""

from .common import require
from .common import cycle, word, data, splice


def small_cycles(M, d, a=3):
    done, found = (set(), {})
    for start in range(1, M):
        if start in done:
            continue
        x, path, local = (start, [], {})
        while 0 < x < M and x not in done and (x not in local):
            local[x] = len(path)
            path.append(x)
            x = (a * x + d) // 2 if x % 2 else x // 2
        if x in local:
            c = path[local[x] :]
            j = c.index(min(c))
            c = c[j:] + c[:j]
            found[c[0]] = c
        done.update(path)
    require(len(done) == M - 1, "len(done) == M - 1")
    return found


def high_gate(src, target, d, a=3):
    """R=0 runs from source maximum M to n=M/2; U starts at target min."""
    M, z = (max(src), min(target))
    require(M % 2 == 0 and z % 2 == 1, "M % 2 == 0 and z % 2 == 1")
    require(max(target) < M, "max(target) < M")
    im = src.index(M)
    rot = src[im + 1 :] + src[: im + 1]
    j = target.index(z)
    target = target[j:] + target[:j]
    require(target[-1] == 2 * z, "target[-1] == 2 * z")
    U = word(target)[:-1]
    rec = splice(d, rot, len(rot) - 1, U, a=a)
    require(
        rec["R"] == "0" and rec["n"] == M // 2 and (rec["m"] == M),
        "rec['R'] == '0' and rec['n'] == M // 2 and (rec['m'] == M)",
    )
    require(rec["h"] == M // 2 - z > 0, "rec['h'] == M // 2 - z > 0")
    require(
        rec["target"] == target and rec["in_interval"],
        "rec['target'] == target and rec['in_interval']",
    )
    A, S, Q = data(U, a)
    require(rec["Delta"] == 2 * Q - A, "rec['Delta'] == 2 * Q - A")
    require(
        rec["J"] == rec["Delta"] * (M // 2) - d * S,
        "rec['J'] == rec['Delta'] * (M // 2) - d * S",
    )
    return rec


def check_fixture(a, d, x):
    src = cycle(x, d, a)
    M, ws = (max(src), word(src))
    smaller = small_cycles(M, d, a)
    summaries, long_targets = ([], [])
    H = (M - 1).bit_length() - 1
    for z, tgt in sorted(smaller.items()):
        if len(tgt) == 1:
            continue
        rec = high_gate(src, tgt, d, a)
        wt = word(tgt)
        L = (max(tgt) - 1).bit_length() - 1 + H
        row = dict(
            z=z,
            target_max=max(tgt),
            p=len(tgt),
            k=wt.count("1"),
            positive_t_display_bound=L,
            h=rec["h"],
        )
        summaries.append(row)
        if len(tgt) > L:
            row.update(
                target=tgt,
                word=wt,
                Delta=rec["Delta"],
                J=rec["J"],
                interval=tuple(map(str, rec["interval"])),
                U=rec["U"],
            )
            long_targets.append(row)
    print(
        "fixture",
        dict(
            a=a,
            d=d,
            source=src,
            p=len(src),
            k=ws.count("1"),
            M=M,
            H=H,
            smaller_length_ge2=summaries,
            fixed_points=[z for z, c in smaller.items() if len(c) == 1],
        ),
        flush=True,
    )
    for rec in long_targets:
        print("period-cost-exclusion", rec, flush=True)
    return (src, smaller, long_targets)


def asymptotic_checks():
    require(10**4 < 2**7 * 3**4, "10 ** 4 < 2 ** 7 * 3 ** 4")
    require(2**9 > 28 * 12 + 20, "2 ** 9 > 28 * 12 + 20")
    require(540 < 2**10, "540 < 2 ** 10")
    k = 4096
    require(27**k > 540**2 * k**28 * 25**k, "27 ** k > 540 ** 2 * k ** 28 * 25 ** k")
    require(27 * (k - 28) > 25 * k, "27 * (k - 28) > 25 * k")
    print(
        "uniform-cost-threshold-checks",
        dict(period_k=2048, odd_count_k=4096),
        flush=True,
    )
