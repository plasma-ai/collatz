"""Fresh CONVERGE implementation of the weld-demand reading, written from the
tracked Setting of leads/rooted_growth_certificate alone.

Definitions used, verbatim from that page:
    T(x) = (3x+1)/2 for odd x, x/2 for even x
    d(x) = v2(x+1)
    D3(x) = max_{j>=0} ( 3 d(T^j x) - 2 j )        (attained)
    x is pd  iff  D3(x) = 3 d(x)
    an anchor is the first odd point of a maximal odd run; with clock r and
    depth d its even exit is e = r + d and its clearance is Q_r = D3(T^e n)
    compliant prefix at threshold V: longest initial segment of the time-ordered
    pd-anchor list on which every clearance is strictly greater than V
    post-tape: anchor clock at least the seed's bitlength

No code, constant, or table is taken from the attack drivers.
"""

import json
import sys


def v2(m):
    """2-adic valuation of a positive integer."""
    return (m & -m).bit_length() - 1


def orbit_to_one(n, tail=4):
    """Orbit clocks 0..c+tail under T, where x_c = 1 is the first hit of 1.

    The tail (1 -> 2 -> 1 -> 2 -> 1) is carried so the terminal odd runs have
    their even exits inside the recorded window; `tail` is even so the last
    recorded clock again holds 1.
    """
    xs = [n]
    x = n
    while x != 1:
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
    conv = len(xs) - 1
    for _ in range(tail):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        xs.append(x)
    return xs, conv


def d3_field(xs):
    """D3 at every clock, by the backward recursion D3_j = max(3 d_j, D3_{j+1} - 2).

    Tail seed: at the clock where x = 1 the depth sequence is 1, 0, 1, 0, ...
    (T: 1 -> 2 -> 1), so D3(1) = max(3*1, 3*0-2, 3*1-4, ...) = 3.
    """
    ds = [v2(x + 1) for x in xs]
    assert xs[-1] == 1 and ds[-1] == 1
    d3 = [0] * len(xs)
    d3[-1] = 3
    for j in range(len(xs) - 2, -1, -1):
        d3[j] = max(3 * ds[j], d3[j + 1] - 2)
    return ds, d3


def anchors(xs, ds, d3, conv):
    """Time-ordered anchor rows (clock, depth, clearance, is_pd), clocks <= conv.

    Clocks past the convergence clock repeat the 1 <-> 2 cycle's single anchor
    and carry no orbit information; they are excluded so the list is exactly the
    orbit's anchors up to and including the terminal 1.
    """
    rows = []
    for r, x in enumerate(xs[:conv + 1]):
        if x % 2 == 0:
            continue
        if r > 0 and xs[r - 1] % 2 == 1:
            continue                      # not the first odd point of its run
        depth = ds[r]
        e = r + depth
        assert e < len(xs), "run exits past the recorded orbit"
        assert xs[e] % 2 == 0, "claimed even exit is odd"
        rows.append((r, depth, d3[e], d3[r] == 3 * depth))
    return rows


def compliant_prefix(rows, V):
    """Longest initial segment of the pd-anchor list with every clearance > V."""
    pd = [(r, dep, Q) for (r, dep, Q, is_pd) in rows if is_pd]
    out = []
    for row in pd:
        if row[2] > V:
            out.append(row)
        else:
            break
    return out, pd


def report(n, V_list, tape_override=None):
    xs, conv = orbit_to_one(n)
    ds, d3 = d3_field(xs)
    rows = anchors(xs, ds, d3, conv)
    bits = n.bit_length() if tape_override is None else tape_override
    out = {
        "n": str(n),
        "bitlength": n.bit_length(),
        "tape_horizon_used": bits,
        "convergence_clock": conv,
        "n_anchors": len(rows),
        "n_pd_anchors": sum(1 for r in rows if r[3]),
        "per_V": {},
    }
    for V in V_list:
        pre, pd = compliant_prefix(rows, V)
        post = [row for row in pre if row[0] >= bits]
        term = pd[len(pre)] if len(pre) < len(pd) else None
        out["per_V"][V] = {
            "prefix": pre,
            "post_tape_in_prefix": post,
            "k": len(post),
            "terminator": term,
        }
    return out


def main():
    n = 14083839511624275732040723641
    rep = report(n, list(range(1, 31)))

    print(f"n = {n}")
    print(f"bitlength            = {rep['bitlength']}")
    print(f"convergence clock    = {rep['convergence_clock']}")
    print(f"anchors / pd anchors = {rep['n_anchors']} / {rep['n_pd_anchors']}")
    print()
    print("V=27 reading:")
    r27 = rep["per_V"][27]
    print(f"  compliant prefix   = {r27['prefix']}")
    print(f"  post-tape in it    = {r27['post_tape_in_prefix']}  (k = {r27['k']})")
    print(f"  terminator         = {r27['terminator']}")
    print()
    print("threshold sweep V=1..30  (k = post-tape compliant pd anchors):")
    ks = {V: rep["per_V"][V]["k"] for V in range(1, 31)}
    for V in range(1, 31):
        print(f"  V={V:2d}  k={ks[V]}  prefix_len={len(rep['per_V'][V]['prefix'])}")
    ge2 = [V for V in range(1, 31) if ks[V] >= 2]
    print()
    print(f"k>=2 exactly for V in {ge2}")
    print(f"claim 'k>=2 iff V<=27 within 1..30' : {ge2 == list(range(1, 28))}")

    # mutation control 1: strict threshold at V=28 (Q=28 must fail Q>28)
    r28 = rep["per_V"][28]
    print()
    print(f"V=28 prefix = {r28['prefix']}  k = {r28['k']}"
          f"  (first pd anchor clearance 28 is not > 28)")

    # mutation control 2: tape horizon 94 -> 95
    rep95 = report(n, [27], tape_override=95)
    print(f"tape horizon 95 at V=27: post-tape rows = "
          f"{rep95['per_V'][27]['post_tape_in_prefix']} "
          f"(k = {rep95['per_V'][27]['k']})")

    dest = sys.argv[1] if len(sys.argv) > 1 else None
    if dest:
        with open(dest, "w") as fh:
            json.dump(rep, fh, indent=1, default=str)
        print(f"report -> {dest}")


if __name__ == "__main__":
    main()
