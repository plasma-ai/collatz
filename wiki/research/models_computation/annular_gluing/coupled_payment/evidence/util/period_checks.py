"""Exact full-period survivor intervals for rational multiplication windows."""
from fractions import Fraction as F
import json
from window_checks import windows, merge, clip_periodic, contains, need, R, Q, base72


def finite_period(k, max_time=16, cap=100000):
    allowed = windows(k)
    current = allowed
    period = 1
    rows = []
    for t in range(max_time+1):
        positive = [(lo,hi) for lo,hi in current if hi > 0]
        lo,hi = positive[0]
        original_min = lo*Q**t
        need(original_min > 0, 'zero stays isolated')
        need(all(contains(original_min*R**s,allowed) for s in range(t+1)),
             'least positive source satisfies every time constraint')
        last = (lo+hi)/2*Q**t
        need(all(contains(last*R**s,allowed) for s in range(t+1)), 'same-original exact survivor')
        row = {'time':t, 'interval_count':len(current), 'source_period':8**t,
               'min_positive_source':str(original_min), 'min_over_2t':str(original_min/2**t),
               'witness':str(last)}
        if t % 2 == 0:
            d = t//2
            scale = F(72,81**d)
            alphabet = set()
            witnesses = {}
            for lo,hi in current:
                a,b = lo*scale,hi*scale
                for j in range(a.numerator//a.denominator,b.numerator//b.denominator+1):
                    alphabet.add(j%72)
                    if j%72 not in witnesses:
                        image = max(lo,F(j)/scale)
                        need(image <= hi and (image*scale).__floor__() == j,
                             'exact digit witness in interval')
                        source = image*Q**t
                        if source == 0:
                            source = F(8**t)
                        need(all(contains(source*R**s,allowed) for s in range(t+1)),
                             'full-window digit witness')
                        need(base72(source*R**d,1-d,1-d)[1-d] == j%72,
                             'lateral position agrees with ordinary real digits')
                        witnesses[j%72] = str(source)
            row['exact_left_alphabet'] = sorted(alphabet)
            row['digit_witnesses'] = witnesses
        rows.append(row)
        if t == max_time or len(current) > cap:
            return {'k':k,'censored':t<max_time,'rows':rows}
        nxt = []
        for a in range(8):
            for lo,hi in current:
                nxt.extend(clip_periodic(R*(lo+a*period),R*(hi+a*period),allowed))
        current = merge(nxt)
        period *= 9
        need(current[0] == (F(0),F(0)), 'zero boundary')
        need(current[-1][1] == period, 'complete closed arithmetic period')


if __name__ == '__main__':
    print(json.dumps([finite_period(k) for k in (2,3)],indent=2))
