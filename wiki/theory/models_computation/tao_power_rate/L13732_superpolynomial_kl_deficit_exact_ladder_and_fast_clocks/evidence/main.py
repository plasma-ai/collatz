#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv, exact integer/Fraction, and C replay verification for L13732.

Default mode (fast, zero-assert, zero-float for all integer/Fraction gates):
  1. Clause (a1): 1/(4 ln K_*), linear-transport packing gates, Doeblin 32*(5/8)^16 < 1/2.
  2. Clause (a2): e^(-I(sigma)), exact Fraction stationary overlap k=1..4, exact integer
     U-cycle T_1..T_8, and exact collective exclusion inequality (< 1/720).
  3. Clause (b): live zero-float k=4, 5 KL two-sided brackets (0.6890 < gamma_4 < 0.6892,
     0.7335 < gamma_5 < 0.7337), 256-bit directed Level-19 coefficients, exact integer
     power checks for all 18 Level-21/22 coefficients, and delta_22/delta_21 < 7535/7967 < e^(-I(sigma)).
  4. Clause (c): exact low-clock height gates, high-clock slope/fair-intercept bounds,
     exact band 71/26 rational gates, all 12 averaged ceilings (3x+1 and 5x+1), both
     typical-target rational tests, exact 4-map physical boxed scan (b=7, X=7*2^12),
     and ternary/quinary constants.

Optional full C replay flags (archived zero-float C kernels):
  --replay-kl      Compile & run KL19/KL21/KL22 unrounded __int128 C kernel.
  --replay-clocks  Compile & run 141-row unbanded pressure C kernel + convex-secant-ray
                   coverage + direct band 71/26 DP C kernel.
  --replay-all     Run both full C replay suites.
"""

from __future__ import annotations

import hashlib
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv
iv.dps = 60

LN2 = iv.log(2)
SIGMA = iv.log(3) / LN2


# =============================================================================
# Archived C Kernel 1: Level-19 Full + Level-21/22 Reduced Frame-Rotated KL
# =============================================================================
KL_C_SOURCE = r"""
#include <inttypes.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static inline uint64_t min3_u64(uint64_t a, uint64_t b, uint64_t c) {
    if (b < a) a = b;
    if (c < a) a = c;
    return a;
}

static inline uint32_t min3_u32(uint32_t a, uint32_t b, uint32_t c) {
    if (b < a) a = b;
    if (c < a) a = c;
    return a;
}

typedef struct {
    size_t n, h, j0, j1;
    const uint64_t *v;
    uint64_t *nv;
    uint64_t A, B, C;
    int inspect;
    uint64_t min_v;
    int64_t min_d, max_d;
    int all_pos_exact, all_neg_exact;
} KL19Task;

static void *kl19_worker(void *arg) {
    KL19Task *tk = (KL19Task *)arg;
    size_t n = tk->n, h = tk->h;
    const uint64_t *v = tk->v;
    uint64_t *nv = tk->nv;
    uint64_t A = tk->A, B = tk->B, C = tk->C;
    int insp = tk->inspect;

    uint64_t lmin_v = UINT64_MAX;
    int64_t lmin_d = INT64_MAX, lmax_d = INT64_MIN;
    int all_pos = 1, all_neg = 1;

    size_t idx0 = (12 * tk->j0 + 2) % n;
    size_t m0 = (4 * tk->j0) % h;
    size_t m2 = (2 * tk->j0 + 1) % h;

    for (size_t j = tk->j0; j < tk->j1; j++) {
        size_t i0 = 3 * j;
        size_t p0 = idx0;
        size_t p1 = p0 + 4; if (p1 >= n) p1 -= n;
        size_t p2 = p1 + 4; if (p2 >= n) p2 -= n;
        idx0 = p2 + 4; if (idx0 >= n) idx0 -= n;

        uint64_t mb0 = min3_u64(v[m0], v[m0 + h], v[m0 + 2 * h]);
        m0 += 4; if (m0 >= h) m0 -= h;
        uint64_t mb2 = min3_u64(v[m2], v[m2 + h], v[m2 + 2 * h]);
        m2 += 2; if (m2 >= h) m2 -= h;

        __uint128_t W0 = (__uint128_t)A * v[p0] + (__uint128_t)B * mb0;
        __uint128_t W1 = (__uint128_t)A * v[p1];
        __uint128_t W2 = (__uint128_t)A * v[p2] + (__uint128_t)C * mb2;

        if (!insp) {
            nv[i0]     = (uint64_t)(W0 >> 62);
            nv[i0 + 1] = (uint64_t)(W1 >> 62);
            nv[i0 + 2] = (uint64_t)(W2 >> 62);
        } else {
            __uint128_t Ws[3] = {W0, W1, W2};
            for (int r = 0; r < 3; r++) {
                uint64_t vi = v[i0 + r];
                if (vi < lmin_v) lmin_v = vi;
                uint64_t q = (uint64_t)(Ws[r] >> 62);
                int64_t diff = (int64_t)q - (int64_t)vi;
                if (diff < lmin_d) lmin_d = diff;
                if (diff > lmax_d) lmax_d = diff;
                __uint128_t dv = ((__uint128_t)vi) << 62;
                if (Ws[r] <= dv) all_pos = 0;
                if (Ws[r] >= dv) all_neg = 0;
            }
        }
    }
    tk->min_v = lmin_v;
    tk->min_d = lmin_d;
    tk->max_d = lmax_d;
    tk->all_pos_exact = all_pos;
    tk->all_neg_exact = all_neg;
    return NULL;
}

static void kl19_sweep_or_inspect(uint64_t **vp, uint64_t **nvp, size_t n,
                                  uint64_t A, uint64_t B, uint64_t C,
                                  int inspect, int nt,
                                  uint64_t *out_minv, int64_t *out_mind, int64_t *out_maxd,
                                  int *out_pos, int *out_neg) {
    size_t h = n / 3;
    pthread_t *ths = (pthread_t *)malloc(nt * sizeof(pthread_t));
    KL19Task *ts = (KL19Task *)malloc(nt * sizeof(KL19Task));
    for (int ti = 0; ti < nt; ti++) {
        ts[ti] = (KL19Task){n, h, (size_t)ti * h / nt, (size_t)(ti + 1) * h / nt,
                            *vp, *nvp, A, B, C, inspect, 0, 0, 0, 1, 1};
        pthread_create(&ths[ti], NULL, kl19_worker, &ts[ti]);
    }
    uint64_t gmin_v = UINT64_MAX;
    int64_t gmin_d = INT64_MAX, gmax_d = INT64_MIN;
    int gpos = 1, gneg = 1;
    for (int ti = 0; ti < nt; ti++) {
        pthread_join(ths[ti], NULL);
        if (inspect) {
            if (ts[ti].min_v < gmin_v) gmin_v = ts[ti].min_v;
            if (ts[ti].min_d < gmin_d) gmin_d = ts[ti].min_d;
            if (ts[ti].max_d > gmax_d) gmax_d = ts[ti].max_d;
            if (!ts[ti].all_pos_exact) gpos = 0;
            if (!ts[ti].all_neg_exact) gneg = 0;
        }
    }
    free(ths); free(ts);
    if (!inspect) {
        uint64_t *tmp = *vp; *vp = *nvp; *nvp = tmp;
    } else {
        *out_minv = gmin_v; *out_mind = gmin_d; *out_maxd = gmax_d;
        *out_pos = gpos; *out_neg = gneg;
    }
}

static void run_kl19(int nt) {
    const uint64_t Al = 1307144858309698425ULL, Bl = 3550060403354719279ULL, Cl = 6668125248262607603ULL;
    const uint64_t Au = 1307144856497610945ULL, Bu = 3550060402333430650ULL, Cu = 6668125250966299866ULL;
    const int sw_lo[5] = {28, 20, 20, 22, 182};
    size_t n = 4782969ULL;
    uint64_t *v = (uint64_t *)malloc(n * sizeof(uint64_t));
    uint64_t *nv = (uint64_t *)malloc(n * sizeof(uint64_t));
    if (!v || !nv) exit(2);
    for (size_t i = 0; i < n; i++) v[i] = 1ULL << 45;

    for (int lv = 0; lv < 5; lv++) {
        if (lv > 0) {
            size_t nn = n * 3;
            uint64_t *v2 = (uint64_t *)malloc(nn * sizeof(uint64_t));
            if (!v2) exit(2);
            memcpy(v2, v, n * sizeof(uint64_t));
            memcpy(v2 + n, v, n * sizeof(uint64_t));
            memcpy(v2 + 2 * n, v, n * sizeof(uint64_t));
            free(v); free(nv);
            v = v2; n = nn;
            nv = (uint64_t *)malloc(n * sizeof(uint64_t));
            if (!nv) exit(2);
        }
        for (int s = 0; s < sw_lo[lv]; s++) {
            kl19_sweep_or_inspect(&v, &nv, n, Al, Bl, Cl, 0, nt, NULL, NULL, NULL, NULL, NULL);
        }
    }
    uint64_t minv; int64_t mind, maxd; int gpos, gneg;
    kl19_sweep_or_inspect(&v, &nv, n, Al, Bl, Cl, 1, nt, &minv, &mind, &maxd, &gpos, &gneg);
    printf("KL19_LO %" PRIu64 " %" PRId64 " %" PRId64 " %d\n", minv, mind, maxd, gpos);
    fflush(stdout);

    for (int s = 0; s < 80; s++) {
        kl19_sweep_or_inspect(&v, &nv, n, Au, Bu, Cu, 0, nt, NULL, NULL, NULL, NULL, NULL);
    }
    kl19_sweep_or_inspect(&v, &nv, n, Au, Bu, Cu, 1, nt, &minv, &mind, &maxd, &gpos, &gneg);
    printf("KL19_HI %" PRIu64 " %" PRId64 " %" PRId64 " %d\n", minv, mind, maxd, gneg);
    fflush(stdout);
    free(v); free(nv);
}

static inline uint32_t q_encode(uint64_t x) {
    if (x < (1ULL << 30)) return (uint32_t)x;
    if (x < (1ULL << 34)) return (1u << 30) | (uint32_t)(x >> 4);
    if (x < (1ULL << 38)) return (2u << 30) | (uint32_t)(x >> 8);
    if (x < (1ULL << 42)) return (3u << 30) | (uint32_t)(x >> 12);
    return 0xFFFFFFFFu;
}

static inline uint64_t q_decode(uint32_t w) {
    uint32_t e = w >> 30;
    return ((uint64_t)(w & 0x3FFFFFFFu)) << (4 * e);
}

static inline uint64_t q_term(uint64_t C, uint32_t w) {
    uint32_t e = w >> 30;
    uint64_t m = (uint64_t)(w & 0x3FFFFFFFu);
    uint32_t sh = 30u - 4u * e;
    return (C * m + (1ULL << (sh - 1u))) >> sh;
}

static uint64_t modinv_odd(uint64_t a, uint64_t m) {
    int64_t t = 0, nt = 1;
    int64_t r = (int64_t)m, nr = (int64_t)(a % m);
    while (nr != 0) {
        int64_t q = r / nr;
        int64_t tmp = t - q * nt; t = nt; nt = tmp;
        tmp = r - q * nr; r = nr; nr = tmp;
    }
    if (r != 1) { fprintf(stderr, "modinv failed\n"); exit(5); }
    if (t < 0) t += (int64_t)m;
    return (uint64_t)t;
}

typedef struct {
    uint64_t h, H, u0, u1;
    uint32_t *buf[2];
    uint32_t *mn[2];
    int flip, quant, inspect;
    uint64_t d[2], g[2], dp[2], gp[2];
    uint64_t C[6];
    uint64_t min_v, max_v;
    __int128 min_w, max_w;
} RedTask;

static void *red_min_worker(void *arg) {
    RedTask *tk = (RedTask *)arg;
    uint64_t H = tk->H;
    const uint32_t *b0 = tk->buf[0], *b1 = tk->buf[1];
    uint32_t *m0 = tk->mn[0], *m1 = tk->mn[1];
    for (uint64_t p = tk->u0; p < tk->u1; p++) {
        m0[p] = min3_u32(b0[p], b0[p + H], b0[p + 2 * H]);
        m1[p] = min3_u32(b1[p], b1[p + H], b1[p + 2 * H]);
    }
    return NULL;
}

static void *red_step_worker(void *arg) {
    RedTask *tk = (RedTask *)arg;
    uint64_t h = tk->h, H = tk->H, u0 = tk->u0, u1 = tk->u1;
    int flip = tk->flip, quant = tk->quant, insp = tk->inspect;
    uint64_t Ca = tk->C[0], Cb = tk->C[1], Cc = tk->C[2], Ca2 = tk->C[3], Cab = tk->C[4], Cac = tk->C[5];

    const int sec_type[2][3] = { {0, 0, 1}, {0, 0, 1} };
    const uint64_t sec_alpha[2][3] = { {4, 16, 4}, {8, 2, 2} };
    const uint64_t sec_beta[2][3]  = { {0, 6, 2}, {2, 1, 1} };
    const uint64_t sec_c[2][3]     = { {Cb, Cab, Cb}, {Cac, Cc, Cc} };
    const uint64_t mand_c[2]       = { Ca, Ca2 };

    uint64_t lmin_v = UINT64_MAX, lmax_v = 0;
    __int128 lmin_w = ((__int128)1 << 125), lmax_w = -((__int128)1 << 125);

    for (int r = 0; r < 2; r++) {
        uint64_t dpr = tk->dp[r], gpr = tk->gp[r];
        uint64_t inv_dp = modinv_odd(dpr % H, H);
        uint32_t *out = tk->buf[r ^ flip ^ 1];
        const uint32_t *self_arr = tk->buf[r ^ flip];
        uint64_t cm = mand_c[r];
        uint64_t dr = tk->d[r], gr = tk->g[r];
        uint64_t step_self = (uint64_t)((((__uint128_t)3 * dr) % h * inv_dp) % h);

        for (int s = 0; s < 3; s++) {
            uint64_t dprs_g = dpr * (uint64_t)s + gpr;
            uint64_t q_rs = (dprs_g / 3) % H;
            uint64_t rem_rs = dprs_g % 3;
            uint64_t t_start = (uint64_t)(((__uint128_t)inv_dp * ((u0 + H - q_rs) % H)) % H);

            int st = sec_type[r][s];
            const uint32_t *mn_sec = tk->mn[st ^ flip];
            uint64_t cs = sec_c[r][s];
            uint64_t alpha = sec_alpha[r][s], beta = sec_beta[r][s];
            uint64_t dst = tk->d[st] % H, gst = tk->g[st] % H;
            uint64_t p_sec = (uint64_t)(((__uint128_t)dst * ((alpha * t_start + beta) % H) + gst) % H);
            uint64_t step_sec = (uint64_t)((((__uint128_t)dst * alpha) % H * inv_dp) % H);

            uint64_t dest = 3 * u0 + rem_rs;

            if (!insp) {
                if (!quant) {
                    for (uint64_t u = u0; u < u1; u++) {
                        uint64_t W = cm * (uint64_t)out[dest] + cs * (uint64_t)mn_sec[p_sec];
                        uint64_t q = (W + (1ULL << 29)) >> 30;
                        out[dest] = (q > UINT32_MAX) ? UINT32_MAX : (uint32_t)q;
                        dest += 3;
                        p_sec += step_sec; if (p_sec >= H) p_sec -= H;
                    }
                } else {
                    for (uint64_t u = u0; u < u1; u++) {
                        uint64_t tot = q_term(cm, out[dest]) + q_term(cs, mn_sec[p_sec]);
                        out[dest] = q_encode(tot);
                        dest += 3;
                        p_sec += step_sec; if (p_sec >= H) p_sec -= H;
                    }
                }
            } else {
                uint64_t p_self = (uint64_t)(((__uint128_t)dr * (3 * t_start + (uint64_t)s) + gr) % h);
                for (uint64_t u = u0; u < u1; u++) {
                    uint64_t vm = quant ? q_decode(out[dest]) : (uint64_t)out[dest];
                    uint64_t vs = quant ? q_decode(mn_sec[p_sec]) : (uint64_t)mn_sec[p_sec];
                    uint64_t v0 = quant ? q_decode(self_arr[p_self]) : (uint64_t)self_arr[p_self];
                    if (v0 < lmin_v) lmin_v = v0;
                    if (v0 > lmax_v) lmax_v = v0;
                    __int128 W = (__int128)cm * vm + (__int128)cs * vs;
                    __int128 diff = W - (((__int128)v0) << 30);
                    if (diff < lmin_w) lmin_w = diff;
                    if (diff > lmax_w) lmax_w = diff;
                    dest += 3;
                    p_sec += step_sec; if (p_sec >= H) p_sec -= H;
                    p_self += step_self; if (p_self >= h) p_self -= h;
                }
            }
        }
    }
    tk->min_v = lmin_v; tk->max_v = lmax_v;
    tk->min_w = lmin_w; tk->max_w = lmax_w;
    return NULL;
}

static void compute_frame(int total_sweeps, uint64_t h, uint64_t d[2], uint64_t g[2]) {
    d[0] = 1; d[1] = 1; g[0] = 0; g[1] = 0;
    for (int s = 0; s < total_sweeps; s++) {
        uint64_t nd0 = (4 * d[1]) % h;
        uint64_t nd1 = (16 * d[0]) % h;
        uint64_t ng0 = g[1] % h;
        uint64_t ng1 = (uint64_t)(((__uint128_t)14 * d[0] + g[0]) % h);
        d[0] = nd0; d[1] = nd1; g[0] = ng0; g[1] = ng1;
    }
}

static void print_i128(__int128 x) {
    if (x < 0) { putchar('-'); x = -x; }
    char buf[64];
    int pos = 0;
    if (x == 0) { putchar('0'); return; }
    while (x > 0) { buf[pos++] = '0' + (int)(x % 10); x /= 10; }
    while (pos > 0) putchar(buf[--pos]);
}

static void run_kl_red(const char *tag, int k_final, uint32_t seed,
                       const int *plain_sw, int n_quant, const uint64_t C[6], int nt) {
    int n_levels = k_final - 14;
    uint64_t h = 1594323ULL;
    uint64_t H = h / 3;
    uint32_t *buf[2], *mn[2];
    buf[0] = (uint32_t *)malloc(h * sizeof(uint32_t));
    buf[1] = (uint32_t *)malloc(h * sizeof(uint32_t));
    mn[0] = (uint32_t *)malloc(H * sizeof(uint32_t));
    mn[1] = (uint32_t *)malloc(H * sizeof(uint32_t));
    if (!buf[0] || !buf[1] || !mn[0] || !mn[1]) exit(2);
    for (uint64_t i = 0; i < h; i++) { buf[0][i] = seed; buf[1][i] = seed; }

    int total_sw = 0;
    uint64_t d[2], g[2], dp[2], gp[2];
    compute_frame(0, h, d, g);
    pthread_t *ths = (pthread_t *)malloc(nt * sizeof(pthread_t));
    RedTask *ts = (RedTask *)malloc(nt * sizeof(RedTask));

    for (int lv = 0; lv < n_levels; lv++) {
        if (lv > 0) {
            uint64_t nh = h * 3;
            uint64_t nH = nh / 3;
            free(mn[0]); free(mn[1]);
            for (int r = 0; r < 2; r++) {
                uint32_t *nb = (uint32_t *)malloc(nh * sizeof(uint32_t));
                if (!nb) exit(2);
                memcpy(nb, buf[r], h * sizeof(uint32_t));
                memcpy(nb + h, buf[r], h * sizeof(uint32_t));
                memcpy(nb + 2 * h, buf[r], h * sizeof(uint32_t));
                free(buf[r]);
                buf[r] = nb;
            }
            h = nh; H = nH;
            mn[0] = (uint32_t *)malloc(H * sizeof(uint32_t));
            mn[1] = (uint32_t *)malloc(H * sizeof(uint32_t));
            if (!mn[0] || !mn[1]) exit(2);
            compute_frame(total_sw, h, d, g);
        }
        int nsw = plain_sw[lv];
        for (int sw = 0; sw < nsw; sw++) {
            dp[0] = (4 * d[1]) % h; dp[1] = (16 * d[0]) % h;
            gp[0] = g[1] % h; gp[1] = (uint64_t)(((__uint128_t)14 * d[0] + g[0]) % h);
            int flip = total_sw & 1;
            for (int ti = 0; ti < nt; ti++) {
                ts[ti] = (RedTask){h, H, (uint64_t)ti * H / nt, (uint64_t)(ti + 1) * H / nt,
                                   {buf[0], buf[1]}, {mn[0], mn[1]}, flip, 0, 0,
                                   {d[0], d[1]}, {g[0], g[1]}, {dp[0], dp[1]}, {gp[0], gp[1]},
                                   {C[0], C[1], C[2], C[3], C[4], C[5]}, 0, 0, 0, 0};
                pthread_create(&ths[ti], NULL, red_min_worker, &ts[ti]);
            }
            for (int ti = 0; ti < nt; ti++) pthread_join(ths[ti], NULL);
            for (int ti = 0; ti < nt; ti++) pthread_create(&ths[ti], NULL, red_step_worker, &ts[ti]);
            for (int ti = 0; ti < nt; ti++) pthread_join(ths[ti], NULL);
            d[0] = dp[0]; d[1] = dp[1]; g[0] = gp[0]; g[1] = gp[1];
            total_sw++;
        }
    }

    int quant = (n_quant > 0);
    if (quant) {
        for (int r = 0; r < 2; r++) {
            uint32_t *b = buf[r];
            for (uint64_t i = 0; i < h; i++) b[i] = q_encode((uint64_t)b[i] * 512ULL);
        }
        for (int sw = 0; sw < n_quant; sw++) {
            dp[0] = (4 * d[1]) % h; dp[1] = (16 * d[0]) % h;
            gp[0] = g[1] % h; gp[1] = (uint64_t)(((__uint128_t)14 * d[0] + g[0]) % h);
            int flip = total_sw & 1;
            for (int ti = 0; ti < nt; ti++) {
                ts[ti] = (RedTask){h, H, (uint64_t)ti * H / nt, (uint64_t)(ti + 1) * H / nt,
                                   {buf[0], buf[1]}, {mn[0], mn[1]}, flip, 1, 0,
                                   {d[0], d[1]}, {g[0], g[1]}, {dp[0], dp[1]}, {gp[0], gp[1]},
                                   {C[0], C[1], C[2], C[3], C[4], C[5]}, 0, 0, 0, 0};
                pthread_create(&ths[ti], NULL, red_min_worker, &ts[ti]);
            }
            for (int ti = 0; ti < nt; ti++) pthread_join(ths[ti], NULL);
            for (int ti = 0; ti < nt; ti++) pthread_create(&ths[ti], NULL, red_step_worker, &ts[ti]);
            for (int ti = 0; ti < nt; ti++) pthread_join(ths[ti], NULL);
            d[0] = dp[0]; d[1] = dp[1]; g[0] = gp[0]; g[1] = gp[1];
            total_sw++;
        }
    }

    dp[0] = (4 * d[1]) % h; dp[1] = (16 * d[0]) % h;
    gp[0] = g[1] % h; gp[1] = (uint64_t)(((__uint128_t)14 * d[0] + g[0]) % h);
    int flip = total_sw & 1;
    for (int ti = 0; ti < nt; ti++) {
        ts[ti] = (RedTask){h, H, (uint64_t)ti * H / nt, (uint64_t)(ti + 1) * H / nt,
                           {buf[0], buf[1]}, {mn[0], mn[1]}, flip, quant, 1,
                           {d[0], d[1]}, {g[0], g[1]}, {dp[0], dp[1]}, {gp[0], gp[1]},
                           {C[0], C[1], C[2], C[3], C[4], C[5]}, 0, 0, 0, 0};
        pthread_create(&ths[ti], NULL, red_min_worker, &ts[ti]);
    }
    for (int ti = 0; ti < nt; ti++) pthread_join(ths[ti], NULL);
    for (int ti = 0; ti < nt; ti++) pthread_create(&ths[ti], NULL, red_step_worker, &ts[ti]);
    uint64_t gmin_v = UINT64_MAX, gmax_v = 0;
    __int128 gmin_w = ((__int128)1 << 125), gmax_w = -((__int128)1 << 125);
    for (int ti = 0; ti < nt; ti++) {
        pthread_join(ths[ti], NULL);
        if (ts[ti].min_v < gmin_v) gmin_v = ts[ti].min_v;
        if (ts[ti].max_v > gmax_v) gmax_v = ts[ti].max_v;
        if (ts[ti].min_w < gmin_w) gmin_w = ts[ti].min_w;
        if (ts[ti].max_w > gmax_w) gmax_w = ts[ti].max_w;
    }
    printf("%s %" PRIu64 " %" PRIu64 " ", tag, gmin_v, gmax_v);
    print_i128(gmin_w); putchar(' '); print_i128(gmax_w); putchar('\n');
    fflush(stdout);
    free(buf[0]); free(buf[1]); free(mn[0]); free(mn[1]); free(ths); free(ts);
}

int main(int argc, char **argv) {
    int nt = (argc >= 2) ? atoi(argv[1]) : 12;
    run_kl19(nt);
    const int sw21_lo[7] = {25, 18, 18, 20, 23, 28, 46};
    const uint64_t c21_lo[6] = {299786463, 823979205, 1559409506, 83699751, 230053264, 435383860};
    run_kl_red("KL21_LO", 21, 1u << 23, sw21_lo, 28, c21_lo, nt);

    const int sw21_hi[7] = {25, 18, 18, 20, 23, 28, 86};
    const uint64_t c21_hi[6] = {299782308, 823976836, 1559415830, 83697431, 230049414, 435379591};
    run_kl_red("KL21_HI", 21, 1u << 23, sw21_hi, 20, c21_hi, nt);

    const int sw22_lo[8] = {23, 17, 17, 17, 20, 24, 27, 44};
    const uint64_t c22_lo[6] = {297992338, 822953444, 1562149710, 82700917, 228391794, 433538710};
    run_kl_red("KL22_LO", 22, 1u << 22, sw22_lo, 0, c22_lo, nt);
    return 0;
}
"""

# =============================================================================
# Archived C Kernel 2: Unbanded Gibbs Pressure + Level-17 Continuations
# =============================================================================
PRESSURE_C_SOURCE = r"""
#include <inttypes.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    size_t n, h0, j0, j1;
    const uint32_t *a, *b;
    uint32_t *na, *nb;
    uint64_t W;
    int upper;
    uint32_t lmax;
} PTask;

static inline uint32_t tri_ext(const uint32_t *arr, size_t idx, size_t h0, int upper) {
    uint32_t x = arr[idx], y = arr[idx + h0], z = arr[idx + 2 * h0];
    if (!upper) {
        if (y < x) x = y;
        if (z < x) x = z;
    } else {
        if (y > x) x = y;
        if (z > x) x = z;
    }
    return x;
}

static void *p_worker(void *arg) {
    PTask *t = (PTask *)arg;
    size_t n = t->n, h0 = t->h0;
    const uint32_t *a = t->a, *b = t->b;
    uint32_t *na = t->na, *nb = t->nb;
    uint64_t W = t->W;
    int upper = t->upper;
    uint64_t bias = upper ? 65535ULL : 0ULL;
    uint32_t lmax = 0;

    size_t idx_even = (6 * t->j0) % n;
    size_t idx_odd = (6 * t->j0 + 1) % n;
    size_t t0 = (2 * t->j0) % h0;
    size_t t1 = (2 * t->j0 + 1) % h0;
    for (size_t j = t->j0; j < t->j1; j++) {
        size_t i0 = 3 * j;
        uint32_t a0 = b[idx_even]; idx_even += 2; if (idx_even >= n) idx_even -= n;
        uint32_t a1 = b[idx_even]; idx_even += 2; if (idx_even >= n) idx_even -= n;
        uint32_t a2 = b[idx_even]; idx_even += 2; if (idx_even >= n) idx_even -= n;
        na[i0] = a0; na[i0 + 1] = a1; na[i0 + 2] = a2;
        if (a0 > lmax) lmax = a0;
        if (a1 > lmax) lmax = a1;
        if (a2 > lmax) lmax = a2;

        uint32_t ma = tri_ext(a, t0, h0, upper);
        uint64_t b0 = (uint64_t)a[idx_odd] + ((W * (uint64_t)ma + bias) >> 16);
        idx_odd += 2; if (idx_odd >= n) idx_odd -= n;

        uint64_t b1 = (uint64_t)a[idx_odd];
        idx_odd += 2; if (idx_odd >= n) idx_odd -= n;

        uint32_t mb = tri_ext(b, t1, h0, upper);
        uint64_t b2 = (uint64_t)a[idx_odd] + ((W * (uint64_t)mb + bias) >> 16);
        idx_odd += 2; if (idx_odd >= n) idx_odd -= n;

        t0 += 2; if (t0 >= h0) t0 -= h0;
        t1 += 2; if (t1 >= h0) t1 -= h0;

        if (b0 > 4000000000ULL || b2 > 4000000000ULL) { fprintf(stderr, "pressure overflow\n"); exit(3); }
        nb[i0] = (uint32_t)b0; nb[i0 + 1] = (uint32_t)b1; nb[i0 + 2] = (uint32_t)b2;
        if ((uint32_t)b0 > lmax) lmax = (uint32_t)b0;
        if ((uint32_t)b1 > lmax) lmax = (uint32_t)b1;
        if ((uint32_t)b2 > lmax) lmax = (uint32_t)b2;
    }
    t->lmax = lmax;
    return NULL;
}

static uint32_t one_step(size_t n, uint32_t **ap, uint32_t **bp, uint32_t **nap, uint32_t **nbp,
                         uint64_t W, int upper, int nt, pthread_t *ths, PTask *ts, int *Ep) {
    size_t h0 = n / 3;
    uint32_t gmax = 0;
    if (n < 100000 || nt <= 1) {
        PTask single = {n, h0, 0, h0, *ap, *bp, *nap, *nbp, W, upper, 0};
        p_worker(&single);
        gmax = single.lmax;
    } else {
        for (int ti = 0; ti < nt; ti++) {
            ts[ti] = (PTask){n, h0, (size_t)ti * h0 / nt, (size_t)(ti + 1) * h0 / nt,
                             *ap, *bp, *nap, *nbp, W, upper, 0};
            pthread_create(&ths[ti], NULL, p_worker, &ts[ti]);
        }
        for (int ti = 0; ti < nt; ti++) {
            pthread_join(ths[ti], NULL);
            if (ts[ti].lmax > gmax) gmax = ts[ti].lmax;
        }
    }
    uint32_t *ta = *ap; *ap = *nap; *nap = ta;
    uint32_t *tb = *bp; *bp = *nbp; *nbp = tb;
    uint32_t *a = *ap, *b = *bp;
    while (gmax >= (1u << 29)) {
        uint32_t nmax = 0;
        if (!upper) {
            for (size_t i = 0; i < n; i++) {
                a[i] >>= 1; b[i] >>= 1;
                if (a[i] > nmax) nmax = a[i];
                if (b[i] > nmax) nmax = b[i];
            }
        } else {
            for (size_t i = 0; i < n; i++) {
                a[i] = (a[i] + 1u) >> 1; b[i] = (b[i] + 1u) >> 1;
                if (a[i] > nmax) nmax = a[i];
                if (b[i] > nmax) nmax = b[i];
            }
        }
        gmax = nmax;
        (*Ep)++;
    }
    return gmax;
}

static void run_ordinary(int tag, int L_final, int m, uint64_t W, int upper, int nt) {
    int cur_L = 9;
    size_t n = 6561;
    uint32_t *a = (uint32_t *)malloc(n * sizeof(uint32_t));
    uint32_t *b = (uint32_t *)malloc(n * sizeof(uint32_t));
    uint32_t *na = (uint32_t *)malloc(n * sizeof(uint32_t));
    uint32_t *nb = (uint32_t *)malloc(n * sizeof(uint32_t));
    if (!a || !b || !na || !nb) exit(2);
    for (size_t i = 0; i < n; i++) { a[i] = 1u << 20; b[i] = 1u << 20; }
    int s0 = 35 + 17 * (L_final - 10) + 45;
    int s1 = s0 + 24;
    int E = 0, E0 = 0;
    uint32_t *snap_a = NULL, *snap_b = NULL;
    pthread_t *ths = (pthread_t *)malloc(nt * sizeof(pthread_t));
    PTask *ts = (PTask *)malloc(nt * sizeof(PTask));

    for (int s = 1; s <= s1; s++) {
        if (cur_L < L_final && s == 35 + 17 * (cur_L - 9)) {
            size_t nn = n * 3;
            uint32_t *a2 = (uint32_t *)malloc(nn * sizeof(uint32_t));
            uint32_t *b2 = (uint32_t *)malloc(nn * sizeof(uint32_t));
            if (!a2 || !b2) exit(2);
            memcpy(a2, a, n * sizeof(uint32_t)); memcpy(a2 + n, a, n * sizeof(uint32_t)); memcpy(a2 + 2 * n, a, n * sizeof(uint32_t));
            memcpy(b2, b, n * sizeof(uint32_t)); memcpy(b2 + n, b, n * sizeof(uint32_t)); memcpy(b2 + 2 * n, b, n * sizeof(uint32_t));
            free(a); free(b); free(na); free(nb);
            a = a2; b = b2; n = nn;
            na = (uint32_t *)malloc(n * sizeof(uint32_t));
            nb = (uint32_t *)malloc(n * sizeof(uint32_t));
            if (!na || !nb) exit(2);
            cur_L++;
        }
        one_step(n, &a, &b, &na, &nb, W, upper, nt, ths, ts, &E);
        if (s == s0) {
            E0 = E;
            snap_a = (uint32_t *)malloc(n * sizeof(uint32_t));
            snap_b = (uint32_t *)malloc(n * sizeof(uint32_t));
            if (!snap_a || !snap_b) exit(2);
            memcpy(snap_a, a, n * sizeof(uint32_t));
            memcpy(snap_b, b, n * sizeof(uint32_t));
            for (size_t i = 0; i < n; i++) {
                if (snap_a[i] == 0 || snap_a[i] >= (1u << 29) || snap_b[i] == 0 || snap_b[i] >= (1u << 29)) exit(4);
            }
        }
    }
    uint64_t q = upper ? 0ULL : UINT64_MAX;
    for (size_t i = 0; i < n; i++) {
        if (!upper) {
            uint64_t r1 = ((uint64_t)a[i] << 24) / snap_a[i];
            uint64_t r2 = ((uint64_t)b[i] << 24) / snap_b[i];
            if (r1 < q) q = r1;
            if (r2 < q) q = r2;
        } else {
            uint64_t r1 = (((uint64_t)a[i] << 24) + snap_a[i] - 1ULL) / snap_a[i];
            uint64_t r2 = (((uint64_t)b[i] << 24) + snap_b[i] - 1ULL) / snap_b[i];
            if (r1 > q) q = r1;
            if (r2 > q) q = r2;
        }
    }
    printf("O %d %d %d %d %d %" PRIu64 "\n", tag, L_final, m, upper, E - E0, q);
    fflush(stdout);
    free(a); free(b); free(na); free(nb); free(snap_a); free(snap_b); free(ths); free(ts);
}

static void run_cont(int cid, int count, const int *ms, const uint64_t *Ws, int nt) {
    const size_t n17 = 43046721ULL;
    pthread_t *ths = (pthread_t *)malloc(nt * sizeof(pthread_t));
    PTask *ts = (PTask *)malloc(nt * sizeof(PTask));

    uint32_t *F1a = (uint32_t *)malloc(n17 * sizeof(uint32_t));
    uint32_t *F1b = (uint32_t *)malloc(n17 * sizeof(uint32_t));
    uint32_t *F2a = (uint32_t *)malloc(n17 * sizeof(uint32_t));
    uint32_t *F2b = (uint32_t *)malloc(n17 * sizeof(uint32_t));
    uint32_t *snap_a = (uint32_t *)malloc(n17 * sizeof(uint32_t));
    uint32_t *snap_b = (uint32_t *)malloc(n17 * sizeof(uint32_t));
    uint32_t *a = NULL, *b = NULL, *na = NULL, *nb = NULL;
    if (!F1a || !F1b || !F2a || !F2b || !snap_a || !snap_b) exit(2);

    for (int idx = 0; idx < count; idx++) {
        uint64_t W = Ws[idx];
        int E = 0, E0 = 0;
        if (idx == 0) {
            int cur_L = 9;
            size_t n = 6561;
            a = (uint32_t *)malloc(n * sizeof(uint32_t));
            b = (uint32_t *)malloc(n * sizeof(uint32_t));
            na = (uint32_t *)malloc(n * sizeof(uint32_t));
            nb = (uint32_t *)malloc(n * sizeof(uint32_t));
            if (!a || !b || !na || !nb) exit(2);
            for (size_t i = 0; i < n; i++) { a[i] = 1u << 20; b[i] = 1u << 20; }
            int s0 = 35 + 17 * (17 - 10) + 45;
            for (int s = 1; s <= s0; s++) {
                if (cur_L < 17 && s == 35 + 17 * (cur_L - 9)) {
                    size_t nn = n * 3;
                    uint32_t *a2 = (uint32_t *)malloc(nn * sizeof(uint32_t));
                    uint32_t *b2 = (uint32_t *)malloc(nn * sizeof(uint32_t));
                    if (!a2 || !b2) exit(2);
                    memcpy(a2, a, n * sizeof(uint32_t)); memcpy(a2 + n, a, n * sizeof(uint32_t)); memcpy(a2 + 2 * n, a, n * sizeof(uint32_t));
                    memcpy(b2, b, n * sizeof(uint32_t)); memcpy(b2 + n, b, n * sizeof(uint32_t)); memcpy(b2 + 2 * n, b, n * sizeof(uint32_t));
                    free(a); free(b); free(na); free(nb);
                    a = a2; b = b2; n = nn;
                    na = (uint32_t *)malloc(n * sizeof(uint32_t));
                    nb = (uint32_t *)malloc(n * sizeof(uint32_t));
                    if (!na || !nb) exit(2);
                    cur_L++;
                }
                one_step(n, &a, &b, &na, &nb, W, 0, nt, ths, ts, &E);
            }
        } else if (idx == 1) {
            memcpy(a, F1a, n17 * sizeof(uint32_t));
            memcpy(b, F1b, n17 * sizeof(uint32_t));
            for (int s = 0; s < 16; s++) one_step(n17, &a, &b, &na, &nb, W, 0, nt, ths, ts, &E);
        } else {
            uint64_t mx = 0;
            for (size_t i = 0; i < n17; i++) {
                uint64_t va = ((uint64_t)F1a[i] * F1a[i]) / F2a[i];
                uint64_t vb = ((uint64_t)F1b[i] * F1b[i]) / F2b[i];
                if (va > mx) mx = va;
                if (vb > mx) mx = vb;
            }
            int sh = 0;
            while ((mx >> sh) >= (1ULL << 29)) sh++;
            for (size_t i = 0; i < n17; i++) {
                a[i] = (uint32_t)((((uint64_t)F1a[i] * F1a[i]) / F2a[i]) >> sh);
                b[i] = (uint32_t)((((uint64_t)F1b[i] * F1b[i]) / F2b[i]) >> sh);
            }
            for (int s = 0; s < 4; s++) one_step(n17, &a, &b, &na, &nb, W, 0, nt, ths, ts, &E);
        }

        E0 = E;
        memcpy(snap_a, a, n17 * sizeof(uint32_t));
        memcpy(snap_b, b, n17 * sizeof(uint32_t));
        for (size_t i = 0; i < n17; i++) {
            if (snap_a[i] == 0 || snap_a[i] >= (1u << 29) || snap_b[i] == 0 || snap_b[i] >= (1u << 29)) exit(4);
        }
        for (int s = 0; s < 8; s++) one_step(n17, &a, &b, &na, &nb, W, 0, nt, ths, ts, &E);
        uint64_t q = UINT64_MAX;
        for (size_t i = 0; i < n17; i++) {
            uint64_t r1 = ((uint64_t)a[i] << 24) / snap_a[i];
            uint64_t r2 = ((uint64_t)b[i] << 24) / snap_b[i];
            if (r1 < q) q = r1;
            if (r2 < q) q = r2;
        }
        printf("C %d %d %d %" PRIu64 "\n", cid, ms[idx], E - E0, q);
        fflush(stdout);

        if (idx >= 1) {
            memcpy(F2a, F1a, n17 * sizeof(uint32_t));
            memcpy(F2b, F1b, n17 * sizeof(uint32_t));
        }
        memcpy(F1a, a, n17 * sizeof(uint32_t));
        memcpy(F1b, b, n17 * sizeof(uint32_t));
    }
    free(a); free(b); free(na); free(nb);
    free(F1a); free(F1b); free(F2a); free(F2b); free(snap_a); free(snap_b);
    free(ths); free(ts);
}

int main(int argc, char **argv) {
    int nt = (argc >= 2) ? atoi(argv[1]) : 12;
    char mode[8];
    while (scanf("%7s", mode) == 1) {
        if (mode[0] == 'O') {
            int tag, L, m, up; uint64_t W;
            if (scanf("%d %d %d %" SCNu64 " %d", &tag, &L, &m, &W, &up) != 5) exit(6);
            run_ordinary(tag, L, m, W, up, nt);
        } else if (mode[0] == 'C') {
            int cid, cnt;
            if (scanf("%d %d", &cid, &cnt) != 2) exit(6);
            int *ms = (int *)malloc(cnt * sizeof(int));
            uint64_t *Ws = (uint64_t *)malloc(cnt * sizeof(uint64_t));
            for (int i = 0; i < cnt; i++) {
                if (scanf("%d %" SCNu64, &ms[i], &Ws[i]) != 2) exit(6);
            }
            run_cont(cid, cnt, ms, Ws, nt);
            free(ms); free(Ws);
        }
    }
    return 0;
}
"""

# =============================================================================
# Archived C Kernel 3: Direct Band DP (clock 71/26, |j| <= 13, c = 2/5, w = 17/8)
# =============================================================================
BAND_C_SOURCE = r"""
#include <inttypes.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int rows, a;
    size_t N, h;
    int w_num, w_den;
    const uint32_t *u1, *u2;
    uint32_t *m1, *m2;
    uint32_t *nu1, *nu2;
    int r0, r1;
    uint32_t lmax;
} DPTask;

static void *dp_min_w(void *arg) {
    DPTask *t = (DPTask *)arg;
    size_t N = t->N, h = t->h;
    for (int row = t->r0; row < t->r1; row++) {
        const uint32_t *p1 = t->u1 + (size_t)row * N;
        const uint32_t *p2 = t->u2 + (size_t)row * N;
        uint32_t *o1 = t->m1 + (size_t)row * h;
        uint32_t *o2 = t->m2 + (size_t)row * h;
        for (size_t j = 0; j < h; j++) {
            uint32_t a1 = p1[j], b1 = p1[j + h], c1 = p1[j + 2 * h];
            if (b1 < a1) a1 = b1; if (c1 < a1) a1 = c1; o1[j] = a1;
            uint32_t a2 = p2[j], b2 = p2[j + h], c2 = p2[j + 2 * h];
            if (b2 < a2) a2 = b2; if (c2 < a2) a2 = c2; o2[j] = a2;
        }
    }
    return NULL;
}

static void *dp_step_w(void *arg) {
    DPTask *t = (DPTask *)arg;
    int rows = t->rows, a = t->a;
    size_t N = t->N, h = t->h;
    uint64_t wn = (uint64_t)t->w_num, wd = (uint64_t)t->w_den;
    uint32_t lmax = 0;
    for (int row = t->r0; row < t->r1; row++) {
        int ev = row + a, od = row + a - 1;
        uint32_t *out1 = t->nu1 + (size_t)row * N;
        uint32_t *out2 = t->nu2 + (size_t)row * N;
        const uint32_t *e1 = (ev >= 0 && ev < rows) ? (t->u1 + (size_t)ev * N) : NULL;
        const uint32_t *e2 = (ev >= 0 && ev < rows) ? (t->u2 + (size_t)ev * N) : NULL;
        const uint32_t *om1 = (od >= 0 && od < rows) ? (t->m1 + (size_t)od * h) : NULL;
        const uint32_t *om2 = (od >= 0 && od < rows) ? (t->m2 + (size_t)od * h) : NULL;
        if (!e2) {
            memset(out1, 0, N * sizeof(uint32_t));
        } else {
            size_t idx = 0;
            for (size_t i = 0; i < N; i++) {
                uint32_t v = e2[idx];
                out1[i] = v;
                if (v > lmax) lmax = v;
                idx += 2; if (idx >= N) idx -= N;
            }
        }
        size_t idx1 = 1 % N, t0 = 0, t1 = 1 % h;
        for (size_t q = 0; q < h; q++) {
            size_t i0 = 3 * q;
            uint64_t v0 = (e1 ? e1[idx1] : 0ULL) + (om1 ? (wn * (uint64_t)om1[t0]) / wd : 0ULL);
            idx1 += 2; if (idx1 >= N) idx1 -= N;
            uint64_t v1 = (e1 ? e1[idx1] : 0ULL);
            idx1 += 2; if (idx1 >= N) idx1 -= N;
            uint64_t v2 = (e1 ? e1[idx1] : 0ULL) + (om2 ? (wn * (uint64_t)om2[t1]) / wd : 0ULL);
            idx1 += 2; if (idx1 >= N) idx1 -= N;
            t0 += 2; if (t0 >= h) t0 -= h;
            t1 += 2; if (t1 >= h) t1 -= h;
            if (v0 > 4000000000ULL || v2 > 4000000000ULL) exit(3);
            out2[i0] = (uint32_t)v0; out2[i0 + 1] = (uint32_t)v1; out2[i0 + 2] = (uint32_t)v2;
            if ((uint32_t)v0 > lmax) lmax = (uint32_t)v0;
            if ((uint32_t)v1 > lmax) lmax = (uint32_t)v1;
            if ((uint32_t)v2 > lmax) lmax = (uint32_t)v2;
        }
    }
    t->lmax = lmax;
    return NULL;
}

int main(int argc, char **argv) {
    int nt = (argc >= 2) ? atoi(argv[1]) : 12;
    const int H0 = 13, rows = 27, c_num = 2, c_den = 5, w_num = 17, w_den = 8;
    const int lifts[7] = {101, 126, 151, 176, 201, 226, 251};
    const int s0 = 305, s1 = 345;
    const uint32_t shift_thr = 1u << 30, cutoff = 128u;

    size_t N = 2187;
    size_t h = N / 3;
    uint32_t *u1 = (uint32_t *)malloc((size_t)rows * N * sizeof(uint32_t));
    uint32_t *u2 = (uint32_t *)malloc((size_t)rows * N * sizeof(uint32_t));
    uint32_t *m1 = (uint32_t *)malloc((size_t)rows * h * sizeof(uint32_t));
    uint32_t *m2 = (uint32_t *)malloc((size_t)rows * h * sizeof(uint32_t));
    uint32_t *nu1 = (uint32_t *)malloc((size_t)rows * N * sizeof(uint32_t));
    uint32_t *nu2 = (uint32_t *)malloc((size_t)rows * N * sizeof(uint32_t));
    uint32_t *snap1 = NULL, *snap2 = NULL;
    if (!u1 || !u2 || !m1 || !m2 || !nu1 || !nu2) exit(2);
    for (size_t i = 0; i < (size_t)rows * N; i++) { u1[i] = 1u << 20; u2[i] = 1u << 20; }

    pthread_t *ths = (pthread_t *)malloc(nt * sizeof(pthread_t));
    DPTask *ts = (DPTask *)malloc(nt * sizeof(DPTask));
    int E = 0, E0 = 0, li = 0;
    uint32_t max_pre = 0;

    for (int s = 1; s <= s1; s++) {
        if (li < 7 && s == lifts[li]) {
            size_t NN = N * 3;
            uint32_t *uu1 = (uint32_t *)malloc((size_t)rows * NN * sizeof(uint32_t));
            uint32_t *uu2 = (uint32_t *)malloc((size_t)rows * NN * sizeof(uint32_t));
            if (!uu1 || !uu2) exit(2);
            for (int r = 0; r < rows; r++) {
                memcpy(uu1 + (size_t)r * NN, u1 + (size_t)r * N, N * sizeof(uint32_t));
                memcpy(uu1 + (size_t)r * NN + N, u1 + (size_t)r * N, N * sizeof(uint32_t));
                memcpy(uu1 + (size_t)r * NN + 2 * N, u1 + (size_t)r * N, N * sizeof(uint32_t));
                memcpy(uu2 + (size_t)r * NN, u2 + (size_t)r * N, N * sizeof(uint32_t));
                memcpy(uu2 + (size_t)r * NN + N, u2 + (size_t)r * N, N * sizeof(uint32_t));
                memcpy(uu2 + (size_t)r * NN + 2 * N, u2 + (size_t)r * N, N * sizeof(uint32_t));
            }
            free(u1); free(u2); free(m1); free(m2); free(nu1); free(nu2);
            u1 = uu1; u2 = uu2; N = NN; h = N / 3; li++;
            m1 = (uint32_t *)malloc((size_t)rows * h * sizeof(uint32_t));
            m2 = (uint32_t *)malloc((size_t)rows * h * sizeof(uint32_t));
            nu1 = (uint32_t *)malloc((size_t)rows * N * sizeof(uint32_t));
            nu2 = (uint32_t *)malloc((size_t)rows * N * sizeof(uint32_t));
            if (!m1 || !m2 || !nu1 || !nu2) exit(2);
        }
        int a = (c_num * s) / c_den - (c_num * (s - 1)) / c_den;
        int n_use = (nt < rows) ? nt : rows;
        for (int ti = 0; ti < n_use; ti++) {
            ts[ti] = (DPTask){rows, a, N, h, w_num, w_den, u1, u2, m1, m2, nu1, nu2,
                              ti * rows / n_use, (ti + 1) * rows / n_use, 0};
            pthread_create(&ths[ti], NULL, dp_min_w, &ts[ti]);
        }
        for (int ti = 0; ti < n_use; ti++) pthread_join(ths[ti], NULL);
        uint32_t gmax = 0;
        for (int ti = 0; ti < n_use; ti++) {
            pthread_create(&ths[ti], NULL, dp_step_w, &ts[ti]);
        }
        for (int ti = 0; ti < n_use; ti++) {
            pthread_join(ths[ti], NULL);
            if (ts[ti].lmax > gmax) gmax = ts[ti].lmax;
        }
        if (gmax > max_pre) max_pre = gmax;
        uint32_t *t1 = u1; u1 = nu1; nu1 = t1;
        uint32_t *t2 = u2; u2 = nu2; nu2 = t2;
        size_t tot = (size_t)rows * N;
        while (gmax >= shift_thr) {
            uint32_t nmax = 0;
            for (size_t i = 0; i < tot; i++) {
                u1[i] >>= 1; u2[i] >>= 1;
                if (u1[i] > nmax) nmax = u1[i];
                if (u2[i] > nmax) nmax = u2[i];
            }
            gmax = nmax;
            E++;
        }
        if (s == s0) {
            for (size_t i = 0; i < tot; i++) {
                if (u1[i] < cutoff) u1[i] = 0;
                if (u2[i] < cutoff) u2[i] = 0;
            }
            E0 = E;
            snap1 = (uint32_t *)malloc(tot * sizeof(uint32_t));
            snap2 = (uint32_t *)malloc(tot * sizeof(uint32_t));
            if (!snap1 || !snap2) exit(2);
            memcpy(snap1, u1, tot * sizeof(uint32_t));
            memcpy(snap2, u2, tot * sizeof(uint32_t));
        }
    }

    size_t tot = (size_t)rows * N;
    uint64_t pos_cnt = 0;
    uint32_t center_min = UINT32_MAX, global_max = 0;
    uint64_t q = UINT64_MAX;
    for (size_t i = 0; i < tot; i++) {
        if (snap1[i] > 0) {
            pos_cnt++;
            if (snap1[i] > global_max) global_max = snap1[i];
            uint64_t r = ((uint64_t)u1[i] << 24) / snap1[i];
            if (r < q) q = r;
        }
        if (snap2[i] > 0) {
            pos_cnt++;
            if (snap2[i] > global_max) global_max = snap2[i];
            uint64_t r = ((uint64_t)u2[i] << 24) / snap2[i];
            if (r < q) q = r;
        }
    }
    const uint32_t *c1 = snap1 + (size_t)H0 * N;
    const uint32_t *c2 = snap2 + (size_t)H0 * N;
    for (size_t i = 0; i < N; i++) {
        if (c1[i] < center_min) center_min = c1[i];
        if (c2[i] < center_min) center_min = c2[i];
    }
    printf("BAND %d %d %" PRIu64 " %u %u %" PRIu64 " %u\n",
           E0, E, pos_cnt, center_min, global_max, q, max_pre);
    free(u1); free(u2); free(m1); free(m2); free(nu1); free(nu2);
    free(snap1); free(snap2); free(ths); free(ts);
    return 0;
}
"""

COMMON_56_SPEC: list[tuple[int, list[tuple[int, int]]]] = [
    (
        14,
        [
            (0, 1),
            (16, 0),
            (32, 0),
            (40, 0),
            (56, 0),
            (140, 0),
            (200, 0),
            (224, 0),
            (288, 0),
        ],
    ),
    (15, [(32, 1), (44, 0), (48, 0), (48, 1), (144, 0)]),
    (16, [(64, 1), (68, 0), (76, 0), (80, 0), (90, 0), (128, 0), (165, 0), (198, 0)]),
    (
        17,
        [
            (60, 1),
            (110, 0),
            (112, 0),
            (118, 0),
            (148, 0),
            (152, 0),
            (156, 0),
            (160, 0),
            (164, 0),
            (168, 0),
            (170, 0),
            (172, 0),
            (174, 0),
            (176, 0),
            (178, 0),
            (180, 0),
            (186, 0),
        ],
    ),
    (
        18,
        [
            (114, 0),
            (116, 0),
            (118, 0),
            (120, 0),
            (122, 0),
            (124, 0),
            (126, 0),
            (127, 0),
            (129, 0),
            (131, 0),
            (133, 0),
            (135, 0),
            (137, 0),
            (138, 0),
            (140, 0),
            (144, 0),
            (150, 0),
        ],
    ),
]
L19_18_MS: list[int] = [
    88,
    91,
    94,
    97,
    100,
    103,
    106,
    109,
    111,
    117,
    119,
    122,
    123,
    126,
    129,
    132,
    136,
    142,
]
L17_FINE_6: list[tuple[int, int, int]] = [
    (486, 13, 18761015),
    (494, 13, 19540327),
    (502, 13, 20355301),
    (510, 13, 21207665),
    (518, 14, 11049617),
    (526, 13, 23030026),
]


def h2_iv(x: Any) -> Any:
    """Return binary entropy H_2(x) in interval arithmetic."""
    return -(x * iv.log(x) + (1 - x) * iv.log(1 - x)) / LN2


def pow_iv_256(u: int, v: int, p: int, q: int) -> tuple[int, int]:
    """Certified [lo, hi] for (u/v)^(p/q) scaled by 2^256 via 160 binary roots."""
    s256 = 1 << 256
    cur_lo = (u * s256) // v
    cur_hi = (u * s256 + v - 1) // v
    prod_lo = s256
    prod_hi = s256
    rem = p
    for _ in range(160):
        cur_lo = math.isqrt(s256 * cur_lo)
        cur_hi = math.isqrt(s256 * cur_hi) + 1
        rem *= 2
        if rem >= q:
            rem -= q
            prod_lo = (prod_lo * cur_lo) // s256
            prod_hi = (prod_hi * cur_hi + s256 - 1) // s256
    if rem > 0:
        if u < v:
            prod_lo = (prod_lo * cur_lo) // s256
        else:
            prod_hi = (prod_hi * cur_hi + s256 - 1) // s256
    return prod_lo, prod_hi


def solve_stationary_rho(k: int) -> list[Fraction]:
    """Compute exact stationary density rho_k(x) = 3^k Pr(Y_k = x mod 3^k)."""
    if k == 0:
        return [Fraction(1)]
    prev = solve_stationary_rho(k - 1)
    mod = 3**k
    p_mod = 3 ** (k - 1)
    ord2 = 2 * p_mod
    denom = (1 << ord2) - 1
    out = [Fraction(0)] * mod
    inv2 = pow(2, -1, mod)
    p2_inv = 1
    for g in range(1, ord2 + 1):
        p2_inv = (p2_inv * inv2) % mod
        w = Fraction(1 << (ord2 - g), denom)
        for y_prev, prob in enumerate(prev):
            if prob == 0:
                continue
            x_new = (p2_inv * (1 + 3 * y_prev)) % mod
            out[x_new] += w * prob
    return [val * 3 for val in out]


def apply_a_op(f: list[Fraction]) -> list[Fraction]:
    """Compute A f(x) = (3/4) sum_{j >= 0} 4^{-j} f(U^j x) where U(x) = 4x + 1 mod 3^k."""
    mod = len(f)
    res = [Fraction(0)] * mod
    for x in range(mod):
        orbit = [x]
        cur = (4 * x + 1) % mod
        while cur != x:
            orbit.append(cur)
            cur = (4 * cur + 1) % mod
        per = len(orbit)
        denom = (1 << (2 * per)) - 1
        acc = Fraction(0)
        for j, node in enumerate(orbit):
            acc += Fraction(1 << (2 * (per - 1 - j)), denom) * f[node]
        res[x] = Fraction(3, 4) * acc * 4
    return res


def check_stationary_overlap_and_t8() -> bool:
    """Verify exact k=1..4 Fraction identities + exact integer U-cycle T_1..T_8 + exclusion bound."""
    rhos = [solve_stationary_rho(k) for k in range(5)]
    expected_t4 = (500000, 200000, 250296, 217458)
    got_t4: list[int] = []
    for k in range(1, 5):
        mod = 3**k
        p_mod = 3 ** (k - 1)
        f_k = [rhos[k][x] - rhos[k - 1][x % p_mod] for x in range(mod)]
        af_k = apply_a_op(f_k)
        norm_fk = sum(abs(v) for v in f_k) / mod
        norm_afk = sum(abs(v) for v in af_k) / mod
        # Verify exact drop identity: ||f_k||_1 - ||A f_k||_1 = (2/3) av[min(3|f_k|, |A f_k o U|) 1_{f_k(A f_k o U)<0}]
        drop_num = Fraction(0)
        t_num = Fraction(0)
        for x in range(mod):
            u_x = (4 * x + 1) % mod
            if f_k[x] * af_k[u_x] < 0:
                drop_num += min(3 * abs(f_k[x]), abs(af_k[u_x]))
            if f_k[x] * f_k[u_x] < 0:
                t_num += min(4 * abs(f_k[x]), abs(f_k[u_x]))
        if norm_fk - norm_afk != Fraction(2, 3) * (drop_num / mod):
            return False
        t_k = (t_num / mod) / norm_fk
        if norm_afk > (1 - Fraction(2, 5) * t_k) * norm_fk:
            return False
        if k < 4:
            n_mod = 3 ** (k + 1)
            f_next = [rhos[k + 1][x] - rhos[k][x % mod] for x in range(n_mod)]
            if sum(abs(v) for v in f_next) / n_mod != norm_afk:
                return False
        got_t4.append(int(t_k * 10**6))
    if tuple(got_t4) != expected_t4:
        return False

    # Fast exact integer U-cycle recurrence for T_1..T_8
    f_cur = [-1, 0, 1]
    got_t8: list[int] = []
    for k in range(1, 9):
        n = 3**k
        num = 0
        den = 0
        for x in range(n):
            fx = f_cur[x]
            fux = f_cur[(4 * x + 1) % n]
            den += abs(fx)
            if fx * fux < 0:
                num += min(4 * abs(fx), abs(fux))
        got_t8.append((10**6 * num) // den)
        if k == 8:
            break
        zs = [0] * n
        cur = 0
        for i in range(n):
            zs[i] = cur
            cur = (4 * cur + 1) % n
        d_cyc = (1 << (2 * n)) - 1
        b_val = 0
        for i in range(n):
            b_val = 4 * b_val + f_cur[zs[i]]
        b0 = b_val
        f_next = [0] * (3 * n)
        inv2 = (3 * n + 1) // 2
        for i in range(n):
            z = zs[i]
            y1 = ((1 + 3 * z) * inv2) % (3 * n)
            y2 = (y1 * inv2) % (3 * n)
            f_next[y1] = 2 * b_val
            f_next[y2] = b_val
            b_val = 4 * b_val - d_cyc * f_cur[z]
        if b_val != b0:
            return False
        f_cur = f_next
    if got_t8 != [500000, 200000, 250296, 217458, 188784, 159234, 142186, 129075]:
        return False

    # Exact collective exclusion bound (< 1/720)
    k_ker = 1 << 17
    b_cap = (10**5) * k_ker * k_ker
    u0 = 40 * k_ker * (1 + b_cap)
    d_bar = 512
    lhs_col = (
        18
        * u0
        * 8
        * k_ker
        * (d_bar + 1)
        * (Fraction(3, 8) ** d_bar + Fraction(24, (1 << 1024) * ((1 << 1024) - 24)))
    )
    return lhs_col < Fraction(1, 720)


def check_small_kl_brackets() -> bool:
    """Live zero-float exact-integer two-sided KL brackets at k=4 (27 rows) and k=5 (81 rows)."""
    d40 = 1 << 40
    s256 = 1 << 256
    specs = [
        (4, 6890, 10000, False, 150),
        (4, 6892, 10000, True, 150),
        (5, 7335, 10000, False, 180),
        (5, 7337, 10000, True, 180),
    ]
    for k, p, q, upper, sweeps in specs:
        n = 3 ** (k - 1)
        h = n // 3
        coeffs: list[int] = []
        for u, v_den in ((1, 4), (3, 4), (3, 2)):
            plo, phi = pow_iv_256(u, v_den, p, q)
            if upper:
                c_int = (d40 * phi + s256 - 1) // s256
            else:
                c_int = (d40 * plo) // s256
            coeffs.append(c_int)
        a_c, b_c, c_c = coeffs
        vec = [1 << 30] * n
        for _ in range(sweeps):
            nv = [0] * n
            for j in range(h):
                p0 = (12 * j + 2) % n
                p1 = (12 * j + 6) % n
                p2 = (12 * j + 10) % n
                m0 = (4 * j) % h
                m2 = (2 * j + 1) % h
                mb0 = min(vec[m0], vec[m0 + h], vec[m0 + 2 * h])
                mb2 = min(vec[m2], vec[m2 + h], vec[m2 + 2 * h])
                nv[3 * j] = (a_c * vec[p0] + b_c * mb0) >> 40
                nv[3 * j + 1] = (a_c * vec[p1]) >> 40
                nv[3 * j + 2] = (a_c * vec[p2] + c_c * mb2) >> 40
            vec = nv
        for j in range(h):
            p0 = (12 * j + 2) % n
            p1 = (12 * j + 6) % n
            p2 = (12 * j + 10) % n
            m0 = (4 * j) % h
            m2 = (2 * j + 1) % h
            mb0 = min(vec[m0], vec[m0 + h], vec[m0 + 2 * h])
            mb2 = min(vec[m2], vec[m2 + h], vec[m2 + 2 * h])
            ws = (a_c * vec[p0] + b_c * mb0, a_c * vec[p1], a_c * vec[p2] + c_c * mb2)
            for r in range(3):
                vi = vec[3 * j + r]
                if vi <= 0:
                    return False
                dv = vi << 40
                if upper and ws[r] >= dv:
                    return False
                if (not upper) and ws[r] <= dv:
                    return False
    return True


def check_kl_19_21_22_coeffs_and_ratios() -> bool:
    """Verify exact directed coefficients for KL19/21/22 and delta_22/delta_21 < e^(-I(sigma))."""
    s256 = 1 << 256
    d62 = 1 << 62
    l19_lo = (1307144858309698425, 3550060403354719279, 6668125248262607603)
    l19_hi = (1307144856497610945, 3550060402333430650, 6668125250966299866)
    bases3 = ((1, 4), (3, 4), (3, 2))
    for (u, v), c_val in zip(bases3, l19_lo):
        plo, _ = pow_iv_256(u, v, 909437631, 10**9)
        if c_val * s256 > d62 * plo:
            return False
    for (u, v), c_val in zip(bases3, l19_hi):
        _, phi = pow_iv_256(u, v, 909437632, 10**9)
        if c_val * s256 < d62 * phi:
            return False

    d30 = 1 << 30
    bases6 = ((1, 4), (3, 4), (3, 2), (1, 16), (3, 16), (3, 8))
    specs_21_22 = [
        (
            92032,
            100000,
            -1,
            (299786463, 823979205, 1559409506, 83699751, 230053264, 435383860),
        ),
        (
            92033,
            100000,
            +1,
            (299782308, 823976836, 1559415830, 83697431, 230049414, 435379591),
        ),
        (
            92465,
            100000,
            -1,
            (297992338, 822953444, 1562149710, 82700917, 228391794, 433538710),
        ),
    ]
    for p, q, sgn, coeffs in specs_21_22:
        g = math.gcd(p, q)
        pr, qr = p // g, q // g
        for (u, v), c_val in zip(bases6, coeffs):
            lhs = (c_val**qr) * (v**pr)
            rhs = (d30**qr) * (u**pr)
            if sgn < 0 and lhs > rhs:
                return False
            if sgn > 0 and lhs < rhs:
                return False

    d21_lo = 1 - Fraction(92033, 10**5)
    d22_hi = 1 - Fraction(92465, 10**5)
    return (
        d22_hi / d21_lo == Fraction(7535, 7967)
        and (3**12 > (1 << 19))
        and ((7535**12) * (1 << 19) * (12**12) * (7**7) < (7967**12) * (19**19))
    )


def check_fast_clock_gates_and_4map() -> bool:
    """Verify exact height/band gates, 12 averaged ceilings, typical-target tests, and 4-map scan."""
    # Certified low-clock height gates (3^a > 2^b <=> a * log_2(3) > b in 60-digit interval arithmetic)
    if not (
        bool(108542 * SIGMA > 172032)
        and bool((9 * 350517) * SIGMA > 5000000)
        and bool(37855799 * SIGMA > 60000000)
    ):
        return False

    # High-clock slopes, sigma upper bound, fair central-window intercept
    if not bool(iv.mpf(158497) / 100000 > SIGMA):
        return False
    for tau_f, c_num in (
        (Fraction(3), 4206201),
        (Fraction(7, 2), 4506644),
        (Fraction(4), 4731976),
    ):
        if not bool(
            iv.mpf(c_num) / 10**7
            > (1 - 1 / iv.mpf(tau_f.numerator) * tau_f.denominator) / SIGMA
        ):
            return False
    if not bool(iv.mpf(20751) / 100000 < 1 - SIGMA / 2):
        return False

    # Direct band 71/26 exact rational gates from archived snapshot
    e0, e1, m_c, m_g, q_b = 224, 254, 1609339, 588934153, 19532501
    g_band = (Fraction(1 << (e1 - e0 - 24)) * q_b) * (Fraction(8, 17) ** 16)
    v_band = 64 * (3**14)
    if not (
        g_band == Fraction(351866256900855361961984, 48661191875666868481)
        and 3**142 > (1 << 225)
        and g_band**71 > Fraction(1 << 910)
        and (Fraction(1 << 63) * m_c / (6 * m_g * (Fraction(17, 8) ** 13))) ** 568
        > Fraction((v_band**497) * (1 << 7280))
    ):
        return False

    # All 12 averaged ceilings (6 ternary + 6 quinary) to 10 downward-truncated digits
    clocks = [
        Fraction(2),
        Fraction(9, 4),
        Fraction(5, 2),
        Fraction(3),
        Fraction(7, 2),
        Fraction(4),
    ]
    exp_a3 = [7987626528, 8526891575, 8925427681, 9452241772, 9753790148, 9917047532]
    exp_a5 = [5031270327, 5360847679, 5608284171, 5949065006, 6164496385, 6304879206]
    s10 = 10**10
    for base_a, exp_list in ((3, exp_a3), (5, exp_a5)):
        la = iv.log(base_a) / LN2
        for tau_f, exp_d in zip(clocks, exp_list):
            tau_iv = iv.mpf(tau_f.numerator) / tau_f.denominator
            th = tau_iv * h2_iv((1 - 1 / tau_iv) / la) - (tau_iv - 1)
            if not bool(iv.mpf(exp_d) / s10 < th < iv.mpf(exp_d + 1) / s10):
                return False
            if base_a == 3 and tau_f == Fraction(2) and not bool(th < iv.mpf(4) / 5):
                return False

    # Typical-target high-clock rational tests (tau = 3, 7/2)
    for tau_f, x_val, p0 in (
        (Fraction(3), Fraction(67, 100), Fraction(21, 50)),
        (Fraction(7, 2), Fraction(72, 100), Fraction(9, 20)),
    ):
        tau_iv = iv.mpf(tau_f.numerator) / tau_f.denominator
        p_iv = (1 - 1 / tau_iv) / SIGMA
        if not bool(iv.mpf(p0.numerator) / p0.denominator < p_iv):
            return False
        if not bool(iv.mpf(x_val.numerator) / x_val.denominator > SIGMA * p_iv):
            return False
        lhs = (
            Fraction(5, 2)
            * x_val
            * ((Fraction(1, 2) - p0) ** 2)
            / (2 * p0 * p0 * (1 - p0))
        )
        rhs2 = (Fraction(9, 10) ** 2) * ((1 - x_val) ** 5)
        if not (lhs * lhs < rhs2):
            return False

    # Exact 4-map physical boxed scan at b = 7, X = 7 * 2^12 across deadlines 24..48
    x_lim = 7 * (1 << 12)
    deadlines = (24, 27, 30, 36, 42, 48)
    expected_4map = {
        (3, 1): (140, 178, 203, 245, 276, 293),
        (3, -1): (264, 346, 414, 523, 579, 603),
        (3, 5): (184, 220, 252, 304, 351, 393),
        (5, 1): (20, 23, 27, 32, 33, 35),
    }
    for (a_m, d_m), exp_cnts in expected_4map.items():
        cnts = [0] * len(deadlines)
        for n in range(1, x_lim, 2):
            if n % a_m == 0:
                continue
            x = n
            hit_step = None
            for step in range(49):
                if x == 7:
                    hit_step = step
                    break
                if step == 48:
                    break
                if x & 1:
                    ux = a_m * x + d_m
                    if ux < 1 or ux > x_lim:
                        break
                    x = ux >> 1
                else:
                    x >>= 1
            if hit_step is not None:
                for idx, dl in enumerate(deadlines):
                    if hit_step <= dl:
                        cnts[idx] += 1
        if tuple(cnts) != exp_cnts:
            return False

    quin_sep = (8 * iv.log(iv.mpf(5) / 4)) / (5 * iv.log(5))
    return bool(iv.mpf(9) / 10 < (4 * LN2) / 3) and bool(quin_sep > iv.mpf('0.2218'))


def _w_root(num_exp: int, root_deg: int, upper: int) -> int:
    target = 1 << num_exp
    bits = (num_exp + root_deg - 1) // root_deg
    lo = 1 << (bits - 1)
    hi = 1 << (bits + 1)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**root_deg <= target:
            lo = mid
        else:
            hi = mid
    if upper and lo**root_deg < target:
        return lo + 1
    return lo


def _log2_q_31(q: int) -> tuple[Fraction, Fraction]:
    e = q.bit_length() - 1
    x = Fraction(q, 1 << e)
    z = (x - 1) / (x + 1)
    z2 = z * z
    s = Fraction(0)
    pw = z
    for i in range(1, 32, 2):
        s += pw / i
        pw *= z2
    rem = 2 * pw / (33 * (1 - z2))
    lnx_lo, lnx_hi = 2 * s, 2 * s + rem

    z0 = Fraction(1, 3)
    z02 = Fraction(1, 9)
    s0 = Fraction(0)
    pw0 = z0
    for i in range(1, 32, 2):
        s0 += pw0 / i
        pw0 *= z02
    rem0 = 2 * pw0 / (33 * (1 - z02))
    ln2_lo, ln2_hi = 2 * s0, 2 * s0 + rem0
    return e + lnx_lo / ln2_hi, e + lnx_hi / ln2_lo


def _verify_pressure_gates(
    low_pts: list[tuple[Fraction, Fraction]],
    upp_pts: list[tuple[Fraction, Fraction]],
) -> bool:
    rays: list[tuple[Fraction, Fraction, Fraction, Fraction]] = []
    for t, p_lo in low_pts:
        sr = Fraction(0)
        sl = Fraction(1)
        for y, u_hi in upp_pts:
            if y < t:
                cand = (p_lo - u_hi) / (t - y)
                if cand > sr:
                    sr = cand
            elif y > t:
                cand = (u_hi - p_lo) / (y - t)
                if cand < sl:
                    sl = cand
        rays.append((t, p_lo, sl, sr))

    def check_target(
        h_t: Fraction,
        c_t: Fraction,
        lo_dom: Fraction | None,
        hi_dom: Fraction | None,
        proved_lines: list[tuple[Fraction, Fraction, Fraction | None, Fraction | None]],
    ) -> bool:
        intervals: list[tuple[Fraction | None, Fraction | None]] = []
        for t, p_lo, sl, sr in rays:
            val_t = p_lo - (h_t + c_t * t)
            if val_t >= 0:
                r_end = None if sr >= c_t else t + val_t / (c_t - sr)
                l_end = None if sl <= c_t else t - val_t / (sl - c_t)
                intervals.append((l_end, r_end))
        for h_p, c_p, dom_lo, dom_hi in proved_lines:
            if c_p == c_t:
                if h_p >= h_t:
                    intervals.append((dom_lo, dom_hi))
            elif c_p > c_t:
                x0 = (h_t - h_p) / (c_p - c_t)
                a = x0 if dom_lo is None else max(dom_lo, x0)
                if dom_hi is None or a <= dom_hi:
                    intervals.append((a, dom_hi))
            else:
                x0 = (h_p - h_t) / (c_t - c_p)
                b = x0 if dom_hi is None else min(dom_hi, x0)
                if dom_lo is None or dom_lo <= b:
                    intervals.append((dom_lo, b))
        clipped: list[tuple[Fraction | None, Fraction | None]] = []
        for a, b in intervals:
            if lo_dom is not None:
                if b is not None and b < lo_dom:
                    continue
                if a is None or a < lo_dom:
                    a = lo_dom
            if hi_dom is not None:
                if a is not None and a > hi_dom:
                    continue
                if b is None or b > hi_dom:
                    b = hi_dom
            clipped.append((a, b))
        if not clipped:
            return False
        clipped.sort(
            key=lambda seg: (0, Fraction(0)) if seg[0] is None else (1, seg[0])
        )
        cur_a, cur_b = clipped[0]
        if cur_a != lo_dom:
            return False
        for a, b in clipped[1:]:
            if cur_b is None:
                break
            if a is not None and a > cur_b:
                return False
            if b is None or b > cur_b:
                cur_b = b
        return cur_b == hi_dom

    proved: list[tuple[Fraction, Fraction, Fraction | None, Fraction | None]] = []
    for h_t, c_t in (
        (Fraction(79701, 200000), Fraction(53, 168)),
        (Fraction(4, 9) * Fraction(84759, 100000), Fraction(350518, 10**6)),
        (Fraction(4407, 12500), Fraction(189279, 500000)),
    ):
        if not check_target(h_t, c_t, None, None, proved):
            return False
        proved.append((h_t, c_t, None, None))

    f_z = Fraction(89468, 100000)
    hi_z = Fraction(158497, 100000) * f_z
    for tau, c_num in (
        (Fraction(3), 4206201),
        (Fraction(7, 2), 4506644),
        (Fraction(4), 4731976),
    ):
        if not check_target(
            f_z / tau + Fraction(1, 10**6),
            Fraction(c_num, 10**7),
            Fraction(0),
            hi_z,
            proved,
        ):
            return False

    for tau, f_c, c_t in (
        (Fraction(3), Fraction(90851, 100000), Fraction(4206201, 10**7)),
        (Fraction(7, 2), Fraction(93365, 100000), Fraction(4506644, 10**7)),
        (Fraction(4), Fraction(95878, 100000), Fraction(4731976, 10**7)),
    ):
        hi_c = Fraction(158497, 100000) * f_c
        proved_c = [
            *proved,
            (Fraction(20751, 100000), Fraction(1, 2), Fraction(0), hi_c),
        ]
        if not check_target(
            f_c / tau + Fraction(1, 10**6), c_t, Fraction(0), hi_c, proved_c
        ):
            return False
    return True


def run_kl_c_replay(nt: int = 12) -> bool:
    """Compile & live-replay KL19/KL21/KL22 exact unrounded __int128 C kernel."""
    cc = shutil.which('cc') or '/usr/bin/cc'
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, 'kl_l13732.c')
        exe = os.path.join(td, 'kl_l13732')
        with open(src, 'w', encoding='utf-8') as f:
            f.write(KL_C_SOURCE)
        subprocess.run(  # noqa: S603
            [cc, '-O3', '-Wall', '-Wextra', src, '-lpthread', '-o', exe], check=True
        )
        out = (
            subprocess.run([exe, str(nt)], capture_output=True, text=True, check=True)  # noqa: S603
            .stdout.strip()
            .splitlines()
        )
        parsed = {line.split()[0]: [int(x) for x in line.split()[1:]] for line in out}
        return (
            parsed.get('KL19_LO') == [2625202481215, 214, 592966, 1]
            and parsed.get('KL19_HI') == [2625202412949, -2094218, -752, 1]
            and parsed.get('KL21_LO')
            == [303896252, 835054698496, 1122911974436, 4091225026184285]
            and parsed.get('KL21_HI')
            == [303618112, 834416230400, -771792745254996, -210072343544]
            and parsed.get('KL22_LO')
            == [251422, 1040957408, 53726558647, 319268478848183]
        )


def run_clocks_c_replay(nt: int = 12) -> bool:
    """Compile & live-replay all 141 unbanded pressure rows + band 71/26 C kernels."""
    cc = shutil.which('cc') or '/usr/bin/cc'
    with tempfile.TemporaryDirectory() as td:
        p_src = os.path.join(td, 'press_l13732.c')
        p_exe = os.path.join(td, 'press_l13732')
        with open(p_src, 'w', encoding='utf-8') as f:
            f.write(PRESSURE_C_SOURCE)
        subprocess.run(  # noqa: S603
            [cc, '-O3', '-Wall', '-Wextra', p_src, '-lpthread', '-o', p_exe], check=True
        )

        stdin_lines: list[str] = []
        for lv, items in COMMON_56_SPEC:
            for m, up in items:
                stdin_lines.append(f'O 0 {lv} {m} {_w_root(2048 + m, 128, up)} {up}')
        stdin_lines.append(f'O 1 17 82 {_w_root(2048 + 82, 128, 0)} 0')
        for m in L19_18_MS:
            stdin_lines.append(f'O 2 19 {m} {_w_root(2048 + m, 128, 0)} 0')
        for j, _, _ in L17_FINE_6:
            stdin_lines.append(f'O 3 17 {j} {_w_root(16384 + j, 1024, 0)} 0')
        for cid, m_lo, m_hi in ((0, 50, 78), (1, 83, 113)):
            ms = list(range(m_lo, m_hi + 1))
            parts = [f'C {cid} {len(ms)}'] + [
                f'{m} {_w_root(2048 + m, 128, 0)}' for m in ms
            ]
            stdin_lines.append(' '.join(parts))

        res = subprocess.run(  # noqa: S603
            [p_exe, str(nt)],
            input='\n'.join(stdin_lines) + '\n',
            capture_output=True,
            text=True,
            check=True,
        )
        c56: list[tuple[int, ...]] = []
        l19: list[tuple[int, ...]] = []
        fine6: dict[int, tuple[int, int]] = {}
        conts: dict[int, list[tuple[int, int, int]]] = {0: [], 1: []}
        low_pts: list[tuple[Fraction, Fraction]] = []
        upp_pts: list[tuple[Fraction, Fraction]] = []
        err_32 = Fraction(32, 24 * (1 << 32))

        for line in res.stdout.strip().splitlines():
            toks = line.split()
            if toks[0] == 'O':
                tag, lv, m, up, e_sh, q = (int(toks[i]) for i in range(1, 7))
                if tag == 0:
                    c56.append((lv, m, up, e_sh, q))
                elif tag == 1 and (e_sh, q) != (15, 11472797):
                    return False
                elif tag == 2:
                    l19.append((lv, m, up, e_sh, q))
                elif tag == 3:
                    fine6[m] = (e_sh, q)
                t_val = Fraction(m, 1024) if tag == 3 else Fraction(m, 128)
                l2_lo, l2_hi = _log2_q_31(q)
                if up == 0:
                    low_pts.append((t_val, (e_sh - 24 + l2_lo) / 24 - err_32))
                else:
                    upp_pts.append((t_val, (e_sh - 24 + l2_hi) / 24 + err_32))
            elif toks[0] == 'C':
                cid, m, e_sh, q = (int(toks[i]) for i in range(1, 5))
                conts[cid].append((m, e_sh, q))
                l2_lo, _ = _log2_q_31(q)
                low_pts.append((Fraction(m, 128), (e_sh - 24 + l2_lo) / 8 - err_32))

        def sha_tuples(tups: list[tuple[int, ...]]) -> str:
            payload = ''.join(
                ' '.join(str(x) for x in row) + '\n' for row in sorted(tups)
            ).encode('ascii')
            return hashlib.sha256(payload).hexdigest()

        if (
            sha_tuples(c56)
            != '7d98e18b659f7d19d493fb2ec95d426a5f3c0118f2883a7f6f0515fac25e9774'
            or sha_tuples(l19)
            != '3efafb6c3c6fd159bb6e0a38f6d087fc3d810336bcd8883bef4e161097caaf33'
            or sha_tuples(conts[0])
            != 'd3f69a1772877195ad8f7808a421e654d963aa9a420ee78cdeb8cb41cb56119b'
            or sha_tuples(conts[1])
            != '3f1f232f2fb2f2ec3631f18734ef99947199b202b718325076d7e441d5eb4049'
        ):
            return False
        for j, ee, eq in L17_FINE_6:
            if fine6.get(j) != (ee, eq):
                return False
        if not _verify_pressure_gates(low_pts, upp_pts):
            return False

        b_src = os.path.join(td, 'band_l13732.c')
        b_exe = os.path.join(td, 'band_l13732')
        with open(b_src, 'w', encoding='utf-8') as f:
            f.write(BAND_C_SOURCE)
        subprocess.run(  # noqa: S603
            [cc, '-O3', '-Wall', '-Wextra', b_src, '-lpthread', '-o', b_exe], check=True
        )
        bout = (
            subprocess.run([b_exe, str(nt)], capture_output=True, text=True, check=True)  # noqa: S603
            .stdout.strip()
            .split()
        )
        if bout[0] != 'BAND':
            return False
        return tuple(int(x) for x in bout[1:]) == (
            224,
            254,
            247049178,
            1609339,
            588934153,
            19532501,
            2079402031,
        )


def main(argv: list[str] | None = None) -> int:
    """Run the L13732 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13732: superpolynomial KL deficit, stationary overlap, KL ladder, and fast clocks.'
    )
    parser.add_argument(
        '--replay-kl', action='store_true', help='Compile and run KL19/21/22 C replay.'
    )
    parser.add_argument(
        '--replay-clocks',
        action='store_true',
        help='Compile and run 141-row + band 71/26 C replays.',
    )
    parser.add_argument(
        '--replay-all', action='store_true', help='Run all C replay suites.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13732 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clause (a1): 1/(4 ln K_*), linear-transport packing gates, Doeblin 32*(5/8)^16 < 1/2
    k_star = 1 / (1 - SIGMA / 2)
    b_max = 1 / (4 * iv.log(k_star))
    g_pack = 2 - SIGMA - iv.mpf(1) / 128
    chk.check(
        'Clause (a1): 1/(4 ln K_*) = 0.158979116626..., packing gates, Doeblin 32*(5/8)^16 < 1/2',
        bool(iv.mpf('0.158979116626') < b_max < iv.mpf('0.158979116627'))
        and bool(8 * g_pack - iv.mpf(1) / 4096 > 2 * SIGMA)
        and bool(40 * g_pack - iv.mpf(1) / 4096 > 10 * SIGMA)
        and (32 * (Fraction(5, 8) ** 16) < Fraction(1, 2)),
    )

    # 2. Clause (a2): e^(-I(sigma)), exact Fraction overlap k=1..4, exact U-cycle T_1..T_8, exclusion < 1/720
    i_sig = SIGMA * LN2 - (SIGMA * iv.log(SIGMA) - (SIGMA - 1) * iv.log(SIGMA - 1))
    base_kl = iv.exp(-i_sig)
    chk.check(
        'Clause (a2): e^(-I(sigma)) = 0.946504576832..., exact T_1..T_8, collective exclusion < 1/720',
        bool(iv.mpf('0.946504576832584198') < base_kl < iv.mpf('0.946504576832584199'))
        and check_stationary_overlap_and_t8(),
    )

    # 3. Clause (b): live zero-float k=4, 5 KL brackets + exact KL 19/21/22 coefficients & ratio proof
    chk.check(
        'Clause (b): live k=4, 5 KL two-sided brackets, KL19/21/22 coeffs, delta_22/delta_21 < 7535/7967 < e^(-I(sigma))',
        check_small_kl_brackets()
        and check_kl_19_21_22_coeffs_and_ratios()
        and bool(iv.mpf(7535) / 7967 < base_kl),
    )

    # 4. Clause (c): height/band gates, all 12 averaged ceilings, typical-target tests, 4-map scan, constants
    chk.check(
        'Clause (c): height/band gates, 12 ceilings (clock-2 < 4/5), typical-target tests, 4-map scan, ternary/quinary',
        check_fast_clock_gates_and_4map(),
    )

    if args.replay_kl or args.replay_all:
        chk.check(
            'Clause (b) LIVE C REPLAY: KL19/KL21/KL22 unrounded __int128',
            run_kl_c_replay(),
        )
    if args.replay_clocks or args.replay_all:
        chk.check(
            'Clause (c) LIVE C REPLAY: 141 unbanded rows + 8 gates + band 71/26',
            run_clocks_c_replay(),
        )

    elapsed = time.time() - t0
    print(f'L13732 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
