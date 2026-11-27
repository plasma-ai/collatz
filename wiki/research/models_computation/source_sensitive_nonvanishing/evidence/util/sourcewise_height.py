"""Every prefix of three unchanged native roots; finite calibration of CSU-root."""
from checks import require as evidence_check

def main():
    import sys, json
    from pathlib import Path
    from fixtures import V0, EPS_WORD, least_t0, chain, pred
    from switch_compression import inspect, root_history
    from checks import CHECKER
    cases = [('direct', 1510035, [9, 9, 8]), ('zero_line', V0, [9 - int(c) for c in EPS_WORD])]
    thue = [9 - j.bit_count() % 2 for j in range(256)]
    cases.append(('Thue256', least_t0(thue), thue))
    rows = []
    for name, t, ds in cases:
        s, whole = root_history(t, ds)
        actual_ts, actual_ds = chain(s, len(whole))
        evidence_check(actual_ds == whole and pred(s)[0] is None, 'actual_ds == whole and pred(s)[0] is None')
        vals = []
        for B in range(1, len(whole) + 1):
            x = inspect(whole[:B], s)
            if x:
                vals.append(x)
        rows.append(dict(name=name, root=s, word=''.join((str(9 - d) for d in whole)), prefixes=len(whole), switched=len(vals), C_tested=1, systems=vals))
    return rows
