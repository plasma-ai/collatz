"""Exact controls for late-input selected windows, without source changes.

The negative-shadow test is a finite template check, explicitly shorter
than its output's required horizon.  The complete-window control uses one
fixed convergent original pair throughout. Neither supplies divergence.
"""
from fractions import Fraction as F

def require(ok, label):
    if not ok:
        raise AssertionError(label)

def T(x, multiplier=3, sign=1):
    return (multiplier * x + sign) // 2 if x % 2 else x // 2

def H(y):
    h, left, right = (0, (y + 1) ** 3, 1)
    while left > right:
        left *= 27
        right *= 32
        h += 1
    return h

def B(ratio):
    h = r = k = 1
    while F(5, 4) ** h <= ratio:
        h += 1
    while F(3, 2) ** r <= ratio:
        r += 1
    while 3 ** k <= 6 * ratio:
        k += 1
    return h + k + (k + 1) * r + r + 2

def required_N(y, ratio, V=0):
    hh, bb = (H(y), B(ratio))
    return hh + V + 2 * (hh + bb) // 3 + 2 * bb + 1

def transport(x, y, a, steps):
    gap = y + 1 - a * (x + 1)
    gaps = [gap]
    for _ in range(steps):
        eps, tau = (x % 2, y % 2)
        aa = a * F(3) ** (tau - eps)
        gap = (3 ** tau * gap + (1 - tau) - aa * (1 - eps)) / 2
        x, y = (T(x), T(y))
        a = aa
        require(gap == y + 1 - a * (x + 1), 'forced literal endpoint identity')
        gaps.append(gap)
    nz = [abs(v) for v in gaps if v]
    return (gaps, max(nz) / min(nz) if nz else F(1))

def run():
    finite = []
    for L in (1, 2, 4, 8, 16):
        N = 3 * L
        y = 2 ** N - 5
        K = 8 * N + 16
        x = 2 ** K
        a = F(y + 5, x + 1)
        gaps, ratio = transport(x, y, a, N)
        require(all((-11 <= g <= -4 for g in gaps)), 'finite negative-shadow strip')
        need = required_N(y, F(11, 4))
        require(N < need, 'template test is not a complete consumer window')
        finite.append(dict(L=L, output=y, input_power=K, checked_steps=N, ratio=str(ratio), complete_window_required=need, complete_window=False))
    K = 4096
    original_input, original_output = (2 ** K, 3)
    ratio_cap = F(32)
    N = required_N(1, ratio_cap)
    complete = []
    C0 = F(32, 3 * (2 ** K + 1))
    for j in (0, 1, 10, 100):
        t, s = (2 * j, 5 + 2 * j)
        x, y = (2 ** (K - t), 1)
        require(K - t > N + 2, 'input stays in its pd depth-zero segment')
        a = F(3, x + 1)
        gaps, ratio = transport(x, y, a, N)
        require(gaps[0] == -1 and ratio <= ratio_cap, 'complete separated gap window')
        require(all((g == 0 or F(1, 8) <= abs(g) <= 4 for g in gaps)), 'uniform complete-window gap bounds')
        px, py = (F(1, 2 ** t), F(9, 32) * F(3, 4) ** j)
        C = a * px / py
        expected = F(2 ** K + 1, 2 ** K + 2 ** (2 * j)) * F(4, 3) ** j
        require(C / C0 == expected, 'original normalized coefficient')
        require(F(1, 2) * F(4, 3) ** j <= C / C0 <= F(4, 3) ** j, 'exponential relative budget growth is visible')
        require(C < 1, 'finite source size can conceal that growth')
        complete.append(dict(t=t, s=s, steps=N, H=H(y), B=B(ratio_cap), input_pd_depth=0, output_envelope=3, ratio_below=32, start_gap=-1, cost_below_one=True, relative_cost_lower=str(F(1, 2) * F(4, 3) ** j), relative_cost_upper=str(F(4, 3) ** j)))
    require(T(3) == 5 and T(5) == 8 and (T(8) == 4) and (T(4) == 2) and (T(2) == 1), 'same original output clock')
    x = 5
    signed = [x]
    for _ in range(3):
        x = T(x, sign=-1)
        signed.append(x)
    require(signed == [5, 7, 10, 5], 'signed control')
    require(F(9, 8) > 1, 'signed cycle expands its linear component')
    payload = dict(negative_shadow_tests=finite, complete_pair=dict(input='2^4096', output=original_output), complete_windows=complete, signed_cycle=signed, scope='Finite literal controls; original input and output both converge.')
    return payload
