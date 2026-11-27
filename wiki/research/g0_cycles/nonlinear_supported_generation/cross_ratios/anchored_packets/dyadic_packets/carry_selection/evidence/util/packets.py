"""Exact packet, substitution, splice and finite graph witnesses."""
from fractions import Fraction as F
from itertools import product
from util.common import require


def affine(w, q=3, c=1):
    C, A = 0, 0
    for a in w:
        C = q * C + c * 2**A
        A += a
    return F(q ** len(w), 2**A), F(C, 2**A)


def carry(w, q=3):
    a, b = affine(w, q)
    return int(b * 2 ** sum(w))


def fixed(w, q=3, c=1):
    a, b = affine(w, q, c)
    return b / (1 - a)


def path(x, w, q=3, c=1):
    out = [F(x)]
    for a in w:
        out.append((q * out[-1] + c) / 2**a)
    return out


def cycle(x, q=3, c=1):
    out, w, y = [x], [], x
    for _ in range(1000):
        z = q * y + c
        a = (abs(z) & -abs(z)).bit_length() - 1
        require(a > 0, "odd states expected")
        y = z // 2**a
        w.append(a)
        if y == x:
            return out, w
        out.append(y)
    raise RuntimeError("fixture did not return")


def decode(C, l, A):
    out = []
    while l > 1:
        r = C - 3 ** (l - 1)
        if r <= 0:
            return None
        a = (r & -r).bit_length() - 1
        if a < 1 or a > A - l + 1:
            return None
        out.append(a)
        C, l, A = r >> a, l - 1, A - a
    return out + [A] if C == 1 and A > 0 else None


def profile(w):
    p, ans = F(1), [F(1)]
    for a in w:
        p *= F(3, 2**a)
        ans.append(p)
    return ans


def point_packet(source, target, q, c, p, s, Q):
    xs, u = cycle(source, q, c)
    ys, v = cycle(target, q, c)
    au, bu = affine(u, q, c)
    av, bv = affine(v, q, c)
    # T_v H - H T_u = e*x + f.
    e = (av - au) * F(p, Q)
    f = av * F(s, Q) + bv - F(p, Q) * bu - F(s, Q)
    require(F(p * source + s, Q) == target, "initial endpoint")
    require(e != 0 and e * source + f == 0, "point-only match")
    return dict(q=q, c=c, source=xs, target=ys, u=u, v=v,
                H=[p, s, Q], defect=[str(e), str(f)],
                source_clock=[len(u), sum(u)], target_clock=[len(v), sum(v)])


def splice_tests():
    controls = [(1, 3, 1), (-1, 3, 1), (-5, 3, 1), (-17, 3, 1),
                (5, 3, -1), (17, 3, -1), (1, 5, 1), (13, 5, 1), (17, 5, 1)]
    out = []
    for x, q, c in controls:
        xs, w = cycle(x, q, c)
        checked = integral = 0
        for m in (2, 3):
            for js in product(range(len(w)), repeat=m):
                if len(set(js)) == 1:
                    continue
                W = sum((w[j:] + w[:j] for j in js), [])
                ys = path(fixed(W, q, c), W, q, c)
                require(max(ys) > max(xs) and min(ys) < min(xs), "splice spread")
                checked += 1
                integral += all(y.denominator == 1 for y in ys)
        out.append(dict(control=[x, q, c], checked=checked, integral=integral))
    return out


def alpha_beta_tests():
    alpha, beta = [1, 2], [1, 2, 2]
    # (p,s,Q,alpha-target,beta-target); rotations are kept as controls.
    maps = [(9, 5, 8, [1, 2], [2, 1, 2]),
            (3, 1, 2, [2, 1], [2, 2, 1]),
            (9, -11, 8, [2, 1], [1, 1, 3]),
            (11, -1, 8, [2, 1], [1, 3, 1]),
            (7, 7, 4, [2, 1], [3, 1, 1])]
    # Recover the two rotation targets without relying on guessed labels.
    for i, (p, s, Q, va, vb) in enumerate(maps):
        recovered = []
        for u in (alpha, beta):
            D = 2**sum(u) - 3**len(u)
            num = p * carry(u) + s * D
            require(num % Q == 0, "integer carry")
            v = decode(num // Q, len(u), sum(u))
            require(v is not None, "decodable partner")
            recovered.append(v)
        maps[i] = (p, s, Q, *recovered)
    counts = [0] * 5
    reparses = 0
    for n in range(2, 10):
        for atoms in product(range(2), repeat=n):
            u = sum((alpha if a == 0 else beta for a in atoms), [])
            D = 2**sum(u) - 3**len(u)
            if D <= 0:
                continue
            x = fixed(u)
            xs = path(x, u)
            if min(xs) < 5:
                continue
            M = max(xs)
            targets = []
            for i, (p, s, Q, va, vb) in enumerate(maps):
                v = sum((va if a == 0 else vb for a in atoms), [])
                targets.append(v)
                y = F(p * x + s, Q)
                ys = path(y, v)
                require(ys[-1] == y, "closed substitution")
                if i < 2:
                    require(max(ys) == M, "rotation preserves maximum")
                else:
                    require(max(ys) > M, "genuine common conjugator ascends")
                counts[i] += 1
            # The markers 2 and 3 uniquely determine any alpha/beta parse.
            # A forward map followed by a different inverse map would require
            # a cyclic overlap of the corresponding marker-gap languages.
            for i in range(2, 5):
                for j in range(i+1, 5):
                    for k in range(len(u)):
                        if targets[i][k:]+targets[i][:k] == targets[j]:
                            reparses += 1
    require(reparses == 0, "different genuine maps must not reparse")
    primitive = []
    for n in range(1, 8):
        atoms = [0, 1] * n + [0, 1, 1]
        w = sum((alpha if a == 0 else beta for a in atoms), [])
        isprimitive = all(w != w[:d] * (len(w) // d)
                          for d in range(1, len(w)) if len(w) % d == 0)
        xs = path(fixed(w), w)
        require(isprimitive and min(xs) > 5, "primitive MHI rational fixture")
        require(all(not (w[i] == w[(i+1) % len(w)] == 1)
                    for i in range(len(w))), "no consecutive 1s")
        primitive.append(dict(n=n, clock=[len(w), sum(w)], minima=w.count(1),
                              minimum=str(min(xs)), maximum=str(max(xs))))
    return dict(maps=maps, cycles_checked_per_map=counts,
                inverse_map_reparses=reparses, primitive_fixtures=primitive)


def asymptotic_counterexample():
    u, v, x = [3,1,2], [2,1,3], 29
    source, target = path(F(x),u), path(F(7*x-3,8),v)
    require(source == list(map(F,[29,11,17,13])), "ordinary source fixture")
    require(target == list(map(F,[25,19,29,11])), "ordinary target fixture")
    require(max(profile(u)) == 1 and max(profile(v))*F(7,8) == F(63,64),
            "strict asymptotic slope decrease")
    require(max(source) == max(target) == 29, "no literal strict maximum decrease")
    require(F(7*source[-1]-3,8) == target[-1], "exact endpoint matching")
    return dict(H=[7,-3,8], u=u, v=v, source=[int(z) for z in source],
                target=[int(z) for z in target], asymptotic_peaks=['1','63/64'])


def doubled_witness():
    w = [1,1,1,1,1,1,5,2]
    v = [1,1,1,2,1,1,2,1,1,2,1,2,2,1,3,4]
    D, E = 2**sum(w)-3**len(w), 2**sum(w)+3**len(w)
    x = fixed(w)
    y = F(5*x-3,8)
    xs, ys = path(x,w+w), path(y,v)
    require(ys[-1] == y and max(ys) < max(xs) and min(xs)>5, "doubled descent")
    require(8*carry(v) == E*(5*carry(w)-3*D), "full conductor transfer")
    vv = v[7:] + v[:7]
    a, b = vv[:8], vv[8:]
    require(sum(a)==sum(b)==sum(w), "halves same clock")
    Ca, Cb = carry(a), carry(b)
    require((Ca-Cb)%E==0 and (3**len(w)*Ca+2**sum(w)*Cb)%(D*E) != 0,
            "new factor paid without ordinary normalization")
    # Clearing only the reduced source denominator is stronger than clearing
    # the full clock conductor: both isolated halves remain nonintegral here.
    c = x.denominator
    source_native = path(c*x,w,3,c)
    target_native = path(c*y,v,3,c)
    require(all(z.denominator==1 for z in source_native+target_native),
            "joint native integer transfer")
    require((c*Ca)%D != 0 and (c*Cb)%D != 0,
            "neither native half closes integrally by itself")
    require(c*carry(v) % (D*E)==0, "joint full conductor paid")
    require(all(647 % d for d in range(2,26)), "native target entry prime")
    require(all(int(z)%647 for z in source_native) and c%647,
            "native target entry unpaid by the frozen source states")
    return dict(source_word=w,target_word=v,source=str(x),target=str(y),
                source_min=str(min(xs)),source_max=str(max(xs)),target_max=str(max(ys)),
                D=D,E=E,half_words=[a,b],half_carries=[Ca,Cb],
                sum_mod_D=(Ca+Cb)%D,native_offset=c,
                native_source=[int(z) for z in source_native],
                native_target=[int(z) for z in target_native],
                native_isolated_half_fixed=[str(F(c*Ca,D)),str(F(c*Cb,D))],
                unpaid_native_target_prime=647)


def denominator_thirteen_sink():
    w = [1,2,1,2,2]
    x = fixed(w)
    xs = path(x,w)
    require(x == F(319,13) and min(xs)>5 and max(xs)==F(557,13),
            "rational source domain")
    q, cutoff = 13, 557
    vertices = set(range(1,cutoff,2))
    edges = {}
    for n in vertices:
        top = 3*n+q
        edges[n] = top//(top&-top)
    found = set()
    terminal_counts = {}
    max_depth = 0
    for n in sorted(vertices):
        seen, seq, z = {}, [], n
        while z in vertices and z not in seen:
            seen[z] = len(seq)
            seq.append(z)
            z = edges[z]
        if z not in vertices:
            terminal = "exit"
            depth = len(seq)
        else:
            cyc = seq[seen[z]:]
            j = cyc.index(min(cyc))
            cyc = tuple(cyc[j:]+cyc[:j])
            found.add(cyc)
            terminal = str(cyc)
            depth = seen[z]
        terminal_counts[terminal] = terminal_counts.get(terminal,0)+1
        max_depth = max(max_depth,depth)
    require(found == {(1,),(13,)}, "all smaller native cycles classified")
    require(sum(terminal_counts.values()) == 278, "every vertex checked")
    return dict(word=w, states=[str(y) for y in xs[:-1]],
                q=q, strict_native_cutoff=cutoff, vertices=len(vertices),
                all_cycles=[list(c) for c in sorted(found)],
                terminal_counts=terminal_counts,max_depth=max_depth,
                cycle_clocks=[[1,4],[1,2]])


def quadratic_growth_test():
    # A dyadic quadratic boundary has denominator dividing 13^2 on the
    # rational hard instance. Every possible smaller target is checked.
    q, cutoff = 169, 7241
    vertices = set(range(1,cutoff,2))
    done, cycles = set(), set()
    for n in sorted(vertices):
        seen, seq, z = {}, [], n
        while z in vertices and z not in seen and z not in done:
            seen[z] = len(seq)
            seq.append(z)
            top = 3*z+q
            z = top//(top&-top)
        if z in seen:
            cyc = seq[seen[z]:]
            j = cyc.index(min(cyc))
            cycles.add(tuple(cyc[j:]+cyc[:j]))
        done.update(seq)
    require(done == vertices, "complete quadratic denominator graph")
    require(len(cycles)==4, "quadratic graph cycle count")
    data = []
    for cyc in sorted(cycles):
        A = sum(((3*n+q)&-(3*n+q)).bit_length()-1 for n in cyc)
        ratio = F(A,len(cyc))
        require(ratio != F(8,5), "quadratic same-ratio target excluded")
        data.append(dict(states=list(cyc),clock=[len(cyc),A],ratio=str(ratio)))
    a,b = affine([1,2,1,2,2])
    require(2*a*b != 0, "square map is not an affine semiconjugacy")
    return dict(q=q,strict_native_cutoff=cutoff,vertices=len(vertices),
                cycles=data,square_linear_defect=str(2*a*b))


def run():
    out = {
        "point_only_packets": [point_packet(17,5,3,-1,1,-7,2),
                               point_packet(-17,-5,3,1,1,7,2),
                               point_packet(13,1,5,1,1,-11,2)],
        "rotation_splices": splice_tests(),
        "alpha_beta": alpha_beta_tests(),
        "slope_certificate_test": asymptotic_counterexample(),
        "nonrotation_doubled": doubled_witness(),
        "denominator_thirteen_sink": denominator_thirteen_sink(),
        "quadratic_growth": quadratic_growth_test(),
    }
    return out
