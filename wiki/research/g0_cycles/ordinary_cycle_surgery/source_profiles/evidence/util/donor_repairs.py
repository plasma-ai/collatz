"""Complete group, complement and repeated-source repair checks.

The repeated presented word is nonprimitive; all 184756 donor choices
are tested without claiming a theorem for every repetition."""

from __future__ import annotations

from . import donor_symmetry as p



def run(g):
    e = tuple(g["source"])
    D, G, xs = p.source(e)
    orb = p.orbit_test("guarded_singleton", e)
    # One repeated source is a proposed extra-relation repair, not a larger census.
    f = e + e
    repeat = p.exact_words(f, cap=200000)
    p.need(repeat is not None, "bounded repeated donor family")
    p.need(repeat["forcing"] == g["forcing"], "same integer forcing under repetition")
    p.need(
        repeat["G"] > 2 ** len(f),
        "repeated full source divisor exceeds binary height count",
    )
    # Exact donor residue and block-loss histograms for the primitive source.
    tw, aa = p.setup(e)
    r = sum(aa)
    residue_hist = {}
    loss_zero = {}
    first_noncanonical = []
    for subset in p.combinations(range(len(tw)), r):
        subset = set(subset)
        d = tuple(int(i in subset) for i in range(len(tw)))
        t = p.target(e, d)
        R = p.rho(t)
        res = R % G
        residue_hist[res] = residue_hist.get(res, 0) + 1
        if res == 0:
            ell = sum(bit and not a for bit, a in zip(d, aa))
            loss_zero[ell] = loss_zero.get(ell, 0) + 1
        if d != aa and len(first_noncanonical) < 2:
            first_noncanonical.append(
                dict(d=list(d), target=list(t), rho=R, residue=res)
            )
    p.need(sum(residue_hist.values()) == 252, "complete source residue histogram")
    p.need(residue_hist[0] == 1, "unique admitted source")
    out = dict(
        group_test=orb,
        repeated_source=repeat,
        residue_histogram=residue_hist,
        zero_loss_histogram=loss_zero,
        first_noncanonical=first_noncanonical,
    )
    return out
