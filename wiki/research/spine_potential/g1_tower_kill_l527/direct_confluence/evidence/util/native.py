"""Complete native prefix images, odd saturation, and exact output prices."""
import importlib.util
import json
from math import gcd

from common import ROOT, require, v2, fmpq, fmpq_poly, fmpz_mat

SS = ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces'


def load(name,path):
    spec = importlib.util.spec_from_file_location(name,path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def hnf(vectors):
    H = fmpz_mat(vectors).hnf()
    out = [(int(H[i,0]),int(H[i,1])) for i in range(H.nrows()) if H[i,0] or H[i,1]]
    require(len(out) == 2, 'full rank original image')
    return out


def gauss(basis):
    matrix = fmpz_mat(basis)
    reduced,change = matrix.lll(transform=True)
    require(change*matrix == reduced and abs(change.det()) == 1, 'unimodular image reduction')
    u,v = [tuple(int(reduced[i,j]) for j in range(2)) for i in range(2)]
    def norm2(x): return x[0]**2+x[1]**2
    if norm2(u) > norm2(v): u,v = v,u
    while True:
        q = (2*(u[0]*v[0]+u[1]*v[1])+norm2(u))//(2*norm2(u))
        v = tuple(y-q*x for x,y in zip(u,v))
        if norm2(v) >= norm2(u): return u,v
        u,v = v,u


def run():
    full = load('direct_native_full',SS/'full_lattice/evidence/main.py')
    M = full.M
    M.controls()
    for k in (4,5):
        full.retained_lattice(k)
        data = json.loads((SS/f'full_lattice/evidence/assets/full_basis_{k}.json').read_text())
        h,d,T = data['grade'],k+8,4**k-1
        pairs = [(fmpq_poly(row[:h+1]),fmpq_poly(row[h+1:])) for row in data['basis']]
        for a,eta in ((3,1),(3,-1),(5,1)):
            m,s,intercept = M.prefix(M.stage_blocks(k-1),a,eta)
            u,z = a**(d+1),fmpq(2**(d+4),a**(d+1))
            w = 2*z*z
            sigma,xi = (2*a+40)+(3*a+52)*z,(4-a)*z-16
            clear = 32*u**(2*h+2)
            forms = []
            for Q,R in pairs:
                c = [clear*a**m*Q(w)*(1-w),
                     clear*intercept*Q(w)*(1-w)+eta*2**s*u**(2*h+2)*z*(sigma*Q(w)+xi*(1-w)*R(w))]
                require(all(x.denominator == 1 for x in c), 'complete native original clearing')
                forms.append(tuple(int(x) for x in c))
            lattice = hnf(forms)
            determinant = lattice[0][0]*lattice[1][1]
            j = v2(determinant)
            odd = determinant//2**j
            saturated = hnf(lattice+[(2**j,0),(0,2**j)])
            require(saturated[0][0]*saturated[1][1] == 2**j, 'complete odd-saturation determinant')
            E = s+T*(2*d+9)+d+4
            require(j == E+10, 'native complete determinant binary valuation')
            mb,sb,ab = M.prefix(M.stage_blocks(k)+((d+1,2),(d+1,3)),a,eta)
            bank,cap = fmpq(-ab,a**mb),sb+d+1
            guaranteed,actual = [],[]
            for c in gauss(saturated):
                lifted = tuple(odd*x for x in c)
                (aa,bb),(_,dd) = lattice
                require(lifted[0]%aa == 0 and (lifted[1]-(lifted[0]//aa)*bb)%dd == 0,
                        'odd lift belongs to the original integral image')
                g = gcd(*c)
                require(gcd(*lifted) == odd*g, 'complete original gcd cancels odd lift')
                primitive = tuple(x//g for x in c)
                value = primitive[0]*bank+primitive[1]
                precision = v2(value)
                require(primitive[0] != 0 and precision < cap+v2(primitive[0]),
                        'unretained native tail cannot alter the certified value valuation')
                height = sum(abs(x) for x in primitive).bit_length()
                guaranteed.append(E-v2(g)-height)
                actual.append(precision-height)
            floor = 5462 if k == 4 else (23366 if a == 3 else 23365)
            require(min(guaranteed) >= floor, 'finite odd-saturated common-guarantee price')
            require(min(actual) >= floor+1, 'finite certified original-value price')
            print(dict(stage=k,multiplier=a,sign=eta,guaranteed=min(guaranteed),actual=min(actual)))
    for k in (3,4,5,6):
        for a,eta in ((3,1),(3,-1),(5,1)):
            m,s,intercept = M.prefix(M.stage_blocks(k-1),a,eta)
            g = gcd(a**m,intercept)
            require(g in (1,3) if a == 3 else g == 1, 'complete prefix truncation content')
            d = k+8
            mb,sb,ab = M.prefix(M.stage_blocks(k)+((d+1,2),(d+1,3)),a,eta)
            coefficients = a**m//g,intercept//g
            value = coefficients[0]*fmpq(-ab,a**mb)+coefficients[1]
            require(v2(value) == s+d and v2(value) < sb+d+1,
                    'truncation valuation retains original prefix and has harmless later tail')
            margin = v2(value)-sum(abs(c) for c in coefficients).bit_length()
            expected = {3:[-96,-538,-2632,-12226],5:[-404,-1961,-8939,-39642]}[a][k-3]
            require(margin == expected, 'negative complete truncation price on the stated calibration')
    require(full.C.passed and M.CHECKER.passed, 'existing full-basis and prefix obligations rerun')
