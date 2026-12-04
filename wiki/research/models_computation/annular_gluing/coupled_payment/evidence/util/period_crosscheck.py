"""Independent finite source-coordinate check of the period recurrence."""
from fractions import Fraction as F
import json
from window_checks import windows, merge, clip_periodic, contains, need, R, Q
from period_checks import finite_period


def direct(k,t):
    # Never lift to another source during a check. Start with the full final
    # source period, then intersect each pullback in source coordinates.
    current = [(F(0),F(8**t))]
    for s in range(t+1):
        current = merge([(lo*Q**s,hi*Q**s)
                         for a,b in current
                         for lo,hi in clip_periodic(a*R**s,b*R**s,windows(k))])
    return current


def main():
    count = 0
    for k in (2,3):
        lifted = finite_period(k,4)['rows']
        for t,row in enumerate(lifted):
            direct_intervals = direct(k,t)
            need(len(direct_intervals) == row['interval_count'], 'direct interval count')
            low = next(lo for lo,hi in direct_intervals if hi > 0)
            need(str(low) == row['min_positive_source'], 'direct least positive source')
            for lo,hi in direct_intervals:
                need(all(contains(z*R**s,windows(k)) for z in (lo,(lo+hi)/2,hi)
                         for s in range(t+1)), 'direct original throughout')
            count += 1
    # A precise failure of strict per-step growth away from the small seeds.
    plateau = F(106048576,153)
    need(all(contains(plateau*R**s,windows(2)) for s in range(14)), 'large plateau witness')
    need(not contains(plateau*R**14,windows(2)), 'plateau has finite life')
    print(json.dumps({'independent_cases':count,'S2_plateau_source':str(plateau),
                      'passes_times':list(range(14)),'fails_time':14},indent=2))


if __name__ == '__main__':
    main()
