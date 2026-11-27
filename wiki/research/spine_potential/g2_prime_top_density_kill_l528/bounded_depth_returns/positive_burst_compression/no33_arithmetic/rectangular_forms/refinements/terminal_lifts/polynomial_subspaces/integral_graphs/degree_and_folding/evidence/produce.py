"""Optional bounded frame-conversion diagnostics; output is disposable.

Run with one or more n (6 or 18), and optional --lll, --popov,
--polycontent, --target. Each method stops at its explicit coefficient
guard. A stopped intermediate computation does not refute odd-input existence.
"""
import json
import math
import sys
import time
from pathlib import Path
import flint
from util.polynomials import P, Y, frame, val, primitive, weak_popov, require
flint.ctx.threads = 1
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent / "output"
HERE.mkdir(exist_ok=True)
def saturate(n, use_lll=False, use_popov=False, use_polycontent=False, target_only=False):
    rows = frame(n)
    r, m = (len(rows), len(rows[0]))
    c = n // 2 + 1
    start = time.monotonic()
    rawL = max((int(x.degree()) for row in rows for x in row))
    record = []
    divided = 0
    maxbits = 0
    for step in range(10 * n * n):
        if use_popov:
            rows = weak_popov(rows)
        if use_polycontent:
            rows = [primitive(row) for row in rows]
        if target_only and any((int(row[n][0]) % 2 for row in rows)):
            break
        order = [n] + [k for k in range(m) if k != n] if target_only else list(range(m))
        const = flint.fmpz_mat([[int(row[k][0]) for k in order] for row in rows])
        h, U = const.hnf(transform=True)
        require(U * const == h and abs(int(U.det())) == 1, 'exact construction obligation')
        new = [[sum((int(U[i, j]) * rows[j][k] for j in range(r)), P()) for k in range(m)] for i in range(r)]
        zero = [i for i in range(r) if all((not h[i, j] for j in range(m)))]
        if not zero:
            rows = new
            break
        for i in zero:
            require(all((not x[0] for x in new[i])), 'exact construction obligation')
            new[i] = [x // Y for x in new[i]]
        divided += len(zero)
        for i, row in enumerate(new):
            content = math.gcd(*(abs(int(x)) for p in row for x in p))
            if content > 1:
                new[i] = [p // content for p in row]
        rows = new
        bits = max((abs(int(x)).bit_length() for row in rows for p in row for x in p))
        maxbits = max(maxbits, bits)
        if step % 25 == 0:
            record.append(dict(step=step, rank=int(const.rank()), bits=bits, divided=divided, first_free_valuation=min((val(row[n]) for row in rows))))
        if use_lll and (step % 4 == 3 or bits > 100):
            flat = flint.fmpz_mat([[int(p[j]) for p in row for j in range(rawL + 1)] for row in rows])
            reduced, T = flat.lll(transform=True)
            require(T * flat == reduced and abs(int(T.det())) == 1, 'exact construction obligation')
            rows = [[P([int(reduced[i, k * (rawL + 1) + j]) for j in range(rawL + 1)]) for k in range(m)] for i in range(r)]
            bits = max((abs(int(x)).bit_length() for row in rows for p in row for x in p))
        if bits >= 20 * n * n:
            (HERE / f'period2_frame_failure_{n}_{int(use_lll)}_{int(use_popov)}_{int(use_polycontent)}_{int(target_only)}.json').write_text(json.dumps(dict(n=n, step=step, bits=bits, divided=divided, rawL=rawL, record=record, reason='intermediate coefficient bound exceeded')) + '\n')
            raise AssertionError(('height explosion', n, step, bits))
    else:
        raise AssertionError('saturation did not end')
    require(all((not sum((p * Y ** ((i - k) ** 2 // 2) for p, k in zip(row, range(c, 2 * n + 1))), P()) for row in rows for i in range(1, n + 1))), 'exact construction obligation')
    odd = [row for row in rows if int(row[n][0]) % 2]
    require(odd, ('no odd character', n))
    odd.sort(key=lambda row: max((abs(int(x)) for p in row[n:] for x in p)))
    row = odd[0]
    L = max((int(x.degree()) for x in row))
    Hf = max((abs(int(x)) for p in row[n:] for x in p))
    H = max((abs(int(x)) for p in row for x in p))
    out = dict(n=n, c=c, rawL=rawL, L=L, Hf=Hf, H=H, steps=step, divided=divided, maxbits=maxbits, odd_constant=int(row[n][0]), paid=576 * 72 ** L * Hf < 9 ** (n * n + 1) * 2 ** (16 * n * n), seconds=round(time.monotonic() - start, 3), record=record, use_lll=use_lll, use_popov=use_popov, use_polycontent=use_polycontent, target_only=target_only)
    (HERE / f'period2_saturated_{n}.json').write_text(json.dumps(dict(**out, R=[[int(x) for x in p] for p in row])) + '\n')
    return {k: v for k, v in out.items() if k != 'record'}

if __name__ == "__main__":
    flags = [arg in sys.argv for arg in ("--lll", "--popov", "--polycontent", "--target")]
    ns = [int(arg) for arg in sys.argv[1:] if not arg.startswith("--")]
    require(bool(ns) and all(n in (6,18) for n in ns), "supported finite diagnostic orders: 6,18")
    for n in ns:
        try:
            print(json.dumps(saturate(n, *flags)), flush=True)
        except (ValueError, AssertionError) as exc:
            print(json.dumps({"n": n, "stopped": str(exc)}), flush=True)
