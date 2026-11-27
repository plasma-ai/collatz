"""Clearing content: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
import json

HERE = OUT
import odd_content as O

G, J, ex, cs = O.G, O.J, O.ex, O.cs


def check(S, label):
    P, _ = G.guarded_chart(S)
    data = G.image_data(P)
    _, images, _ = data
    s = min((G.v2(x) for v in images for x in v if x))
    I = [tuple((x >> s for x in v)) for v in images]
    unit = next((v for v in I if v[0] & 1))
    r = G.v2(cs.combine.det(*I))
    rhoI = -unit[1] * pow(unit[0], -1, 1 << r) % (1 << r)
    H = P["H"]
    Q = 1 << H
    _require(
        H < r and (rhoI - P["rho"]) % Q == 0, "H < r and (rhoI - P['rho']) % Q == 0"
    )
    gap = r - H
    _, JJ, _, d2, loss = O.invariants(images)
    target = O.odd(d2) // loss
    phys = [(u[0], Q * u[1] - P["rho"] * u[0]) for u in P["U"]]
    A3 = (cs.combine.det(phys[0], JJ[1]), cs.combine.det(JJ[0], phys[0]))
    B3 = (cs.combine.det(phys[1], JJ[1]), cs.combine.det(JJ[0], phys[1]))
    modulus = 9 if loss == 3 else 3
    t3 = next(
        (t for t in (1, 2) if any(((3 * a + t * b) % modulus for a, b in zip(A3, B3))))
    )
    w = (rhoI - P["rho"]) // Q
    A2 = w * P["U"][0][0] + P["U"][0][1]
    B2 = w * P["U"][1][0] + P["U"][1][1]
    _require(B2 & 1, "B2 & 1")
    rows = []
    for j in range(gap + 1):
        bits = gap if j == 0 else gap - j + 1
        M2 = 1 << bits
        target2 = 0 if j == 0 else 1 << gap - j
        t2 = (target2 - 3 * A2) * pow(B2, -1, M2) % M2
        t0 = next((t2 + M2 * k for k in range(3) if (t2 + M2 * k) % 3 == t3))
        hits = []
        for ell in range(1001):
            t = t0 + 3 * M2 * ell
            z = cs.add(cs.scale(phys[0], 3), phys[1], t)
            L = O.denominator(images, z)
            _require(G.v2(L) == s + j, "G.v2(L) == s + j")
            if O.odd(L) != target:
                continue
            rec = G.lift_record(P, z, data)
            _require(
                rec["delta"] == s + j and int(rec["content_hex"], 16) == L,
                "rec['delta'] == s + j and int(rec['content_hex'], 16) == L",
            )
            h = F(*[int(x, 16) for x in rec["h1_hex"]])
            _require(
                h * P["pair_gain"] / Q <= 15 + 8 * t,
                "h * P['pair_gain'] / Q <= 15 + 8 * t",
            )
            rec.update(
                t=t,
                two_modulus_bits=bits,
                progression_index=ell,
                cost_over_sigma=float(h * P["pair_gain"] / Q),
            )
            hits.append(rec)
            if len(hits) == 2:
                break
        _require(len(hits) == 2, "len(hits) == 2")
        rows.append(dict(delta=s + j, witnesses=hits))
    return dict(
        label=label,
        N=P["N"],
        H=H,
        common_two=s,
        intrinsic_precision=r,
        max_odd_content_hex=hex(target),
        three_loss=loss,
        strata=rows,
    )


def run():
    raw = json.loads((OUT / "clearing_scan.json").read_text())
    rows = []
    for rec in raw["exceptions"]:
        if rec["tau"] is not None or rec["r"] <= rec["H"]:
            continue
        letters = [int(c) for c in rec["letters"]]
        old = cs.burst_word
        cs.burst_word = lambda _: letters
        try:
            S = ex.setup("burst", rec["N"])
        finally:
            cs.burst_word = old
        result = check(S, f"trial{rec['trial']}_N{rec['N']}")
        rows.append(result)
    _require(len(rows) == 62, "len(rows) == 62")
    orbit0 = cs.orbit_coefficients
    setup0 = J.norms.setup

    def setup(_, N):
        cs.orbit_coefficients = lambda M, K: orbit0(1587, K)
        try:
            S = setup0("seed7", N)
        finally:
            cs.orbit_coefficients = orbit0
        S["M"] = S["src"] = 1587
        return S

    J.norms.setup = setup
    try:
        rows.append(check(ex.setup("seed1587", 6), "actual1587"))
    finally:
        J.norms.setup = setup0
    out = dict(
        cuts=len(rows),
        strata=sum((len(r["strata"]) for r in rows)),
        max_contact_gap=max((r["intrinsic_precision"] - r["H"] for r in rows)),
        records=rows,
    )
    (HERE / "clearing_content.json").write_text(json.dumps(out, indent=2) + "\n")
    print({k: v for k, v in out.items() if k != "records"}, flush=True)
