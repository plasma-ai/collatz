"""Finite calibrations of explicitly scoped potential failures."""

from fractions import Fraction as F

from util.common import graph, inverse, need, step, trace


def valuation(x, p):
    need(x > 0, 'positive valuation input')
    count = 0
    while x % p == 0:
        count += 1
        x //= p
    return count


def checks():
    anchors = 0
    for root in range(2, 121):
        words = graph(root, 12*root)
        for q in range(1, 5):
            anchor = root % 3**q or 3**q
            for u, word in words.items():
                S = word.count('1')
                if S > q:
                    continue
                lam = F(2**len(word), 3**S)
                ua = F(u)-lam*(root-anchor)
                need(ua.denominator == 1 and ua > 0, 'positive integral anchor source')
                need(trace(int(ua), word)[-1] == anchor, 'all positive anchor guards')
                need(F(u) >= F(root, anchor), 'positive anchor lower bound')
                anchors += 1
    need(anchors == 6693, 'complete declared anchor grid')

    for a, b, root, height, size, minimum in (
            (3, 1, 61, 488, 8, 61), (3, 1, 61, 4616, 1231, 27),
            (3, 1, 7586, 60688, 39, 2247), (3, 1, 7586, 638468, 3262, 1819),
            (3, -1, 5, 512, 108, 5), (5, 1, 5, 512, 7, 5)):
        vertices = graph(root, height, a, b)
        need((len(vertices), min(vertices)) == (size, minimum), 'declared full flux graph')
        for alpha in (1, 2):
            def f(x):
                return F(1, (x+1)**alpha)
            local, boundary = F(0), F(0)
            for x in vertices:
                children = inverse(x, a, b)
                local += f(x)-sum((f(y) for y, _ in children), F(0))
                boundary += sum((f(y) for y, _ in children if y not in vertices), F(0))
            exits = sum((f(x) for x in vertices if step(x, a, b) not in vertices), F(0))
            need(local+boundary == exits, 'exact whole-graph flux balance')

    for K in range(1, 9):
        D = K+1
        x, y = 3**D-1, 2*3**(D-1)-1
        need(x % 3**K == y % 3**K == 3**K-1, 'same finite ternary class')
        need((y, '1') in inverse(x), 'periodic-weight legal counteredge')
        for alpha in (1, 2, 3):
            need(F(x+1, y+1)**alpha > 1, 'periodic positive weight fails')

    def weight(x, alpha, delta, eta):
        z = x+1
        return F(2)**(delta*valuation(z, 2))*F(3)**(eta*valuation(z, 3))/F(z)**alpha

    cases = 0
    for alpha in (1, 2, 3):
        for delta in range(-3, 4):
            for eta in range(-3, 4):
                witness = None
                for D in range(2, 50, 2):
                    if eta > 0:
                        x = (3**D-1)//2
                        y = 2*x
                    elif delta < 0:
                        x = 2**D-1
                        y = 2*x
                    else:
                        x, y = 3**D-1, 2*3**(D-1)-1
                    if weight(y, alpha, delta, eta) > weight(x, alpha, delta, eta):
                        witness = (x, y)
                        break
                need(witness is not None, 'two-valuation counterexample found in calibration')
                x, y = witness
                need(any(z == y for z, _ in inverse(x)), 'positive legal power-weight counteredge')
                cases += 1
    need(cases == 147, 'complete power-weight calibration grid')
    for alpha in (1, 2, 3):
        for gamma in (1, 2, 3):
            D = 2
            while F(2**(D*alpha)*(D+1)**gamma, (2**(D+1)-1)**alpha) <= 1:
                D += 2
            x, y = 2**D-1, 2**(D+1)-2
            need(valuation(x+1, 2) == D and valuation(y+1, 2) == 0,
                 'depth penalty counteredge valuations')
            need((y, '0') in inverse(x), 'depth penalty legal doubling edge')
    print('POTENTIALS 6693 anchor heads; 12 flux balances; scoped counterfamilies')
