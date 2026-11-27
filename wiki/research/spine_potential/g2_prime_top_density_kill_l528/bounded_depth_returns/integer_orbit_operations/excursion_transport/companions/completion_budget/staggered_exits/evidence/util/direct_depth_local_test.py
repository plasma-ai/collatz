"""First test of a local paid, scale-preserving full-depth selector.

All paths here are ordinary positive integer paths. Exact complete depth
values are propagated from the verified 1,2 cycle. A finite test cap is
not interpreted as an orbit theorem.
"""
from fractions import Fraction as F
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent.parent/"output"


def need(p, why):
    if not p:
        raise ValueError(why)


def step(n):
    return (3*n+1)//2 if n & 1 else n//2


def dep(n):
    return ((n+1) & -(n+1)).bit_length()-1


cache = {1: 3, 2: 1}


def envelope(n):
    trail = []
    x = n
    while x not in cache:
        trail.append(x)
        x = step(x)
        need(len(trail) < 10000, "finite test has not reached cached cycle")
    D = cache[x]
    for x in reversed(trail):
        D = max(3*dep(x), D-2)
        cache[x] = D
    return cache[n]


def one(x, y, W=15):
    xx, yy, ox, oy = x, y, 0, 0
    first = None
    peak_paid = (0, None)
    failures = []
    prefix_minimum = True
    seen = set()
    for t in range(10000):
        key = (xx, yy, ox-oy)
        if key in seen:
            break
        seen.add(key)
        prefix_minimum &= 3**ox >= 2**t
        if envelope(yy) <= W:
            ratio = F(yy+1, xx+1)*F(3)**(ox-oy)
            row = dict(time=t, x=str(xx), y=str(yy), D_y=envelope(yy),
                       ratio=str(ratio), input_prefix_P_ge_1=prefix_minimum)
            if ratio <= F(9, 10):
                if yy+1 > peak_paid[0]:
                    peak_paid = (yy+1, row)
                if (yy+1)**2 >= y+1 and first is None:
                    first = row
            elif len(failures) < 3:
                failures.append(row)
        ox += xx & 1
        oy += yy & 1
        xx, yy = step(xx), step(yy)
    else:
        raise ValueError("pair did not reach its finite joint cycle cap")
    return dict(x=str(x), y=str(y), initial_D_x=envelope(x),
                initial_D_y=envelope(y), first=first,
                peak_paid_z=str(peak_paid[0]), peak_paid_row=peak_paid[1],
                first_cost_failures=failures)


def main():
    tested = shallow = easy = hard = 0
    failed = []
    nontrivial = []
    for q in range(1, 65536, 2):
        x, y = 32*q-1, 17*q-1
        tested += 1
        if envelope(x) != 15:
            continue
        shallow += 1
        if envelope(y) <= 15:
            easy += 1
            continue
        hard += 1
        row = one(x, y)
        if row['first'] is None:
            failed.append(row)
        elif len(nontrivial) < 12:
            nontrivial.append(row)
    report = dict(tested=tested, shallow=shallow, immediate=easy,
                  nontrivial=hard, failures=len(failed), failed=failed,
                  successful_samples=nontrivial, cached_states=len(cache))
    (HERE/'direct_depth_local_test.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: report[k] for k in ('tested','shallow','immediate',
                                           'nontrivial','failures','cached_states')}))
    print(json.dumps(failed[:3], indent=2))


if __name__ == '__main__':
    main()
