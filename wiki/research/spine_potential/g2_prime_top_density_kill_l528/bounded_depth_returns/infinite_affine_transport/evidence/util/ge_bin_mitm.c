/*
 * Exact Meet-in-the-Middle Census for Test 2 (|V_j| and E(V_j)) of ge_bin_cut_tests.md
 * Targets:
 *   - GE_bin (L9400): j = 6, 8..20
 *   - L9960:          j = 24, 25, 26
 *
 * Uses:
 *   - Exact 256-bit (4x uint64_t) arithmetic mod M = 2^{q*n} for weights, H, and final verification.
 *   - Native 64-bit top-word radix-bucketed Meet-in-the-Middle (zero bignum ops in inner loop,
 *     zero false negatives guaranteed by carry margin N, zero false positives guaranteed by exact u256 check).
 *
 * Compile: cc -O3 -Wall -Wextra -o ge_bin_mitm ge_bin_mitm.c
 */

#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>

/* ---- Exact 256-bit unsigned integer arithmetic (little-endian limbs w[0..3]) ---- */
typedef struct { uint64_t w[4]; } u256;

static inline u256 u256_zero(void) { u256 r = {{0,0,0,0}}; return r; }
static inline u256 u256_from_u64(uint64_t x) { u256 r = {{x,0,0,0}}; return r; }
static inline int u256_is_zero(u256 a) { return (a.w[0]|a.w[1]|a.w[2]|a.w[3]) == 0; }

static inline int u256_cmp(u256 a, u256 b) {
    for (int i = 3; i >= 0; i--) {
        if (a.w[i] < b.w[i]) return -1;
        if (a.w[i] > b.w[i]) return 1;
    }
    return 0;
}

static inline u256 u256_add(u256 a, u256 b) {
    u256 r;
    __uint128_t c = 0;
    for (int i = 0; i < 4; i++) {
        c += (__uint128_t)a.w[i] + b.w[i];
        r.w[i] = (uint64_t)c;
        c >>= 64;
    }
    return r;
}

static inline u256 u256_sub(u256 a, u256 b) {
    u256 r;
    __uint128_t borrow = 0;
    for (int i = 0; i < 4; i++) {
        __uint128_t ai = a.w[i];
        __uint128_t bi = (__uint128_t)b.w[i] + borrow;
        if (ai >= bi) { r.w[i] = (uint64_t)(ai - bi); borrow = 0; }
        else { r.w[i] = (uint64_t)((((__uint128_t)1 << 64) + ai) - bi); borrow = 1; }
    }
    return r;
}

static inline u256 u256_shl(u256 a, int s) {
    if (s <= 0) return a;
    if (s >= 256) return u256_zero();
    u256 r = u256_zero();
    int ws = s / 64, bs = s % 64;
    for (int i = ws; i < 4; i++) {
        r.w[i] = a.w[i - ws] << bs;
        if (bs && i > ws) r.w[i] |= a.w[i - ws - 1] >> (64 - bs);
    }
    return r;
}

static inline u256 u256_shr(u256 a, int s) {
    if (s <= 0) return a;
    if (s >= 256) return u256_zero();
    u256 r = u256_zero();
    int ws = s / 64, bs = s % 64;
    for (int i = 0; i < 4 - ws; i++) {
        r.w[i] = a.w[i + ws] >> bs;
        if (bs && i + ws + 1 < 4) r.w[i] |= a.w[i + ws + 1] << (64 - bs);
    }
    return r;
}

static inline u256 u256_mask_bits(u256 a, int B) {
    if (B >= 256) return a;
    int ws = B / 64, bs = B % 64;
    if (bs) a.w[ws] &= ((uint64_t)1 << bs) - 1;
    else a.w[ws] = 0;
    for (int i = ws + 1; i < 4; i++) a.w[i] = 0;
    return a;
}

static inline u256 u256_mul_u64(u256 a, uint64_t m) {
    u256 r;
    __uint128_t c = 0;
    for (int i = 0; i < 4; i++) {
        c += (__uint128_t)a.w[i] * m;
        r.w[i] = (uint64_t)c;
        c >>= 64;
    }
    return r;
}

/* Exact division of u256 by u64 (returning quotient and remainder) */
static inline u256 u256_divmod_u64(u256 a, uint64_t d, uint64_t *rem_out) {
    u256 q = u256_zero();
    __uint128_t r = 0;
    for (int i = 3; i >= 0; i--) {
        r = (r << 64) | a.w[i];
        q.w[i] = (uint64_t)(r / d);
        r = r % d;
    }
    if (rem_out) *rem_out = (uint64_t)r;
    return q;
}

/* Multiply mod 2^256 */
static inline u256 u256_mul(u256 a, u256 b) {
    u256 r = u256_zero();
    for (int i = 0; i < 4; i++) {
        __uint128_t c = 0;
        for (int j = 0; j + i < 4; j++) {
            c += (__uint128_t)a.w[i] * b.w[j] + r.w[i + j];
            r.w[i + j] = (uint64_t)c;
            c >>= 64;
        }
    }
    return r;
}

/* Modular inverse of odd a modulo 2^256 via Newton-Raphson */
static u256 u256_inv_odd(u256 a) {
    u256 x = u256_from_u64(1);
    u256 two = u256_from_u64(2);
    for (int iter = 0; iter < 8; iter++) {
        u256 ax = u256_mul(a, x);
        x = u256_mul(x, u256_sub(two, ax));
    }
    return x;
}

/* Top 64 bits of a (which lies in [0, 2^B)): if B >= 64, returns a >> (B-64); else a << (64-B) */
static inline uint64_t u256_top64(u256 a, int B) {
    if (B >= 64) return u256_shr(a, B - 64).w[0];
    else return u256_shl(a, 64 - B).w[0];
}

/* ---- Dynamic array of u256 for V_j ---- */
typedef struct {
    u256 *data;
    size_t len;
    size_t cap;
} u256_vec;

static void vec_init(u256_vec *v) { v->data = NULL; v->len = 0; v->cap = 0; }
static void vec_push(u256_vec *v, u256 x) {
    if (v->len == v->cap) {
        v->cap = v->cap ? v->cap * 2 : 64;
        v->data = realloc(v->data, v->cap * sizeof(u256));
    }
    v->data[v->len++] = x;
}
static void vec_free(u256_vec *v) { free(v->data); v->data = NULL; v->len = v->cap = 0; }

static int cmp_u256_ptr(const void *pa, const void *pb) {
    return u256_cmp(*(const u256 *)pa, *(const u256 *)pb);
}

static size_t vec_dedup(u256_vec *v) {
    if (v->len <= 1) return v->len;
    qsort(v->data, v->len, sizeof(u256), cmp_u256_ptr);
    size_t out = 1;
    for (size_t i = 1; i < v->len; i++) {
        if (u256_cmp(v->data[i], v->data[out - 1]) != 0)
            v->data[out++] = v->data[i];
    }
    v->len = out;
    return out;
}

/* Exact E(V) = sum_{u != 0} b_V(u) * (b_V(u) - 1) = 2 * sum_{u > 0} b_V(u) * (b_V(u) - 1) */
static uint64_t compute_energy(const u256_vec *v) {
    size_t n = v->len;
    if (n < 2) return 0;
    size_t npairs = n * (n - 1) / 2;
    u256 *diffs = malloc(npairs * sizeof(u256));
    size_t idx = 0;
    for (size_t i = 0; i < n; i++) {
        for (size_t j = i + 1; j < n; j++) {
            diffs[idx++] = u256_sub(v->data[j], v->data[i]);
        }
    }
    qsort(diffs, npairs, sizeof(u256), cmp_u256_ptr);
    uint64_t E = 0;
    size_t i = 0;
    while (i < npairs) {
        size_t j = i + 1;
        while (j < npairs && u256_cmp(diffs[j], diffs[i]) == 0) j++;
        uint64_t b = (uint64_t)(j - i);
        E += 2 * b * (b - 1);
        i = j;
    }
    free(diffs);
    return E;
}

/* Check whether i_star is the FIRST index in 0..m-1 minimizing v_2(X_i) for word E_bits */
static inline int check_istar(uint64_t E_bits, int m, int k, int n, int i_star) {
    uint64_t win_mask = (n == 64) ? ~0ULL : (((uint64_t)1 << n) - 1);
    int best_i = -1;
    int best_tz = n + 1;
    for (int i = 0; i < m; i++) {
        uint64_t w = (E_bits >> (i * k)) & win_mask;
        if (w != 0) {
            int tz = __builtin_ctzll(w);
            if (tz < best_tz) {
                best_tz = tz;
                best_i = i;
            }
        }
    }
    return best_i == i_star;
}

/* Global buffers reused across (i_star, c) vectors */
static uint64_t *g_Lvals = NULL;
static uint32_t *g_Lmasks = NULL;
static uint32_t *g_bucket_start = NULL;
static uint32_t *g_bucket_cnt = NULL;
static size_t g_Lcap = 0;
static size_t g_Bcap = 0;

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

/* Run exact Test 2 census for (pair: 0=L9960, 1=GE_bin) at cut j */
static void run_test2(int pair, int j) {
    clock_t t0 = clock();
    uint64_t p = (pair == 0) ? 9 : 243;
    int q = (pair == 0) ? 3 : 7;
    uint64_t delta = (pair == 0) ? 1 : 1035;
    int k = (pair == 0) ? 6 : 2;
    int T = (pair == 0) ? (6 * (j / 24)) : (2 * (j / 4));
    int m = 1 + T / k;
    int n = 2 * j - T - 1;
    int N = n + T;
    int B = q * n;

    if (B > 256 || N > 60) {
        printf("ERROR: B=%d or N=%d out of range\n", B, N);
        exit(1);
    }

    /* Exact H = ceil((2 + 4*rho/(rho-1)) * (p/Q)^T * (U + gamma)) */
    u256 U_plus_gam;
    uint64_t C_num, C_den;
    if (pair == 0) {
        /* U + 1 = (8^j + 4)/2 + 1 = 2^{3j-1} + 3 */
        U_plus_gam = u256_add(u256_shl(u256_from_u64(1), 3 * j - 1), u256_from_u64(3));
        C_num = 2664358ULL;
        C_den = 269297ULL;
    } else {
        /* U + 9 = (115 * 128^j + 136)/4 + 9 = 115 * 2^{7j-2} + 43 */
        U_plus_gam = u256_add(u256_shl(u256_from_u64(115), 7 * j - 2), u256_from_u64(43));
        C_num = 321526ULL;
        C_den = 42665ULL;
    }
    /* Compute num = C_num * p^T * (U + gamma), then ceil(num / (C_den * 2^{q*T})) */
    u256 num = u256_mul_u64(U_plus_gam, C_num);
    for (int t = 0; t < T; t++) num = u256_mul_u64(num, p);
    /* First exact ceil division by C_den, then ceil division by 2^{q*T} */
    /* Wait: ceil(A / (C_den * 2^s)) = ceil(ceil(A / 2^s) / C_den) or exact:
     * Let num = q1 * 2^s + r1 (0 <= r1 < 2^s). Actually even simpler:
     * Let num = Q_d * C_den + R_d (0 <= R_d < C_den). Then
     * ceil(num / (C_den * 2^s)) = ceil((Q_d + (R_d > 0)) / 2^s) NO! Wait:
     * If num = a * (C_den * 2^s) + rem (0 <= rem < C_den * 2^s),
     * dividing by C_den gives Q_d = a * 2^s + floor(rem / C_den).
     * Notice floor(rem / C_den) < 2^s, so a = floor(Q_d / 2^s), and
     * rem > 0 iff (Q_d mod 2^s != 0 OR R_d != 0)!! */
    uint64_t R_d = 0;
    u256 Q_d = u256_divmod_u64(num, C_den, &R_d);
    int s_shift = q * T;
    u256 H = u256_shr(Q_d, s_shift);
    u256 low_mask = u256_mask_bits(Q_d, s_shift);
    if (R_d != 0 || !u256_is_zero(low_mask)) {
        H = u256_add(H, u256_from_u64(1));
    }

    /* Precompute exact weights w[0..n-1] mod 2^B: w_i = -delta * Q^i * p^{-(i+1)} mod 2^B */
    u256 inv_p = u256_inv_odd(u256_from_u64(p));
    u256 w[64];
    u256 cur = u256_mul(u256_sub(u256_zero(), u256_from_u64(delta)), inv_p);
    for (int i = 0; i < n; i++) {
        w[i] = u256_mask_bits(cur, B);
        cur = u256_mul(u256_shl(cur, q), inv_p);
    }

    u256_vec V;
    vec_init(&V);

    if (N <= 21) {
        /* Direct exact brute-force enumeration for tiny N <= 21 */
        uint64_t total = (uint64_t)1 << N;
        uint64_t win_mask = ((uint64_t)1 << n) - 1;
        for (uint64_t E_bits = 1; E_bits < total; E_bits++) {
            u256 X[8];
            int best_i = -1, best_tz = n + 1;
            for (int i = 0; i < m; i++) {
                uint64_t ew = (E_bits >> (i * k)) & win_mask;
                u256 acc = u256_zero();
                if (ew) {
                    int tz = __builtin_ctzll(ew);
                    if (tz < best_tz) { best_tz = tz; best_i = i; }
                    uint64_t tmp = ew;
                    while (tmp) {
                        int bit = __builtin_ctzll(tmp);
                        acc = u256_add(acc, w[bit]);
                        tmp &= tmp - 1;
                    }
                    acc = u256_mask_bits(acc, B);
                }
                X[i] = acc;
            }
            u256 base = u256_mask_bits(u256_shl(X[best_i], 1), B);
            int num_c = 1 << m;
            for (int c = 0; c < num_c; c++) {
                u256 s = base;
                for (int i = 0; i < m; i++) {
                    if ((c >> i) & 1) s = u256_add(s, u256_shl(X[i], 2));
                }
                s = u256_mask_bits(s, B);
                if (!u256_is_zero(s) && u256_cmp(s, H) <= 0) {
                    vec_push(&V, s);
                }
            }
        }
    } else {
        /* Exact Radix-Bucketed Meet-in-the-Middle in native uint64_t top bits! */
        int NL = N / 2;
        int NR = N - NL;
        if (NL > 25) { NL = 25; NR = N - NL; }
        size_t Lsize = (size_t)1 << NL;
        size_t Rsize = (size_t)1 << NR;

        uint64_t H_top = u256_top64(H, B);
        /* Safe window width in uint64_t: W_win = H_top + N + 2 */
        uint64_t W_win = H_top + (uint64_t)N + 2;
        /* Choose bucket bit-width P <= NL such that 2^{64-P} > W_win (so each query touches <= 2 buckets!) */
        int P = NL;
        if (P > 23) P = 23;
        while (P > 1 && ((uint64_t)1 << (64 - P)) <= W_win) P--;
        if (((uint64_t)1 << (64 - P)) <= W_win) { fprintf(stderr, "W_win too large\n"); exit(1); }
        size_t Bsize = (size_t)1 << P;
        int bshift = 64 - P;
        uint64_t bmask = Bsize - 1;

        ensure_buffers(Lsize, Bsize);
        /* Temporary array for fast Gray-code left sums */
        uint64_t *tmp_L = malloc(Lsize * sizeof(uint64_t));

        int num_c = 1 << m;
        for (int i_star = 0; i_star < m; i_star++) {
            for (int c = 0; c < num_c; c++) {
                /* Compute exact weight W[0..N-1] mod 2^B and top-64-bit u[0..N-1] */
                u256 W[64];
                uint64_t u[64];
                for (int r = 0; r < N; r++) {
                    u256 wr = u256_zero();
                    for (int i = 0; i < m; i++) {
                        int t = r - i * k;
                        if (t >= 0 && t < n) {
                            int mult = (i == i_star ? 2 : 0) + (((c >> i) & 1) ? 4 : 0);
                            if (mult) wr = u256_add(wr, u256_mul_u64(w[t], (uint64_t)mult));
                        }
                    }
                    W[r] = u256_mask_bits(wr, B);
                    u[r] = u256_top64(W[r], B);
                }

                /* Enumerate left half [0..NL-1] into tmp_L, counting bucket sizes */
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
                /* Prefix sums for buckets */
                uint32_t off = 0;
                for (size_t b = 0; b < Bsize; b++) {
                    g_bucket_start[b] = off;
                    uint32_t cnt = g_bucket_cnt[b];
                    g_bucket_cnt[b] = off; /* write cursor */
                    off += cnt;
                }
                g_bucket_start[Bsize] = off;
                /* Scatter into g_Lvals, g_Lmasks */
                for (size_t idx = 0; idx < Lsize; idx++) {
                    uint64_t val = tmp_L[idx];
                    size_t b = val >> bshift;
                    uint32_t pos = g_bucket_cnt[b]++;
                    g_Lvals[pos] = val;
                    g_Lmasks[pos] = (uint32_t)idx;
                }

                /* Enumerate right half [NL..N-1] via Gray code! */
                uint64_t R_top = 0;
                uint64_t R_mask = 0;
                for (size_t step = 0; step < Rsize; step++) {
                    /* Target: (L_top + R_top + N) mod 2^64 <= W_win
                     * i.e. L_top in [lo, lo + W_win] mod 2^64 where lo = -(R_top + N) */
                    uint64_t lo = -(R_top + (uint64_t)N);
                    uint64_t hi = lo + W_win;
                    size_t b0 = lo >> bshift;
                    size_t b1 = hi >> bshift;

                    /* Scan bucket b0 (and b1 if different) */
                    size_t buckets[2] = { b0, b1 };
                    int nb = (b0 == b1) ? 1 : 2;
                    for (int bi = 0; bi < nb; bi++) {
                        size_t b = buckets[bi] & bmask;
                        uint32_t s_idx = g_bucket_start[b];
                        uint32_t e_idx = g_bucket_start[b + 1];
                        for (uint32_t pos = s_idx; pos < e_idx; pos++) {
                            if ((uint64_t)(g_Lvals[pos] - lo) <= W_win) {
                                uint64_t E_bits = (uint64_t)g_Lmasks[pos] | (R_mask << NL);
                                if (E_bits != 0 && check_istar(E_bits, m, k, n, i_star)) {
                                    /* Exact 256-bit verification! */
                                    u256 exact_s = u256_zero();
                                    uint64_t tmp = E_bits;
                                    while (tmp) {
                                        int rb = __builtin_ctzll(tmp);
                                        exact_s = u256_add(exact_s, W[rb]);
                                        tmp &= tmp - 1;
                                    }
                                    exact_s = u256_mask_bits(exact_s, B);
                                    if (!u256_is_zero(exact_s) && u256_cmp(exact_s, H) <= 0) {
                                        vec_push(&V, exact_s);
                                    }
                                }
                            }
                        }
                    }

                    /* Advance Gray code */
                    if (step + 1 < Rsize) {
                        int flip = __builtin_ctzll(step + 1);
                        uint64_t bitm = (uint64_t)1 << flip;
                        if (R_mask & bitm) {
                            R_mask ^= bitm;
                            R_top -= u[NL + flip];
                        } else {
                            R_mask ^= bitm;
                            R_top += u[NL + flip];
                        }
                    }
                }
            }
        }
        free(tmp_L);
    }

    size_t sz = vec_dedup(&V);
    uint64_t E_val = compute_energy(&V);
    uint64_t thresh = 1;
    uint64_t p6 = 1, p4 = 1, p2 = 1;
    for (int i = 0; i < m; i++) { p6 *= 6; p4 *= 4; p2 *= 2; }
    thresh = p6 - 2 * p4 + p2;
    double elapsed = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("%-6s j=%2d (m=%d, T=%2d, n=%2d, N=%2d): |V_j| = %4zu, E(V_j) = %6llu (thresh %8llu)  [%.3fs]\n",
           pair == 0 ? "L9960" : "GE_bin", j, m, T, n, N, sz,
           (unsigned long long)E_val, (unsigned long long)thresh, elapsed);
    fflush(stdout);
    vec_free(&V);
}

int main(void) {
    printf("=== Exact Test 2 (|V_j| & E(V_j)) Meet-in-the-Middle Census ===\n");
    /* 1. GE_bin: j = 6, 8..20 */
    int ge_js[] = {6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20};
    for (size_t i = 0; i < sizeof(ge_js)/sizeof(ge_js[0]); i++) {
        run_test2(1, ge_js[i]);
    }
    /* 2. L9960: j = 24, 25, 26 */
    int l9_js[] = {24, 25, 26};
    for (size_t i = 0; i < sizeof(l9_js)/sizeof(l9_js[0]); i++) {
        run_test2(0, l9_js[i]);
    }
    free(g_Lvals); free(g_Lmasks); free(g_bucket_start); free(g_bucket_cnt);
    return 0;
}
