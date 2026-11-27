"""Exact first test of shallow-pd transfer to real tail minima.

This checks a formal affine tape, not an integer orbit. Finite integer
realizers are separately checked and are allowed to change with the horizon.
The infinite assertions are proved in the retained proofs, not by this finite test.
"""
from .checks import require
from fractions import Fraction as Q

def parameters(j, deep_blocks=1):
    depth = j + 8
    runs = depth + 1
    odds = deep_blocks * depth + 2 * runs
    base_time = deep_blocks * (depth + 1) + 3 * runs
    e = (3 ** (odds + 1)).bit_length() - 1 - (base_time + 2)
    require(e >= 1, 'tail_minimum_bridge:20: e >= 1')
    lam = Q(3 ** odds, 2 ** (base_time + e))
    require(Q(4, 3) <= lam < Q(8, 3), 'tail_minimum_bridge:22: Q(4, 3) <= lam < Q(8, 3)')
    block_multiplier = Q(3 ** depth, 2 ** (depth + 1))
    deep_constant = sum((block_multiplier ** i / 2 for i in range(deep_blocks)), Q(0))
    constant = ((deep_constant + 4) * Q(9, 8) ** runs - 4) / 2 ** e + 1 - Q(1, 2 ** e)
    require(0 < constant < 2, 'tail_minimum_bridge:26: 0 < constant < 2')
    word = ([1] * depth + [0]) * deep_blocks + [1, 1, 0] * runs + [0] * e
    require(len(word) == base_time + e, 'tail_minimum_bridge:28: len(word) == base_time + e')
    return (depth, runs, e, lam, constant, word)

def envelope_repair_test():
    """Test the stronger U_t=z_t^3 (3/2)^D3_t tail-minimum repair."""
    word, starts, anchors = ([], [], [])
    for j in range(16):
        d, r, e, lam, c, stage = parameters(j, 2)
        starts.append(len(word))
        anchors.append(len(word) + 2 * (d + 1))
        word.extend(stage)
    ds = depths(word)
    envelope = [0] * (len(word) + 1)
    envelope[-1] = 3 * (16 + 8)
    for t in range(len(word) - 1, -1, -1):
        envelope[t] = max(3 * ds[t], envelope[t + 1] - 2)
    for j, t in enumerate(starts):
        require(envelope[t] == 3 * (j + 8), 'tail_minimum_bridge:48: envelope[t] == 3 * (j + 8)')
    for t in anchors:
        require(ds[t] == 2 and envelope[t] == 6, 'tail_minimum_bridge:50: ds[t] == 2 and envelope[t] == 6')
    values = affine(word, Q(4))
    weighted = [z ** 3 * Q(3, 2) ** env for z, env in zip(values, envelope)]
    rows = []
    for j, start in enumerate(starts):
        d, r, e, lam, c, stage = parameters(j, 2)
        end = start + len(stage)
        cutoff = (2 * d + 18) // 5
        require(weighted[end] < Q(3, 2) ** 12 * weighted[start], 'tail_minimum_bridge:60: weighted[end] < Q(3, 2) ** 12 * weighted[start]')
        require(all((weighted[t] > weighted[end] for t in range(start + cutoff, end))), 'tail_minimum_bridge:61: all((weighted[t] > weighted[end] for t in range(start + cutoff, end)))')
        suffix_min = weighted[end]
        offsets = []
        for t in range(end - 1, start - 1, -1):
            if weighted[t] <= suffix_min:
                offsets.append(t - start)
                suffix_min = weighted[t]
        require(all((i < cutoff for i in offsets)), 'tail_minimum_bridge:68: all((i < cutoff for i in offsets))')
        require(all((5 * ds[start + i] > 3 * d - 14 for i in offsets)), 'tail_minimum_bridge:69: all((5 * ds[start + i] > 3 * d - 14 for i in offsets))')
        rows.append({'stage': j, 'depth': d, 'weighted_minimum_offsets': sorted(offsets), 'minimum_observed_depth': min((ds[start + i] for i in offsets)), 'cutoff': cutoff})
    return {'status': 'PASS', 'stages': 16, 'time': len(word), 'rows': rows}

def affine(word, z):
    values = [z]
    for bit in word:
        z = 3 * z / 2 if bit else (z + 1) / 2
        values.append(z)
    return values

def depths(word):
    out = [0] * len(word)
    for i in range(len(word) - 1, -1, -1):
        if word[i]:
            out[i] = 1 + (out[i + 1] if i + 1 < len(word) else 0)
    return out

def least_positive_seed(word):
    c, power, odds = (0, 1, 0)
    for bit in word:
        if bit:
            c = 3 * c + power
            odds += 1
        power *= 2
    residue = -c * pow(3 ** odds, -1, power) % power
    return residue or power

def run():
    all_bits = []
    stage_rows = []
    z = Q(4)
    starts = []
    pd_positions = []
    for j in range(16):
        depth, runs, e, lam, constant, word = parameters(j)
        start = len(all_bits)
        starts.append(start)
        pd_positions.append(start + depth + 1)
        values = affine(word, z)
        endpoint = values[-1]
        require(endpoint == lam * z + constant, 'tail_minimum_bridge:116: endpoint == lam * z + constant')
        require(z < endpoint < Q(27, 8) * z, 'tail_minimum_bridge:117: z < endpoint < Q(27, 8) * z')
        require(all((v > endpoint for v in values[3:-1])), 'tail_minimum_bridge:118: all((v > endpoint for v in values[3:-1]))')
        require(all((v >= z for v in values)), 'tail_minimum_bridge:119: all((v >= z for v in values))')
        stage_rows.append({'j': j, 'depth': depth, 'shallow_runs': runs, 'extra_zeros': e, 'time': len(word), 'lambda': str(lam), 'constant': str(constant), 'start_time': start, 'tail_minimum_candidate_offsets': [i for i in range(3) if values[i] < endpoint], 'minimum_candidate_depths': [depth - i for i in range(3) if values[i] < endpoint], 'shallow_pd_time': start + depth + 1, 'shallow_height_over_start': str(values[depth + 1] / z)})
        all_bits.extend(word)
        z = endpoint
    ds = depths(all_bits)
    for t in pd_positions:
        require(ds[t] == 2, 'tail_minimum_bridge:133: ds[t] == 2')
        require(all((3 * ds[u] - 2 * (u - t) <= 6 for u in range(t, len(ds)))), 'tail_minimum_bridge:134: all((3 * ds[u] - 2 * (u - t) <= 6 for u in range(t, len(ds))))')
    values = affine(all_bits, Q(4))
    suffix_min = values[-1]
    observed = []
    for t in range(len(all_bits) - 1, -1, -1):
        if values[t] <= suffix_min:
            observed.append(t)
            suffix_min = values[t]
    allowed = {start + i for start in starts for i in range(3)}
    require(set(observed) <= allowed, 'tail_minimum_bridge:143: set(observed) <= allowed')
    finite_lifts = []
    for stages in (1, 2, 4, 8):
        word = sum((parameters(j)[-1] for j in range(stages)), [])
        n = least_positive_seed(word)
        x = n
        actual_z = [n + 1]
        for bit in word:
            require(x % 2 == bit, 'tail_minimum_bridge:153: x % 2 == bit')
            x = (3 * x + 1) // 2 if bit else x // 2
            actual_z.append(x + 1)
        require(actual_z == affine(word, Q(n + 1)), 'tail_minimum_bridge:156: actual_z == affine(word, Q(n + 1))')
        offset = 0
        for j in range(stages):
            block = parameters(j)[-1]
            endpoint = actual_z[offset + len(block)]
            require(all((v > endpoint for v in actual_z[offset + 3:offset + len(block)])), 'tail_minimum_bridge:161: all((v > endpoint for v in actual_z[offset + 3:offset + len(block)]))')
            offset += len(block)
        finite_lifts.append({'stages': stages, 'length': len(word), 'seed': n})
    result = {'scope': 'Formal infinite construction, with exact finite checks and separate positive finite lifts', 'stages_checked': 16, 'shortcut_times_checked': len(all_bits), 'stage_rows': stage_rows, 'positive_finite_lifts': finite_lifts, 'weighted_envelope_repair': envelope_repair_test(), 'status': 'PASS'}
    return result
