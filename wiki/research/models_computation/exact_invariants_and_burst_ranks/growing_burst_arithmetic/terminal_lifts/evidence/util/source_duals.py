"""Replay intrinsic source-dual certificates without numerical optimization."""
from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from flint import fmpz_mat

from . import residue_wraps, source_repairs
from .common import exact_part
from .source_math import matrix_kernel, need, path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def minimum_certificates():
    records = json.loads((ASSETS / 'source_dual_minima.json').read_text())
    need(
        [r['N'] for r in records] == list(range(24, 73, 8)), 'all seven declared scales'
    )
    for rec in records:
        N, p, q, y0 = rec['N'], rec['p'], rec['q'], int(rec['y0'])
        need((p, q, y0) == (3, 2, 2), 'one unchanged ceiling source at its own weight')
        b, L = N + 1, 3 * N // 4
        y, e = path(p, q, p - q, y0, b + L + 1)
        need(len(e) == b + L + 1, 'actual positive binary path')
        T = [[e[b + t - i] for i in range(b)] for t in range(L)]
        K = [list(map(int, a)) for a in rec['basis']]
        need(all(len(a) == b for a in K), 'complete source-dual basis coordinates')
        need(fmpz_mat(K).rank() == b - fmpz_mat(T).rank(), 'full rational kernel span')
        need(all(dot(a, t) == 0 for a in K for t in T), 'every kernel equation')
        w = [F(q, p) ** i for i in range(b)]
        source = [F(y[b - i], q**L) for i in range(b)]
        f = [dot(a, source) for a in K]
        need(
            f == list(map(F, rec['source_values'])), 'actual divided source functional'
        )
        nz = [v for v in f if v]
        need(
            len(nz) == 1 and abs(nz[0]) == 1,
            'primitive source ray and corank-one zero space',
        )
        V = [a for a, v in zip(K, f) if not v]
        h0 = max(dot(list(map(abs, a)), w) for a in V)
        need(h0 == F(rec['zero_source_basis_height']), 'exact cheap zero-source rows')
        a = list(map(F, rec['fiber_vector']))
        eta = list(map(F, rec['supporting_form']))
        need(len(a) == len(eta) == b, 'complete primal and supporting coordinates')
        H = F(rec['exact_minimum_source_fiber_norm'])
        need(
            all(dot(a, t) == 0 for t in T) and dot(a, source) == 1,
            'primal fiber feasibility',
        )
        need(
            dot(list(map(abs, a)), w) == H
            and all(abs(x) <= wi for x, wi in zip(eta, w)),
            'attained norm and supporting form inequalities',
        )
        need(
            all(dot(v, eta) == H * dot(v, source) for v in K),
            'supporting form on entire kernel',
        )
        need(
            h0 < H and F(rec['exact_lambda1']) == 1 / H,
            'source primitive ray is shortest',
        )
    need(
        F(records[0]['exact_lambda1']) == F(20617356163113, 89957879273290),
        'exact scale-24 value',
    )


def finite_dual_controls():
    records = json.loads((ASSETS / 'source_dual_tests.json').read_text())['dual']
    ge_scales = []
    for rec in records:
        N, p, q, c, y0 = rec['N'], rec['p'], rec['q'], rec['c'], int(rec['y0'])
        b, L = N + 1, 3 * N // 4
        y, e = path(p, q, c, y0, b + L + 4)
        T = [[e[b + t - i] for i in range(b)] for t in range(L)]
        K = [list(map(int, a)) for a in rec['basis']]
        need(all(len(a) == b for a in K), 'complete finite-control coordinates')
        need(
            fmpz_mat(K).rank() == b - fmpz_mat(T).rank(),
            'finite dual full rational kernel',
        )
        need(all(dot(a, t) == 0 for a in K for t in T), 'finite dual all equations')
        f = [F(dot(a, [y[b - i] for i in range(b)]), q**L) for a in K]
        need(all(v.denominator == 1 for v in f), 'integral actual source functional')
        heights = [dot(list(map(abs, a)), [F(q, p) ** i for i in range(b)]) for a in K]
        lower = max(abs(v) / h for v, h in zip(f, heights))
        independent = matrix_kernel(fmpz_mat(T))
        d = gcd(
            *(int(F(dot(a, [y[b - i] for i in range(b)]), q**L)) for a in independent)
        )
        need(
            d == int(rec['image_gcd']) and lower == F(rec['source_norm_lower']),
            'full primitive source image and norm lower bound',
        )
        if p == 243:
            ge_scales.append(N)
            need(rec['shorter_than_primitive_source'], 'a genuine shorter dual witness')
            for v in rec['shorter_than_primitive_source']:
                i = v['coordinate']
                coords = [a[i] for a in K]
                need(
                    any(coords) and F(p, q) ** i < lower / d,
                    'coordinate dual strictly shorter than primitive source',
                )
                need(
                    fmpz_mat([coords, [int(x) for x in f]]).rank() == 2,
                    'independent dual directions',
                )
        if (p, N) == (3, 16):
            need(
                sum(bool(x) for x in f) == 2,
                'scale sixteen does not have one nonzero reduced row',
            )
    need(ge_scales == [4, 8, 10], 'all three finite GE countertests')


def literal_source_repairs():
    expected = json.loads((ASSETS / 'source_repairs.json').read_text())
    fresh = dict(
        coherence=source_repairs.coherence(),
        drift=source_repairs.drift(),
        residues=source_repairs.residues_table(),
        other_charts=source_repairs.other_chart_first_tests(),
    )
    need(
        exact_part(fresh) == expected,
        'coherence, drift, residues and every original block guard',
    )
    need(
        fresh['coherence']['bad_recurrence_indices'] == [4, 5],
        'exact inverse-coherence failure',
    )
    residue_wraps.automata()
    residue_wraps.ge_zero_quotient()
    identity = residue_wraps.identity
    records = [
        identity(243, 128, 42320696565383753730142410189463477631, 8, range(1, 7), 'GE')
    ]
    for rec in fresh['other_charts']:
        records.append(
            identity(
                rec['p'],
                rec['q'],
                int(rec['y0']),
                8,
                range(1, 7),
                'other required chart',
            )
        )
    need(
        all(not r['all_shifted_high'] for r in records),
        'finite native cylinder tests precede the high-precision transient',
    )
    control = identity(3, 2, 2, 24, range(1, 19), 'fixed ceiling source two')
    need(
        control['rank_added_by_all_high_wraps'] == 1,
        'all high wraps give exactly one source ray',
    )
    need(
        [(r['h'], r['t']) for r in control['all_shifted_high']]
        == [(16, 0), (17, 0), (17, 1), (18, 0)],
        'complete set of charged high-depth shifted windows',
    )
