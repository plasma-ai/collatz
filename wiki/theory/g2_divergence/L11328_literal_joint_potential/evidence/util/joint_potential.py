"""Two-row price/quality product on complete declared literal rolling banks.

No quality cutoff. Each candidate pays its own complete original and local
content. The best two distinct original rays minimize product(P_i/Q_i).
The source stays fixed and every chosen endpoint precedes the floor exit.
"""

from literal import output_path

from fractions import Fraction as F
import json
import time

import literal as j


def order(x, p):
    j.need(x != 0, 'nonzero valuation')
    x = abs(x)
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def local(z, ray, nu, eta, zeta, Q):
    A, B = ray
    g = 2 ** min(z['t'] + eta, nu) * z['p'] ** min(z['s'], zeta)
    a = 2 ** z['t'] * A // g
    rb = z['p'] ** z['s'] * B - A * z['C']
    j.need(rb % g == 0, 'entire local content divides')
    b = rb // g
    price = max(a, abs(b))
    return dict(local=(a, b), price=price, cost=F(price) / Q)


def offer(bank, rec):
    # Only the two best distinct rays are needed, since independent vectors
    # in this two-dimensional problem are precisely different primitive rays.
    old = next((r for r in bank if r['ray'] == rec['ray']), None)
    if old is not None:
        return
    bank.append(rec)
    bank.sort(key=lambda r: (r['cost'], r['ray']))
    del bank[2:]


def run(n):
    hs, D = j.complete_history(n)
    end = next(z['t'] for z in hs if z['x'] < n)
    entry = n.bit_length()
    anchors = [t for t in range(entry, end) if D[t] == 3 * j.order(hs[t]['x'] + 1, 2)]
    cache = {}
    for t in anchors:
        z = j.original(n, t)
        j.need(z['floor'], 'whole unchanged original floor')
        cache[t] = [j.partial_rows(z, off) for off in range(1, t + 1)]
        cache[t] = [rs for rs in cache[t] if rs]
    available = {t: [] for t in anchors}
    lookahead = {t: [] for t in anchors}
    good_available = {t: [] for t in anchors}
    good_lookahead = {t: [] for t in anchors}
    good_occurrences = 0
    good_rays = set()
    zero_rows = 0

    def offer_price(bank, rec):
        if any(v['ray'] == rec['ray'] for v in bank):
            return
        bank.append(rec)
        bank.sort(key=lambda v: (v['price'], v['ray']))
        del bank[2:]

    count = 0
    dedup = set()
    for right in anchors:
        for left in anchors:
            if left >= right or hs[left]['s'] == hs[right]['s']:
                continue
            for xs in cache[left]:
                for ys in cache[right]:
                    for q in sorted(xs.keys() & ys.keys() - {0}):
                        r = j.pair(xs[q], ys[q], hs[right])
                        count += 1
                        if r is None:
                            zero_rows += 1
                        elif r['Q'] >= 1:
                            good_occurrences += 1
                            good_rays.add(r['ray'])
                        if r is None or r['ray'] in dedup:
                            continue
                        dedup.add(r['ray'])
                        eta, zeta = order(r['ray'][0], 2), order(r['ray'][0], 3)
                        base = dict(
                            ray=r['ray'],
                            Q=r['Q'],
                            nu=r['nu'],
                            eta=eta,
                            zeta=zeta,
                            available=right,
                            cuts=[left, right],
                            offsets=[xs[q]['offset'], ys[q]['offset']],
                            q=q,
                        )
                        for T in anchors:
                            loc = local(hs[T], r['ray'], r['nu'], eta, zeta, r['Q'])
                            rec = {**base, **loc}
                            if T == right:
                                j.need(
                                    loc['local'] == r['local']
                                    and loc['price'] == r['price'],
                                    'closed content formula agrees with complete gcd',
                                )
                            if T >= right:
                                offer(available[T], rec)
                            offer(lookahead[T], rec)
                            if r['Q'] >= 1:
                                if T >= right:
                                    offer_price(good_available[T], rec)
                                offer_price(good_lookahead[T], rec)
    reports = []
    previous = None
    for T in anchors:
        rec = dict(
            T=T,
            X=hs[T]['x'],
            available=available[T],
            lookahead=lookahead[T],
            good_available=good_available[T],
            good_lookahead=good_lookahead[T],
        )
        if len(available[T]) == 2:
            a, b = available[T]
            j.need(a['ray'] != b['ray'], 'independent pair')
            R = a['cost'] * b['cost']
            rec['potential'] = R
            if previous is not None:
                before_t, before_pair, before_R = previous
                moved = [
                    local(hs[T], z['ray'], z['nu'], z['eta'], z['zeta'], z['Q'])
                    for z in before_pair
                ]
                transported = moved[0]['cost'] * moved[1]['cost']
                j.need(
                    R <= transported, 'full bank includes exact transported old pair'
                )
                rec['transported_previous'] = transported
                rec['transport_multiplier'] = transported / before_R
                rec['acquisition_multiplier'] = R / transported
                rec['net_multiplier'] = R / before_R
            previous = (T, available[T], R)
        if len(lookahead[T]) == 2:
            rec['lookahead_potential'] = (
                lookahead[T][0]['cost'] * lookahead[T][1]['cost']
            )
        reports.append(rec)
    return dict(
        n=n,
        entry=entry,
        floor_exit=end,
        anchors=anchors,
        rows=count,
        distinct_rays=len(dedup),
        good_occurrences=good_occurrences,
        distinct_good_rays=len(good_rays),
        zero_rows=zero_rows,
        reports=reports,
    )


def summary(r):
    return dict(
        n=r['n'],
        rows=r['rows'],
        distinct=r['distinct_rays'],
        cuts=[
            dict(
                T=z['T'],
                R=str(z.get('potential')),
                R_float=float(z.get('potential', 0)),
                lookahead=float(z.get('lookahead_potential', 0)),
                transport=float(z.get('transport_multiplier', 0)),
                acquisition=float(z.get('acquisition_multiplier', 0)),
                net=float(z.get('net_multiplier', 0)),
                pair=[
                    dict(
                        local=x['local'],
                        Q=str(x['Q']),
                        price=x['price'],
                        cost=str(x['cost']),
                        cuts=x['cuts'],
                        offsets=x['offsets'],
                        q=x['q'],
                    )
                    for x in z['available']
                ],
            )
            for z in r['reports']
        ],
    )


if __name__ == '__main__':
    for n in [4194303, 129999294555010143092735]:
        start = time.monotonic()
        r = run(n)
        output_path(f'joint_potential_{n}.json').write_text(
            json.dumps(r, default=str, indent=2) + '\n'
        )
        print(
            json.dumps({'seconds': time.monotonic() - start, **summary(r)}), flush=True
        )
