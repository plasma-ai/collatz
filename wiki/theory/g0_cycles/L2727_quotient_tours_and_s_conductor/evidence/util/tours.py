"""Signed quotient edges and their exact physical reconstruction."""


def canonical(state):
    h, u = state
    if h == u == 0:
        raise ValueError('the zero state has no signed representative')
    sign = 1 if h > 0 or (h == 0 and u > 0) else -1
    return (sign*h, sign*u), sign


def edges(states, alpha):
    vertices, sheets = zip(*(canonical(s) for s in states))
    return [(vertices[i], vertices[i+1], sheets[i]*sheets[i+1], a)
            for i, a in enumerate(alpha)]


def lift(edge_list, initial, need):
    vertex, sheet = canonical(initial)
    states, alpha = [initial], []
    for old, nxt, delta, a in edge_list:
        need(old == vertex, 'quotient edge endpoints match')
        sheet *= delta
        states.append(tuple(sheet*z for z in nxt))
        alpha.append(a)
        vertex = nxt
    need(states[-1] == tuple(-z for z in states[0]), 'antiperiodic lifted endpoint')
    return states, alpha


def word(states, alpha):
    ell = [max(-h, 0) for h, _ in states]
    rr = [max(h, 0) for h, _ in states]
    return tuple(a+ell[i+1]-ell[i] for i, a in enumerate(alpha)) + \
        tuple(a+rr[i+1]-rr[i] for i, a in enumerate(alpha))


def numerator(states, alpha, lo=0, hi=None):
    if hi is None:
        hi = len(alpha)
    value, clock = 0, 0
    for i in range(lo, hi):
        value = 3*value+(1+2**abs(states[i][0]))*2**clock
        clock += alpha[i]
    return value
