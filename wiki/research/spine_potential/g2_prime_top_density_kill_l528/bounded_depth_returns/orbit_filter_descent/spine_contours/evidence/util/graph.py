"""Literal port identities and ordinary-point sublevel closure; no search log is read."""

from .common import T, order, psi, require, val


def ports(state):
    u, d = state
    return [2**(d-h)*3**h*u-1 for h in range(d+1)]


def edges(state):
    for h, x in enumerate(ports(state)):
        w = 2*x+1
        b = val(w, 3)
        yield (w//3**b, b), h


def depth_cap(K, initial):
    D = initial
    while 3**(D+1) < K*2**(D+1):
        D += 1
    return D


def trace(x, steps):
    word = ''
    for _ in range(steps):
        word += str(x % 2)
        x = T(x)
    return x, word


def lower_cut(n, peak, forward=False):
    """Independent ordinary-point BFS certifies the strict sublevel closure."""
    root = psi(n)
    todo, seen = [root], {root}
    boundary = set()
    while todo:
        state = todo.pop()
        require(len(seen) <= 100000, 'sublevel closure resource limit exceeded')
        require(state >= root, 'no paid vertex below the certified peak')
        x = 2**state[1]*state[0]-1
        neighbours = []
        while True:
            doubled = 2*x
            neighbours.append(psi(doubled))
            if x % 2 == 0:
                break
            x = T(x)
        if forward:
            neighbours.append(psi(T(x)))
        for child in neighbours:
            if child[0] < peak:
                if child not in seen:
                    seen.add(child)
                    todo.append(child)
            else:
                boundary.add(child)
    require(min(u for u,d in boundary) == peak, 'exact first boundary level')
    return dict(vertices=len(seen), boundary_vertices=len(boundary),
                max_depth=max(d for u,d in seen),
                all_lengths_below_peak_excluded=True)


def complete_initial_envelope(n):
    x,t,peak = n,0,0
    while x != 1:
        peak = max(peak,3*val(x+1,2)-2*t)
        x,t = T(x),t+1
        require(t < 10000,'fixture convergence cutoff')
    # The complete tail is 1,2,1,2,... and its score has maximum 3-2*t.
    return max(peak,3-2*t)


def native_controls():
    # In y=(q-2)x+c the odd branch multiplies by q/2. The integer
    # congruence y=c modulo q-2 must be preserved; x=1 is separate for c=-1.
    for q,c in [(3,-1),(5,1)]:
        for x in range(2 if c == -1 else 1,500):
            y = (q-2)*x+c
            a,b = val(y,2),val(y,q)
            u,d = y//(2**a*q**b),a+b
            p = []
            for h in range(d+1):
                centered = 2**(d-h)*q**h*u
                require((centered-c) % (q-2) == 0,'native source lattice')
                z = (centered-c)//(q-2)
                require(z > 0, 'native positive spine')
                p.append(z)
            require(x in p,'native spine contains actual point')
            for h in range(d):
                require(T(p[h],q,c) == p[h+1],'native odd spine')
            for h,z in enumerate(p):
                r = (q-2)*(2*z)+c
                bb = val(r,q)
                uu,dd = r//q**bb,bb
                canon = (2**dd*uu-c)//(q-2)
                zz = canon
                for j in range(bb+1):
                    zz = T(zz,q,c)
                require(zz == z,'native inverse port')
                require(h == 0 or bb == 0,'native non-top port has no stripping')
    return dict(signed_cycle=[5,7,10],quinary_cycles=[[1,3,8,4,2],
                [13,33,83,208,104,52,26]],status='structural identities transport')


def uniform_shadow_cut():
    Umin = 2**67-1  # N=23, and U=(8^N-4)/4.
    require(9**21 < 12*8**21 and 9**22 > 12*8**22,
            'the cut lies between shadow spines 21 and 22')
    require(9**21*(Umin+1) <= 8**21*(12*Umin-1),
            'including the exact additive terms at the least U')
    rows = []
    for N in [23,25,101]:
        n = 8**N-5
        U = (n+1)//4
        cut = lower_cut(n,12*U-1,True)
        require(cut['vertices'] == 23 and cut['boundary_vertices'] == 46,
                'complete symbolic sublevel component')
        expected = {(2**(3*(N-j)-2)*9**j-1,2) for j in range(22)}
        expected.add((8*U-1,0))
        for state in expected:
            neighbours = [child for child,h in edges(state)]
            neighbours.append(psi((3**state[1]*state[0]-1)//2))
            require(all(child in expected or child[0] >= 12*U-1
                        for child in neighbours),'symbolic boundary closed')
        rows.append(dict(N=N,cut=cut,complete_initial_envelope=complete_initial_envelope(n)))
    return rows


def check_local_graph():
    for n in range(1,2000):
        state = psi(n)
        p = ports(state)
        require(n in p and all(psi(x) == state for x in p), 'spine membership')
        require(all(T(p[h]) == p[h+1] for h in range(len(p)-1)), 'literal odd spine')
        for child,h in edges(state):
            z = 2**child[1]*child[0]-1
            require(z > 0 and trace(z,child[1]+1)[0] == p[h], 'literal inverse port')
            require(h == 0 or child[1] == 0, 'non-top port valuation')
    for K in [1,2,3,5,17,181,1000]:
        cap = depth_cap(K,2)
        for u in range(1,K+1,2):
            if u % 3 == 0:
                continue
            for d in range(cap+1):
                if (u,d) == (1,0):
                    continue
                require(all(child[1] <= cap for child,h in edges((u,d))),
                        'bounded-core inverse depth bound')
    native_controls()


def check_uniform_cut():
    rows = uniform_shadow_cut()
    require([r['N'] for r in rows] == [23,25,101], 'uniform-cut fixture coverage')
    require(all(r['complete_initial_envelope'] == 6 for r in rows),
            'complete finite-source envelopes with exact periodic tail')
