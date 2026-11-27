"""Inherited exact controls; no independent verification standing."""
from .checks import require

def fixtures():
    from . import native_fixtures as f
    f.test1()
    eps = f.test3()
    f.test2(eps)
    f.test4(40)
    f.controls()
    a = f.OUT['test1']
    require(a['eps_word'] == '001' and a['Y0'] == 0 and a['r0'] == 0
            and a['r1'] == 128 and a['v2_r1'] == 7 and a['native'], 'direct zero fixture')
    a = f.OUT['test2']
    require(a['a'] == 1 and a['b_eq_minus_zeta0'] and a['a_zeta_plus_b'] == 0
            and a['M'] == 126, 'zeta zero fixture and exact precision')
    a = f.OUT['test3']
    require(a['native126'] and a['windows_distinct'] and a['all_cols_eq_t']
            and a['H'] == 251299856273 and a['twoH_lt_q6'] and a['src_form'] == 1
            and a['A'] == 115 and a['B_eq_minus_115v0'] and a['Av0_plus_B'] == 0
            and a['gcd'] == 115 and a['shortcut_steps_to_1'] == 887,
            'full retained gamma and original positive source')
    expected = {
        '3x-1@5': [5, 7, 10],
        '3x-1@17': [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34],
        '5x+1@13': [13, 33, 83, 208, 104, 52, 26],
        '5x+1@17': [17, 43, 108, 54, 27, 68, 34],
    }
    for name, cycle in expected.items():
        require(f.OUT['controls'][name]['cycle'] == cycle, 'complete native control ' + name)
        require(f.OUT['controls'][name]['source_defect_a'] == 0,
                'native cycle has its full zero leading defect: ' + name)
    controls = f.OUT['controls']
    require(controls['quinary_short'] == {'110': (25, 8, 7), '101': (25, 8, 9)},
            'native short quinary deposits')
    require(controls['quinary_short_guards_mod8'] == {'110': [1], '101': [7]},
            'native short quinary guards')
    require(controls['quinary_7blocks'] ==
            {'1101110': (3125, 128, 1187), '1110110': (3125, 128, 1087)},
            'native quinary GE multipliers and offsets')
    require(all(controls[name]['P'] == 125 and controls[name]['Q'] == 128
                for name in ('5x+1@13', '5x+1@17')),
            'complete quinary control cycles are contracting')
    return f.OUT

def words():
    from . import native_fixtures as f
    result = f.test5()
    require(result['nwords'] == 8190 and result['native_fail'] == 0
            and result['min_Rstar_drop'] == 2 and result['min_Rstar'] == 317
            and result['liouville_checks'] == 548862, 'complete finite word and repetition coverage')
    # Use the complete unique inverse history, including earlier predecessors.
    import itertools
    for B in range(1, 13):
        for word in itertools.product((8, 9), repeat=B):
            start = f.least_t0(word)
            ts, ds = f.chain(start, B)
            while True:
                prev, digit = f.pred(ts[0])
                if prev is None:
                    break
                ts.insert(0, prev)
                ds.insert(0, digit)
            n = len(ds)
            a, b = 115 * ts[0] - ds[0], 115 * ts[-1] - ds[-1]
            rhs = sum((ds[i] - ds[i-1]) * 128**i * 243**(n-i)
                      for i in range(1, n) if ds[i] != ds[i-1])
            require(243**n*a - 128**n*b == rhs, 'signed S-unit identity at the full original root')
    from . import native_clock as clock
    clock.main()
    return result
