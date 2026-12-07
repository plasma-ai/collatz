#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>

/*
 * Fast exact C census for ge_bin_cut_tests.md:
 * Exact disjoint-cut verification via zero-RAM DFS for:
 *   - L9960 ({110, 101}, Q=8, p=9, guards {1, 3} mod 8) for j = 16..30
 *   - GE_bin (L9400, {1101110, 1110110}, Q=128, p=243, guards {39, 91} mod 128) for j = 14..28
 *     using exact 256-bit arithmetic.
 * (MITM censuses for Test 2 |V_j|/E(V_j) and Test 1 F_j live in ge_bin_mitm.c and ge_bin_fj_mitm.c.)
 */

/* ===== Part 1A: L9960 exact DFS disjoint cuts (__uint128_t, exact up to j <= 40) ===== */
static __uint128_t l9960_pow9[42];
static int l9960_target_j;
static uint64_t l9960_hits;
static int l9960_max_extra;

static void dfs_l9960(int d, __uint128_t x_cur) {
    if (d == l9960_target_j) {
        // Test how many MORE blocks x_cur follows!
        __uint128_t x = x_cur;
        int extra = 0;
        while (extra < l9960_target_j) {
            unsigned r = (unsigned)(x & 7);
            if (r == 3) {
                x = (9 * x + 5) >> 3;
            } else if (r == 1) {
                x = (9 * x + 7) >> 3;
            } else {
                break;
            }
            extra++;
        }
        if (extra > l9960_max_extra) l9960_max_extra = extra;
        if (extra >= l9960_target_j) l9960_hits++;
        return;
    }
    // Since 9^d == 1 (mod 8) for ALL d >= 0, adding t * 8^d to x_0 adds t * 9^d == t (mod 8) to x_cur!
    unsigned r = (unsigned)(x_cur & 7);
    // Branch 0: guard 3, map (9x + 5)/8
    unsigned t0 = (3 - r) & 7;
    __uint128_t x0 = x_cur + (__uint128_t)t0 * l9960_pow9[d];
    dfs_l9960(d + 1, (9 * x0 + 5) >> 3);
    // Branch 1: guard 1, map (9x + 7)/8
    unsigned t1 = (1 - r) & 7;
    __uint128_t x1 = x_cur + (__uint128_t)t1 * l9960_pow9[d];
    dfs_l9960(d + 1, (9 * x1 + 7) >> 3);
}

/* ===== Part 1B: GE_bin (L9400) exact DFS disjoint cuts (exact 256-bit uint64_t[4], exact up to j <= 32) ===== */
typedef struct { uint64_t w[4]; } u256;

static inline u256 u256_zero(void) { u256 r = {{0,0,0,0}}; return r; }
static inline u256 u256_from64(uint64_t v) { u256 r = {{v,0,0,0}}; return r; }

static inline u256 u256_add_mul_u64(u256 a, u256 b, uint64_t m) {
    // Returns a + b * m
    u256 r;
    __uint128_t carry = 0;
    for (int i = 0; i < 4; i++) {
        __uint128_t s = (__uint128_t)a.w[i] + (__uint128_t)b.w[i] * m + carry;
        r.w[i] = (uint64_t)s;
        carry = s >> 64;
    }
    return r;
}

static inline u256 u256_mul243_add_shr7(u256 a, uint64_t c) {
    // Returns (243 * a + c) >> 7
    uint64_t tmp[5];
    __uint128_t carry = c;
    for (int i = 0; i < 4; i++) {
        __uint128_t s = (__uint128_t)a.w[i] * 243 + carry;
        tmp[i] = (uint64_t)s;
        carry = s >> 64;
    }
    tmp[4] = (uint64_t)carry;
    u256 r;
    for (int i = 0; i < 4; i++) {
        r.w[i] = (tmp[i] >> 7) | (tmp[i + 1] << 57);
    }
    return r;
}

static u256 ge_pow243[34];
static unsigned ge_inv243_pow[34]; // (243^d)^{-1} mod 128
static int ge_target_j;
static uint64_t ge_hits;
static int ge_max_extra;

static void dfs_gebin(int d, u256 x_cur) {
    if (d == ge_target_j) {
        u256 x = x_cur;
        int extra = 0;
        while (extra < ge_target_j) {
            unsigned r = (unsigned)(x.w[0] & 127);
            if (r == 39) {
                x = u256_mul243_add_shr7(x, 251);
            } else if (r == 91) {
                x = u256_mul243_add_shr7(x, 287);
            } else {
                break;
            }
            extra++;
        }
        if (extra > ge_max_extra) ge_max_extra = extra;
        if (extra >= ge_target_j) ge_hits++;
        return;
    }
    unsigned r = (unsigned)(x_cur.w[0] & 127);
    unsigned inv = ge_inv243_pow[d];
    // Branch 0: guard 39, map (243x + 251)/128
    unsigned t0 = ((39 - r) * inv) & 127;
    u256 x0 = u256_add_mul_u64(x_cur, ge_pow243[d], t0);
    dfs_gebin(d + 1, u256_mul243_add_shr7(x0, 251));
    // Branch 1: guard 91, map (243x + 287)/128
    unsigned t1 = ((91 - r) * inv) & 127;
    u256 x1 = u256_add_mul_u64(x_cur, ge_pow243[d], t1);
    dfs_gebin(d + 1, u256_mul243_add_shr7(x1, 287));
}

int main(void) {
    l9960_pow9[0] = 1;
    for (int i = 1; i <= 40; i++) l9960_pow9[i] = l9960_pow9[i - 1] * 9;

    ge_pow243[0] = u256_from64(1);
    // Compute inv(243) mod 128: 243 == 115 (mod 128); 115 * 19 = 2185 = 17*128 + 9... let's find by loop
    unsigned inv243 = 0;
    for (unsigned u = 1; u < 128; u += 2) {
        if ((243 * u) % 128 == 1) { inv243 = u; break; }
    }
    ge_inv243_pow[0] = 1;
    for (int i = 1; i <= 32; i++) {
        ge_pow243[i] = u256_add_mul_u64(u256_zero(), ge_pow243[i - 1], 243);
        ge_inv243_pow[i] = (ge_inv243_pow[i - 1] * inv243) & 127;
    }

    printf("=== Exact Disjoint-Cut Census: L9960 ({110, 101}) ===\n");
    for (int j = 16; j <= 30; j++) {
        l9960_target_j = j;
        l9960_hits = 0;
        l9960_max_extra = 0;
        clock_t t0 = clock();
        dfs_l9960(0, 0);
        double dt = (double)(clock() - t0) / CLOCKS_PER_SEC;
        printf("  L9960 j=%2d (2^%d leaves): hits=%llu, max_extra_blocks=%2d (need %2d) [%.3fs]\n",
               j, j, (unsigned long long)l9960_hits, l9960_max_extra, j, dt);
        fflush(stdout);
    }

    printf("\n=== Exact Disjoint-Cut Census: GE_bin (L9400, {1101110, 1110110}) ===\n");
    for (int j = 14; j <= 28; j++) {
        ge_target_j = j;
        ge_hits = 0;
        ge_max_extra = 0;
        clock_t t0 = clock();
        dfs_gebin(0, u256_zero());
        double dt = (double)(clock() - t0) / CLOCKS_PER_SEC;
        printf("  GE_bin j=%2d (2^%d leaves): hits=%llu, max_extra_blocks=%2d (need %2d) [%.3fs]\n",
               j, j, (unsigned long long)ge_hits, ge_max_extra, j, dt);
        fflush(stdout);
    }
    return 0;
}
