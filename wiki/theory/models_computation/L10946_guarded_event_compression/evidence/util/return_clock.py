"""Exact author evidence; failures raise under optimized Python too."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

from pathlib import Path
import json, math

def need(x, msg):
    if not x:
        raise AssertionError(msg)

def v2(x):
    need(x > 0, 'positive ordinary argument')
    return (x & -x).bit_length() - 1

def sign(n):
    need(n >= 98 and n % 115 == 98 and (n % 128 in (1, 127)), 'whole D guard')
    return 1 if n % 128 == 1 else -1

def G(n):
    return (243 * n - 115 * sign(n)) // 128

def event(n):
    s = sign(n)
    m = (n - s) // 128
    a = v2(m)
    j, r = divmod(a, 7)
    mu = 243 ** j * (m >> a)
    if r != 1 or (243 * mu + s) % 64:
        return {'kind': 'exit', 'delay': j + 1, 'r': r, 'mu': mu}
    return {'kind': 'flip', 'delay': j, 'r': r, 'mu': mu, 'boundary': 256 * mu + s}
meta = json.load(open(BANK / 'product_data.json'))
counts = {}
returns = []
for s, t in zip(meta['sources'], meta['targets']):
    a = event(s)
    b = event(t)
    counts[a['kind'], b['kind']] = counts.get((a['kind'], b['kind']), 0) + 1
    if a['delay'] > 0:
        need(a['kind'] == b['kind'] and a['mu'] == b['mu'] and (a['r'] == b['r']) and (a['delay'] == b['delay'] + 1), 'exact no-flip event invariance')
    if a['kind'] == b['kind'] == 'flip' and a['delay'] == 0:
        returns.append({'source': s, 'target': b['boundary'], 'return_length': b['delay'] + 1})
    n = s
    for _ in range(a['delay']):
        need(n % 128 in (1, 127) and n % 115 == 98, 'literal intermediate guard')
        n = G(n)
    if a['kind'] == 'flip':
        need(n == a['boundary'] and G(n) % 128 in (1, 127), 'complete event')
    else:
        need(n % 128 not in (1, 127), 'literal exit')
families = []
for s in (-1, 1):
    for j in range(9):
        h = 7 * (j + 1)
        mod = 2 ** (h + 6)
        r2 = s * (2 ** h - 243 ** (j + 1)) * pow(243 ** (j + 2), -1, mod) % mod
        r115 = (98 - s) * pow(256, -1, 115) % 115
        mu = r2 + mod * ((r115 - r2) * pow(mod, -1, 115) % 115)
        need(mu > 0 and mu % 2 and (v2(243 * mu + s) == h), 'first exact return length')
        mu2 = 243 ** j * ((243 * mu + s) // 2 ** h)
        need((243 * mu2 - s) % 64 == 0, 'second actual flip guard')
        n = 256 * mu + s
        nn = 256 * mu2 - s
        need(sign(n) == s and sign(nn) == -s, 'one whole-source progression')
        r = n
        for _ in range(j + 1):
            r = G(r)
        need(r == nn and mu2 > mu, 'literal return')
        families.append({'sign': s, 'j': j, 'mu': mu, 'mu_next': mu2, 'source': n, 'target': nn})

def order(a, m):
    x = a % m
    k = 1
    while x != 1:
        x = x * a % m
        k += 1
    return k
L = math.lcm(order(128, 115), order(243, 64))
r115 = 97 * pow(256, -1, 115) % 115
r64 = -pow(243, -1, 64) % 64
c = r64 + 64 * ((r115 - r64) * pow(64, -1, 115) % 115)
need(c > 0 and c % 2, 'fixed odd head')
seq = []
for k in range(40):
    j = L * k
    n = 256 * c * 2 ** (7 * j) + 1
    a = event(n)
    need(a['kind'] == 'flip' and a['delay'] == j and (a['mu'] == c * 243 ** j), 'guarded unary slice')
    seq.append(a['mu'].bit_length() % 2)
B = 2 ** (7 * L)
digit = 21 * (B - 1) // 115
head = (4608 * c - 21) // 115
need(21 * (B - 1) % 115 == 0 and 2 < digit < B, 'canonical repeated original-source block')
for k in range(5):
    nu = 256 * c * B ** k + 1
    n = (18 * nu - 269) // 115
    need(18 * nu - 269 == 115 * n, 'original ordinary source')
    zz = head * B ** k + digit * sum((B ** i for i in range(k)))
    need(n == zz - 2, 'regular original-source slice')
    if k:
        need(n % B == digit - 2, 'fixed low block')
        tail = n // B
        for _ in range(k - 1):
            need(tail % B == digit, 'fixed repeated block')
            tail //= B
        need(tail == head, 'fixed canonical high head')
record = {'event_counts': {str(k): v for k, v in counts.items()}, 'core_returns': returns, 'literal_two_flip_families': families, 'nonclosure_slice': {'L': L, 'c': c, 'original_head': head, 'original_repeat_digit': str(digit), 'original_block_width': 7 * L, 'formula': 'nu_k=256*c*2^(7*L*k)+1; C(nu_k)=c*243^(L*k)', 'length_parity_first40': seq, 'scope': 'samples support the symbolic proof; no finite sample establishes aperiodicity'}}
json.dump(record, open(O / 'return_clock.json', 'w'), indent=2)
print('PASS exact event compression on all', len(meta['sources']), 'retained ordinary edges;', len(returns), 'projected returns')
print('PASS', len(families), 'literal two-flip families with j=0..8')
print('guarded nonclosure slice c=', c, 'L=', L, 'parities=', seq)
