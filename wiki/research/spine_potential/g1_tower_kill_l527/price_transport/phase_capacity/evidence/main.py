"""Exact finite tests of coherent phases and a soft phase-sum repair.

The twenty-anchor integer is specified by its parity word below. Its finite
matched phase cap is not a certificate for any infinite low-price sum.
No numerical value for an ineffective Evertse constant is assumed.
"""

from fractions import Fraction as F
from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(value, label):
    if not CHECKER.check(label, bool(value)):
        raise AssertionError(label)


def depth(y):
    return (y & -y).bit_length() - 1


def all_energy(value, threshold):
    size = threshold + 1
    mask, width = value, 1
    while 2 * width <= size:
        mask &= mask >> width
        width *= 2
    if width < size:
        mask &= mask >> (size - width)
    return mask.bit_count()


def weighted_energy(value, threshold=12):
    runs = sorted((len(run) - threshold for run in bin(value)[2:].split('0')
                   if len(run) > threshold), reverse=True)
    result = F(0)
    for length in reversed(runs):
        result = length + result / 2
    return result


def fixture():
    ds = [512 + i // 6 for i in range(20)]
    word, anchors = [], []
    for d in ds:
        anchors.append(len(word))
        word.extend([1] * d + [0])
    word.extend([1] * 518 + [0])
    carry = odds = 0
    for t, p in enumerate(word):
        if p:
            carry = 3 * carry + (1 << t)
            odds += 1
    modulus = 1 << len(word)
    seed = (-carry * pow(3**odds, -1, modulus)) % modulus
    check(seed > 0, 'one positive integer realizes the whole finite word')
    exits = [t + d for t, d in zip(anchors, ds, strict=True)]
    exit_set = set(exits)
    x, observed, banks = seed, [], []
    # An exact terminating tail certifies global pd status, not just a scan.
    for t in range(300000):
        observed.append(depth(x + 1))
        if t < len(word):
            check(x % 2 == word[t], 'prescribed parity at exact source')
        if t in exit_set:
            banks.append(x + 1)
        if x == 1:
            break
        x = (3*x + 1)//2 if x % 2 else x//2
    check(x == 1, 'the source reaches its certified 1,2 tail')
    best, pd_anchors, minimum_pd = -10**20, set(), 10**20
    anchor_set = set(anchors)
    for t in range(len(observed) - 1, -1, -1):
        score = 3*observed[t] - 2*t
        if score >= best:
            if t in anchor_set:
                pd_anchors.add(t)
            if t <= exits[-1]:
                minimum_pd = min(minimum_pd, observed[t])
        best = max(best, score)
    check(pd_anchors == anchor_set, 'all twenty selected anchors are globally pd')
    check(len(banks) == len(ds), 'all complete exit banks retained')
    return seed, ds, exits, banks, len(observed)-1, minimum_pd


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    for z in range(512):
        check(all_energy(z, 3) == sum(max(0, len(r)-3) for r in bin(z)[2:].split('0')),
              'exact window counter')
        check(0 <= weighted_energy(z, 3) <= all_energy(z, 3), 'rank weighting upper bound')
    seed, ds, exits, banks, termination, minimum_pd = fixture()
    check((seed.bit_length(), termination, minimum_pd) == (10801, 93450, 307),
          'retained integer size, exact terminating tail, and full pd-depth scope')
    cap = sum(ds[1:])
    N, j, threshold = exits[-1] - exits[0], len(ds)-1, 12
    check((cap, N, j) == (9752, 9771, 19), 'retained matched-cap scales')
    cap_max, max_at = -1, None
    value = banks[0]
    for a in range(cap + 1):
        upper = 100*all_energy(value-1, threshold)-a
        if upper > cap_max:
            cap_max, max_at = upper, a
        check(upper <= 50000, 'finite all-run bound dominates the weighted score')
        value *= 3
    check(weighted_energy(banks[0]-1) == 500, 'source cap maximum is attained at zero')
    check(weighted_energy(banks[-1]-1) == 506, 'terminal cap-zero energy')
    # Soft potential U=(1/100) log2 sum 2^(100E-a). Bound the source
    # sum by (cap+1)2^50000 and the target sum exactly by 2^50600.
    check(cap+1 < (1 << 14), 'exact phase-count entropy bound')
    check(50600-50000-14 == 586, 'soft potential increases by more than 586/100')
    proposed_drift = -F(3*N,100) + (threshold+2)*j
    check(F(586,100) > proposed_drift, 'matched soft sum fails the proposed block drift')

    traces = []
    for terminal_phase in (0, 1, 4, 17):
        phases = [terminal_phase + sum(ds[i+1:]) for i in range(len(ds))]
        energies = [weighted_energy(3**a * B - 1) for a, B in zip(phases, banks, strict=True)]
        joints, drifts, total_k, total_h, C = [], [], 0, 0, 0
        for i, d in enumerate(ds[1:]):
            k = d+1
            check((banks[i+1] << k) == 3**d*(banks[i]+1), 'complete actual interval')
            b = phases[i+1]+d
            m = banks[i+1]//3**d
            check(phases[i] == b and banks[i+1] == 3**d*m, 'coherent phase clocks')
            local = weighted_energy(3**b*m-1)
            source = weighted_energy(3**b*banks[i]-1)
            check(local == energies[i+1] and source == energies[i], 'same-phase evaluations')
            J = k-threshold+local-source
            joints.append(J)
            drifts.append(F(d,100)+local-source)
            C = 3**d*C + (1 << total_k)*3**d
            total_k += k
            total_h += d
            check((banks[i+1] << total_k) == 3**total_h*banks[0]+C,
                  'one original bank in every prefix carry')
        check(sum(joints) == N-threshold*j+energies[-1]-energies[0], 'whole-block exact joint telescope')
        check(sum(drifts) == F(cap,100)+energies[-1]-energies[0], 'candidate-price telescope')
        a0 = phases[0]
        source_candidate = energies[0]-F(a0,100)
        initial_finite_slack = F(500)-source_candidate
        target_candidate = energies[-1]-F(terminal_phase,100)
        check(sum(drifts)-initial_finite_slack == target_candidate-500,
              'coherent telescoping with initial slack is only the endpoint identity')
        traces.append({'terminal_phase':terminal_phase,'initial_phase':a0,
                       'initial_synchronized_energy':str(energies[0]),
                       'terminal_energy':str(energies[-1]),'total_joint_cost':str(sum(joints)),
                       'candidate_drift':str(sum(drifts)),
                       'finite_initial_slack':str(initial_finite_slack)})
    print('Finite phase caps only; no infinite low-price maximum is computed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
