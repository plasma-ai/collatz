"""Exact paid operations; all generated data belong to ignored output/."""

import json
import math

from arithmetic import HERE, check, fixture, prefix, norm, out, valuation, c

import arithmetic as L
from arithmetic import subset_distinct_valuations
from pathlib import Path
from sympy import Matrix


def relation_certificates():
    """Check retained integer-kernel witnesses; do not replay LLL discovery."""
    path = Path(__file__).resolve().parent / 'assets' / 'integer_relations.json'
    records = json.loads(path.read_text())
    check(
        [(r['name'], r['n']) for r in records]
        == [('crt', 1), ('crt', 2), ('deep', 1), ('deep', 2), ('deep', 3), ('deep', 6)],
        'full declared relation-witness domain',
    )
    expected_bits = [905, 363, 11100, 812, 812, 812]
    for record, expected in zip(records, expected_bits):
        rows = fixture(record['name'])
        n = record['n']
        B0, _, _, O, tolls = prefix(rows, n)
        terms = [3**O * B0] + tolls
        coeffs = [[int(x, 16) for x in row] for row in record['relations']]
        check(all(len(row) == len(terms) for row in coeffs), 'relation dimension')
        check(
            min(max(abs(a).bit_length() for a in row) for row in coeffs) == expected,
            'declared smallest found coefficient height',
        )
        check(
            len(coeffs) == n and Matrix(coeffs).rank() == n,
            'independent relations span the rational kernel',
        )
        for row in coeffs:
            check(sum(a * x for a, x in zip(row, terms)) == 0, 'exact kernel relation')
        if record['name'] == 'deep':
            check(
                all(r['toll'] == 1 and r['o'] == 0 for r in rows[:n]),
                'unit-toll domain for relation coefficient bound',
            )
            for row in coeffs:
                last = max(i for i, a in enumerate(row) if a)
                check(last >= 1, 'a nonzero relation uses a toll')
                if last == 1:
                    check(abs(row[last]) >= B0, 'first-toll relation pays source')
                else:
                    divisor = 3 ** rows[last - 2]['d']
                    check(
                        row[last] % divisor == 0,
                        'last-toll coefficient pays its separating ternary gap',
                    )


def transport():
    records = []
    for name, ns in [('crt', [1, 2]), ('deep', [1, 2, 19])]:
        rows = fixture(name)
        for n in ns:
            B0, Bn, N, O, ts = prefix(rows, n)
            l, K = max(c.runs(Bn - 1), key=lambda x: x[1] - x[0])
            rem = (Bn - 1) % (1 << l)
            D = (1 << l) - 1 - rem
            H = (Bn + D) >> K
            clock = N + K
            terminal = H << clock
            oldsrc = 3**O * B0
            other = ts + [D << N]
            check(terminal == oldsrc + sum(other), 'terminal identity')
            original = norm([oldsrc] + other + [-terminal])
            outB = out(B0)
            outH = out(H)
            vH3 = valuation(H, 3)
            vB3 = valuation(B0, 3)
            outside_gcd = math.gcd(outB, outH)
            old_gout = out(original[3])
            split_factor = outB // old_gout
            best_split = None
            best_grouped = None
            degenerate = 0
            count = 0
            p3 = 1
            for h in range(1, O + 1):
                p3 *= 3
                b = O - h
                base = oldsrc // p3
                rfloor = p3.bit_length() - 1
                for shift in sorted({0, rfloor, rfloor + 1}):
                    moved = base << shift
                    correction = oldsrc - moved
                    check(correction != 0, 'multiplicatively independent')
                    # The only possible proper vanishing subsum is a subset
                    # of the unchanged positive coordinates equalling -correction.
                    deg = correction < 0 and subset_distinct_valuations(
                        -correction, other
                    )
                    if deg:
                        degenerate += 1
                    # Exact norm update avoids refactoring every unchanged
                    # coordinate at every phase. The new common divisor is
                    # gcd(old gcd, moved); its prime-to-six part is unchanged.
                    gcd = math.gcd(original[3], moved)
                    difference = abs(p3 - (1 << shift))
                    difference_out = difference >> valuation(difference, 2)
                    hnew = max(terminal, moved) // gcd
                    wnew = original[1] * split_factor * difference_out
                    delta = L.lg(hnew) - L.lg(wnew)
                    if not deg and (
                        best_split is None
                        or hnew * best_split['W'] > best_split['H'] * wnew
                    ):
                        best_split = dict(
                            H=hnew,
                            W=wnew,
                            delta=delta,
                            h=h,
                            b=b,
                            shift=shift,
                            correction_sign=1 if correction > 0 else -1,
                            correction_bits=abs(correction).bit_length(),
                            gcd2=valuation(gcd, 2),
                            gcd3=valuation(gcd, 3),
                        )
                    residual = terminal - moved
                    if residual:
                        common2 = min(clock, shift)
                        common3 = min(vH3, b + vB3)
                        gg = ((3**common3) * outside_gcd) << common2
                        rv2 = common2 if clock != shift else valuation(residual, 2)
                        rv3 = common3 if vH3 != b + vB3 else valuation(residual, 3)
                        rout = (abs(residual) >> rv2) // 3**rv3
                        hg = max(terminal, moved) // gg
                        wg = (
                            (outB // outside_gcd)
                            * (outH // outside_gcd)
                            * (rout // outside_gcd)
                        )
                        dg = L.lg(hg) - L.lg(wg)
                        if (
                            best_grouped is None
                            or hg * best_grouped['W'] > best_grouped['H'] * wg
                        ):
                            best_grouped = dict(
                                H=hg,
                                W=wg,
                                delta=dg,
                                h=h,
                                b=b,
                                shift=shift,
                                correction_sign=1 if residual > 0 else -1,
                                correction_bits=abs(residual).bit_length(),
                                gcd2=valuation(gg, 2),
                                gcd3=valuation(gg, 3),
                            )
                    count += 1
            for best in (best_split, best_grouped):
                # This comparison is exact; decimals are presentation only.
                best['beats_original'] = (
                    best['H'] * original[1] > original[0] * best['W']
                )
                check(
                    not best['beats_original'],
                    'tested signed split or merged repair loses finite Phi',
                )
                best['delta'] = round(best['delta'], 6)
                moved = (3 ** best['b'] * B0) << best['shift']
                direct = norm(
                    ([moved, oldsrc - moved] + other + [-terminal])
                    if best is best_split
                    else [moved, terminal - moved, -terminal]
                )
                check(
                    direct[0] == best['H'] and direct[1] == best['W'],
                    'optimized norm exact replay',
                )
                del best['H'], best['W']
            rec = dict(
                name=name,
                n=n,
                N=N,
                O=O,
                block=[l, K],
                clock=clock,
                original_delta=round(original[2], 6),
                original_height_bits=original[0].bit_length(),
                count=count,
                degenerate=degenerate,
                split=best_split,
                grouped=best_grouped,
            )
            records.append(rec)
            print(json.dumps(rec), flush=True)
    (HERE / 'transport.json').write_text(json.dumps(records, indent=2) + '\n')


def restart():
    records = []
    for D, d in [(256, 16), (1024, 24), (4096, 32), (16384, 40)]:
        word = [1] * D + [0] + ([1] * d + [0]) * 6
        carry = odds = 0
        for t, bit in enumerate(word):
            if bit:
                carry = 3 * carry + (1 << t)
                odds += 1
        seed = (-carry * pow(3**odds, -1, 1 << len(word))) % (1 << len(word))
        x = seed
        xs = [x]
        for bit in word:
            check(x & 1 == bit, 'entire concentrated prefix')
            x = (3 * x + 1) // 2 if bit else x // 2
            xs.append(x)
        anchors = [0] + [D + 1 + i * (d + 1) for i in range(6)]
        depths = [valuation(xs[a] + 1, 2) for a in anchors]
        check(depths == [D] + [d] * 6, 'prescribed depths')
        banks = [(xs[a] + 1) >> z for a, z in zip(anchors, depths)]
        ratios = []
        # The local mantissa premise is tested at the original large anchor
        # AND after the severe collapse, with every available k<=6.
        for i, (a, z, m) in enumerate(zip(anchors, depths, banks)):
            ratios.append(
                dict(
                    i=i,
                    depth=z,
                    mantissa_bits=m.bit_length(),
                    log2_m=round(L.lg(m), 6),
                    per_window=[
                        dict(
                            k=k,
                            N=anchors[i + k] + depths[i + k] - a - z,
                            log2_m_over_N=round(
                                L.lg(m) / (anchors[i + k] + depths[i + k] - a - z), 6
                            ),
                        )
                        for k in range(1, len(anchors) - i)
                    ],
                )
            )
        rec = dict(D=D, d=d, anchors=ratios)
        print(json.dumps(rec), flush=True)
        records.append(rec)
    (HERE / 'restart.json').write_text(json.dumps(records, indent=2) + '\n')


def peel():
    records = []
    for name, n in [('crt', 2), ('deep', 19)]:
        rows = fixture(name)
        initial = None
        for cut in range(n):
            B0, Bn, N, O, ts = prefix(rows[cut:n], n - cut)
            vec = [3**O * B0] + ts + [-(Bn << N)]
            h, w, delta, g = norm(vec)
            if initial is None:
                initial = delta
            rec = dict(
                name=name,
                cut=cut,
                terms=len(vec),
                N=N,
                log2_source_out=round(L.lg(out(B0)), 6),
                delta=round(delta, 6),
                loss_from_original=round(initial - delta, 6),
            )
            records.append(rec)
            if cut in {0, 1, 2, n - 2, n - 1}:
                print(json.dumps(rec), flush=True)
    (HERE / 'peel.json').write_text(json.dumps(records, indent=2) + '\n')
