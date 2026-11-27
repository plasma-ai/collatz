"""Exact endpoint lattices and their fixed partition images."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm
import gmpy2 as gp
from .sources import need


def integral_form(row):
    den = lcm(*(v.denominator for v in row))
    return tuple(int(v * den) for v in row), den


def restrict(base, matrix, u, v, rhs, mod):
    """Intersect base+matrix Z^2 with u*x+v*y=rhs mod mod, exactly."""
    if mod == 1:
        return base, matrix
    a, b, c, d = matrix
    uu, vv = u*a + v*c, u*b + v*d
    rhs = (rhs - u*base[0] - v*base[1]) % mod
    h, p, q = (int(z) for z in gp.gcdext(uu, vv))
    if h == 0:
        return (base, matrix) if rhs == 0 else None
    common = gcd(h, mod)
    if rhs % common:
        return None
    step = mod // common
    t = ((rhs // common) * pow(h // common, -1, step)) % step if step > 1 else 0
    new_base = (base[0] + (a*p + b*q)*t, base[1] + (c*p + d*q)*t)
    new_matrix = ((a*p + b*q)*step, (a*vv - b*uu)//h,
                  (c*p + d*q)*step, (c*vv - d*uu)//h)
    return new_base, new_matrix


@lru_cache(maxsize=100000)
def image_modulus(match_x, match_y, incoming, contents, forcing=1):
    ax, bx = match_x
    ay, by = match_y
    ends = [(F(1), F(0), F(0)), (F(0), F(1), F(0)),
            (ax, F(0), bx*forcing), (F(0), ay, by*forcing)]
    constraints = []
    for row, parity in zip(ends, incoming):
        (u, v, c), den = integral_form(row)
        constraints.append((u, v, den-c, 2*den))
        constraints.append((u, v, den*((-1)**parity)*forcing-c, 3*den))
    hrow = [F(0), F(0), F(0)]
    for t, g in enumerate(contents):
        diff = tuple(ends[(t+1) % 4][z]-ends[t][z] for z in range(3))
        (u, v, c), den = integral_form(diff)
        constraints.append((u, v, -c, den*g))
        for z in range(3):
            hrow[z] += diff[z]/g
    state = ((0, 0), (1, 0, 0, 1))
    for u, v, rhs, mod in constraints:
        state = restrict(*state, u, v, rhs, mod)
        if state is None:
            return dict(inconsistent=True)
    base, (a, b, c, d) = state
    u, v, w = hrow
    values = (u*base[0]+v*base[1]+w, u*a+v*c, u*b+v*d)
    need(all(x.denominator == 1 for x in values), 'integer image of partition sum')
    values = tuple(int(x) for x in values)
    modulus = gcd(*values)
    spacing = gcd(values[1], values[2])
    residue = values[0] % spacing if spacing else values[0]
    gap = (min(residue, spacing-residue) if residue else spacing) if spacing else abs(residue)
    need(modulus % 4 == 0, 'parity/telescoping modulus')
    for dx, dy in ((0, 0), (1, 0), (0, 1), (-1, 1)):
        x, y = base[0]+a*dx+b*dy, base[1]+c*dx+d*dy
        need(all((u*x+v*y-rhs) % mod == 0 for u, v, rhs, mod in constraints),
             'constructed lattice is contained in every constraint')
    return dict(inconsistent=False, modulus=modulus, base=base,
                matrix=(a, b, c, d), image=values,
                spacing=spacing, residue=residue, gap=gap,
                form=tuple(str(z) for z in hrow))


def rectangle(table, i, j, forcing=1, cleared=False):
    """Replay the unit source, or its same-denominator full-forcing clearing."""
    need((not cleared and forcing == 1) or (cleared and forcing == int(table.q)),
         'source evaluation uses unit forcing or its exact q-clearing')
    k, m = table.k, table.m
    cuts = (i, j, i+k, j+k)
    edges = tuple(zip(cuts, cuts[1:]+cuts[:1]))
    gs = tuple(table.content(u, v) for u, v in edges)
    if cleared:
        gs2 = []
        for u, v in edges:
            length = (v-u) % m
            total = table.sp[u+length]-table.sp[u]
            con = (table.cp[u+length]-table.pp[length]*table.cp[u]) >> table.sp[u]
            gs2.append(int(gp.gcd(con*forcing, (gp.mpz(1) << total)-table.pp[length])))
        gs = tuple(gs2)
    incoming = tuple(table.es[(v-1) % m] % 2 for v in cuts)
    image = image_modulus(table.match[i], table.match[j], incoming, gs, forcing)
    if image['inconsistent']:
        return dict(cuts=cuts, contents=gs, inconsistent=True, strict=True)
    numerator = gp.mpz(0)
    for (u, v), g in zip(edges, gs):
        difference = table.ns[v]-table.ns[u]
        need(difference % g == 0, 'numerator divisibility after full forcing')
        numerator += difference//g
    den = 1 if cleared else table.q
    modulus = image['modulus']
    if cleared:
        need(not numerator if modulus == 0 else numerator % modulus == 0,
             'full-forcing cleared source belongs to image modulus')
    if modulus == 0:
        need(numerator == 0, 'zero lattice image implies zero source expression')
    return dict(cuts=cuts, contents=gs, inconsistent=False, numerator=numerator,
                denominator=den, modulus=modulus, image=image,
                strict_coset=bool(abs(numerator) < den*image['gap'] and
                                  (numerator != 0 or image['residue'] != 0)),
                strict=bool(0 < abs(numerator) < den*modulus))



def section(table, i, j, forcing=1, cleared=False):
    r=rectangle(table,i,j,forcing,cleared)
    if r['inconsistent']:
        return dict(kind='empty_endpoint',strict=True,old=r)
    length=j-i
    e=table.sp[j]-table.sp[i]
    p=table.pp[length]
    t=gp.mpz(1)<<e
    cp=(table.cp[j]-p*table.cp[i])>>table.sp[i]
    constant=cp*forcing
    base=r['image']['base']
    a,b,c,d=r['image']['matrix']
    u,v=-p*a+t*c,-p*b+t*d
    rhs=constant+p*base[0]-t*base[1]
    h,s,z=gp.gcdext(u,v)
    if h==0:
        need(rhs==0,'nonconstant physical path through full endpoint plane')
        raise ArithmeticError('unexpected full plane contained in path')
    if rhs%h:
        return dict(kind='empty_path',strict=True,old=r,
                    divisor=str(h),rhs_remainder=str(rhs%h))
    mul=rhs//h
    x0=base[0]+(a*s+b*z)*mul
    y0=base[1]+(c*s+d*z)*mul
    dx=(a*v-b*u)//h
    dy=(c*v-d*u)//h
    need(-p*x0+t*y0==constant and -p*dx+t*dy==0,'literal path section')
    need(dx or dy,'rank-one section')
    # Normalize the origin so the X coordinate is the least nonnegative one.
    if dx<0:
        dx,dy=-dx,-dy
    shift=x0//dx
    x0-=shift*dx; y0-=shift*dy
    A,B,C=map(F,r['image']['form'])
    h0=A*int(x0)+B*int(y0)+C
    dh=A*int(dx)+B*int(dy)
    need(h0.denominator==dh.denominator==1,'integer image of path section')
    h0,dh=int(h0),int(dh)
    spacing=abs(dh)
    residue=h0%spacing if spacing else h0
    gap=(min(residue,spacing-residue) if residue else spacing) if spacing else abs(residue)
    actual=F(int(r['numerator']),int(r['denominator']))
    source_x=F(int(table.ns[i]),1 if cleared else int(table.q))
    parameter=(source_x-int(x0))/int(dx)
    need(actual==h0+dh*parameter,'actual closed point has the computed path image')
    strict=bool(abs(actual)<gap and (actual or residue))
    zero_allowed=(residue==0 if spacing else h0==0)
    if cleared:
        n=table.ns[i]
        need((n-x0)%dx==0,'cleared start belongs to exact path lattice')
        tt=(n-x0)//dx
        need(table.ns[j]==y0+dy*tt,'cleared target belongs to same path lattice')
        need(actual==h0+dh*tt,'cleared image is in exact affine coset')
        need(not strict,'correct full-forcing source survives path test')
    zstart=None
    if dh and zero_allowed:
        tt=-h0//dh
        need(h0+dh*tt==0,'zero parameter')
        zstart=(int(x0+dx*tt),int(y0+dy*tt))
    return dict(kind='line',strict=strict,old=r,
                base=(str(x0),str(y0)),direction=(str(dx),str(dy)),
                image=(str(h0),str(dh)),spacing=str(spacing),residue=str(residue),
                gap=str(gap),zero_allowed=zero_allowed,zero_start=zstart,
                actual=str(actual))
