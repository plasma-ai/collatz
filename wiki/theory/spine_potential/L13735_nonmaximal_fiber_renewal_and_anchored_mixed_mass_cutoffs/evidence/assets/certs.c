/* Zero-float exact-integer spectral and Perron witness certifier for L13735.
 *
 * Subcommands (pass optional thread count as argv[2], default 12):
 *   fast   : Clause (c) fiber Perron (mod 81..3^13 + vector SHA-256),
 *            Clause (c) non-maximal p-th moments (d=7..9, p=2..4),
 *            Clause (e) 9 high-side rational binary rows,
 *            Clause (f) 21 critical d=10 binary rows (high table SHA-256),
 *            and Clause (g) Q=3^14 tilted Perron (5/4 and 17/16 d=13,14).
 *   b3_d7  : Clauses (d)-(e) 13 distinct d=7 ternary rows (4 moving-cut + 11 renewal).
 *   all    : Run both subcommands in order.
 *
 * Compile:
 *   cc -O3 -pthread -Wall -Wextra -Werror -o certs certs.c
 */

#include <inttypes.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ===================== Minimal FIPS-180-4 SHA-256 ===================== */

typedef struct {
    uint32_t s[8];
    uint64_t len;
    uint8_t buf[64];
    size_t idx;
} Sha256Ctx;

static const uint32_t SHA_K[64] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u,0xa81a664bu,0xc24b8b70u,0xc76c51a3u,0xd192e819u,0xd6990624u,0xf40e3585u,0x106aa070u,
    0x19a4c116u,0x1e376c08u,0x2748774cu,0x34b0bcb5u,0x391c0cb3u,0x4ed8aa4au,0x5b9cca4fu,0x682e6ff3u,
    0x748f82eeu,0x78a5636fu,0x84c87814u,0x8cc70208u,0x90befffau,0xa4506cebu,0xbef9a3f7u,0xc67178f2u
};

static inline uint32_t rotr32(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }

static void sha256_block(Sha256Ctx *c, const uint8_t b[64]) {
    uint32_t w[64];
    for (int i = 0; i < 16; i++) {
        w[i] = ((uint32_t)b[4*i] << 24) | ((uint32_t)b[4*i+1] << 16) |
               ((uint32_t)b[4*i+2] << 8) | (uint32_t)b[4*i+3];
    }
    for (int i = 16; i < 64; i++) {
        uint32_t s0 = rotr32(w[i-15], 7) ^ rotr32(w[i-15], 18) ^ (w[i-15] >> 3);
        uint32_t s1 = rotr32(w[i-2], 17) ^ rotr32(w[i-2], 19) ^ (w[i-2] >> 10);
        w[i] = w[i-16] + s0 + w[i-7] + s1;
    }
    uint32_t a=c->s[0], bb=c->s[1], cc=c->s[2], d=c->s[3], e=c->s[4], f=c->s[5], g=c->s[6], h=c->s[7];
    for (int i = 0; i < 64; i++) {
        uint32_t S1 = rotr32(e, 6) ^ rotr32(e, 11) ^ rotr32(e, 25);
        uint32_t ch = (e & f) ^ ((~e) & g);
        uint32_t t1 = h + S1 + ch + SHA_K[i] + w[i];
        uint32_t S0 = rotr32(a, 2) ^ rotr32(a, 13) ^ rotr32(a, 22);
        uint32_t maj = (a & bb) ^ (a & cc) ^ (bb & cc);
        uint32_t t2 = S0 + maj;
        h = g; g = f; f = e; e = d + t1;
        d = cc; cc = bb; bb = a; a = t1 + t2;
    }
    c->s[0]+=a; c->s[1]+=bb; c->s[2]+=cc; c->s[3]+=d;
    c->s[4]+=e; c->s[5]+=f; c->s[6]+=g; c->s[7]+=h;
}

static void sha256_init(Sha256Ctx *c) {
    c->s[0]=0x6a09e667u; c->s[1]=0xbb67ae85u; c->s[2]=0x3c6ef372u; c->s[3]=0xa54ff53au;
    c->s[4]=0x510e527fu; c->s[5]=0x9b05688cu; c->s[6]=0x1f83d9abu; c->s[7]=0x5be0cd19u;
    c->len = 0; c->idx = 0;
}

static void sha256_update(Sha256Ctx *c, const void *data, size_t n) {
    const uint8_t *p = (const uint8_t *)data;
    c->len += n;
    while (n > 0) {
        size_t take = 64 - c->idx;
        if (take > n) take = n;
        memcpy(c->buf + c->idx, p, take);
        c->idx += take; p += take; n -= take;
        if (c->idx == 64) { sha256_block(c, c->buf); c->idx = 0; }
    }
}

static void sha256_hex(Sha256Ctx *c, char out[65]) {
    uint64_t bits = c->len * 8ULL;
    uint8_t pad = 0x80;
    sha256_update(c, &pad, 1);
    uint8_t zero = 0;
    while (c->idx != 56) sha256_update(c, &zero, 1);
    uint8_t lbuf[8];
    for (int i = 0; i < 8; i++) lbuf[i] = (uint8_t)(bits >> (56 - 8*i));
    sha256_update(c, lbuf, 8);
    static const char hex[] = "0123456789abcdef";
    for (int i = 0; i < 8; i++) {
        uint32_t v = c->s[i];
        for (int j = 0; j < 8; j++) out[i*8 + j] = hex[(v >> (28 - 4*j)) & 0xFu];
    }
    out[64] = '\0';
}

/* ===================== Exact Multi-Limb BigU (3072-bit) ===================== */

#define MAX_LIMBS 96

typedef struct {
    uint32_t d[MAX_LIMBS];
    int n;
} BigU;

static inline void big_norm(BigU *a) {
    while (a->n > 0 && a->d[a->n - 1] == 0) a->n--;
}

static void big_from_u64(BigU *a, uint64_t v) {
    a->d[0] = (uint32_t)(v & 0xFFFFFFFFu);
    a->d[1] = (uint32_t)(v >> 32);
    a->n = a->d[1] ? 2 : (a->d[0] ? 1 : 0);
}

static void big_mul_u64(BigU *a, uint64_t m) {
    if (a->n == 0 || m == 0) { a->n = 0; return; }
    uint64_t carry = 0;
    for (int i = 0; i < a->n; i++) {
        __uint128_t cur = (__uint128_t)a->d[i] * m + carry;
        a->d[i] = (uint32_t)(cur & 0xFFFFFFFFu);
        carry = (uint64_t)(cur >> 32);
    }
    while (carry > 0) {
        if (a->n >= MAX_LIMBS) { fprintf(stderr, "BigU overflow\n"); exit(2); }
        a->d[a->n++] = (uint32_t)(carry & 0xFFFFFFFFu);
        carry >>= 32;
    }
    big_norm(a);
}

static void big_mul(BigU *out, const BigU *a, const BigU *b) {
    if (a->n == 0 || b->n == 0) { out->n = 0; return; }
    if (a->n + b->n > MAX_LIMBS) { fprintf(stderr, "BigU mul overflow (%d+%d)\n", a->n, b->n); exit(2); }
    BigU res;
    int rn = a->n + b->n;
    memset(res.d, 0, (size_t)rn * sizeof(uint32_t));
    for (int i = 0; i < a->n; i++) {
        uint64_t carry = 0;
        uint64_t ai = a->d[i];
        for (int j = 0; j < b->n; j++) {
            uint64_t cur = res.d[i + j] + ai * b->d[j] + carry;
            res.d[i + j] = (uint32_t)(cur & 0xFFFFFFFFu);
            carry = cur >> 32;
        }
        int k = i + b->n;
        while (carry > 0) {
            uint64_t cur = res.d[k] + carry;
            res.d[k] = (uint32_t)(cur & 0xFFFFFFFFu);
            carry = cur >> 32;
            k++;
        }
    }
    res.n = rn;
    big_norm(&res);
    *out = res;
}

static void big_pow_big(BigU *out, const BigU *base, int exp) {
    big_from_u64(out, 1);
    if (exp == 0) return;
    if (base->n == 0) { out->n = 0; return; }
    BigU b = *base;
    int e = exp;
    while (e > 0) {
        if (e & 1) big_mul(out, out, &b);
        e >>= 1;
        if (e > 0) big_mul(&b, &b, &b);
    }
}

static void big_pow_u64(BigU *out, uint64_t base, int exp) {
    if (exp == 0) { big_from_u64(out, 1); return; }
    if (base == 0) { out->n = 0; return; }
    BigU b;
    big_from_u64(&b, base);
    big_pow_big(out, &b, exp);
}

static void big_add(BigU *out, const BigU *a, const BigU *b) {
    int n = a->n > b->n ? a->n : b->n;
    uint64_t carry = 0;
    for (int i = 0; i < n; i++) {
        uint64_t av = i < a->n ? a->d[i] : 0;
        uint64_t bv = i < b->n ? b->d[i] : 0;
        uint64_t s = av + bv + carry;
        out->d[i] = (uint32_t)(s & 0xFFFFFFFFu);
        carry = s >> 32;
    }
    if (carry) {
        if (n >= MAX_LIMBS) { fprintf(stderr, "BigU add overflow\n"); exit(2); }
        out->d[n++] = (uint32_t)carry;
    }
    out->n = n;
    big_norm(out);
}

static int big_cmp(const BigU *a, const BigU *b) {
    if (a->n != b->n) return a->n > b->n ? 1 : -1;
    for (int i = a->n - 1; i >= 0; i--) {
        if (a->d[i] != b->d[i]) return a->d[i] > b->d[i] ? 1 : -1;
    }
    return 0;
}

static int big_bitlen(const BigU *a) {
    if (a->n == 0) return 0;
    uint32_t top = a->d[a->n - 1];
    return (a->n - 1) * 32 + (32 - __builtin_clz(top));
}

static void big_set_bit(BigU *a, int bit) {
    int limb = bit >> 5;
    if (limb >= MAX_LIMBS) { fprintf(stderr, "BigU bit overflow\n"); exit(2); }
    while (a->n <= limb) a->d[a->n++] = 0;
    a->d[limb] |= (1u << (bit & 31));
}

static void big_clr_bit(BigU *a, int bit) {
    int limb = bit >> 5;
    if (limb < a->n) {
        a->d[limb] &= ~(1u << (bit & 31));
        big_norm(a);
    }
}

/* Exact floor(val^(1/root)) for root >= 1 using bit-by-bit construction */
static void big_iroot(BigU *out, const BigU *val, int root) {
    if (val->n == 0) { out->n = 0; return; }
    if (root == 1) { *out = *val; return; }
    int bl = big_bitlen(val);
    int top_bit = (bl - 1) / root;
    out->n = 0;
    BigU pw;
    for (int b = top_bit; b >= 0; b--) {
        big_set_bit(out, b);
        big_pow_big(&pw, out, root);
        if (big_cmp(&pw, val) > 0) {
            big_clr_bit(out, b);
        }
    }
}

/* Exact ceil(val / div) when div fits in uint64_t? Not needed; we have big_div_u64_ceil if needed */
static uint64_t big_div_u64_ceil(const BigU *a, uint64_t d) {
    /* Assumes quotient fits in uint64_t */
    __uint128_t rem = 0;
    uint64_t q = 0;
    for (int i = a->n - 1; i >= 0; i--) {
        __uint128_t cur = (rem << 32) | a->d[i];
        uint64_t qi = (uint64_t)(cur / d);
        rem = cur % d;
        q = (q << 32) | qi;
    }
    return q + (rem > 0 ? 1ULL : 0ULL);
}

static uint64_t modinv_pow2(uint64_t a, uint64_t mod) {
    uint64_t inv = 1;
    for (int i = 0; i < 6; i++) inv *= (2 - a * inv);
    return inv & (mod - 1);
}


/* Exact rational tables for base-3 k = A/B:
 *   J[i] = min{j : j^B * D^(A-B) >= i^A} for 0 <= i <= D
 *   K[t] = min{k : k^A >= t^B * D^(A-B)} for 0 <= t <= 3 * J[D]
 */
static void build_rational_tables(int A, int B, uint64_t D, uint32_t **J_out, uint32_t **K_out) {
    uint32_t *J = (uint32_t *)malloc((D + 1) * sizeof(uint32_t));
    if (!J) exit(2);
    BigU Dab, iA, jB, lhs;
    big_pow_u64(&Dab, D, A - B);
    uint64_t j = 0;
    lhs.n = 0;
    for (uint64_t i = 0; i <= D; i++) {
        big_pow_u64(&iA, i, A);
        while (big_cmp(&lhs, &iA) < 0) {
            j++;
            big_pow_u64(&jB, j, B);
            big_mul(&lhs, &jB, &Dab);
        }
        J[i] = (uint32_t)j;
    }
    uint64_t max_t = 3ULL * J[D];
    uint32_t *K = (uint32_t *)malloc((max_t + 1) * sizeof(uint32_t));
    if (!K) exit(2);
    uint64_t k = 0;
    BigU kA, tB, rhs;
    kA.n = 0;
    for (uint64_t t = 0; t <= max_t; t++) {
        big_pow_u64(&tB, t, B);
        big_mul(&rhs, &tB, &Dab);
        while (big_cmp(&kA, &rhs) < 0) {
            k++;
            big_pow_u64(&kA, k, A);
        }
        K[t] = (uint32_t)k;
    }
    *J_out = J;
    *K_out = K;
}


/* L13735 global (untiled) Base-3 generator (Clauses (d)-(e)) */
static uint64_t run_base3_global(int d_max, int A, int B, uint64_t u, uint64_t v,
                               uint32_t M, const int *sweeps) {
    uint64_t D0 = 8192ULL;
    uint32_t h = 24u;
    uint64_t vu = v - u;
    uint32_t *J_rat = NULL, *K_rat = NULL;
    build_rational_tables(A, B, D0, &J_rat, &K_rat);

    uint32_t *V = NULL, *Y = NULL;
    uint32_t q = 1;
    size_t sz = 0;
    for (int d = 3; d <= d_max; d++) {
        q = 1; for (int i = 0; i < d; i++) q *= 3u;
        uint32_t P = 2u * q, mod3q = 3u * q;
        size_t new_sz = (size_t)P * q;
        uint32_t *newV = (uint32_t *)malloc(new_sz * sizeof(uint32_t));
        if (!newV) exit(2);
        if (d == 3) {
            for (size_t i = 0; i < new_sz; i++) newV[i] = M;
        } else {
            uint32_t oldq = q / 3u, oldP = P / 3u;
            for (uint32_t r = 0; r < P; r++) {
                const uint32_t *src = V + (size_t)(r % oldP) * oldq;
                uint32_t *dst = newV + (size_t)r * q;
                memcpy(dst, src, oldq * sizeof(uint32_t));
                memcpy(dst + oldq, src, oldq * sizeof(uint32_t));
                memcpy(dst + 2u * oldq, src, oldq * sizeof(uint32_t));
            }
            free(V);
        }
        V = newV; sz = new_sz;
        free(Y); Y = (uint32_t *)malloc(sz * sizeof(uint32_t));
        uint32_t *H = (uint32_t *)malloc(P * sizeof(uint32_t));
        uint32_t *w_even = (uint32_t *)malloc(P * sizeof(uint32_t));
        int32_t *ind2 = (int32_t *)malloc(mod3q * sizeof(int32_t));
        for (uint32_t x = 0; x < mod3q; x++) ind2[x] = -1;
        uint32_t p2 = 1;
        for (uint32_t i = 0; i < P; i++) {
            H[i] = p2; ind2[p2] = (int32_t)i;
            w_even[i] = (i & 1u) ? 0u : ((p2 - 1u) / 3u);
            p2 = (2u * p2) % mod3q;
        }

        uint32_t *E = (uint32_t *)malloc((size_t)P * P * sizeof(uint32_t));
        uint32_t *a_cur = (uint32_t *)malloc(P * sizeof(uint32_t));
        uint32_t *a_nxt = (uint32_t *)malloc(P * sizeof(uint32_t));
        uint32_t *Z = (uint32_t *)malloc(mod3q * sizeof(uint32_t));
        if (!E || !a_cur || !a_nxt || !Z) exit(2);

        int nsw = sweeps[d - 3];
        for (int sw = 0; sw <= nsw; sw++) {
            if (sw == nsw && d < d_max) break;
            for (uint32_t i = 0; i < P; i++) a_cur[i] = M;
            for (int r = (int)P + (int)h - 1; r >= 0; r--) {
                uint32_t rp1 = (uint32_t)((r + 1) % (int)P);
                const uint32_t *Vrp1 = V + (size_t)rp1 * q;
                for (uint32_t i = 0; i < P; i++) {
                    uint32_t ip1 = (i + 1u == P) ? 0u : (i + 1u);
                    uint64_t bval = (ip1 & 1u) ? 0ULL : (uint64_t)Vrp1[w_even[ip1]];
                    a_nxt[i] = (uint32_t)((vu * bval + u * (uint64_t)a_cur[ip1] + v - 1) / v);
                }
                memcpy(a_cur, a_nxt, P * sizeof(uint32_t));
                if (r < (int)P) memcpy(E + (size_t)r * P, a_cur, P * sizeof(uint32_t));
            }
            for (uint32_t x = 0; x < mod3q; x++) Z[x] = M;
            for (int r = -(int)h; r < (int)P; r++) {
                uint32_t s = (uint32_t)(((r - 1) % (int)P + (int)P) % (int)P);
                const uint32_t *Es = E + (size_t)s * P;
                uint32_t Hs = H[s];
                for (uint32_t x = 0; x < mod3q; x++) {
                    uint32_t sum = Hs + x; if (sum >= mod3q) sum -= mod3q;
                    int32_t id = ind2[sum];
                    uint64_t bx = (id >= 0) ? (uint64_t)Es[id] : 0ULL;
                    Z[x] = (uint32_t)((vu * bx + u * (uint64_t)Z[x] + v - 1) / v);
                }
                if (r >= 0) {
                    uint32_t *Yr = Y + (size_t)r * q;
                    for (uint32_t w = 0; w < q; w++) {
                        uint64_t z0 = Z[w], z1 = Z[w + q], z2 = Z[w + 2u * q];
                        uint64_t mx = z0 > z1 ? z0 : z1; if (z2 > mx) mx = z2;
                        if (mx == 0) mx = 1;
                        uint64_t j0 = (D0 * z0 + mx - 1) / mx;
                        uint64_t j1 = (D0 * z1 + mx - 1) / mx;
                        uint64_t j2 = (D0 * z2 + mx - 1) / mx;
                        uint64_t ss = (uint64_t)J_rat[j0] + (uint64_t)J_rat[j1] + (uint64_t)J_rat[j2];
                        Yr[w] = (uint32_t)(((__uint128_t)mx * K_rat[ss] + D0 - 1) / D0);
                    }
                }
            }
            if (sw < nsw) {
                uint32_t maxY = 0;
                for (size_t i = 0; i < sz; i++) if (Y[i] > maxY) maxY = Y[i];
                for (size_t i = 0; i < sz; i++) {
                    uint64_t nv = ((uint64_t)M * Y[i]) / maxY;
                    V[i] = nv >= 1 ? (uint32_t)nv : 1u;
                }
            }
        }
        free(H); free(w_even); free(ind2); free(E); free(a_cur); free(a_nxt); free(Z);
    }

    uint64_t max_num = 0;
    for (size_t i = 0; i < sz; i++) {
        uint64_t val = ((__uint128_t)100000000ULL * Y[i] + V[i] - 1) / V[i];
        if (val > max_num) max_num = val;
    }
    free(V); free(Y); free(J_rat); free(K_rat);
    return max_num;
}

typedef struct {
    int A, B, d_max;
    uint64_t u, v;
    uint32_t M;
    const int *sweeps;
    uint64_t out;
} B3GlobalJob;

static void *b3_global_thread(void *arg) {
    B3GlobalJob *j = (B3GlobalJob *)arg;
    j->out = run_base3_global(j->d_max, j->A, j->B, j->u, j->v, j->M, j->sweeps);
    return NULL;
}

/* ===================== L13735 Clause (c) Fiber Perron & Non-Max p-th ===================== */

static uint64_t run_b4_fiber_perron(uint64_t mod3m, char *out_le_sha) {
    uint64_t m = mod3m / 3;
    uint64_t d0 = (mod3m + 1) / 2;
    uint64_t len = 2 * m;
    uint32_t *res_i = (uint32_t *)malloc(len * sizeof(uint32_t));
    uint32_t *idx_j = (uint32_t *)malloc(len * sizeof(uint32_t));
    uint64_t r = d0;
    for (uint64_t t = 0; t < len; t++) {
        res_i[t] = (uint32_t)(r % m);
        uint64_t num = 2 * r - 1;
        idx_j[t] = (num % 3 == 0) ? (uint32_t)((num / 3) % m) : 0u;
        r = (uint64_t)(((__uint128_t)r * d0) % mod3m);
    }
    uint32_t *W = (uint32_t *)calloc(m, sizeof(uint32_t));
    uint32_t *U = (uint32_t *)calloc(m, sizeof(uint32_t));
    for (uint64_t i = 0; i < m; i++) if (i % 3 != 0) W[i] = 100000000u;

    uint64_t S_init = (100ULL * 100000000ULL + 30ULL) / 31ULL;
    uint64_t warm = len < 128 ? len : 128;
    for (int rnd = 0; rnd < 56; rnd++) {
        uint64_t S = S_init;
        for (uint64_t t = len - warm; t < len; t++) {
            S = (uint64_t)W[idx_j[t]] + (69ULL * S + 99ULL) / 100ULL;
        }
        memset(U, 0, m * sizeof(uint32_t));
        for (uint64_t t = 0; t < len; t++) {
            S = (uint64_t)W[idx_j[t]] + (69ULL * S + 99ULL) / 100ULL;
            uint32_t i = res_i[t];
            if (S > U[i]) U[i] = (uint32_t)S;
        }
        if (rnd < 55) {
            uint32_t maxU = 0;
            for (uint64_t i = 0; i < m; i++) if (i % 3 != 0 && U[i] > maxU) maxU = U[i];
            for (uint64_t i = 0; i < m; i++) {
                if (i % 3 != 0) W[i] = (uint32_t)((100000000ULL * U[i]) / maxU);
            }
        }
    }
    if (out_le_sha) {
        Sha256Ctx ctx; sha256_init(&ctx);
        uint8_t le[4];
        for (uint64_t i = 0; i < m; i++) {
            uint32_t val = W[i];
            le[0] = (uint8_t)(val); le[1] = (uint8_t)(val >> 8);
            le[2] = (uint8_t)(val >> 16); le[3] = (uint8_t)(val >> 24);
            sha256_update(&ctx, le, 4);
        }
        sha256_hex(&ctx, out_le_sha);
    }
    uint64_t maxG = 0;
    for (uint64_t i = 0; i < m; i++) {
        if (i % 3 != 0) {
            uint64_t val = (1000000ULL * U[i] + W[i] - 1) / W[i];
            if (val > maxG) maxG = val;
        }
    }
    free(res_i); free(idx_j); free(W); free(U);
    return maxG;
}

/* 256-bit unsigned helper for L13735 Clause (c) non-maximal p-th moment (4^96 = 2^192) */
typedef struct { uint64_t w[4]; } U256;

static inline void u256_zero(U256 *a) { a->w[0]=a->w[1]=a->w[2]=a->w[3]=0; }

static inline void u256_add_mul_u32(U256 *acc, const U256 *c, uint32_t f) {
    if (f == 0) return;
    __uint128_t carry = 0;
    for (int i = 0; i < 4; i++) {
        __uint128_t cur = (__uint128_t)acc->w[i] + (__uint128_t)c->w[i] * f + carry;
        acc->w[i] = (uint64_t)cur;
        carry = cur >> 64;
    }
}

static uint64_t ceil_proot_sum3(uint64_t a, uint64_t b, uint64_t c, int p) {
    BigU pa, pb, pc, s, ab, rt, chk;
    big_pow_u64(&pa, a, p);
    big_pow_u64(&pb, b, p);
    big_pow_u64(&pc, c, p);
    big_add(&ab, &pa, &pb);
    big_add(&s, &ab, &pc);
    big_iroot(&rt, &s, p);
    uint64_t r = (rt.n >= 1 ? (uint64_t)rt.d[0] : 0ULL) | (rt.n >= 2 ? ((uint64_t)rt.d[1] << 32) : 0ULL);
    big_pow_u64(&chk, r, p);
    if (big_cmp(&chk, &s) < 0) r++;
    return r;
}

static uint64_t run_b4_nonmax(int d, int p) {
    uint32_t m = 1;
    for (int i = 0; i < d - 1; i++) m *= 3u;
    uint32_t m3 = 3u * m;

    /* Precompute coeff[g] = 3^(g-1) * 4^(96-g) for g = 1..96 and c96 = 3^96 */
    U256 coeff[97], c96;
    /* Start with 3^0 * 4^95 = 2^190 in w[2] bit 62 */
    for (int g = 1; g <= 96; g++) {
        /* Compute 3^(g-1) in BigU, then shift left by 2*(96-g) */
        BigU p3; big_pow_u64(&p3, 3, g - 1);
        int sh = 2 * (96 - g);
        u256_zero(&coeff[g]);
        /* Copy p3 limbs shifted by sh bits */
        for (int li = 0; li < p3.n; li++) {
            uint64_t val = p3.d[li];
            int bitpos = li * 32 + sh;
            int wi = bitpos >> 6;
            int bi = bitpos & 63;
            coeff[g].w[wi] |= (val << bi);
            if (bi > 0 && wi + 1 < 4) coeff[g].w[wi + 1] |= (val >> (64 - bi));
        }
    }
    {
        BigU p3; big_pow_u64(&p3, 3, 96);
        u256_zero(&c96);
        for (int li = 0; li < p3.n; li++) {
            int wi = (li * 32) >> 6, bi = (li * 32) & 63;
            c96.w[wi] |= ((uint64_t)p3.d[li] << bi);
        }
    }

    uint32_t *W = (uint32_t *)calloc(m, sizeof(uint32_t));
    uint32_t *F = (uint32_t *)calloc(m3, sizeof(uint32_t));
    uint64_t *Z = (uint64_t *)malloc(m3 * sizeof(uint64_t));
    uint64_t *U = (uint64_t *)calloc(m, sizeof(uint64_t));
    for (uint32_t r = 0; r < m; r++) if (r % 3 != 0) W[r] = 1000000000u;

    /* Precompute 2^g mod 3m for g = 1..96 */
    uint32_t pow2g[97];
    pow2g[0] = 1;
    for (int g = 1; g <= 96; g++) pow2g[g] = (2u * pow2g[g - 1]) % m3;

    for (int rnd = 0; rnd <= 50; rnd++) {
        uint32_t maxF = 0;
        for (uint32_t k = 0; k < m3; k++) {
            if (k % 3 == 1) {
                uint32_t fv = W[((k - 1u) / 3u) % m];
                F[k] = fv;
                if (fv > maxF) maxF = fv;
            } else {
                F[k] = 0;
            }
        }
        for (uint32_t y = 0; y < m3; y++) {
            U256 acc; u256_zero(&acc);
            u256_add_mul_u32(&acc, &c96, maxF);
            uint32_t cur = (2u * y) % m3;
            for (int g = 1; g <= 96; g++) {
                uint32_t fv = F[cur];
                if (fv) u256_add_mul_u32(&acc, &coeff[g], fv);
                cur += cur; if (cur >= m3) cur -= m3;
            }
            uint64_t zy = acc.w[3] + ((acc.w[0] | acc.w[1] | acc.w[2]) ? 1ULL : 0ULL);
            Z[y] = zy;
        }
        uint64_t maxU = 0;
        for (uint32_t r = 0; r < m; r++) {
            if (r % 3 != 0) {
                U[r] = ceil_proot_sum3(Z[r], Z[r + m], Z[r + 2u * m], p);
                if (U[r] > maxU) maxU = U[r];
            } else {
                U[r] = 0;
            }
        }
        if (rnd < 50) {
            for (uint32_t r = 0; r < m; r++) {
                if (r % 3 != 0) {
                    uint64_t nv = ((__uint128_t)1000000000ULL * U[r]) / maxU;
                    W[r] = nv >= 1 ? (uint32_t)nv : 1u;
                }
            }
        }
    }

    uint64_t max_lam = 0;
    for (uint32_t r = 0; r < m; r++) {
        if (r % 3 != 0) {
            BigU num, den;
            big_pow_u64(&num, U[r], p);
            big_mul_u64(&num, 100000000ULL);
            big_pow_u64(&den, W[r], p);
            /* Exact ceil(num / den) via binary search or small comparison: lam <= 10^8! */
            uint64_t lo = 0, hi = 200000000ULL;
            while (lo < hi) {
                uint64_t mid = lo + (hi - lo) / 2;
                BigU prod = den;
                big_mul_u64(&prod, mid);
                if (big_cmp(&prod, &num) >= 0) hi = mid;
                else lo = mid + 1;
            }
            if (lo > max_lam) max_lam = lo;
        }
    }
    free(W); free(F); free(Z); free(U);
    return max_lam;
}

/* ===================== L13735 Clause (e) High-Side 9 Rational Binary ===================== */

static uint64_t run_b6_high_rat(int d, int A, int B, uint64_t z) {
    const uint64_t G = 8192ULL, J = 1ULL << 20, S = 1ULL << 17, T = 1000000000000ULL;
    uint32_t *f_tbl = (uint32_t *)malloc((G + 1) * sizeof(uint32_t));
    BigU JB, GA, SA, JB_den, iA, tmp, jplB, num_f;
    big_pow_u64(&JB, J, B);
    big_pow_u64(&GA, G, A);
    big_pow_u64(&SA, S, A);
    big_pow_u64(&JB_den, J, B);
    for (uint64_t i = 0; i <= G; i++) {
        /* l_i = floor((J^B * i^A / G^A)^(1/B)) */
        big_pow_u64(&iA, i, A);
        big_mul(&tmp, &JB, &iA);
        /* Integer floor(tmp / GA) -> actually binary search l_i in [0, J] using l^B * G^A <= J^B * i^A! */
        uint64_t lo = 0, hi = J;
        while (lo < hi) {
            uint64_t mid = lo + (hi - lo + 1) / 2;
            BigU mB, lhs;
            big_pow_u64(&mB, mid, B);
            big_mul(&lhs, &mB, &GA);
            if (big_cmp(&lhs, &tmp) <= 0) lo = mid;
            else hi = mid - 1;
        }
        uint64_t l_i = lo;
        /* f_i = floor((S^A * (J + l_i)^B / J^B)^(1/A)) -> binary search f in [S, 2*S] using f^A * J^B <= S^A * (J + l_i)^B */
        big_pow_u64(&jplB, J + l_i, B);
        big_mul(&num_f, &SA, &jplB);
        lo = S; hi = 2 * S;
        while (lo < hi) {
            uint64_t mid = lo + (hi - lo + 1) / 2;
            BigU mA, lhs;
            big_pow_u64(&mA, mid, A);
            big_mul(&lhs, &mA, &JB_den);
            if (big_cmp(&lhs, &num_f) <= 0) lo = mid;
            else hi = mid - 1;
        }
        f_tbl[i] = (uint32_t)lo;
    }

    uint32_t q = 1u << d, mask_w = q - 1u, half = q >> 1, p_ord = q >> 1, mask_p = p_ord - 1u;
    uint32_t mod_lift = q << 1;
    size_t sz = (size_t)p_ord * q;
    uint64_t *V = (uint64_t *)malloc(sz * sizeof(uint64_t));
    uint64_t *Y = (uint64_t *)malloc(sz * sizeof(uint64_t));
    uint32_t *se = (uint32_t *)malloc(p_ord * sizeof(uint32_t));
    uint32_t *so = (uint32_t *)malloc(p_ord * sizeof(uint32_t));
    for (size_t i = 0; i < sz; i++) V[i] = T;
    uint64_t inv3 = modinv_pow2(3, mod_lift), p3 = 1;
    for (uint32_t e = 0; e < p_ord; e++) {
        se[e] = (uint32_t)(((p3 - 1) >> 1) & mask_w);
        uint64_t p3_inv = (p3 * inv3) & (mod_lift - 1);
        uint64_t num = (1 + mod_lift - p3_inv) & (mod_lift - 1);
        so[e] = (uint32_t)((num >> 1) & mask_w);
        p3 = (p3 * 3) & (mod_lift - 1);
    }
    uint64_t z2 = z * z;
    for (int sw = 0; sw < 240; sw++) {
        uint64_t maxY = 0;
        for (uint32_t r = 0; r < p_ord; r++) {
            const uint64_t *Vr = V + (size_t)r * q;
            const uint64_t *Vrp1 = V + (size_t)((r + 1) & mask_p) * q;
            const uint64_t *Vrm1 = V + (size_t)((r - 1) & mask_p) * q;
            uint64_t *Yr = Y + (size_t)r * q;
            uint32_t ser = se[r], sor = so[r];
            for (uint32_t j = 0; j < q; j++) {
                uint32_t h0 = j >> 1, h1 = h0 + half;
                uint64_t x0, x1;
                if ((j & 1u) == 0) {
                    x0 = Vr[h0] + z2 * Vr[(3u * h0 - ser) & mask_w];
                    x1 = Vr[h1] + z2 * Vr[(3u * h1 - ser) & mask_w];
                } else {
                    x0 = z * (Vrp1[(3u * h0 + 2u) & mask_w] + Vrm1[(h0 + sor) & mask_w]);
                    x1 = z * (Vrp1[(3u * h1 + 2u) & mask_w] + Vrm1[(h1 + sor) & mask_w]);
                }
                uint64_t mx = x0 >= x1 ? x0 : x1, mn = x0 >= x1 ? x1 : x0;
                uint64_t idx = (G * mn) / mx;
                uint64_t yv = (uint64_t)(((__uint128_t)mx * f_tbl[idx]) / S);
                Yr[j] = yv;
                if (yv > maxY) maxY = yv;
            }
        }
        uint64_t scale = (maxY + T - 1) / T;
        if (scale == 0) scale = 1;
        for (size_t i = 0; i < sz; i++) {
            uint64_t nv = Y[i] / scale;
            V[i] = nv >= 1 ? nv : 1ULL;
        }
    }

    /* Final exact integer verification */
    uint64_t max_num = 0;
    for (uint32_t r = 0; r < p_ord; r++) {
        const uint64_t *Vr = V + (size_t)r * q;
        const uint64_t *Vrp1 = V + (size_t)((r + 1) & mask_p) * q;
        const uint64_t *Vrm1 = V + (size_t)((r - 1) & mask_p) * q;
        uint32_t ser = se[r], sor = so[r];
        for (uint32_t j = 0; j < q; j++) {
            uint32_t h0 = j >> 1, h1 = h0 + half;
            uint64_t x0, x1;
            if ((j & 1u) == 0) {
                x0 = Vr[h0] + z2 * Vr[(3u * h0 - ser) & mask_w];
                x1 = Vr[h1] + z2 * Vr[(3u * h1 - ser) & mask_w];
            } else {
                x0 = z * (Vrp1[(3u * h0 + 2u) & mask_w] + Vrm1[(h0 + sor) & mask_w]);
                x1 = z * (Vrp1[(3u * h1 + 2u) & mask_w] + Vrm1[(h1 + sor) & mask_w]);
            }
            /* s_l = floor(((10^8 * x_l)^A)^(1/B)) + 1 */
            BigU b0, b1, p0, p1, r0, r1, one, sum, sumB, norm;
            big_from_u64(&one, 1);
            big_from_u64(&b0, x0); big_mul_u64(&b0, 100000000ULL);
            big_pow_big(&p0, &b0, A); big_iroot(&r0, &p0, B); big_add(&r0, &r0, &one);
            big_from_u64(&b1, x1); big_mul_u64(&b1, 100000000ULL);
            big_pow_big(&p1, &b1, A); big_iroot(&r1, &p1, B); big_add(&r1, &r1, &one);
            big_add(&sum, &r0, &r1);
            big_pow_big(&sumB, &sum, B);
            big_iroot(&norm, &sumB, A); big_add(&norm, &norm, &one);
            uint64_t lam = big_div_u64_ceil(&norm, Vr[j]);
            if (lam > max_num) max_num = lam;
        }
    }
    free(f_tbl); free(V); free(Y); free(se); free(so);
    return max_num;
}

/* ===================== L13735 Clause (f) Critical Depth-10 Binary ===================== */

static uint64_t run_b7_crit(int A, int B, uint64_t u, uint64_t v) {
    const uint64_t M = 4096ULL, J = 65536ULL;
    uint32_t *f_tbl = (uint32_t *)malloc((M + 1) * sizeof(uint32_t));
    if (B == 1) {
        BigU JA, JiA, sum, rt;
        big_pow_u64(&JA, J, A);
        for (uint64_t i = 0; i <= M; i++) {
            /* J * i / M = 16 * i */
            big_pow_u64(&JiA, (J * i) / M, A);
            big_add(&sum, &JA, &JiA);
            big_iroot(&rt, &sum, A);
            f_tbl[i] = rt.n ? rt.d[0] : 0u;
        }
    } else {
        /* B == 2: l_i = floor((J^2 * i^A / M^A)^(1/2)), f_i = floor((J^(A-2) * (J + l_i)^2)^(1/A)) */
        BigU J2, MA, Jam2, iA, tmp, l2, rt_f;
        big_pow_u64(&J2, J, 2);
        big_pow_u64(&MA, M, A);
        big_pow_u64(&Jam2, J, A - 2);
        for (uint64_t i = 0; i <= M; i++) {
            big_pow_u64(&iA, i, A);
            big_mul(&tmp, &J2, &iA);
            uint64_t lo = 0, hi = J;
            while (lo < hi) {
                uint64_t mid = lo + (hi - lo + 1) / 2;
                BigU m2, lhs;
                big_pow_u64(&m2, mid, 2);
                big_mul(&lhs, &m2, &MA);
                if (big_cmp(&lhs, &tmp) <= 0) lo = mid;
                else hi = mid - 1;
            }
            uint64_t li = lo;
            big_pow_u64(&l2, J + li, 2);
            big_mul(&tmp, &Jam2, &l2);
            big_iroot(&rt_f, &tmp, A);
            f_tbl[i] = rt_f.n ? rt_f.d[0] : 0u;
        }
    }

    uint64_t u2 = u * u, v2 = v * v, uv = u * v;
    uint64_t *V = NULL, *Y = NULL;
    uint32_t *se = NULL, *so = NULL;
    size_t sz = 0;
    for (int d = 4; d <= 10; d++) {
        uint32_t q = 1u << d, mask_w = q - 1u, half = q >> 1, p_ord = q >> 1, mask_p = p_ord - 1u;
        uint32_t mod_lift = q << 1;
        size_t new_sz = (size_t)p_ord * q;
        uint64_t *newV = (uint64_t *)malloc(new_sz * sizeof(uint64_t));
        if (d == 4) {
            for (size_t i = 0; i < new_sz; i++) newV[i] = 10000000ULL;
        } else {
            uint32_t old_q = q >> 1, old_p = p_ord >> 1;
            for (uint32_t r = 0; r < p_ord; r++) {
                const uint64_t *src = V + (size_t)(r % old_p) * old_q;
                uint64_t *dst = newV + (size_t)r * q;
                memcpy(dst, src, old_q * sizeof(uint64_t));
                memcpy(dst + old_q, src, old_q * sizeof(uint64_t));
            }
            free(V);
        }
        V = newV; sz = new_sz;
        free(Y); Y = (uint64_t *)malloc(sz * sizeof(uint64_t));
        free(se); free(so);
        se = (uint32_t *)malloc(p_ord * sizeof(uint32_t));
        so = (uint32_t *)malloc(p_ord * sizeof(uint32_t));
        uint64_t inv3 = modinv_pow2(3, mod_lift), p3 = 1;
        for (uint32_t e = 0; e < p_ord; e++) {
            se[e] = (uint32_t)(((p3 - 1) >> 1) & mask_w);
            uint64_t p3_inv = (p3 * inv3) & (mod_lift - 1);
            uint64_t num = (1 + mod_lift - p3_inv) & (mod_lift - 1);
            so[e] = (uint32_t)((num >> 1) & mask_w);
            p3 = (p3 * 3) & (mod_lift - 1);
        }

        for (int sw = 0; sw < 60; sw++) {
            uint64_t maxY = 0;
            for (uint32_t r = 0; r < p_ord; r++) {
                const uint64_t *Vr = V + (size_t)r * q;
                const uint64_t *Vrp1 = V + (size_t)((r + 1) & mask_p) * q;
                const uint64_t *Vrm1 = V + (size_t)((r - 1) & mask_p) * q;
                uint64_t *Yr = Y + (size_t)r * q;
                uint32_t ser = se[r], sor = so[r];
                for (uint32_t j = 0; j < q; j++) {
                    uint32_t h0 = j >> 1, h1 = h0 + half;
                    uint64_t x0, x1;
                    if ((j & 1u) == 0) {
                        x0 = v2 * Vr[h0] + u2 * Vr[(3u * h0 - ser) & mask_w];
                        x1 = v2 * Vr[h1] + u2 * Vr[(3u * h1 - ser) & mask_w];
                    } else {
                        x0 = uv * (Vrp1[(3u * h0 + 2u) & mask_w] + Vrm1[(h0 + sor) & mask_w]);
                        x1 = uv * (Vrp1[(3u * h1 + 2u) & mask_w] + Vrm1[(h1 + sor) & mask_w]);
                    }
                    uint64_t mx = x0 >= x1 ? x0 : x1, mn = x0 >= x1 ? x1 : x0;
                    uint64_t idx = (M * mn) / mx;
                    uint64_t yv = (uint64_t)(((__uint128_t)mx * f_tbl[idx]) / J);
                    Yr[j] = yv;
                    if (yv > maxY) maxY = yv;
                }
            }
            for (size_t i = 0; i < sz; i++) {
                uint64_t nv = (uint64_t)(((__uint128_t)10000000ULL * Y[i]) / maxY);
                V[i] = nv >= 1 ? nv : 1ULL;
            }
        }
    }

    /* Final exact verification at d=10 */
    uint32_t q = 1024u, mask_w = 1023u, half = 512u, p_ord = 512u, mask_p = 511u;
    uint64_t P_best = 0;
    BigU scale1e6; big_pow_u64(&scale1e6, 1000000ULL, A);
    for (uint32_t r = 0; r < p_ord; r++) {
        const uint64_t *Vr = V + (size_t)r * q;
        const uint64_t *Vrp1 = V + (size_t)((r + 1) & mask_p) * q;
        const uint64_t *Vrm1 = V + (size_t)((r - 1) & mask_p) * q;
        uint32_t ser = se[r], sor = so[r];
        for (uint32_t j = 0; j < q; j++) {
            uint32_t h0 = j >> 1, h1 = h0 + half;
            uint64_t x0, x1;
            if ((j & 1u) == 0) {
                x0 = v2 * Vr[h0] + u2 * Vr[(3u * h0 - ser) & mask_w];
                x1 = v2 * Vr[h1] + u2 * Vr[(3u * h1 - ser) & mask_w];
            } else {
                x0 = uv * (Vrp1[(3u * h0 + 2u) & mask_w] + Vrm1[(h0 + sor) & mask_w]);
                x1 = uv * (Vrp1[(3u * h1 + 2u) & mask_w] + Vrm1[(h1 + sor) & mask_w]);
            }
            uint64_t vrj = Vr[j];
            /* Quick lower check using P_best before BigU */
            BigU rhs, p0, p1;
            if (B == 1) {
                /* Check if (P_best * vrj)^A >= 10^{6A} * (x0^A + x1^A) */
                big_pow_u64(&p0, x0, A);
                big_pow_u64(&p1, x1, A);
                BigU s; big_add(&s, &p0, &p1);
                big_mul(&rhs, &scale1e6, &s);
            } else {
                BigU b0, b1, r0, r1, two, s;
                big_from_u64(&two, 2);
                big_from_u64(&b0, x0); big_mul_u64(&b0, 1000000ULL);
                big_pow_big(&p0, &b0, A); big_iroot(&r0, &p0, 2);
                big_from_u64(&b1, x1); big_mul_u64(&b1, 1000000ULL);
                big_pow_big(&p1, &b1, A); big_iroot(&r1, &p1, 2);
                big_add(&s, &r0, &r1); big_add(&s, &s, &two);
                big_pow_big(&rhs, &s, 2);
            }
            /* Check P_best first */
            if (P_best > 0) {
                BigU lhs;
                big_from_u64(&lhs, P_best); big_mul_u64(&lhs, vrj);
                big_pow_big(&lhs, &lhs, A);
                if (big_cmp(&lhs, &rhs) >= 0) continue;
            }
            BigU rt, chk;
            big_iroot(&rt, &rhs, A);
            big_pow_big(&chk, &rt, A);
            if (big_cmp(&chk, &rhs) < 0) { BigU one; big_from_u64(&one, 1); big_add(&rt, &rt, &one); }
            uint64_t P_need = big_div_u64_ceil(&rt, vrj);
            if (P_need > P_best) P_best = P_need;
        }
    }
    free(f_tbl); free(V); free(Y); free(se); free(so);
    return P_best;
}

typedef struct {
    int A, B;
    uint64_t u, v, target, out;
} CritJob;

static void *crit_thread(void *arg) {
    CritJob *j = (CritJob *)arg;
    j->out = run_b7_crit(j->A, j->B, j->u, j->v);
    return NULL;
}

/* ===================== L13735 Clause (g) Q=3^d Tilted Perron ===================== */

static uint64_t run_b8_perron(int depth, uint64_t u, uint64_t v, char *out_le_sha) {
    uint32_t Q = 1;
    for (int i = 0; i < depth; i++) Q *= 3u;
    uint32_t Q3 = Q / 3u;
    uint32_t *V = (uint32_t *)malloc(Q * sizeof(uint32_t));
    uint64_t *U = (uint64_t *)malloc(Q * sizeof(uint64_t));
    for (uint32_t r = 0; r < Q; r++) V[r] = 100000000u;

    for (int sw = 0; sw <= 360; sw++) {
        uint64_t maxU = 0;
        for (uint32_t r = 0; r < Q; r++) {
            uint32_t r2 = r + r; if (r2 >= Q) r2 -= Q;
            uint64_t val = v * (uint64_t)V[r2];
            if (r % 3u == 2u) {
                uint32_t base = ((2u * r - 1u) / 3u) % Q3;
                uint32_t m = V[base];
                if (V[base + Q3] > m) m = V[base + Q3];
                if (V[base + 2u * Q3] > m) m = V[base + 2u * Q3];
                val += u * (uint64_t)m;
            }
            U[r] = val;
            if (val > maxU) maxU = val;
        }
        if (sw < 360) {
            for (uint32_t r = 0; r < Q; r++) {
                uint64_t nv = ((__uint128_t)100000000ULL * U[r]) / maxU;
                V[r] = nv >= 1 ? (uint32_t)nv : 1u;
            }
        }
    }
    if (out_le_sha) {
        Sha256Ctx ctx; sha256_init(&ctx);
        uint8_t le[4];
        for (uint32_t r = 0; r < Q; r++) {
            uint32_t val = V[r];
            le[0] = (uint8_t)(val); le[1] = (uint8_t)(val >> 8);
            le[2] = (uint8_t)(val >> 16); le[3] = (uint8_t)(val >> 24);
            sha256_update(&ctx, le, 4);
        }
        sha256_hex(&ctx, out_le_sha);
    }
    uint64_t max_num = 0;
    for (uint32_t r = 0; r < Q; r++) {
        uint64_t den = v * (uint64_t)V[r];
        uint64_t q = (10000000ULL * U[r] + den - 1) / den;
        if (q > max_num) max_num = q;
    }
    free(V); free(U);
    return max_num;
}


static int cmd_b_fast(int nthreads) {
    (void)nthreads;
    int fail = 0;
    /* 1. Clause (c) Fiber Perron */
    const uint64_t mods[5] = {81, 243, 729, 531441, 1594323};
    const uint64_t tgts[5] = {1209364, 1175162, 1156490, 1095865, 1091958};
    char fsha[65];
    for (int i = 0; i < 5; i++) {
        uint64_t g = run_b4_fiber_perron(mods[i], i == 4 ? fsha : NULL);
        int ok = (g == tgts[i]);
        if (i == 4) ok = ok && (strcmp(fsha, "6f354573614d96ceee1d23b5c075cf2f7d25e829850db10ed7d05f65254208c7") == 0);
        printf("b4_fiber mod=%" PRIu64 " got=%" PRIu64 " target=%" PRIu64 " %s\n", mods[i], g, tgts[i], ok ? "PASS" : "FAIL");
        if (!ok) fail = 1;
    }

    /* 2. Clause (c) Non-maximal p-th moments */
    const uint64_t nm_tgts[3][3] = {
        {33337313ULL, 11115104ULL, 3706374ULL},
        {33334921ULL, 11112701ULL, 3704765ULL},
        {33333974ULL, 11111752ULL, 3704132ULL},
    };
    for (int di = 0; di < 3; di++) {
        for (int pi = 0; pi < 3; pi++) {
            uint64_t g = run_b4_nonmax(7 + di, 2 + pi);
            int ok = (g == nm_tgts[di][pi]);
            printf("b4_nonmax d=%d p=%d got=%" PRIu64 " target=%" PRIu64 " %s\n",
                   7 + di, 2 + pi, g, nm_tgts[di][pi], ok ? "PASS" : "FAIL");
            if (!ok) fail = 1;
        }
    }

    /* 3. Clause (e) High-side 9 rational binary rows */
    const struct { int d, A, B; uint64_t z, target; } high9[9] = {
        { 8, 2, 1,  7,   5050625848ULL},
        {10, 2, 1,  8,   6545774662ULL},
        { 8, 2, 1, 10,  10147691552ULL},
        { 8, 5, 2,  6,   3706504765ULL},
        { 8, 5, 3, 20,  40363132045ULL},
        { 8, 5, 4, 50, 253064404345ULL},
        { 8, 7, 4, 11,  12346587357ULL},
        { 8, 7, 4, 18,  32674532640ULL},
        { 8, 9, 5, 11,  12318763744ULL},
    };
    for (int i = 0; i < 9; i++) {
        uint64_t g = run_b6_high_rat(high9[i].d, high9[i].A, high9[i].B, high9[i].z);
        int ok = (g <= high9[i].target);
        printf("b6_high_%d d=%2d k=%d/%d z=%" PRIu64 " got=%" PRIu64 " target=%" PRIu64 " %s\n",
               i, high9[i].d, high9[i].A, high9[i].B, high9[i].z, g, high9[i].target, ok ? "PASS" : "FAIL");
        if (!ok) fail = 1;
    }

    /* 4. Clause (f) Critical 21 depth-10 binary rows (run in parallel) */
    CritJob cjobs[21] = {
        /* 11 High rows (SHA 16365187...) */
        { 3,1,13, 4,  185621472ULL,0}, { 2,1, 9, 2,   87882768ULL,0}, { 2,1, 6, 1,   37500659ULL,0},
        { 2,1, 7, 1,   50493394ULL,0}, { 3,1,25, 8,  693434850ULL,0}, { 4,1,21, 8,  505353386ULL,0},
        { 3,1,27, 8,  794751515ULL,0}, { 2,1,17, 4,  318006105ULL,0}, { 5,2, 7, 2,   54078321ULL,0},
        { 7,2,23, 8,  593865570ULL,0}, { 9,2, 5, 2,   29004875ULL,0},
        /* 4 Low rows */
        { 9,1,16, 9,  337641056ULL,0}, {14,1,49,31, 3363277436ULL,0}, {28,1,11, 8,  185057232ULL,0},
        {34,1, 4, 3,   25008924ULL,0},
        /* 6 extra rows used in 0.252 test */
        {16,1, 8, 5,   89000002ULL,0}, { 8,1,19,10,  461002997ULL,0}, {32,1,13,10,  270335163ULL,0},
        {26,1,39,28, 2305568253ULL,0}, {30,1,49,36, 3697582961ULL,0}, { 4,1,11, 4,  137035726ULL,0},
    };
    pthread_t cths[21];
    for (int i = 0; i < 21; i++) pthread_create(&cths[i], NULL, crit_thread, &cjobs[i]);
    for (int i = 0; i < 21; i++) pthread_join(cths[i], NULL);
    Sha256Ctx hctx; sha256_init(&hctx);
    for (int i = 0; i < 21; i++) {
        int ok = (cjobs[i].out <= cjobs[i].target);
        printf("b7_crit_%02d k=%2d/%d z=%" PRIu64 "/%" PRIu64 " got=%" PRIu64 " <= target=%" PRIu64 " %s\n",
               i, cjobs[i].A, cjobs[i].B, cjobs[i].u, cjobs[i].v, cjobs[i].out, cjobs[i].target, ok ? "PASS" : "FAIL");
        if (!ok) fail = 1;
        if (i < 11) {
            char rec[64];
            int n = snprintf(rec, sizeof(rec), "%s%d,%d,%" PRIu64 ",%" PRIu64 ",%" PRIu64,
                             i ? ";" : "", cjobs[i].A, cjobs[i].B, cjobs[i].u, cjobs[i].v, cjobs[i].target);
            sha256_update(&hctx, rec, (size_t)n);
        }
    }
    char hsha[65]; sha256_hex(&hctx, hsha);
    int hok = (strcmp(hsha, "16365187cdb16a238ea613b662288fa4b228e6a206ba03c5be16ac193473deb0") == 0);
    printf("b7_high_sha %s %s\n", hsha, hok ? "PASS" : "FAIL");
    if (!hok) fail = 1;

    /* 5. Clause (g) Q=3^14 tilted Perron */
    char psha1[65], psha2[65];
    uint64_t p54 = run_b8_perron(14, 5, 4, psha1);
    uint64_t p17_13 = run_b8_perron(13, 17, 16, NULL);
    uint64_t p17_14 = run_b8_perron(14, 17, 16, psha2);
    int pok1 = (p54 == 14186755ULL && strcmp(psha1, "dcec5e0b28a4a38dd690ec47b9a811356097820799668567fcb9e494163bcebe") == 0);
    int pok2 = (p17_13 == 13546874ULL);
    int pok3 = (p17_14 == 13545082ULL && strcmp(psha2, "34911d1efa05da52e7ea4b1e2140003a14729dcc7489f3e3cf277e55e852bb97") == 0);
    printf("b8_perron_5_4_d14 got=%" PRIu64 " sha=%s %s\n", p54, psha1, pok1 ? "PASS" : "FAIL");
    printf("b8_perron_17_16_d13 got=%" PRIu64 " target=13546874 %s\n", p17_13, pok2 ? "PASS" : "FAIL");
    printf("b8_perron_17_16_d14 got=%" PRIu64 " sha=%s %s\n", p17_14, psha2, pok3 ? "PASS" : "FAIL");
    if (!pok1 || !pok2 || !pok3) fail = 1;
    fflush(stdout);
    return fail;
}

static int cmd_b_b3_d7(int nthreads) {
    (void)nthreads;
    int fail = 0;
    const int sw7[] = {36, 35, 32, 25, 26};
    /* 4 Clause (d) rows + 11 Clause (e) rows (overlap on (3,36/100) and (4,40/100), 13 distinct) */
    B3GlobalJob jobs[13] = {
        /* Clause (d) rows 0..3 */
        {2, 1, 7,  7, 25, 1000000000u, sw7, 0}, /* 0: (2, .28) M=1e9 -> 60726752 */
        {5, 2, 7, 33,100, 1000000000u, sw7, 0}, /* 1: (5/2, .33) M=1e9 -> 53140406 */
        {3, 1, 7,  9, 25,   10000000u, sw7, 0}, /* 2: (3, .36) M=1e7 -> 48906390 */
        {4, 1, 7,  2,  5,   10000000u, sw7, 0}, /* 3: (4, .40) M=1e7 -> 44164118 */
        /* remaining 9 Clause (e) rows (all M=1e7) */
        {2, 1, 7, 17, 50,   10000000u, sw7, 0}, /* 4: (2, .34) -> 58281688 */
        {2, 1, 7,  9, 25,   10000000u, sw7, 0}, /* 5: (2, .36) -> 58028069 */
        {2, 1, 7, 19, 50,   10000000u, sw7, 0}, /* 6: (2, .38) -> 57893320 */
        {2, 1, 7, 21, 50,   10000000u, sw7, 0}, /* 7: (2, .42) -> 57783993 */
        {3, 1, 7,  3,  8,   10000000u, sw7, 0}, /* 8: (3, .375) -> 48439554 */
        {3, 1, 7, 39,100,   10000000u, sw7, 0}, /* 9: (3, .39) -> 48278876 */
        {3, 1, 7, 21, 50,   10000000u, sw7, 0}, /* 10: (3, .42) -> 48149821 */
        {4, 1, 7, 41,100,   10000000u, sw7, 0}, /* 11: (4, .41) -> 44034756 */
        {4, 1, 7, 21, 50,   10000000u, sw7, 0}, /* 12: (4, .42) -> 43976352 */
    };
    pthread_t ths[13];
    for (int i = 0; i < 13; i++) pthread_create(&ths[i], NULL, b3_global_thread, &jobs[i]);
    for (int i = 0; i < 13; i++) pthread_join(ths[i], NULL);

    char s5[128], sha5[65];
    int n5 = snprintf(s5, sizeof(s5), "%" PRIu64 " %" PRIu64 " %" PRIu64 " %" PRIu64 "\n",
                      jobs[0].out, jobs[1].out, jobs[2].out, jobs[3].out);
    Sha256Ctx c5; sha256_init(&c5); sha256_update(&c5, s5, (size_t)n5); sha256_hex(&c5, sha5);
    int ok5 = (strcmp(sha5, "2add43f08a3b443778ec548fcd4cbcf5c09051eabab77d0b71b6860accb8afce") == 0);
    printf("b5_b3_4 %.*s sha=%s %s\n", n5 - 1, s5, sha5, ok5 ? "PASS" : "FAIL");
    if (!ok5) fail = 1;

    char s6[256], sha6[65];
    int n6 = snprintf(s6, sizeof(s6),
                      "%" PRIu64 " %" PRIu64 " %" PRIu64 " %" PRIu64 " %" PRIu64 " %" PRIu64
                      " %" PRIu64 " %" PRIu64 " %" PRIu64 " %" PRIu64 " %" PRIu64 "\n",
                      jobs[4].out, jobs[5].out, jobs[6].out, jobs[7].out,
                      jobs[2].out, jobs[8].out, jobs[9].out, jobs[10].out,
                      jobs[3].out, jobs[11].out, jobs[12].out);
    Sha256Ctx c6; sha256_init(&c6); sha256_update(&c6, s6, (size_t)n6); sha256_hex(&c6, sha6);
    int ok6 = (strcmp(sha6, "e661e62ef1887532371fd65442110b0d67d872fadc6a02d3cdabb6569c4e0a32") == 0);
    printf("b6_b3_11 %.*s sha=%s %s\n", n6 - 1, s6, sha6, ok6 ? "PASS" : "FAIL");
    if (!ok6) fail = 1;
    fflush(stdout);
    return fail;
}


int main(int argc, char **argv) {
    const char *mode = (argc >= 2) ? argv[1] : "all";
    int nthreads = (argc >= 3) ? atoi(argv[2]) : 12;
    if (nthreads < 1) nthreads = 1;
    if (nthreads > 18) nthreads = 18;

    int fail = 0;
    if (strcmp(mode, "fast") == 0 || strcmp(mode, "all") == 0) fail |= cmd_b_fast(nthreads);
    if (strcmp(mode, "b3_d7") == 0 || strcmp(mode, "all") == 0) fail |= cmd_b_b3_d7(nthreads);
    return fail;
}
