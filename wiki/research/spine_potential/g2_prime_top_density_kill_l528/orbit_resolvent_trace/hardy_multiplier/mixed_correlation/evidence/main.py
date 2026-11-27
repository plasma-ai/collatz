"""Exact controls and certified time integrals for the mixed mass construction.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/main.py

Checks: complete-orbit pd witnesses; exact lag-collision counts; finite
word/residue identities with both endpoints; dyadic root cycles, twists,
antipodes and mixed polynomial images; and the stated cube-resonance signs.
Arithmetic is integer/rational except for mpmath outward interval evaluation
with the analytic second-derivative midpoint error proved on L4802 and Arb
enclosures of orthogonal-polynomial quadrature. The source-phase helpers
also check exact all-interval Bernstein signs, original-source Gram window
identities, periodic filters, and full finite mass bounds with scale tails.
Floating Cholesky proposes rational trials; exact costs decide their bounds.
The non-orbit/formal controls must fail the original source equation.
No cached data, private files, unproved source behavior or floating sign is
used. These finite checks do not prove the infinite tangent, Fourier or
uniform logarithmic statements; their mathematical arguments are on the
claim pages. Dependencies: the standard library, mpmath, repository tools,
python-flint, NumPy, SciPy, and the adjacent source_mass_controls module for
the formal grammars. Runtime: about a minute. --quick has the same coverage.
--outdir optionally writes recomputed data to disposable working storage.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
import importlib.util
import json
import os
from pathlib import Path
import sys

from mpmath import iv

from tools import Checker, evidence_parser

for variable in ['OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS']:
    os.environ[variable] = '1'
sys.path.insert(0, str(Path(__file__).resolve().parent/'util'))
import phase_checks


def require(ok, message):
    """Keep every obligation active under optimized Python."""
    if not ok:
        raise RuntimeError(message)


def step(x, a=3, c=1):
    """Apply the literal positive-integer shortcut map."""
    return x // 2 if x % 2 == 0 else (a*x+c)//2


def orbit(n, count, a=3, c=1):
    """Return one source and all requested successive states."""
    xs = [n]
    while len(xs) < count:
        xs.append(step(xs[-1], a, c))
    return xs


def complete(n, a=3, c=1):
    """Complete only the explicitly known finite test sources."""
    xs, seen = [], {}
    while n not in seen:
        require(len(xs) < 10000, 'completed-source limit exhausted')
        seen[n] = len(xs)
        xs.append(n)
        n = step(n, a, c)
    return xs, seen[n], len(xs)-seen[n]


def depth(x):
    """Return v2(x+1) for a positive integer."""
    require(x > 0, 'positive-state domain')
    return ((x+1) & -(x+1)).bit_length()-1


def pd(xs, K, p, k):
    """Check the infinite pd property using the exact periodic completion."""
    depths = [depth(x) for x in xs]
    maximum = max(depths)
    def at(t):
        return depths[t] if t < len(depths) else depths[K+(t-K) % p]
    horizon = (3*maximum+1)//2+1
    return all(at(k+h) <= at(k)+2*h//3 for h in range(horizon))


def lag_energy(xs):
    """Return the exact fourth moment and unordered equal-lag pairs."""
    N = len(xs)
    pairs = 0
    for d in range(1, N):
        rows = Counter(xs[t+d]-xs[t] for t in range(N-d))
        pairs += sum(v*(v-1)//2 for v in rows.values())
    return 2*N*N-N+4*pairs, pairs


def pd_and_energy():
    """Check complete shallow witnesses and the retained collision census."""
    xs, K, p = complete(16)
    require(all(pd(xs,K,p,k) for k in [0,1,2,4]), 'source 16 full pd cuts')
    xs, K, p = complete(1)
    require((K,p) == (0,2), 'source 1 cycle')
    require(all(pd(xs,K,p,k) == (k % 2 == 0) for k in range(12)),
            'source 1 consecutive even pd cuts')
    xs, K, p = complete(27)
    require((K,p) == (69,2), 'source 27 complete tail')
    require(all(pd(xs,K,p,k) for k in [6,7,56,64]), 'source 27 full pd starts')
    require([xs[t] for t in [56,58,64,66]] == [61,46,20,5],
            'the two cross-word lag-two pairs')
    require([depth(xs[t]) for t in [56,64]] == [1,0], 'cross-word shallow depths')
    require([[xs[t+j] % 2 for j in range(2)] for t in [56,64]] == [[1,0],[0,0]],
            'the two different words')
    rows = []
    for n,N,excess in [(27,70,144),(837799,329,204),(63728127,592,16),
                       (21845,16,0),(16384,14,0)]:
        xs = orbit(n,N)
        require(len(set(xs)) == N, 'declared transient is distinct')
        e,pairs = lag_energy(xs)
        require(e-(2*N*N-N) == excess, 'retained exact collision excess')
        rows.append(dict(seed=n,N=N,energy=e,unordered_pairs=pairs,excess=excess))
    for xs in [orbit(27,32),orbit(33,32,c=-1),orbit(7,32,a=5),
               [4*(t+5)**2+1 for t in range(32)],[2**t for t in range(32)]]:
        sums = Counter((i+j,x+y) for i,x in enumerate(xs) for j,y in enumerate(xs))
        require(sum(v*v for v in sums.values()) == lag_energy(xs)[0],
                'independent sum-pair and lag fourth moments')
    return rows


def cycles(q, a):
    """List the multiplication-by-a permutation cycles of dyadic indices."""
    Q = 1 << q
    unseen = set(range(Q))
    result = []
    while unseen:
        j = min(unseen)
        row = []
        while j in unseen:
            unseen.remove(j)
            row.append(j)
            j = a*j % Q
        require(j == row[0], 'odd multiplication is a permutation')
        result.append(row)
    return result


def group_checks():
    """Check primitive conjugate cycles, antipodes, and weighted twists."""
    count = 0
    for q in range(3,15):
        Q,L = 1 << q, 1 << (q-2)
        for a in [3,5]:
            rows = [r for r in cycles(q,a) if r[0] % 2]
            require(len(rows) == 2 and all(len(r) == L for r in rows),
                    'two primitive cycles of the stated length')
            require(set(rows[1]) == {(-r) % Q for r in rows[0]},
                    'conjugation exchanges primitive cycles')
            twist = sum(rows[0]) % Q
            require(twist == Q//2 if a == 3 else twist in [Q//4,3*Q//4],
                    'weighted shift twist')
            if q >= 4:
                require(pow(a,L//2,Q) == 1+Q//2, 'antipodal half-cycle')
            count += 1
    return count


def root_sum(terms, Q):
    """Reduce a sum of monomials modulo z^(Q/2)+1 exactly."""
    result = Counter()
    for coefficient, exponent in terms:
        r = exponent % Q
        result[r % (Q//2)] += coefficient*(1 if r < Q//2 else -1)
    return {r:c for r,c in result.items() if c}


def source_controls():
    """Construct the finite controls, keeping formal markings distinct."""
    controls = []
    for name,n,a,c,N in [('one',1,3,1,96),('source27',27,3,1,160),
                         ('odd_power_source',21845,3,1,96),
                         ('power_of_two',16384,3,1,96),
                         ('signed33',33,3,-1,110),('quinary13',13,5,1,96),
                         ('quinary7',7,5,1,120)]:
        controls.append((name,orbit(n,N+1,a,c),a,c,True))
    controls += [('quadratic',[4*(t+5)**2+1 for t in range(97)],3,1,False),
                 ('doubling',[2**t for t in range(97)],3,1,False)]
    source = Path(__file__).resolve().parents[2]/'evidence/util/source_mass_controls.py'
    spec = importlib.util.spec_from_file_location('retained_formal_grammars',source)
    require(spec is not None and spec.loader is not None, 'formal grammar module')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for family in ['L4901_k1','L4901_k2','L4902']:
        word = sum([module.stage(j,family)['word'] for j in range(4)],[])
        require(word[:3] == [1,1,1], 'formal initial word')
        A,B,ell = module.affine(word[:128])
        residue = (-B*pow(A,-1,1 << ell)) % (1 << ell)
        require(residue % 8 == 7, 'formal least seed residue')
        value = Fraction(3)
        for bit in word[:3]:
            value = (3*value+1)/2 if bit else value/2
        require(value == Fraction(25,2), 'prescribed source 3 is nonintegral')
        controls.append((family+'_marking',[2-b for b in word[:161]],3,1,False))
    return controls


def channel_checks(controls):
    """Check every time coefficient in the two-component identities exactly."""
    rows = []
    for name,xs,a,c,actual in controls:
        N = len(xs)-1
        defects = [t for t in range(N) if step(xs[t],a,c) != xs[t+1]]
        require((not defects) == actual, 'source/endpoint scope of control')
        checked = 0
        for q in [4,5]:
            Q = 1 << q
            cyc = [r for r in cycles(q,a) if r[0] % 2][0]
            for j,r in enumerate(cyc):
                rnext = cyc[(j+1) % len(cyc)]
                require(cyc[(j+len(cyc)//2) % len(cyc)] == (r+Q//2) % Q,
                        'literal antipode, not complex conjugation')
                for x in xs[:N]:
                    f,g = r*x, (r+Q//2)*x
                    cf,cg = c*r+rnext*x, c*r+(rnext+Q//2)*x
                    y = step(x,a,c)
                    require(root_sum([(1,f),(1,g),(1,cf),(-1,cg)],Q)
                            == root_sum([(2,2*r*y)],Q), 'forced component coefficient')
                    require(root_sum([(1,f),(1,g),(-1,cf),(1,cg)],Q)
                            == root_sum([(2*(1-2*(x%2)),2*r*y)],Q),
                            'other component retains the original parity sign')
                    checked += 1
        rows.append(dict(name=name,N=N,actual_source=actual,
                         first_successor_defect=defects[0] if defects else None,
                         exact_channel_coefficients=checked))
    return rows


def word_checks():
    """Check whole-word residue/dilation formulas on fixed sources."""
    count = 0
    for n,a,c,N,w in [(27,3,1,70,5),(27,3,1,70,9),
                       (837799,3,1,329,12),(33,3,-1,110,6),(7,5,1,120,8)]:
        xs = orbit(n,N+w,a,c)
        classes = {}
        for t in range(N):
            word = tuple(x % 2 for x in xs[t:t+w])
            A,B = 1,0
            for j,bit in enumerate(word):
                if bit:
                    A *= a
                    B = a*B+c*(1 << j)
            r = xs[t] % (1 << w)
            require((A*r+B) % (1 << w) == 0, 'integral word offset')
            offset = (A*r+B)//(1 << w)
            require(xs[t+w] == A*(xs[t] >> w)+offset, 'full word successor identity')
            require(word not in classes or classes[word] == (r,offset),
                    'one residue and offset per word')
            classes[word] = (r,offset)
            count += 1
    return count


def time_mass(xs, q, residues, S):
    """Enclose a midpoint sum using interval complex multiplication."""
    Q = 1 << q
    total = iv.mpf(0)
    coeffs = []
    for r in residues:
        row = []
        for x in xs:
            angle = 2*iv.pi*((r*x) % Q)/Q
            row.append((iv.cos(angle),iv.sin(angle)))
        coeffs.append(row)
    for j in range(S):
        angle = iv.pi*(2*j+1)/S
        sr,si = iv.cos(angle),iv.sin(angle)
        for row in coeffs:
            zr,zi = iv.mpf(0),iv.mpf(0)
            for cr,ci in reversed(row):
                zr,zi = zr*sr-zi*si+cr,zr*si+zi*sr+ci
            total += iv.log(1+zr*zr+zi*zi)
    return total/(S*len(residues))


def difference(n, N, q, residues, S):
    """Return an interval quadrature difference and its separate error bound."""
    xs = orbit(n,N+1)
    d = time_mass(xs[1:],q,residues,S)-time_mass(xs[:-1],q,residues,S)
    A,B = sum(range(N)),sum(t*t for t in range(N))
    error = iv.pi**2*(2*A*A+B)/(3*S*S)
    record = dict(seed=n,N=N,source_exponents=xs[:-1],image_exponents=xs[1:],
                  terminal=xs[-1],q=q,root_indices=residues,mesh=S,
                  midpoint=str(d),absolute_error=str(error),
                  lower_interval=str(d-error),upper_interval=str(d+error))
    return d,error,record


def interval_checks():
    """Certify the fixed-point obstruction and both finite-cycle tests."""
    iv.dps = 35
    d,e,halving = difference(16,4,1,[1],512)
    require(d-e > iv.mpf(2)/5, 'fixed-source cube obstruction exceeds 2/5')
    require(d-e > iv.mpf(409)/1000 and d+e < iv.mpf(413)/1000,
            'displayed rational enclosure')
    d,e,primitive = difference(27,3,3,[1,3],512)
    require(d-e > iv.mpf(117)/1000, 'time-averaged primitive resonance')
    d6,e6,cut6 = difference(27,6,3,[1,3],1024)
    d7,e7,cut7 = difference(27,7,3,[1,3],1024)
    require(d7-d6-e7-e6 > iv.mpf(7)/100, 'positive consecutive-pd residual increment')
    return dict(precision=iv.dps,halving=halving,primitive=primitive,
                cut6=cut6,cut7=cut7,
                increment_lower_interval=str(d7-d6-e7-e6),
                increment_upper_interval=str(d7-d6+e7+e6))


def main():
    """Run all declared obligations and propagate every failure."""
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir',type=Path)
    args = parser.parse_args()
    checker = Checker()
    records = {}
    try:
        records['collisions'] = pd_and_energy()
        checker.check('complete pd witnesses and five exact lag-collision censuses',
                      len(records['collisions']) == 5)
        checker.check('24 primitive cycle, twist and antipodal domains',group_checks() == 24)
        records['channels'] = channel_checks(source_controls())
        checker.check('twelve exact mixed-channel and original-source controls',
                      len(records['channels']) == 12)
        checker.check('699 whole-word source/residue/endpoint identities',word_checks() == 699)
        records['intervals'] = interval_checks()
        checker.check('interval-certified fixed-point and primitive-cycle signs',True)
        records['source_phase'] = phase_checks.run(checker)
    except Exception as exc:
        checker.check('all required obligations complete',False,str(exc))
    if args.outdir is not None:
        args.outdir.mkdir(parents=True,exist_ok=True)
        (args.outdir/'checks.json').write_text(json.dumps(records,indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
