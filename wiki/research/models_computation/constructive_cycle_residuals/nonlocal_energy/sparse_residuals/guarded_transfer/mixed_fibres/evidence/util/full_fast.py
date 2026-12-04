"""Complete exact source-channel horizon check with no probabilistic skips."""

from common import HERE, ROOT, WORD, require

import json
import math
import os
from pathlib import Path
import sys
import time
from chan import channels, mpz
from fast_channel import batch_invert, fast_visits
from screen_fast import compose


def main():
    print('pid', os.getpid(), flush=True)
    path = Path(sys.argv[1])
    tag = sys.argv[2]
    w = json.loads(path.read_text())
    K = len(w)
    require(
        'full_fast: all((type(e) is int and e >= 1 for e in w))',
        all((type(e) is int and e >= 1 for e in w)),
    )
    A, P3, rho0 = compose(w)
    J = int(sys.argv[3]) if len(sys.argv) > 3 else K
    PJ = mpz(3) ** J
    D = (mpz(1) << A) - P3
    require(
        'full_fast: D > 0 and 4 * A < 7 * K and (1 in w) and (math.gcd(K, A) == 1)',
        D > 0 and 4 * A < 7 * K and (1 in w) and (math.gcd(K, A) == 1),
    )
    tested = skipped = zeros = coordinates = 0
    n = rho0
    batch = []
    minrho = rho0
    maxrho = rho0
    found = None
    t0 = time.time()

    def checkpoint(status):
        result = dict(
            source=str(path),
            K=K,
            A=A,
            J=J,
            D_bits=D.bit_length(),
            status=status,
            tested=tested,
            skipped_shared=skipped,
            coordinates=coordinates,
            zero_channels=zeros,
            found=found,
            secs=time.time() - t0,
        )
        (HERE / f'full_{tag}.json').write_text(json.dumps(result, indent=1))

    def run_batch():
        nonlocal tested, found
        invs = batch_invert([2 * abs(row[2]) for row in batch], PJ)
        for (label, eps, H, b, s), inv in zip(batch, invs):
            visits = fast_visits(D, H, J, PJ, inv=inv, first_only=True)
            tested += 1
            if visits:
                j = visits[0]
                M = 2 * abs(H)
                power = mpz(3) ** j
                h = D * pow(mpz(3), -j, M) % M
                if 2 * h > M:
                    h -= M
                require('full_fast: 0 < abs(h) < D', 0 < abs(h) < D)
                t = (power * h - D) // M
                require('full_fast: D + M * t == power * h', D + M * t == power * h)
                found = dict(
                    label=label,
                    eps=eps,
                    b=b,
                    s=s,
                    depth=j,
                    t_bits=abs(t).bit_length(),
                    h_over_D=float(h / D),
                )
                checkpoint('VISIT')
                print(
                    'visit',
                    found,
                    'tested',
                    tested,
                    'secs',
                    time.time() - t0,
                    flush=True,
                )
                return True
        batch.clear()
        if tested % 10240 == 0:
            checkpoint('RUNNING')
            print(
                'tested',
                tested,
                'coords',
                coordinates,
                'secs',
                time.time() - t0,
                flush=True,
            )
        return False

    for i, e in enumerate(w):
        require('full_fast: n > D', n > D)
        minrho = min(minrho, n)
        maxrho = max(maxrho, n)
        entries = [('x%d' % i, n)]
        if w[i - 1] > 1:
            k = 1
            while w[(i + k - 1) % K] == 1:
                k += 1
            require('full_fast: (n + D) % (1 << k) == 0', (n + D) % (1 << k) == 0)
            entries.append(('q%d' % i, n + D >> k))
        for label, N in entries:
            coordinates += 1
            for eps, H, b, s in channels(N, D):
                if H is None:
                    zeros += 1
                    continue
                if label[0] == 'x' and (
                    eps == -1 and w[i - 1] == 1 or (eps == 1 and w[i - 1] == 2)
                ):
                    skipped += 1
                    continue
                batch.append((label, eps, H, b, s))
                if len(batch) == 256 and run_batch():
                    return
        numerator = 3 * n + D
        require('full_fast: numerator % (1 << e) == 0', numerator % (1 << e) == 0)
        n = numerator >> e
    require('full_fast: n == rho0', n == rho0)
    if batch and run_batch():
        return
    require(
        'full_fast: tested + skipped + zeros == 2 * coordinates',
        tested + skipped + zeros == 2 * coordinates,
    )
    checkpoint('NO_VISIT_ALL_CHANNELS')
    print('complete', tested, skipped, zeros, coordinates, time.time() - t0, flush=True)


if __name__ == '__main__':
    main()
