"""Exact finite mathematical checks. All requirements survive python -O."""
import importlib.util
import json
import os
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parents[1]
ASSETS = HERE / 'assets'
LANGUAGES = ((243, 128), (9, 8), (2187, 2048))


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def data(name):
    return json.loads((ASSETS / (name + '.json')).read_text())


def digits(word):
    result = list(map(int, word))
    require(all(e in (0, 1) for e in result), 'binary word')
    return result


def source(word, P, Q):
    N, R = len(word), P - Q
    modulus = Q**N
    carry = sum(e * Q**i * P**(N-1-i) for i, e in enumerate(word))
    y = (-R * carry * pow(P, -N, modulus)) % modulus or modulus
    residue = {243: 106, 9: None, 2187: 0}[P]
    if residue is not None:
        y += modulus * (((residue-y) * pow(modulus, -1, R)) % R)
    replay(y, word, P, Q)
    return y


def replay(y, word, P, Q):
    require(y > 0, 'positive source')
    R = P-Q
    for e in word:
        require((y+e) % Q == 0, 'legal phase of same integer source')
        y = (P*y+R*e)//Q
        require(y > 0, 'positive native state')


def matrix(word, d):
    return flint.fmpz_mat([[word[k-j] for j in range(d+1)]
                          for k in range(d+1, len(word))])


@lru_cache(maxsize=24)
def balanced(word):
    w = digits(word)
    N = len(w)
    require(N % 2 == 0, 'even balance length')
    return int(matrix(w, N//2-1).det())


def numerator(word, b, d):
    product = flint.fmpz_poly(word) * flint.fmpz_poly(b)
    require(all(product[k] == 0 for k in range(d+1, len(word))), 'comparison membership')
    return [int(product[k]) for k in range(d+1)]


def evaluate(word, b, d, P, Q, y=None, a=None):
    require(d < len(word) and len(b) <= d+1 and any(b), 'comparison degree')
    b = list(b) + [0]*(d+1-len(b))
    computed = numerator(word, b, d)
    if a is not None:
        require(computed == list(a)+[0]*(d+1-len(a)), 'retained numerator')
    a = computed
    weights = [Q**j * P**(d-j) for j in range(d+1)]
    U = sum(x*t for x, t in zip(b, weights))
    V = sum(x*t for x, t in zip(a, weights))
    T = P*sum(abs(x)*t for x, t in zip(b, weights))
    N, R, H = len(word), P-Q, sum(map(abs, b))
    phi = sum(e*Q**i*P**(N-1-i) for i, e in enumerate(word))
    require(R*abs(U*phi - V*P**(N-1)) < P**d*H*Q**N, 'localization')
    if y is not None:
        D = P*y*U+R*V
        require(D % Q**N == 0, 'integer dividend')
        require(abs(D) < (y+1)*T, 'strict absolute dividend price')
        if D:
            require((y+1)*T > Q**N, 'nonzero source price')
    return U, V, T


def dual_bound(word, d, P, Q, dual, upper):
    M = matrix(word, d)
    c = [F(x) for x in dual]
    require(len(c) == M.nrows(), 'dual dimension')
    u = F(Q, P)
    residual = max(abs(u**j-sum(c[i]*int(M[i,j]) for i in range(M.nrows())))
                   for j in range(d+1))
    require(residual <= upper < F(47021442854, 2**40) <= u**len(word),
            'coefficient-cleared full-space dual separation')


def dual_certificates():
    retained = data('comparison_witnesses')
    w = digits(retained['failure_word'])
    require(balanced(retained['failure_word']) == -25, 'balanced determinant -25')
    dual_bound(w, 36, 2187, 2048, retained['dual'], F(41377340822, 2**40))
    require(source(w, 2187, 2048).bit_length() == 531, 'positive native failure source')
    for P, Q in LANGUAGES:
        b = [int(i == 20)-int(i == 25) for i in range(37)]
        U, V, T = evaluate(w, b, 36, P, Q, source(w, P, Q))
        require(U > 0 and V > 0, 'sign repair')
        old_b = [int(i == 0)-int(i == 5) for i in range(17)]
        old_U, old_V, old_T = evaluate(w[:28], old_b, 16, P, Q)
        require((U, V, T) == tuple(Q**20*x for x in (old_U, old_V, old_T)), 'exact shift price')
        require(old_T == P**12*(P**5+Q**5), 'true-degree price')
        require(F(Q**48, T) > 2**{243:61, 9:29, 2187:118}[P], 'sign repair source bound')
    old = data('degree_28_dual')
    w = digits(old['word'])
    dual_bound(w, 28, 2187, 2048, old['dual'], F(43818880381, 2**40))
    y = source(w, 2187, 2048)
    require(y.bit_length() == 535, 'degree-28 native source')
    b = [-6,-7,-5,0,-5,0,0,0,0,0,2,4,5,2,0,5,5,2]
    U, _, T = evaluate(w, b, 36, 2187, 2048, y)
    require(sum(map(abs,b)) == 48, 'repair height')
    require(abs(U)*2187**48 > 2187**36*48*2048**48, 'degree-36 robust repair')
    require(F(2048**48, T) > 2**112, 'repair paid bound')


def paid_pairs():
    retained = data('comparison_witnesses')
    w = digits(retained['antichain_word'])
    require(len(w) == 192 and balanced(retained['antichain_word']) != 0, 'antichain balanced')
    M = matrix(w, 144)
    require(all(any(M[i,j] for i in range(47)) for j in range(145)), 'nonzero columns')
    witnesses = retained['antichain_witnesses']
    require(len(witnesses) == 145, 'all antichain witness columns')
    count = 0
    for j, rs in enumerate(witnesses):
        require(len(rs) == 144, 'all ordered witness pairs')
        for i, k in zip((i for i in range(145) if i != j), rs):
            require(0 <= k < 47 and M[k,i] == 1 and M[k,j] == 0, 'antichain row witness')
            count += 1
    require(count == 20880, 'antichain coverage')
    require(len(retained['paid_pairs']) == 15, 'fifteen retained pairs')
    for item in retained['paid_pairs']:
        word, P, Q, d = digits(item['word']), item['P'], item['Q'], item['d']
        require(balanced(item['word']) != 0, 'paid window balanced')
        y = source(word, P, Q)
        require(y == item['source'], 'retained source replay')
        values = []
        for row in item['rows']:
            val = evaluate(word, row['B'], d, P, Q, y, row['A'])
            require(val == (row['U'], row['V'], row['T']), 'retained cleared evaluations and cost')
            values.append(val)
        require(len(values) == 2, 'exact pair size')
        (U,V,T), (U2,V2,T2) = values
        require(U*V2-U2*V != 0, 'evaluated pair independence')
        price = F(Q**len(word), max(T,T2))
        require(price == F(item['certificate']), 'retained source price')
        require((y+1)*max(T,T2) > Q**len(word), 'paid pair native source')
        if len(word) == 192:
            require(price > 2**{243:196,9:114,2187:500}[P], 'antichain price')
        else:
            order = len(word).bit_length()-1
            require(len(word) == 2**order and order in (6,7,8,9), 'de Bruijn length')
            blocks = {tuple(word[(i+j)%len(word)] for j in range(order)) for i in range(len(word))}
            require(len(blocks) == len(word), 'de Bruijn distinct cyclic blocks')


def cluster(seed, flips):
    p = len(seed)
    N, d, h = 6*p-2, 9*p//2-2, 4*p-1
    delta = {i: 1-2*seed[i%p] for i in flips}
    require(p % 2 == 0 and p >= 8 and h in delta, 'cluster dimensions')
    word = [seed[i%p]+delta.get(i,0) for i in range(N)]
    J, T = list(range(p//2,2*p-1)), list(range(3*p,4*p))
    free = [j for j in range(d+1) if j not in J and j not in T]
    rows = []
    for typ, at in [('s',i) for i in range(p)]+[('f',j) for j in free]:
        s = [int(typ == 's' and i == at) for i in range(p)]
        b = [int(typ == 'f' and j == at) for j in range(d+1)]
        for j in reversed(J):
            rhs = sum(seed[(j+h-a)%p]*s[a] for a in range(p))
            rhs += sum(v*b[j+h-i] for i,v in delta.items() if i<h and j+h-i<=d)
            b[j] = -delta[h]*rhs
        for a in range(p):
            b[3*p+a] = s[a]-sum(b[j] for j in range(a,d+1,p) if j!=3*p+a)
        require([sum(b[j] for j in range(a,d+1,p)) for a in range(p)] == s, 'aggregate coordinates')
        rows.append(b)
    return word, d, rows


def feedback(seed, flips):
    p = len(seed)
    N, d, h = 6*p-2, 9*p//2-2, 4*p-1
    delta = {i:1-2*seed[i%p] for i in flips}
    J = list(range(d+1-h,N-h))
    G = [[int(i == j) for j in range(p)] for i in range(p)]
    for col in range(p):
        b = [int(j == 3*p+col) for j in range(d+1)]
        for j in reversed(J):
            b[j] = -delta[h]*sum(v*b[j+h-i] for i,v in delta.items() if i<h and j+h-i<=d)
        for j in J:
            G[j%p][col] += b[j]
    return flint.fmpz_mat(G)


def basis_checks(word, d, rows, bound):
    M, B = matrix(word,d), flint.fmpz_mat(rows)
    require(B.nrows() == 2*d+2-len(word), 'kernel dimension')
    require(B*M.transpose() == flint.fmpz_mat(B.nrows(),M.nrows()), 'whole basis membership')
    require(B.rank() == B.nrows(), 'basis independence')
    require(max(sum(map(abs,b)) for b in rows) <= bound, 'basis height bound')


def two_defect(seed):
    p = len(seed)
    N, d, h = 6*p-2, 9*p//2-2, 4*p-1
    J, T = list(range(p//2,2*p-1)), list(range(3*p,4*p))
    free = [j for j in range(d+1) if j not in J and j not in T]
    a, b = 1-2*seed[-1], 1-2*seed[0]
    I, L = flint.fmpz_mat(p,p), flint.fmpz_mat(p,p)
    for i in range(p):
        I[i,i] = 1
    for j in range(p//2,p+1):
        L[j%p,j-1] = 1
    G = feedback(seed,[p,h])
    require(G == I-a*b*L, 'two-defect feedback identity')
    inv, power = I, I
    for ell in range(1,p//2+2):
        power = power*L
        inv = inv+(a*b)**ell*power
    require(power*L == flint.fmpz_mat(p,p) and G*inv == I, 'nilpotent integral inverse')
    require(max(sum(abs(int(inv[i,j])) for i in range(p)) for j in range(p)) <= p//2+2,
            'inverse column price')
    rows = []
    for typ, at in [('s',i) for i in range(p)]+[('f',j) for j in free]:
        s = [int(typ == 's' and i == at) for i in range(p)]
        row = [int(typ == 'f' and j == at) for j in range(d+1)]
        def solve_J():
            for j in J:
                row[j] = -a*sum(seed[(j+h-r)%p]*s[r] for r in range(p))
                if j+3*p-1<=d:
                    row[j] -= a*b*row[j+3*p-1]
        solve_J()
        rhs = [s[i]-sum(row[j] for j in range(i,d+1,p)) for i in range(p)]
        z = inv*flint.fmpz_mat([[x] for x in rhs])
        for i in range(p):
            row[3*p+i] = int(z[i,0])
        solve_J()
        require([sum(row[j] for j in range(i,d+1,p)) for i in range(p)] == s, 'feedback aggregates')
        rows.append(row)
    word = [seed[i%p]^int(i in (p,h)) for i in range(N)]
    basis_checks(word,d,rows,4*(p+2)**2)
    return max(sum(map(abs,r)) for r in rows)


def defect_bases():
    inputs = data('construction_inputs')
    seen = set()
    require(len(inputs['cluster']) == 36, 'cluster instance coverage')
    for item in inputs['cluster']:
        seed, flips = digits(item['seed']), item['flips']
        p, P, Q = len(seed), item['P'], item['Q']
        key = (item['seed'],tuple(flips))
        word,d,rows = cluster(seed,flips)
        if key not in seen:
            basis_checks(word,d,rows,2**(len(word)-d))
            if len(flips) == 1:
                require(max(sum(map(abs,r)) for r in rows) <= 3*p-1, 'single-defect height')
            seen.add(key)
        b = [int(j==0)-int(j==3*p) for j in range(3*p+1)]
        U,_,T = evaluate(word,b,4*p-1,P,Q,source(word,P,Q))
        require(U*P**len(word) > 2*P**(4*p-1)*Q**len(word), 'cluster robust row')
        require(T == P**p*(P**(3*p)+Q**(3*p)), 'cluster exact price')
    for item in inputs['outside_failure']:
        word,d,rows = cluster(digits(item['seed']),item['flips'])
        row = rows[item['first_bad_row']]
        k = item['first_bad_coefficient']
        require(sum(row[j]*word[k-j] for j in range(d+1)) == item['residual'] != 0,
                'premature pivot counterexample')
    require([two_defect(digits(seed)) for seed in inputs['two_defect']] == [51,137,423,403],
            'four repaired saturated constructions')


def middle_repairs():
    retained = data('comparison_witnesses')
    singular = retained['singular_feedback']
    G = feedback(digits(singular['seed']),singular['flips'])
    require(G == flint.fmpz_mat(singular['G']) and G.rank() == 7, 'reconstructed singular feedback')
    require(G*flint.fmpz_mat([[1],[0],[-1],[0],[0],[0],[0],[0]]) == flint.fmpz_mat(8,1),
            'integer null witness')
    inputs = data('construction_inputs')['middle']
    require(len(inputs) == 48, 'middle family coverage')
    for item in inputs:
        seed, P, Q = digits(item['seed']),item['P'],item['Q']
        p, shift = len(seed),item['shift']
        N = 6*p-2
        word = [seed[i%p]^int(i in item['flips']) for i in range(N)]
        b = [int(i==0)-int(i==shift) for i in range(shift+1)]
        raw = flint.fmpz_poly(word)*flint.fmpz_poly(b)
        d = max(shift,max((i for i in range(N) if raw[i]),default=0))
        require(d <= (4*p-1 if shift==2*p else 5*p), 'middle degree bound')
        U,V,T = evaluate(word,b,d,P,Q,source(word,P,Q))
        if shift == 5*p:
            require(U > 0 and V >= 0, 'nonnegative middle numerator')
            require(all(raw[i]>=0 for i in range(N)), 'nonnegative coefficients')
            require(T == P*(P**(5*p)+Q**(5*p)), 'middle exact price')
        else:
            require(U*P**N > 2*P**d*Q**N, 'early-band robust repair')


def constants_and_roots():
    require(2**79248 < 243**10000 < 2**79249, 'exact logarithm brackets')
    lo,hi = F(79248,10000),F(79249,10000)
    factor = 1/(lo-7)+F(1,7)
    require(1+2*factor < F(345,100) and hi+1+(hi+F(1,50))*factor+2 < 21,
            'conservative pinning constants')
    require(107**50 < 2*106**50, 'positive-source logarithmic correction')
    require(2187**46-2048**24*2187**22 > 2*2048**46, 'extreme cluster robustness')
    require(2187**46-2048**16*2187**30 > 2*2048**46, 'extreme two-defect robustness')
    for P,Q in LANGUAGES:
        require(Q**6 > P**5 and Q**4 > P**3, 'positive parameter rates')
        word = digits(data('comparison_witnesses')['failure_word'])
        b = [int(i==20)-int(i==25) for i in range(37)]
        a = numerator(word,b,36)
        g = flint.fmpz_poly([-Q,P])
        B,A = flint.fmpz_poly(b),flint.fmpz_poly(a)
        gb,ga = g*B,g*A
        require((gb*flint.fmpz_poly(word)-ga).truncate(len(word)) == 0, 'inserted common root membership')
        qb,rb = divmod(gb,g)
        qa,ra = divmod(ga,g)
        require(not rb and not ra and qb == B and qa == A, 'integral root removal')
        norm = sum(int(x)**2 for x in B.coeffs())
        newnorm = sum(int(x)**2 for x in gb.coeffs())
        coeff = [int(x) for x in B.coeffs()]
        boundary = coeff[0]**2+coeff[-1]**2+sum((coeff[i]-coeff[i-1])**2 for i in range(1,len(coeff)))
        require(newnorm == (P-Q)**2*norm+P*Q*boundary and newnorm > norm, 'strict norm reduction')


def kernel(word,d):
    M = matrix(word,d)
    H,T = M.transpose().hnf(transform=True)
    zero = [i for i in range(H.nrows()) if all(H[i,j] == 0 for j in range(H.ncols()))]
    B = flint.fmpz_mat([[int(T[i,j]) for j in range(d+1)] for i in zero]).lll()
    require(B*M.transpose() == flint.fmpz_mat(B.nrows(),M.nrows()), 'integer transport kernel')
    return [[int(x) for x in row] for row in B.tolist()]


def original_transport():
    # Reuse the maintained finite-orbit and matched-liability construction.
    owner = HERE.parents[1] / 'evidence' / 'util' / 'bank_checks.py'
    os.environ['COMPARISON_OUTPUT'] = str(HERE / 'output')
    spec = importlib.util.spec_from_file_location('balanced_bank_checks',owner)
    bk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bk)
    def cap(m):
        return max(2,1+((128*(m+3)+1)**2).bit_length())
    def bank(m):
        return 3*(m+3)+45*(cap(m)+1)+8*(m.bit_length()-1)+12
    originals = data('construction_inputs')['originals']
    require(len(originals) == len(set(originals)) == 34, '34 actual originals')
    edges = exchanges = windows = longest = 0
    for m in originals:
        rows = bk.odd_path(m)
        K = bank(m)
        require(max(x['upper'] for x in bk.unit_prices(rows)) <= K, 'sampled sufficient unit payment')
        exchanges += bk.coupled_lift(rows,K)
        edges += len(rows)-1
        for start in range(len(rows)-1):
            word = []
            at = start
            while at+2<len(rows):
                pair = (rows[at+1]['A']-rows[at]['A'],rows[at+2]['A']-rows[at+1]['A'])
                if pair not in ((1,2),(2,1)):
                    break
                word.append(int(pair == (2,1)))
                at += 2
            if len(word)<3:
                continue
            N, d, sr = len(word), min(len(word)-2,3*len(word)//4), rows[start]
            y = (sr['n']+5)//2
            replay(y,word,9,8)
            for b in kernel(word,d):
                U,V,T = evaluate(word,b,d,9,8,y)
                D = 9*y*U+V
                anchored = 9*U*(sr['p']*m+sr['C']+5*2**sr['A'])+2**(sr['A']+1)*V
                require(anchored == 2**(sr['A']+1)*D, 'same-original dividend transport')
                require(anchored % (2**(sr['A']+1)*8**N) == 0, 'transported divisibility')
                if D:
                    require(2*sr['x']*F(8**N,T)-F(sr['C'],sr['p'])-7*sr['x'] < m,
                            'original lower bound, no deposit')
            windows += 1
            longest = max(longest,N)
    require((edges,exchanges,windows,longest) == (10600,9563,244,48), 'transport coverage')
    rows = bk.odd_path(9)
    sr = rows[2]
    request = sr['t']+3*sr['x']*(sr['n']+3)+45*(cap(sr['n'])+1)+8*sr['j']+12
    require(sr['n'] == 11 and sr['x'] == F(8,9) and cap(9) == cap(11) == 23, 'renewal path')
    require(bank(9) == 1152 and request == F(3466,3) and request-bank(9) == F(10,3),
            'sufficient-renewal counterexample')
    controls = bk.controls()
    require([r['first_lap']['D'] for r in controls] == [4,2224,-36,-48], 'four lap offsets')
    require([r['exhausted_t'] for r in controls] == [98,111,80,88], 'four exhausted control banks')
