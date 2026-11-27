"""First test of the source-side repair on the same prescribed original.

This scans one originally affordable donor at all matched anchor clocks through
32768; it does not enumerate other donors or later clocks.
"""
import json
import sys
import time
from pathlib import Path

HERE=Path(__file__).resolve().parent.parent/'output'
HERE.mkdir(parents=True,exist_ok=True)
from guard_code import P, need
from util.fixed_input import target_parameter


def run_pair(t, limit):
    N = 527+P*t
    need(N > 4*limit+20, 'ordinary coefficient separation at all tested cuts')
    modulus = 1 << (limit+1)
    z = pow(3, N, modulus)
    x = z-1
    y = z*pow(3, -1, modulus) % modulus-1
    a = b = C = D = 0
    ws = []
    wd = []
    returns = []
    contacts = []
    checkpoints = []
    for j in range(limit):
        xo, yo = x & 1, y & 1
        ws.append('O' if xo else 'E')
        wd.append('O' if yo else 'E')
        if xo:
            x = (3*x+1)//2
            a += 1
            C *= 3
        else:
            x //= 2
            C += 1 << j
        if yo:
            y = (3*y+1)//2
            b += 1
            D *= 3
        else:
            y //= 2
            D += 1 << j
        # The initial residues determine all letters through the limit.
        r = j+1
        if a+1 == b:
            need((D-C) % (1 << r) == 0, 'equal leading terms have integer difference')
            delta = (D-C) >> r
            returns.append({'r': r, 'donor_minus_source': str(delta)})
            if delta == 0:
                contacts.append({'r': r, 'source_odds': a, 'donor_odds': b,
                                 'source_clock': 'N+'+str(r+9),
                                 'donor_clock': 'N+'+str(r-1)})
                break
        if r in (3942, 7442, 7500, 10000, 16384, 32768):
            checkpoints.append({'r': r, 'source_odds': a, 'donor_odds': b,
                                'relative_odd_exponent': a+1-b})
    return {'limit': limit, 'checked': r, 'contacts': contacts,
            'equal_slope_returns': returns, 'checkpoints': checkpoints,
            'source_word': ''.join(ws), 'donor_word': ''.join(wd)}


if __name__ == '__main__':
    started = time.monotonic()
    calibration = run_pair(7429+(1 << 2048), 7360)
    need(calibration['contacts'] and calibration['contacts'][0]['r'] == 7359,
         'known paid original retained by fresh native replay')
    hard = run_pair(target_parameter(), 32768)
    result = {'calibration': calibration, 'hard': hard,
              'scope': 'donor 2**(N-1)-1 at all equal anchor clocks through 32768 only',
              'seconds': time.monotonic()-started}
    (HERE/'paired_extension.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'calibration_contacts': calibration['contacts'],
                      'hard_contacts': hard['contacts'],
                      'hard_equal_slopes': hard['equal_slope_returns'],
                      'hard_checkpoints': hard['checkpoints'],
                      'seconds': result['seconds']}), flush=True)
