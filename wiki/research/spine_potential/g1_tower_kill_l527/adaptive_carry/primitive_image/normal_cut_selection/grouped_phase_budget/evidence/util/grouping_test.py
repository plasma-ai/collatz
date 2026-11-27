"""Full paid blocks around short good resets, and repeated-block repair."""
from local_checks import require
from selector_test import *
import prefix_blocks as PB

def groups(label, prefix, kind, start, ends):
    tail, ats = PB.tail(kind, count=120)
    ats = [dict(a, i=i, J=a['J'] + sum(prefix), t=a['t'] + len(prefix)) for i, a in enumerate(ats)]
    word = prefix + tail
    raw = raw_anchors(word, ats, max(ends))
    f = cs.word_coefficients(word, ats[max(ends) + 1]['J'] + 101)
    schedule = J.B8.normal_schedule(f, ats[max(ends) + 1]['J'] + 100)
    left = max((N for N in schedule if DB.horizon(f, N) <= ats[start]['t']))
    print('start', label, kind, left, flush=True)
    old = DB.setup(word, left)
    rows = []
    for end in ends:
        right = min((N for N in schedule if DB.horizon(f, N) >= ats[end]['t'] + ats[end]['d']))
        print('end', label, kind, end, right, flush=True)
        new = DB.setup(word, right)
        selected = raw[start:end]
        require(all((q['good'] for q in selected)), "all((q['good'] for q in selected))")
        r = V.record(label + '_' + kind, old, new, dict(start=start, end=end, prefix=''.join(map(str, prefix)), depth_mass=sum((q['d'] for q in selected)), phase_mass=sum((q['phase_drop'] for q in selected)), last_local_ratio=str(selected[-1]['local_fraction'])))
        rows.append(r)
        (HERE / (label + '_' + kind + '_groups.json')).write_text(json.dumps(rows, indent=2) + '\n')
    return rows

def plateau_certificates():
    rows = []
    for prefix in ([1, 0] * 10, PB.orbit_prefix(63728127, 128), [1] * 7 + [0]):
        for d in (4, 8, 16):
            for R in (4, 16, 64, 128):
                word = prefix + ([1] * d + [0]) * R + [1] * (d + 1) + [0] + ([1] * 20 + [0]) * 20
                c, e = (len(prefix), len(prefix) + d)
                O = 0
                b = 1
                for t, bit in enumerate(prefix):
                    if bit:
                        O += 1
                        b *= 3
                    else:
                        b += 1 << t
                delta = 3 ** d - 2 ** (d + 1)
                a0, b0 = (delta * 3 ** O, delta * b + (1 << e))
                common = gcd(a0, b0)
                a, b = (a0 // common, b0 // common)
                require(common & 1 and a > 0 and (b > 0), 'common & 1 and a > 0 and (b > 0)')
                precision = e + R * (d + 1)
                src = cs.word_source(word, precision + 32)
                nu = val((a * src + b) % (1 << precision + 32), 2)
                require(nu == precision, 'nu == precision')
                height = abs(a) + abs(b)
                rows.append(dict(prefix=''.join(map(str, prefix)), depth=d, repetitions=R, a_hex=hex(a), b_hex=hex(b), full_gcd_hex=hex(common), precision=precision, actual_v2=nu, height_hex=hex(height), margin=precision - log2(height), root_negative=True))
    (HERE / 'plateau_certificates.json').write_text(json.dumps(rows, indent=2) + '\n')
    print('plateau certificates', len(rows), 'margin range', min((x['margin'] for x in rows)), max((x['margin'] for x in rows)), flush=True)
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'groups':
        groups('actual128', PB.orbit_prefix(63728127, 128), 'ramp', 1, (2, 3, 5, 8, 12, 20))
        groups('actual128', PB.orbit_prefix(63728127, 128), 'burst', 1, (2, 3, 5, 8, 12))
    elif mode == 'plateau':
        plateau_certificates()
    else:
        raise ValueError(mode)
    print('exact assertions passed', mode, flush=True)
