"""First-test new packet transfers against the complete direct slope query."""

from pathlib import Path
from fractions import Fraction
import json, sys, time
from balanced_transfers import catalogue, tail_search
from packet_budget import step

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def certificate(residue, s, row, ans, t):
    mod = 3**s
    binary = 8**t
    n = residue + mod * ((-3 - residue) * pow(mod, -1, binary) % binary)
    if n <= 0:
        n += mod * binary
    n += mod * binary
    x = n
    for _ in range(2 * t):
        x = step(x)
    meeting = x
    H = 'UV' * (t - row['tmin']) + row['H'] + ans['word']
    for ch in H:
        if ch == 'P':
            x = 4 * x + 2
        elif ch == 'U':
            if not x % 3 == 0:
                raise ValueError('Exact arithmetic obligation failed: x % 3 == 0')
            x = 4 * x // 3
        else:
            if not x % 3 == 2:
                raise ValueError('Exact arithmetic obligation failed: x % 3 == 2')
            x = (2 * x - 1) // 3
    c = 3 * 2 ** row['a'] - row['y'] - 1
    e = row['a']
    f = 0
    for ch in ans['word']:
        if ch == 'P':
            c = 4 * c + 2 * 3**f
            e += 2
        elif ch == 'U':
            c *= 4
            e += 2
            f += 1
        else:
            c = 2 * c - 3**f
            e += 1
            f += 1
    if not (3**f * x == 2**e * n + c and x < n and (x >= 0)):
        raise ValueError(
            'Exact arithmetic obligation failed: 3 ** f * x == 2 ** e * n + c and x < n and (x >= 0)'
        )
    z = x
    for _ in H:
        z = step(z)
    if not z == meeting:
        raise ValueError('Exact arithmetic obligation failed: z == meeting')
    return dict(
        residue=residue,
        s=s,
        t=t,
        n=n,
        m=x,
        meeting=meeting,
        word=H,
        numerator=2**e,
        denominator=3**f,
        constant=c,
        price=str(Fraction(2**e, 3**f)),
    )


def run(s):
    amax = 0
    while 2 ** (amax + s) < 3**s:
        amax += 1
    cat = catalogue(amax - 1)
    rows = cat['rows']
    if not not cat['unresolved']:
        raise ValueError("Exact arithmetic obligation failed: not cat['unresolved']")
    new = []
    direct = joint = 0
    start = time.monotonic()
    for residue in range(3**s):
        base = tail_search(residue, 0, 2, s)
        if not base['status'] != 'cap':
            raise ValueError(
                "Exact arithmetic obligation failed: base['status'] != 'cap'"
            )
        if base['status'] == 'paid':
            direct += 1
            joint += 1
            continue
        for row in rows:
            if row['y'] == 2:
                continue
            ans = tail_search(residue, row['a'], row['y'], s)
            if not ans['status'] != 'cap':
                raise ValueError(
                    "Exact arithmetic obligation failed: ans['status'] != 'cap'"
                )
            if ans['status'] == 'paid':
                joint += 1
                if len(new) < 20:
                    new.append(
                        dict(
                            transfer=row,
                            tail=ans,
                            certificates=[
                                certificate(residue, s, row, ans, t)
                                for t in (
                                    max(1, row['tmin']),
                                    max(1, row['tmin']) + 1,
                                    max(1, row['tmin']) + 10,
                                )
                            ],
                        )
                    )
                break
    out = dict(
        s=s,
        amax=amax - 1,
        modulus=3**s,
        direct_classes=direct,
        joint_classes=joint,
        new_examples=new,
        seconds=time.monotonic() - start,
    )
    (HERE / f'transfer_suppliers_{s}.json').write_text(json.dumps(out, indent=2))
    print(
        json.dumps(
            dict(
                s=s,
                direct=direct,
                joint=joint,
                examples=new[:2],
                seconds=out['seconds'],
            )
        ),
        flush=True,
    )
    return out


if __name__ == '__main__':
    for s in [int(x) for x in sys.argv[1:]] or [4, 6, 8]:
        run(s)
