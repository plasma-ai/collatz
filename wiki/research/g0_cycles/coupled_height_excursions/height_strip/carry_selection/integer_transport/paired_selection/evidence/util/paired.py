"""Exact paired-source repair tests; retained words, no source census.

Complement-legal words are generated directly, avoiding traversal of the
much larger unrestricted height language. Large counts are counted only.
"""
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys
HERE = Path(__file__).resolve().parent.parent
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').exists()))
OUT = HERE / 'output'
OUT.mkdir(parents=True, exist_ok=True)
EV = ROOT / 'wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence'
sys.path.insert(0, str(EV))
from util.model import profile, legal_heights, numerator, replay, valuation2


def need(condition, message):
    if not condition:
        raise ValueError(message)

def complementary_words(al, H):

    def extend(q):
        i = len(q)
        if i == len(H):
            if al[-1] + q[0] - q[-1] >= 1 and al[-1] + H[0] - q[0] - H[-1] + q[-1] >= 1:
                yield tuple(q)
            return
        lower = max(0, q[-1] + 1 - al[i - 1]) if i else 0
        upper = min(H[i], q[-1] + al[i - 1] + H[i] - H[i - 1] - 1) if i else H[0]
        for z in range(lower, upper + 1):
            yield from extend(q + [z])
    yield from extend([])

def complementary_count(al, H):
    total = 0
    for q0 in range(H[0] + 1):
        states = {q0: 1}
        for i in range(1, len(H)):
            new = Counter()
            for q, count in states.items():
                for z in range(max(0, q + 1 - al[i - 1]), min(H[i], q + al[i - 1] + H[i] - H[i - 1] - 1) + 1):
                    new[z] += count
            states = new
        total += sum((count for q, count in states.items() if al[-1] + q0 - q >= 1 and al[-1] + H[0] - q0 - H[-1] + q >= 1))
    return total

def rational_phases(p, q, f):
    R = [Fraction(f * numerator(p['c'], q), p['D'])]
    for a, z in zip(p['alpha'], q):
        R.append((3 * R[-1] + f * 2 ** z) / 2 ** a)
    need(R[-1] == R[0] and min(R) > 0, 'paired transport: R[-1] == R[0] and min(R) > 0')
    return R

def analyze(word, f, complete_targets=False):
    p = profile(word)
    t = p['t']
    H = p['H'][:t]
    al = p['alpha']
    D = p['D']
    G = D // gcd(f, D)
    F = numerator(p['c'], [0] * t) + numerator(p['c'], H)
    need(F == D * p['S'][0] and all(((f * s).denominator == 1 for s in p['S'])), "paired transport: F == D * p['S'][0] and all(((f * s).denominator == 1 for s in p['S']))")
    need(p['M'] * p['U'][0] == numerator(p['c'], p['rr'][:t]) - numerator(p['c'], p['ell'][:t]), "paired transport: p['M'] * p['U'][0] == numerator(p['c'], p['rr'][:t]) - numerator(p['c'], p['ell'][:t])")
    P, Q = (f * (p['S'][0] + p['U'][0]) / 2, f * (p['S'][0] - p['U'][0]) / 2)
    need(P.denominator == Q.denominator == 1, 'paired transport: P.denominator == Q.denominator == 1')
    need(replay(p, int(P), f)[-1] == Q and replay(p, int(Q), f)[-1] == P, 'paired transport: replay(p, int(P), f)[-1] == Q and replay(p, int(Q), f)[-1] == P')
    out = dict(word=word, f=f, t=t, G=G, S_den=p['S'][0].denominator, U_den=p['U'][0].denominator, complementary_legal=complementary_count(al, H))
    if out['complementary_legal'] > 20000:
        if G == 1:
            out.update(status='complete count; gate-one divisibility by formula; not individual replay', target_words_with_legal_complement=out['complementary_legal'], paired_targets=out['complementary_legal'])
            return out
        out['status'] = 'count only: explicit bounded enumeration limit'
        return out
    hits = 0
    paired = 0
    dens = Counter()
    witness = None
    number = 0
    residues = Counter()
    sum_hits = difference_hits = 0
    for q in complementary_words(al, H):
        number += 1
        qc = tuple((h - z for h, z in zip(H, q)))
        N = numerator(p['c'], q)
        Nc = numerator(p['c'], qc)
        residues[N % G, Nc % G] += 1
        K = sum((c * ((1 << z) - 1) * ((1 << h - z) - 1) for c, h, z in zip(p['c'], H, q)))
        need(N + Nc == F - K, 'paired transport: N + Nc == F - K')
        sum_ok = (N + Nc) % G == 0
        difference_ok = (N - Nc) % G == 0
        sum_hits += sum_ok
        difference_hits += difference_ok
        need((sum_ok and difference_ok) == (N % G == 0 and Nc % G == 0), 'paired transport: (sum_ok and difference_ok) == (N % G == 0 and Nc % G == 0)')
        if N % G:
            continue
        hits += 1
        den = G // gcd(G, K)
        dens[den] += 1
        need(den == Fraction(f * Nc, D).denominator, 'paired transport: den == Fraction(f * Nc, D).denominator')
        R = rational_phases(p, q, f)
        Rc = rational_phases(p, qc, f)
        need(all((r.denominator == 1 for r in R)), 'paired transport: all((r.denominator == 1 for r in R))')
        need(replay(p, int(R[0]), f) == tuple(map(int, R)), 'paired transport: replay(p, int(R[0]), f) == tuple(map(int, R))')
        delta = [f * p['S'][i] - R[i] - Rc[i] for i in range(t)]
        need(all((z >= 0 for z in delta)), 'paired transport: all((z >= 0 for z in delta))')
        need(all((z > 0 for z in delta)) == (K > 0), 'paired transport: all((z > 0 for z in delta)) == (K > 0)')
        need(delta[0] == Fraction(f * K, D), 'paired transport: delta[0] == Fraction(f * K, D)')
        for i in range(t):
            defect = ((1 << q[i]) - 1) * ((1 << qc[i]) - 1)
            need(2 ** al[i] * delta[(i + 1) % t] - 3 * delta[i] == f * defect, 'paired transport: 2 ** al[i] * delta[(i + 1) % t] - 3 * delta[i] == f * defect')
        if den == 1:
            paired += 1
            need(replay(p, int(Rc[0]), f) == tuple(map(int, Rc)), 'paired transport: replay(p, int(Rc[0]), f) == tuple(map(int, Rc))')
        elif witness is None:
            witness = dict(q=q, qc=qc, K=K, R=list(map(str, R)), Rc=list(map(str, Rc)), delta=list(map(str, delta)), complement_denominator=den)
    need(number == out['complementary_legal'], "paired transport: number == out['complementary_legal']")
    out.update(status='complete', target_words_with_legal_complement=hits, paired_targets=paired, sum_conductor_hits=sum_hits, difference_conductor_hits=difference_hits, complement_denominators=dict(dens), witness=witness)
    out['residue_pairs'] = [[r, s, n] for (r, s), n in sorted(residues.items())]
    if complete_targets:
        targets = []
        all_words = 0
        for q in legal_heights(al, H):
            all_words += 1
            need(all_words <= 10000, 'paired transport: all_words <= 10000')
            N = numerator(p['c'], q)
            if N % G:
                continue
            R = rational_phases(p, q, f)
            need(replay(p, int(R[0]), f) == tuple(map(int, R)), 'paired transport: replay(p, int(R[0]), f) == tuple(map(int, R))')
            targets.append(dict(q=q, R=list(map(int, R))))
        compressed = []
        signed = []
        signed_witness = None
        for i, A in enumerate(targets):
            for j, B in enumerate(targets[i:], i):
                delta = [f * p['S'][k] - A['R'][k] - B['R'][k] for k in range(t)]
                V = [A['R'][k] - B['R'][k] for k in range(t)]
                need(all((z.denominator == 1 for z in delta)), 'paired transport: all((z.denominator == 1 for z in delta))')
                need(D * delta[0] == f * (F - numerator(p['c'], A['q']) - numerator(p['c'], B['q'])), "paired transport: D * delta[0] == f * (F - numerator(p['c'], A['q']) - numerator(p['c'], B['q']))")
                need(D * V[0] == f * (numerator(p['c'], A['q']) - numerator(p['c'], B['q'])), "paired transport: D * V[0] == f * (numerator(p['c'], A['q']) - numerator(p['c'], B['q']))")
                for k in range(t):
                    need(2 ** al[k] * delta[(k + 1) % t] - 3 * delta[k] == f * (1 + 2 ** H[k] - 2 ** A['q'][k] - 2 ** B['q'][k]), "paired transport: 2 ** al[k] * delta[(k + 1) % t] - 3 * delta[k] == f * (1 + 2 ** H[k] - 2 ** A['q'][k] - 2 ** B['q'][k])")
                    need(2 ** al[k] * V[(k + 1) % t] - 3 * V[k] == f * (2 ** A['q'][k] - 2 ** B['q'][k]), "paired transport: 2 ** al[k] * V[(k + 1) % t] - 3 * V[k] == f * (2 ** A['q'][k] - 2 ** B['q'][k])")
                if min(delta) >= 0:
                    compressed.append((i, j))
                else:
                    signed.append((i, j))
                    if signed_witness is None:
                        signed_witness = dict(A=A, B=B, delta=list(map(int, delta)), V=V)
        out.update(legal_words=all_words, target_count=len(targets), independent_compressed_pairs=len(compressed), independent_pairs_with_negative_deficit=len(signed), signed_witness=signed_witness, independent_pair=None if not compressed else [targets[compressed[0][0]], targets[compressed[0][1]]])
    return out
native = json.loads((EV / 'assets/modular_transport.json').read_text())['sources']
names = {'den11', 'den24917', 'den1753', 'forcing59', 'forcing2741', 'W1016', 'W2337', 'L1077'}
results = {'native': {}, 'retained': {}}
for row in native:
    if row['name'] in names:
        results['native'][row['name']] = analyze(row['word'], row['f'])
prior = json.loads((HERE / 'assets/sources.json').read_text())
for name, row in prior.items():
    results['retained'][name] = analyze(row['source_word'], row['f'], row['complete_targets'])
    got = results['retained'][name]
    if row['complete_targets']:
        pp = profile(row['source_word'])
        need(all(u.denominator == 1 for u in pp['U']), 'full unit U on occupied sources')
        if name == 'forcing2617':
            need(min(pp['x']) == Fraction(4199, 2617), 'size-qualified complementary counterexample')
            need(len(set(pp['x'])) == 2 * pp['t'], 'primitive complementary counterexample')
            need(all(x.denominator == 2617 for x in pp['x']), 'exact reduced source denominator')
            need(got['residue_pairs'] == [[0,2,6],[1,4,1],[2,0,6],[2,3,1],[3,2,1],[3,4,6],[4,1,1],[4,3,6]], 'complete L2720 residue-pair histogram')
        need(got['target_count'] == row['expected_targets'], "paired transport: got['target_count'] == row['expected_targets']")
        need(got['paired_targets'] == 0 and got['independent_compressed_pairs'] > 0, "paired transport: got['paired_targets'] == 0 and got['independent_compressed_pairs'] > 0")
expected = {
    'forcing47': (312,7,52,1,28,0),
    'forcing2617': (132,16,28,6,109,27),
    'corridor233': (84,12,14,3,63,15),
    'projection233': (191,26,26,4,285,66),
    'closure2617': (275,46,26,3,966,115),
}
for name, counts in expected.items():
    row = results['retained'][name]
    keys = ('legal_words','target_count','complementary_legal','target_words_with_legal_complement','independent_compressed_pairs','independent_pairs_with_negative_deficit')
    need(tuple(row[k] for k in keys) == counts, 'complete paired-language table: ' + name)
H, Hn, al = (3, 2, 2)
P, Q = (121, 24)
Pn, Qn = (91, 20)
A, B = (56, 88)
An, Bn = (44, 68)
for R, Rn in ((P, Pn), (Q, Qn), (A, An), (B, Bn)):
    q, qn = (valuation2(R), valuation2(Rn))
    need(q <= H and qn <= Hn, 'paired transport: q <= H and qn <= Hn')
    need(2 ** al * Rn == 3 * R + 2 ** q, 'paired transport: 2 ** al * Rn == 3 * R + 2 ** q')
    need(R // 2 ** q > 1 and Rn // 2 ** qn > 1, 'paired transport: R // 2 ** q > 1 and Rn // 2 ** qn > 1')
    need(al + qn - q >= 1, 'paired transport: al + qn - q >= 1')
need(all((R not in (P, Q) for R in (A, B))), 'paired transport: all((R not in (P, Q) for R in (A, B)))')
need(all((R not in (Pn, Qn) for R in (An, Bn))), 'paired transport: all((R not in (Pn, Qn) for R in (An, Bn)))')
need(P + Q - A - B == 1 and Pn + Qn - An - Bn == -1, 'paired transport: P + Q - A - B == 1 and Pn + Qn - An - Bn == -1')
need(all((0 < R < P + Q for R in (A, B))) and all((0 < R < Pn + Qn for R in (An, Bn))), 'paired transport: all((0 < R < P + Q for R in (A, B))) and all((0 < R < Pn + Qn for R in (An, Bn)))')
need(2 ** al * (Pn + Qn - (An + Bn)) == 3 * (P + Q - (A + B)) + 1 + 2 ** H - 2 ** valuation2(A) - 2 ** valuation2(B), 'paired transport: 2 ** al * (Pn + Qn - (An + Bn)) == 3 * (P + Q - (A + B)) + 1 + 2 ** H - 2 ** valuation2(A) - 2 ** valuation2(B)')
results['unit_compression_failure'] = dict(alpha=al, H=[H, Hn], source=[[P, Pn], [Q, Qn]], independent=[[A, An], [B, Bn]], sum_source=[P + Q, Pn + Qn], sum_independent=[A + B, An + Bn], delta=[1, -1])
controls = []
for m, f, start in ((3, -1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 1), (5, 1, 13), (5, 1, 17)):
    x = start
    xs = []
    es = []
    while x not in xs:
        xs.append(x)
        v = m * x + f
        need(v > 0, 'paired transport: v > 0')
        e = valuation2(v)
        need(e > 0, 'paired transport: e > 0')
        es.append(e)
        x = v // 2 ** e
    need(x == start and (len(es) % 2 or sum(es) % 2), 'paired transport: x == start and (len(es) % 2 or sum(es) % 2)')
    t, a = (len(es), sum(es))
    D = 2 ** a - m ** t
    M = 2 ** a + m ** t
    need(D * M == 2 ** (2 * a) - m ** (2 * t), 'paired transport: D * M == 2 ** (2 * a) - m ** (2 * t)')
    controls.append(dict(m=m, f=f, start=start, primitive_period=t, total=a, even_even=False, doubled_half_D=D, doubled_half_M=M, doubled_U=0))
results['comparison_cycles'] = controls
(OUT / 'paired.json').write_text(json.dumps(results, indent=2) + '\n')
print(json.dumps({kind: {name: {k: v for k, v in row.items() if k not in {'word', 'witness', 'independent_pair', 'signed_witness'}} for name, row in results[kind].items()} for kind in ('native', 'retained')}, indent=2))
print('All exact paired-source repair checks passed.')
