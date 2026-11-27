"""Counterexample search, not an all-depth proof, for L5841."""
from paths import OUT, ASSETS
import json
import time
from pathlib import Path
from core import step, address
outdir = OUT
start = time.monotonic()
exceptions = {3, 7, 15, 51}
bad = []
unresolved = []
same = 0
tested = 0
max_time = (0, None)
long_equal = []
for w in range(1, 1202, 2):
    if w % 3 == 0:
        continue
    pow3 = 1
    for k in range(129):
        for l in range(3):
            n = (w * pow3 << l) - 3
            if n <= 0:
                continue
            tested += 1
            x = n
            word = []
            for t in range(1, 20001):
                x, ch = step(x)
                word.append(ch)
                ww, ll, kk = address(x)
                if ww <= w:
                    if t > max_time[0]:
                        max_time = (t, n)
                    if ww == w:
                        same += 1
                        W, WW = (2 * l + 3 * k, 2 * ll + 3 * kk)
                        row = dict(n=n, w=w, L=l, K=k, end=x, time=t, W=W, W_end=WW, word=''.join(word))
                        if t > 25:
                            long_equal.append(row)
                        if WW >= W and n not in exceptions:
                            bad.append(row)
                    break
            else:
                unresolved.append(dict(n=n, w=w, L=l, K=k, last=x))
        pow3 *= 3
    if bad:
        break
result = dict(tested=tested, same_unit=same, counterexamples=bad, unresolved=unresolved, max_time=max_time, long_same_unit=sorted(long_equal, key=lambda r: r['time'], reverse=True)[:20], seconds=time.monotonic() - start, scope='gcd(w,6)=1, 1<=w<=1201, L=0,1,2, 0<=K<=128; time cap 20000')
(outdir / 'return_scan.json').write_text(json.dumps(result, indent=2))
print(json.dumps({k: v for k, v in result.items() if k != 'long_same_unit'}))
