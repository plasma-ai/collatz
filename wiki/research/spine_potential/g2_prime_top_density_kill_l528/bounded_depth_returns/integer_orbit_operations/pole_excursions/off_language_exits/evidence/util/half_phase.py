"""Exact first tests of the -17 half-phase and source-conditioned selection.

All ordinary tests are finite. The two old bad futures are tested without
installing a new odd-prime guard. Negative shadows only specify cylinders.
"""
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "output"
ASSETS = HERE / "assets"
from .arithmetic import trajectory
from .arithmetic import data, need, residue, step
from .arithmetic import prefix_word

U = "11110111000"
MU = F(2187, 2048)
B = prefix_word()
Q, O0, C0 = data(B)
P0 = F(3**O0, 2**Q)


def half(x):
    need(x % 2 == 1, "actual binary guard for H")
    return (x-17)//2


def shadow(x, limit=10000):
    x = F(x)
    seen, vals, bits = {}, [], []
    for _ in range(limit):
        if x in seen:
            j = seen[x]
            return dict(start=str(vals[0]), values=[str(z) for z in vals],
                        pre="".join(bits[:j]), cycle="".join(bits[j:]),
                        center=str(x), cycle_min=str(min(vals[j:])))
        need(x.denominator % 2 == 1, "rational shadow in Z_2")
        seen[x] = len(vals)
        vals.append(x)
        bit = x.numerator & 1
        bits.append(str(bit))
        x = (3*x+1)/2 if bit else x/2
    raise RuntimeError("unresolved shadow")


def min_product(word):
    p = F(1)
    ans = p
    for e in word:
        p *= F(3 if e == "1" else 1, 2)
        ans = min(ans, p)
    return ans


def cut_rows(n, cuts):
    xs, dx, xi = trajectory(n, cuts)
    m = half(xs[Q][0])
    need(0 < m < n, "positive smaller original source")
    outcuts = [t-Q for t in cuts]
    ys, dy, yi = trajectory(m, outcuts)
    rows = []
    for t in cuts:
        s = t-Q
        x, ox, _ = xs[t]
        y, oy, _ = ys[s]
        need(y == half(x), "same original companion on U boundaries")
        px, py = F(3**ox, 2**t), F(3**oy, 2**s)
        ratio = F(y+1, x+1)*px/py
        need(F(y+1)/py == P0/2*F(x+1)/px-8/py,
             "original completion identity including offset")
        need(ratio < P0/2 < F(9,10), "original full source cap")
        rows.append(dict(t=t, s=s, input_D=dx[t], output_D=dy[s],
                         input_depth=xs[t][2], ratio=str(ratio),
                         output_bits=y.bit_length()))
    return dict(n=str(n), m=str(m), n_mod103=n%103,
                rows=rows, input_info=xi, output_info=yi)


def main():
    old = json.loads((ASSETS/"half_phase_comparison_inputs.json").read_text())
    repaired = []
    for f in old["second_shadow"]:
        n = int(f["original_input"])
        need(n == residue(f['word'])+(1 << len(f['word'])),
             'retained second-shadow input and exact parity word agree')
        cuts = [Q+11*k for k in range(40)]
        row = cut_rows(n, cuts)
        row["r"] = f["r"]
        need(all(a["input_D"] == 12 for a in row["rows"]), "full input pd")
        need(all(a["output_D"] == 12 for a in row["rows"]),
             "second-shadow comparison has full output depth twelve")
        repaired.append(row)
    old2 = json.loads((ASSETS/"half_phase_comparison_inputs.json").read_text())["first_shadow"]
    repaired2 = []
    for f in old2:
        need(int(f['original_input']) == residue(f['input_word'])+(1 << len(f['input_word'])),
             'retained first-shadow input and exact parity word agree')
        row = cut_rows(int(f["original_input"]), [Q, Q+11*f["k"]])
        row["k"], row["h"] = f["k"], f["h"]
        need(all(a["output_D"] <= 12 for a in row["rows"]),
             "first-shadow comparison has full output depth at most twelve")
        repaired2.append(row)

    shadows = {str(r): shadow(-17+(r+17)/2)
               for r in (F(-25,9), F(-1801,9))}
    bad_shadow = shadow(-47)
    need(half(-47) == -32, "new exact pole preimage")
    need(bad_shadow["cycle_min"] == "-10", "input shadow avoids the pole")
    tail = bad_shadow["pre"]+bad_shadow["cycle"]
    padding = 1
    while P0*MU**padding*min_product(tail) < 1:
        padding += 1
    # Keep an entire last U block between each selected cut and the new tail.
    padding = max(40, padding)
    bad = []
    for r in (128,256,512):
        word = B+U*padding+bad_shadow["pre"]+bad_shadow["cycle"]*r+"11111"
        n = residue(word)+(1<<len(word))
        need(min_product(word) >= 1, "all input prefix prices paid")
        row = cut_rows(n, [Q+11*k for k in range(padding)])
        row["r"], row["word"] = r, word
        need(all(a["input_D"] == 12 for a in row["rows"]), "complete input pd")
        # Determine the exact last agreement with -47 and hence with -32.
        xend = n
        for _ in range(Q+11*padding):
            xend = step(xend)
        agree = ((xend+47) & -(xend+47)).bit_length()-1
        need(agree >= len(bad_shadow["pre"])+len(bad_shadow["cycle"])*r,
             "literal shadow precision")
        row["tail_agreement"] = agree
        # H loses one bit, then five even steps reach the negative pole.
        burst = agree-6
        for a in row["rows"]:
            bound = 3*burst-2*(11*padding+5-a["s"])
            need(a["output_D"] >= bound, "new future burst lower bound")
            a["proved_lower_bound"] = bound
        bad.append(row)
    out = dict(map="H(x)=(x-17)/2", coefficient=str(P0/2),
               identity="K_m(11k)=(P0/2) K_n(Q+11k)-8/MU^k",
               shadows=shadows, old_R2_repair=repaired,
               old_R1_repair=repaired2, new_shadow=bad_shadow,
               padding=padding, new_failure=bad)
    (OUT / "half_phase.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(dict(
        repaired_R2=[dict(r=f["r"], n_mod103=f["n_mod103"],
                         max_D=max(a["output_D"] for a in f["rows"])) for f in repaired],
        repaired_R1=[dict(k=f["k"],h=f["h"],
                         max_D=max(a["output_D"] for a in f["rows"])) for f in repaired2],
        new_shadow=bad_shadow, padding=padding,
        failed=[dict(r=f["r"],min_D=min(a["output_D"] for a in f["rows"]),
                     min_bound=min(a["proved_lower_bound"] for a in f["rows"]),
                     input_converges=f["input_info"]["reached_one"],
                     output_converges=f["output_info"]["reached_one"]) for f in bad]
    ),indent=2))


if __name__ == "__main__":
    main()
