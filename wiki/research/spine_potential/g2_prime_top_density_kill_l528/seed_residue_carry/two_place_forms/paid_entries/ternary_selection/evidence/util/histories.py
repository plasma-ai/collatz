"""Exact deterministic checks for the stated ordinary-word domains."""

from fractions import Fraction as F
from .checks import require


def step(x, A=3, c=1):
    return (A * x + c) // 2 if x % 2 else x // 2


def history(n, A=3, c=1, cap=10000):
    out = []
    seen = set()
    x = n
    P = F(1)
    while x not in seen and len(out) < cap:
        seen.add(x)
        out.append((x, P))
        odd = x % 2
        x = step(x, A, c)
        P *= F(A if odd else 1, 2)
    require(x in seen, "complete finite history before the declared safety cap")
    return (out, (x, P))


def first_meeting(n, m, A=3, c=1):
    h, _ = history(n, A, c)
    positions = {x: (j, P) for j, (x, P) in enumerate(h)}
    g, _ = history(m, A, c)
    for k, (y, Q) in enumerate(g):
        if y in positions:
            j, P = positions[y]
            no = sum((z % 2 for z, _ in h[:j]))
            mo = sum((z % 2 for z, _ in g[:k]))
            return dict(
                original=n,
                competitor=m,
                endpoint=y,
                original_steps=j,
                competitor_steps=k,
                original_odd=no,
                competitor_odd=mo,
                odd_excess=mo - no,
                time_excess=k - j,
                ratio=str(Q / P),
            )
    return None


def replay():
    fixtures = [
        (12, 2920730981538732438103, 27692856713848722376095),
        (
            24,
            20127668544328291988181674056598127396565591,
            89355408946542630272314463647019585568685167,
        ),
        (
            36,
            174224152747756474283323988432649966342519024263431618650347791831,
            3716781925285471451377578419896532615307072517619874531207419559079,
        ),
    ]
    rows = []
    for K, v, n in fixtures:
        h, cycle = history(n)
        positions = {x: (j, P) for j, (x, P) in enumerate(h)}
        head = 36 * v + 31
        a = 32 * v + 27
        t, P = positions[head]
        ha, _ = history(a)
        apos = {x: (j, Q) for j, (x, Q) in enumerate(ha)}
        witnesses = []
        for k in (0, 1, 2, 4, K // 2, K):
            x, Pk = h[t + 7 * k]
            j, Q = apos[x]
            require(Q == F(9, 8) * F(243, 128) ** k, "Q == F(9, 8) * F(243, 128) ** k")
            require(Q / Pk == F(9, 8) / P, "Q / Pk == F(9, 8) / P")
            witnesses.append(dict(blocks=k, relative=str(Q / Pk), source=a))
        rows.append(
            dict(
                K=K,
                original=n,
                head=head,
                entry_steps=t,
                entry_price=str(P),
                first_one=positions[1][0],
                inherited=witnesses,
                first_meeting=first_meeting(n, a),
            )
        )
    for row, ratio in zip(rows, ("8/27", "8192/59049", "2/3")):
        require(
            all((w["relative"] == ratio for w in row["inherited"])),
            "all((w['relative'] == ratio for w in row['inherited']))",
        )
    local = [first_meeting(23328 * t + 7335, 16384 * t + 5151) for t in range(17)]
    require(
        all((F(r["ratio"]) == F(729, 512) for r in local)),
        "all((F(r['ratio']) == F(729, 512) for r in local))",
    )
    signed = []
    for n in (1, 5, 17):
        h, end = history(n, 3, -1)
        require(end[0] == n, "end[0] == n")
        signed.append(dict(n=n, period=len(h), price=str(end[1])))
    five = first_meeting(13, 5, 5, 1)
    require(F(five["ratio"]) == F(5, 2), "F(five['ratio']) == F(5, 2)")
    return dict(
        histories=rows, local_paid_family=local, signed_cycles=signed, native_five=five
    )
