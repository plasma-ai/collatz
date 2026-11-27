"""Complete finite descent check for the original even-head selector's tails.

Ascending induction: every even start halves; every tested odd start > 1
reaches a positive integer below itself. No cached convergence, heuristic
horizon success, floating point, or assertions removed by -O are used.
"""
TAIL_BOUND = 17 * (1 << 18)

def verify_descent(bound):
    checked = 0
    total_steps = 0
    largest_steps = 0
    largest_steps_start = 0
    global_peak = 0
    global_peak_start = 0
    for start in range(3, bound, 2):
        x = start
        steps = 0
        local_peak = start
        while x >= start:
            x = (3 * x + 1) // 2 if x % 2 else x // 2
            steps += 1
            local_peak = max(local_peak, x)
            if steps >= 10000:
                raise RuntimeError(f'Unresolved first descent at {start}')
        if not 0 < x < start:
            raise RuntimeError(f'Invalid terminal value at {start}: {x}')
        checked += 1
        total_steps += steps
        if steps > largest_steps:
            largest_steps, largest_steps_start = (steps, start)
        if local_peak > global_peak:
            global_peak, global_peak_start = (local_peak, start)
    if checked != (bound - 2) // 2:
        raise RuntimeError('Incomplete odd-start coverage')
    return dict(upper_bound_exclusive=bound, odd_starts_checked=checked, literal_steps=total_steps, largest_first_descent_steps=largest_steps, largest_first_descent_start=largest_steps_start, largest_excursion_value=global_peak, largest_excursion_start=global_peak_start, conclusion='every positive integer below the bound reaches 1', proof='ascending induction; even starts halve and each odd start > 1 strictly descends')

def main():
    result = verify_descent(TAIL_BOUND)
    return result
