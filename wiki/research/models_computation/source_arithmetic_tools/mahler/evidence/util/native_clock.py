"""Deterministic clock checks; see the evidence index for scope."""
from .checks import require
import itertools
import json
from pathlib import Path
from .recurrence import bm
from .native_fixtures import least_t0, pred, Rstar, p, q, native_ok
BASE = Path(__file__).resolve().parents[1] / 'output'

def main():
    tested = 0
    eligible = 0
    minimum = None
    extras = 0
    for length in range(1, 13):
        for digits in itertools.product((8, 9), repeat=length):
            t0 = least_t0(digits)
            t = t0
            for d in digits:
                require((p * t - d) % q == 0, 'clock: (p * t - d) % q == 0')
                t = (p * t - d) // q
            end = t
            hist = []
            while True:
                v, d = pred(t)
                if v is None:
                    break
                hist.append(d)
                t = v
            hist.reverse()
            B = len(hist)
            require(B >= length and hist[-length:] == list(digits), 'clock: B >= length and hist[-length:] == list(digits)')
            require(native_ok(t, hist), 'clock: native_ok(t, hist)')
            h, C = bm([9 - d for d in hist])
            clock = Rstar(end)
            tested += 1
            extras += B > length
            if 10 * h > B:
                continue
            eligible += 1
            require(115 * t - 8 > 2 ** (6 * B), 'clock: 115 * t - 8 > 2 ** (6 * B)')
            require(clock >= -700, 'clock: clock >= -700')
            if minimum is None or clock < minimum['Rstar']:
                minimum = dict(Rstar=clock, root=str(t), endpoint=str(end), B=B, h=h, digits=list(hist), requested_length=length)
    require(tested == 8190 and extras == 67 and eligible == 18,
            'clock: full-history coverage and eligible counts')
    require(minimum['Rstar'] == 317, 'clock: retained finite eligible minimum')
    ans = dict(tested=tested, extra_predecessor_cases=extras, eligible=eligible, partial_floor=-700, minimum_eligible=minimum)
    print(ans, flush=True)
    (BASE / 'clock.json').write_text(json.dumps(ans, indent=2) + '\n')
