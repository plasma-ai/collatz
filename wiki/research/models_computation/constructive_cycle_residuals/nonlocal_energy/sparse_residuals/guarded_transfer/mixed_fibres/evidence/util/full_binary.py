"""Complete actual-source dual-horizon test, with exact shared-H reductions."""

from common import HERE, ROOT, WORD, require

import json
import math
import os
from pathlib import Path
import sys
import time
from binary_fast import batch_invert, gmpy2, mpz, visits
from screen_fast import compose
from chan import channels


def main():
    print('pid', os.getpid(), flush=True)
    path = WORD
    w = json.loads(path.read_text())
    K = len(w)
    require(
        'full_binary: all((type(e) is int and e >= 1 for e in w))',
        all((type(e) is int and e >= 1 for e in w)),
    )
    A, P3, first = compose(w)
    D = (mpz(1) << A) - P3
    J = A
    require(
        'full_binary: D > 0 and 4 * A < 7 * K and (1 in w) and (math.gcd(K, A) == 1)',
        D > 0 and 4 * A < 7 * K and (1 in w) and (math.gcd(K, A) == 1),
    )
    modulus = mpz(1) << J
    tested = skipped = zeros = coordinates = 0
    n = first
    batch = []
    found = None
    started = time.time()

    def checkpoint(status):
        row = dict(
            K=K,
            A=A,
            J=J,
            D_bits=D.bit_length(),
            status=status,
            tested=tested,
            skipped_shared=skipped,
            zero_channels=zeros,
            coordinates=coordinates,
            found=found,
            secs=time.time() - started,
        )
        (HERE / 'full_binary_source190537.json').write_text(json.dumps(row, indent=1))

    def run_batch():
        nonlocal tested, found
        inverses = batch_invert([3 * abs(row[3]) for row in batch], modulus)
        for (lab, N, eps, H, b, s), inverse in zip(batch, inverses):
            depths = visits(D, H, J, inverse=inverse, first_only=True)
            tested += 1
            if not depths:
                continue
            j = depths[0]
            M = 3 * abs(H)
            h = D * pow(gmpy2.invert(mpz(2), M), j, M) % M
            if 2 * h > M:
                h -= M
            require('full_binary: 0 < abs(h) < D', 0 < abs(h) < D)
            t, rem = divmod((h << j) - D, 3 * H)
            require('full_binary: rem == 0', rem == 0)
            c = 3 if s == 0 else 1
            scale = (mpz(1) << b) * mpz(3) ** max(0, s - 1)
            raw = c * t * N + (scale - c * eps * t) * D
            require(
                'full_binary: raw == scale * (D + 3 * H * t)',
                raw == scale * (D + 3 * H * t),
            )
            norm, v2 = gmpy2.remove(abs(raw), 2)
            norm, v3 = gmpy2.remove(norm, 3)
            require('full_binary: 0 < norm < D', 0 < norm < D)
            found = dict(
                label=lab,
                shift=eps,
                t=str(c * t),
                scale=str(scale),
                depth=j,
                raw_v2=v2,
                raw_v3=v3,
                source_K=K,
                source_A=A,
                J=J,
                b=b,
                s=s,
                H_bits=abs(H).bit_length(),
                normalized_ratio=float(norm / D),
                tested=tested,
            )
            (HERE / 'binary_witness.json').write_text(json.dumps(found, indent=1))
            checkpoint('VISIT')
            print(
                'visit',
                {k: v for k, v in found.items() if k not in ('t', 'scale')},
                'secs',
                time.time() - started,
                flush=True,
            )
            return True
        batch.clear()
        if tested % 10240 == 0:
            checkpoint('RUNNING')
            print(
                'tested',
                tested,
                'coordinates',
                coordinates,
                'secs',
                time.time() - started,
                flush=True,
            )
        return False

    for i, e in enumerate(w):
        require('full_binary: n > D and n % 2', n > D and n % 2)
        entries = [('x%d' % i, n)]
        if w[i - 1] > 1:
            k = 1
            while w[(i + k - 1) % K] == 1:
                k += 1
            require('full_binary: (n + D) % (1 << k) == 0', (n + D) % (1 << k) == 0)
            N = n + D >> k
            require('full_binary: N > 0 and N % 2', N > 0 and N % 2)
            entries.append(('q%d' % i, N))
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
                batch.append((label, N, eps, H, b, s))
                if len(batch) == 256 and run_batch():
                    return
        numerator = 3 * n + D
        require('full_binary: numerator % (1 << e) == 0', numerator % (1 << e) == 0)
        n = numerator >> e
    require('full_binary: n == first', n == first)
    if batch and run_batch():
        return
    require(
        'full_binary: tested + skipped + zeros == 2 * coordinates',
        tested + skipped + zeros == 2 * coordinates,
    )
    checkpoint('NO_VISIT_ALL_CHANNELS')
    print(
        'complete',
        tested,
        skipped,
        zeros,
        coordinates,
        time.time() - started,
        flush=True,
    )


if __name__ == '__main__':
    main()
