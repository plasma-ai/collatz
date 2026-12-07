/*
 * Exact Meet-in-the-Middle Census for Test 1 (F_j) of ge_bin_cut_tests.md
 * Targets:
 *   - L9960:  j = 16..24
 *   - GE_bin: j = 16..23
 *
 * Key speedup:
 *   For each denominator d in [D_min, D_max], multiplying weights w_i by d mod M
 *   collapses all phi(d) reduced fractions A/d simultaneously into a single target
 *   interval (0, M / (B_j * d)] mod M, solved by native 64-bit radix-bucketed MITM!
 *   Every candidate word S is verified in exact 320-bit arithmetic via the exact
 *   Euclidean continued fraction of R(S) / M (zero false positives, zero false negatives).
 *
 * Compile: cc -O3 -Wall -Wextra -o ge_bin_fj_mitm ge_bin_fj_mitm.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

/* ---- Exact 320-bit unsigned integer arithmetic (5 x uint64_t) ---- */
typedef struct { uint64_t w[5]; } u320;

static inline u320 u320_zero(void) { u320 r = {{0,0,0,0,0}}; return r; }
static inline u320 u320_from_u64(uint64_t x) { u320 r = {{x,0,0,0,0}}; return r; }
static inline int u320_is_zero(u320 a) { return (a.w[0]|a.w[1]|a.w[2]|a.w[3]|a.w[4]) == 0; }

static inline int u320_cmp(u320 a, u320 b) {
    for (int i = 4; i >= 0; i--) {
        if (a.w[i] < b.w[i]) return -1;
        if (a.w[i] > b.w[i]) return 1;
    }
    return 0;
}

static inline u320 u320_add(u320 a, u320 b) {
    u320 r;
    __uint128_t c = 0;
    for (int i = 0; i < 5; i++) {
        c += (__uint128_t)a.w[i] + b.w[i];
        r.w[i] = (uint64_t)c;
        c >>= 64;
    }
    return r;
}

static inline u320 u320_sub(u320 a, u320 b) {
    u320 r;
    __uint128_t borrow = 0;
    for (int i = 0; i < 5; i++) {
        __uint128_t ai = a.w[i];
        __uint128_t bi = (__uint128_t)b.w[i] + borrow;
        if (ai >= bi) { r.w[i] = (uint64_t)(ai - bi); borrow = 0; }
        else { r.w[i] = (uint64_t)((((__uint128_t)1 << 64) + ai) - bi); borrow = 1; }
    }
    return r;
}

static inline u320 u320_shl(u320 a, int s) {
    if (s <= 0) return a;
    if (s >= 320) return u320_zero();
    u320 r = u320_zero();
    int ws = s / 64, bs = s % 64;
    for (int i = ws; i < 5; i++) {
        r.w[i] = a.w[i - ws] << bs;
        if (bs && i > ws) r.w[i] |= a.w[i - ws - 1] >> (64 - bs);
    }
    return r;
}

static inline u320 u320_shr(u320 a, int s) {
    if (s <= 0) return a;
    if (s >= 320) return u320_zero();
    u320 r = u320_zero();
    int ws = s / 64, bs = s % 64;
    for (int i = 0; i < 5 - ws; i++) {
        r.w[i] = a.w[i + ws] >> bs;
        if (bs && i + ws + 1 < 5) r.w[i] |= a.w[i + ws + 1] << (64 - bs);
    }
    return r;
}

static inline u320 u320_mask_bits(u320 a, int B) {
    if (B >= 320) return a;
    int ws = B / 64, bs = B % 64;
    if (bs) a.w[ws] &= ((uint64_t)1 << bs) - 1;
    else a.w[ws] = 0;
    for (int i = ws + 1; i < 5; i++) a.w[i] = 0;
    return a;
}

static inline u320 u320_mul_u64(u320 a, uint64_t m) {
    u320 r;
    __uint128_t c = 0;
    for (int i = 0; i < 5; i++) {
        c += (__uint128_t)a.w[i] * m;
        r.w[i] = (uint64_t)c;
        c >>= 64;
    }
    return r;
}

static inline u320 u320_mul(u320 a, u320 b) {
    u320 r = u320_zero();
    for (int i = 0; i < 5; i++) {
        __uint128_t c = 0;
        for (int j = 0; j + i < 5; j++) {
            c += (__uint128_t)a.w[i] * b.w[j] + r.w[i + j];
            r.w[i + j] = (uint64_t)c;
            c >>= 64;
        }
    }
    return r;
}

static u320 u320_inv_odd(u320 a) {
    u320 x = u320_from_u64(1);
    u320 two = u320_from_u64(2);
    for (int iter = 0; iter < 9; iter++) {
        u320 ax = u320_mul(a, x);
        x = u320_mul(x, u320_sub(two, ax));
    }
    return x;
}

static inline int u320_bitlen(u320 a) {
    for (int i = 4; i >= 0; i--) {
        if (a.w[i]) return i * 64 + (64 - __builtin_clzll(a.w[i]));
    }
    return 0;
}

/* Exact binary long division: q = a / b, *rem_out = a % b */
static u320 u320_divmod(u320 a, u320 b, u320 *rem_out) {
    u320 q = u320_zero();
    u320 r = u320_zero();
    int bl = u320_bitlen(a);
    for (int bit = bl - 1; bit >= 0; bit--) {
        r = u320_shl(r, 1);
        r.w[0] |= (a.w[bit / 64] >> (bit % 64)) & 1ULL;
        if (u320_cmp(r, b) >= 0) {
            r = u320_sub(r, b);
            q.w[bit / 64] |= (uint64_t)1 << (bit % 64);
        }
    }
    if (rem_out) *rem_out = r;
    return q;
}

static inline uint64_t u320_top64(u320 a, int B) {
    if (B >= 64) return u320_shr(a, B - 64).w[0];
    else return u320_shl(a, 64 - B).w[0];
}

/* Exact continued-fraction test for F_j on z = num / M (0 < num < M):
 * Returns 1 iff some convergent A/d (other than the last, with last digit >= 2)
 * satisfies 0 < A/d < z, D_min <= d <= D_max, and next digit >= B_j. */
static int cf_passes_Fj(u320 num, u320 M, uint64_t D_min, uint64_t D_max, u320 B_j) {
    if (u320_is_zero(num)) return 0;
    /* Compute partial quotients a_0 = 0, a_1, a_2, ... of num / M */
    u320 u = num, v = M;
    /* Convergent denominators: q_{-1} = 0, q_0 = 1 */
    u320 q_prev = u320_zero();
    u320 q_cur = u320_from_u64(1);
    u320 Dmax_u = u320_from_u64(D_max);
    u320 Dmin_u = u320_from_u64(D_min);
    u320 a_list[256];
    u320 q_list[256];
    int len = 0;

    /* First step: a_0 = 0, next is v / u */
    a_list[len] = u320_zero();
    q_list[len] = q_cur;
    len++;

    while (!u320_is_zero(u) && len < 255) {
        u320 rem;
        u320 aq = u320_divmod(v, u, &rem);
        v = u;
        u = rem;
        u320 q_next = u320_add(u320_mul(aq, q_cur), q_prev);
        a_list[len] = aq;
        q_list[len] = q_next;
        q_prev = q_cur;
        q_cur = q_next;
        len++;
        /* Once previous denominator q_{k-1} > D_max, we still keep one extra step
         * to know a_{k+1} and whether a_{k+1} = 1 is the final digit! */
        if (len >= 3 && u320_cmp(q_list[len - 3], Dmax_u) > 0) break;
    }

    /* If we terminated completely (u == 0) and last digit is 1 (len >= 2), fold into previous digit */
    if (u320_is_zero(u) && len >= 2 && u320_cmp(a_list[len - 1], u320_from_u64(1)) == 0) {
        a_list[len - 2] = u320_add(a_list[len - 2], u320_from_u64(1));
        len--;
    }

    /* Check convergents k = 2, 4, 6, ... (even k >= 2 <=> 0 < A/d < z_S),
     * other than the last (k <= len - 2): next digit is a_{k+1}! */
    for (int k = 2; k <= len - 2; k += 2) {
        if (u320_cmp(q_list[k], Dmin_u) >= 0 && u320_cmp(q_list[k], Dmax_u) <= 0) {
            if (u320_cmp(a_list[k + 1], B_j) >= 0) return 1;
        }
    }
    return 0;
}

static uint64_t *g_Lvals = NULL;
static uint32_t *g_Lmasks = NULL;
static uint32_t *g_bucket_start = NULL;
static uint32_t *g_bucket_cnt = NULL;
static size_t g_Lcap = 0, g_Bcap = 0;

static void ensure_buffers(size_t Lsize, size_t Bsize) {
    if (Lsize > g_Lcap) {
        free(g_Lvals); free(g_Lmasks);
        g_Lvals = malloc(Lsize * sizeof(uint64_t));
        g_Lmasks = malloc(Lsize * sizeof(uint32_t));
        g_Lcap = Lsize;
    }
    if (Bsize + 2 > g_Bcap) {
        free(g_bucket_start); free(g_bucket_cnt);
        g_bucket_start = malloc((Bsize + 2) * sizeof(uint32_t));
        g_bucket_cnt = malloc((Bsize + 2) * sizeof(uint32_t));
        g_Bcap = Bsize + 2;
    }
}

static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return (x < y) ? -1 : (x > y);
}

static void run_test1(int pair, int j) {
    clock_t t0 = clock();
    uint64_t p = (pair == 0) ? 9 : 243;
    int q = (pair == 0) ? 3 : 7;
    uint64_t delta = (pair == 0) ? 1 : 1035;
    uint64_t g = (pair == 0) ? 1 : 9;

    int n = (15 * j) / 8;
    int T = j / 16;
    int L = j / 8;
    int B = q * n;
    if (B >= 319) { fprintf(stderr, "B=%d >= 319\n", B); exit(1); }

    /* Splits a: j/32 <= a <= 3j/32 and 1 <= a < L */
    uint64_t D_min = ~0ULL, D_max = 0;
    int N_a = 0;
    for (int a = 1; a < L; a++) {
        if (32 * a >= j && 32 * a <= 3 * j) {
            uint64_t da = 1;
            for (int i = 0; i < a; i++) da *= p;
            da /= g;
            da <<= (q * (L - a));
            if (da < D_min) D_min = da;
            if (da > D_max) D_max = da;
            N_a++;
        }
    }
    uint64_t W_j = (uint64_t)(T + 1) * (uint64_t)N_a * ((uint64_t)1 << (L - 2));

    /* Exact H = ceil((p/Q)^T * (U + gamma)) */
    u320 U_plus_gam;
    if (pair == 0) {
        U_plus_gam = u320_add(u320_shl(u320_from_u64(1), 3 * j - 1), u320_from_u64(3));
    } else {
        U_plus_gam = u320_add(u320_shl(u320_from_u64(115), 7 * j - 2), u320_from_u64(43));
    }
    u320 H_num = U_plus_gam;
    for (int t = 0; t < T; t++) H_num = u320_mul_u64(H_num, p);
    int hshift = q * T;
    u320 H = u320_shr(H_num, hshift);
    if (!u320_is_zero(u320_mask_bits(H_num, hshift))) H = u320_add(H, u320_from_u64(1));

    /* Exact M = 2^B and B_j = floor(M / (2 * D_max^2 * H)) */
    u320 M = u320_shl(u320_from_u64(1), B);
    u320 denom = u320_mul_u64(u320_mul_u64(u320_shl(H, 1), D_max), D_max);
    u320 B_j = u320_divmod(M, denom, NULL);

    /* Exact weights w[0..n-1] mod 2^B */
    u320 inv_p = u320_inv_odd(u320_from_u64(p));
    u320 w[64];
    u320 cur = u320_mul(u320_sub(u320_zero(), u320_from_u64(delta)), inv_p);
    for (int i = 0; i < n; i++) {
        w[i] = u320_mask_bits(cur, B);
        cur = u320_mul(u320_shl(cur, q), inv_p);
    }

    int NL = n / 2;
    int NR = n - NL;
    size_t Lsize = (size_t)1 << NL;
    size_t Rsize = (size_t)1 << NR;
    uint64_t *tmp_L = malloc(Lsize * sizeof(uint64_t));

    /* Collect distinct passing words S (in case a word passes for multiple d) */
    uint64_t *hits = NULL;
    size_t nhits = 0, hits_cap = 0;

    for (uint64_t d = D_min; d <= D_max; d++) {
        /* Required: (d * R(S)) mod M in [1, floor(M / (B_j * d))] */
        u320 target_lim = u320_divmod(M, u320_mul_u64(B_j, d), NULL);
        uint64_t lim_top = u320_top64(target_lim, B);
        uint64_t W_win = lim_top + (uint64_t)n + 2;
        int P = NL;
        if (P > 22) P = 22;
        while (P > 1 && ((uint64_t)1 << (64 - P)) <= W_win) P--;
        if (((uint64_t)1 << (64 - P)) <= W_win) { fprintf(stderr, "W_win too large at j=%d, d=%llu\n", j, (unsigned long long)d); exit(1); }
        size_t Bsize = (size_t)1 << P;
        int bshift = 64 - P;
        uint64_t bmask = Bsize - 1;
        ensure_buffers(Lsize, Bsize);

        uint64_t u[64];
        for (int i = 0; i < n; i++) {
            u320 dw = u320_mask_bits(u320_mul_u64(w[i], d), B);
            u[i] = u320_top64(dw, B);
        }

        memset(g_bucket_cnt, 0, Bsize * sizeof(uint32_t));
        tmp_L[0] = 0;
        g_bucket_cnt[0] = 1;
        for (int bit = 0; bit < NL; bit++) {
            size_t half = (size_t)1 << bit;
            uint64_t ub = u[bit];
            for (size_t idx = 0; idx < half; idx++) {
                uint64_t val = tmp_L[idx] + ub;
                tmp_L[idx + half] = val;
                g_bucket_cnt[val >> bshift]++;
            }
        }
        uint32_t off = 0;
        for (size_t b = 0; b < Bsize; b++) {
            g_bucket_start[b] = off;
            uint32_t cnt = g_bucket_cnt[b];
            g_bucket_cnt[b] = off;
            off += cnt;
        }
        g_bucket_start[Bsize] = off;
        for (size_t idx = 0; idx < Lsize; idx++) {
            uint64_t val = tmp_L[idx];
            size_t b = val >> bshift;
            uint32_t pos = g_bucket_cnt[b]++;
            g_Lvals[pos] = val;
            g_Lmasks[pos] = (uint32_t)idx;
        }

        uint64_t R_top = 0, R_mask = 0;
        for (size_t step = 0; step < Rsize; step++) {
            uint64_t lo = -(R_top + (uint64_t)n);
            uint64_t hi = lo + W_win;
            size_t b0 = lo >> bshift;
            size_t b1 = hi >> bshift;
            size_t buckets[2] = { b0, b1 };
            int nb = (b0 == b1) ? 1 : 2;
            for (int bi = 0; bi < nb; bi++) {
                size_t b = buckets[bi] & bmask;
                uint32_t s_idx = g_bucket_start[b];
                uint32_t e_idx = g_bucket_start[b + 1];
                for (uint32_t pos = s_idx; pos < e_idx; pos++) {
                    if ((uint64_t)(g_Lvals[pos] - lo) <= W_win) {
                        uint64_t S_bits = (uint64_t)g_Lmasks[pos] | (R_mask << NL);
                        if (S_bits == 0) continue;
                        /* Compute exact R(S) mod 2^B and check exact CF! */
                        u320 RS = u320_zero();
                        uint64_t tmp = S_bits;
                        while (tmp) {
                            int ib = __builtin_ctzll(tmp);
                            RS = u320_add(RS, w[ib]);
                            tmp &= tmp - 1;
                        }
                        RS = u320_mask_bits(RS, B);
                        if (cf_passes_Fj(RS, M, D_min, D_max, B_j)) {
                            if (nhits == hits_cap) {
                                hits_cap = hits_cap ? hits_cap * 2 : 16;
                                hits = realloc(hits, hits_cap * sizeof(uint64_t));
                            }
                            hits[nhits++] = S_bits;
                        }
                    }
                }
            }
            if (step + 1 < Rsize) {
                int flip = __builtin_ctzll(step + 1);
                uint64_t bitm = (uint64_t)1 << flip;
                if (R_mask & bitm) { R_mask ^= bitm; R_top -= u[NL + flip]; }
                else { R_mask ^= bitm; R_top += u[NL + flip]; }
            }
        }
    }
    free(tmp_L);

    size_t F_j = 0;
    if (nhits > 0) {
        qsort(hits, nhits, sizeof(uint64_t), cmp_u64);
        F_j = 1;
        for (size_t i = 1; i < nhits; i++) if (hits[i] != hits[i - 1]) F_j++;
    }
    free(hits);
    double elapsed = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("%-6s j=%2d (n=%2d, L=%d, d in [%llu,%llu]): F_j = %4zu  (thresh W_j = %4llu)  [%.3fs]\n",
           pair == 0 ? "L9960" : "GE_bin", j, n, L,
           (unsigned long long)D_min, (unsigned long long)D_max,
           F_j, (unsigned long long)W_j, elapsed);
    fflush(stdout);
}

int main(void) {
    printf("=== Exact Test 1 (F_j) Meet-in-the-Middle Census ===\n");
    for (int j = 16; j <= 24; j++) run_test1(0, j);
    for (int j = 16; j <= 23; j++) run_test1(1, j);
    free(g_Lvals); free(g_Lmasks); free(g_bucket_start); free(g_bucket_cnt);
    return 0;
}
