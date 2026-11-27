"""Complete rank-bounded incoming lists and a finite inverse closure."""

from collections import deque

from .common import Q, fiber, rank, require, roots_before_descent, valuation


def numerator_bound(bound):
    require(bound >= 2, 'rank-bound domain')
    j = bound.bit_length()-1
    return bound*3**j//2**j


def forward_bound(bound):
    return (numerator_bound(bound)+1)//2


def incoming(target, bound):
    if bound < 2:
        return [], 0
    vmax = numerator_bound(bound)
    out = []
    trials = 0
    for m in fiber(target):
        twice = 2*m
        while twice+1 <= vmax:
            trials += 1
            j = valuation(twice+1, 3)
            if j:
                x = (j, (twice+1)//3**j)
                if rank(x) <= bound:
                    require(Q(x) == target, 'incoming literal replay')
                    out.append(x)
            twice *= 2
    require(len(set(out)) == len(out), 'unique incoming parametrization')
    return out, trials


def two_heads(target, bound):
    middles, trials = incoming(target, forward_bound(bound))
    out = set()
    for mid in middles:
        preds, count = incoming(mid, bound)
        trials += count
        for p in preds:
            require(Q(Q(p)) == target, 'two-head replay')
            out.add(p)
    return out, trials


def check_oracle():
    bound = 512
    expected = {}
    total = 0
    for j in range(1, bound.bit_length()):
        for v in range(1, bound//2**j+1, 2):
            if v % 3:
                x = (j, v)
                require(rank(Q(x)) <= forward_bound(bound), 'forward rank bound')
                expected.setdefault(Q(Q(x)), set()).add(x)
                total += 1
    for target, sources in expected.items():
        got, _ = two_heads(target, bound)
        require(got == sources, 'separate direct-state two-head oracle')
    require((total, len(expected)) == (171, 70), 'oracle scope')


def check_two_head_panels():
    cases = [((16, 28223), 21, 5445), ((55, 1), 19, 20137),
             ((24, 1104508127), 22, 21379), ((19, 1), 14, 1488)]
    for source, layers, expected_trials in cases:
        roots = roots_before_descent(source)
        require(len(roots) == layers, 'pre-descent target count')
        trials = 0
        for target in roots:
            got, count = two_heads(target, rank(source)-1)
            require(not got, 'complete two-head exclusion')
            trials += count
        require(trials == expected_trials, 'two-head enumeration scope')


def check_closure():
    """No search cap: empty queue is essential to this negative result."""
    source = (16, 28223)
    roots = roots_before_descent(source)
    bound = 2*max(map(rank, roots))
    require(bound == 14979412324540 and len(roots) == 21, 'closure inputs')
    queue = deque(roots)
    seen = set(roots)
    trials = 0
    while queue:
        x = queue.popleft()
        require(rank(x) >= rank(source), 'no smaller state in finite closure')
        preds, count = incoming(x, bound)
        trials += count
        for p in preds:
            if p not in seen:
                seen.add(p)
                queue.append(p)
    require((len(seen), trials) == (32868, 1487799), 'exhausted closure scope')
    print('Complete bounded-height inverse closure:', len(seen), 'states;',
          trials, 'incoming trials; rank ceiling', bound, flush=True)
