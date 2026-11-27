"""Integer certificates for two proposed diagonal band closures.

Every fractional quantity here is enclosed by rational intervals whose
endpoints have common denominator 2**80. Integer twentieth powers check
every enclosure; no floating result enters an assertion. The displayed
decimal approximations are only for reading the certified inequalities.
"""
import json
from progression import window, v3
BITS = 80
SCALE = 1 << BITS

def root20_interval(num, den):
    """Return integer L,U with L/SCALE <= (num/den)**(1/20) <= U/SCALE."""
    if not (num >= 0 and den > 0):
        raise AssertionError('Failed obligation: num >= 0 and den > 0')
    target = (num << 20 * BITS) // den
    low = 0
    high = 1 << (target.bit_length() + 19) // 20
    while high - low > 1:
        mid = (high + low) // 2
        if mid ** 20 <= target:
            low = mid
        else:
            high = mid
    if not low ** 20 * den <= num << 20 * BITS:
        raise AssertionError('Failed obligation: low ** 20 * den <= num << 20 * BITS')
    if not high ** 20 * den > num << 20 * BITS:
        raise AssertionError('Failed obligation: high ** 20 * den > num << 20 * BITS')
    return (low, high)

def energy20(m, time, odd, coefficient=3):
    return ((1 << 28 * v3(m + 1)) * coefficient ** (7 * odd), (m + 1) ** 35 * (1 << 7 * time))

def source_generations(m, limit):
    x, time, odd = (m, 0, 0)
    answer = [root20_interval(*energy20(m, time, odd))]
    for _ in range(limit):
        x, h, o = window(x)
        time += h
        odd += o
        answer.append(root20_interval(*energy20(m, time, odd)))
    return answer

def band_generations(K, limit):
    answer = [[0, 0] for _ in range(limit + 1)]
    for m in range(1 << K, 2 << K):
        for g, (low, high) in enumerate(source_generations(m, limit)):
            answer[g][0] += low
            answer[g][1] += high
    return answer

def check_block_expansion():
    rows = band_generations(7, 5)
    for start, length in ((2, 2), (1, 4)):
        low = rows[start + length][0]
        high = rows[start][1]
        if not low > high:
            raise AssertionError('Failed obligation: low > high')
        print(json.dumps(dict(test='certified_block_expansion', K=7, start=start, length=length, denominator=str(SCALE), incoming_upper=str(high), outgoing_lower=str(low), ratio_lower_approx=low / high)))

def check_band_envelope():
    m = 2047
    x, time, odd = (m, 0, 0)
    for _ in range(2):
        x, h, o = window(x)
        time += h
        odd += o
    if not (x, time, odd) == (319234, 26, 21):
        raise AssertionError('Failed obligation: (x, time, odd) == (319234, 26, 21)')
    H = x.bit_length() - 1
    an, ad = energy20(m, time, odd)
    wn, wd = energy20(x, 0, 0)
    lower, upper = root20_interval(an * wd, ad * wn * (1 << 15 * H + 35))
    V = band_generations(10, 0)[0]
    if not lower > 100 * V[1]:
        raise AssertionError('Failed obligation: lower > 100 * V[1]')
    print(json.dumps(dict(test='certified_fresh_band_envelope_loss', source=m, image=x, time=time, odd=odd, target_band=H, denominator=str(SCALE), forced_one_band_mass_lower=str(lower), full_input_band_mass_upper=str(V[1]), amplification_lower_approx=lower / V[1])))

def check_low_original_bands():
    largest = (0, 0)
    for m in range(1, 1 << 12):
        x = m
        for g in range(1000):
            if x in (1, 2):
                largest = max(largest, (g, m))
                break
            x, _, _ = window(x)
        else:
            raise AssertionError(('unpaid original source', m))
    print(json.dumps(dict(test='low_original_bands_exact_core_entry', first=1, last=(1 << 12) - 1, largest_windows=largest[0], witness=largest[1], cycle_two_window_multiplier='3/4')))

def control_window(x, coefficient, offset):
    h = max(1, x.bit_length() - 1)
    odd = 0
    for _ in range(h):
        if x & 1:
            odd += 1
            x = (coefficient * x + offset) // 2
        else:
            x //= 2
    return (x, h, odd)

def check_native_controls():
    if not control_window(10, 3, -1) == (10, 3, 2):
        raise AssertionError('Failed obligation: control_window(10, 3, -1) == (10, 3, 2)')
    K = 12
    V_low = V_high = E_low = E_high = 0
    for m in range(1 << K, 2 << K):
        low, high = root20_interval(*energy20(m, 0, 0))
        V_low += low
        V_high += high
        x, time, odd = (m, 0, 0)
        for _ in range(2):
            x, h, o = control_window(x, 5, 1)
            time += h
            odd += o
        low, high = root20_interval(*energy20(m, time, odd, coefficient=5))
        E_low += low
        E_high += high
    if not E_low > V_high:
        raise AssertionError('Failed obligation: E_low > V_high')
    print(json.dumps(dict(test='native_five_two_window_expansion', source_law='same original v3 weight raised to p; map is native five', K=K, start=0, length=2, denominator=str(SCALE), incoming_upper=str(V_high), outgoing_lower=str(E_low), ratio_lower_approx=E_low / V_high)))
if __name__ == '__main__':
    check_block_expansion()
    check_band_envelope()
    check_low_original_bands()
    check_native_controls()
