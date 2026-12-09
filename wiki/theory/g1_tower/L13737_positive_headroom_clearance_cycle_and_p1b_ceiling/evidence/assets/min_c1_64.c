/* Exhaustive exact 128-bit verifier for min C_1(64) on x <= 2^35 (L13737(b2)).
 *
 * Every x in C_1(64) satisfies 5 * d_0 >= Q_0 >= 64 => d_0 >= 13, so
 * x = 2^13 * m - 1 with m >= 1. Scanning 1 <= m <= 2^22 is 100% exhaustive
 * over all positive integers x <= 2^35 - 1 = 34,359,738,367.
 */

#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef unsigned __int128 u128;

#define CACHE_BITS 25
#define CACHE_SZ (1ULL << CACHE_BITS)
#define UNK (-30000)
#define MAX_PATH 8192

static int16_t *d3_cache = NULL;
static u128 path_x[MAX_PATH];
static int path_a[MAX_PATH];

static inline int v2_u128(u128 n) {
    uint64_t lo = (uint64_t)n;
    if (lo != 0) {
        return __builtin_ctzll(lo);
    }
    return 64 + __builtin_ctzll((uint64_t)(n >> 64));
}

static int compute_d3(u128 start) {
    int len = 0;
    u128 cur = start;
    int tail = 0;
    for (;;) {
        if (cur < CACHE_SZ && d3_cache[(uint64_t)cur] != UNK) {
            tail = d3_cache[(uint64_t)cur];
            break;
        }
        if (len >= MAX_PATH) {
            fprintf(stderr, "path buffer overflow\n");
            exit(2);
        }
        int a = (cur & 1U) ? v2_u128(cur + 1) : 0;
        path_x[len] = cur;
        path_a[len] = a;
        len++;
        if (cur & 1U) {
            if (cur > ((u128)-1 - 1) / 3) {
                fprintf(stderr, "u128 overflow\n");
                exit(3);
            }
            cur = (3 * cur + 1) >> 1;
        } else {
            cur >>= 1;
        }
    }
    int val = tail;
    for (int i = len - 1; i >= 0; i--) {
        int cand = 3 * path_a[i];
        int nv = val - 2;
        val = (cand > nv) ? cand : nv;
        if (path_x[i] < CACHE_SZ) {
            d3_cache[(uint64_t)path_x[i]] = (int16_t)val;
        }
    }
    return val;
}

int main(void) {
    d3_cache = (int16_t *)malloc(CACHE_SZ * sizeof(int16_t));
    if (!d3_cache) {
        fprintf(stderr, "malloc failed\n");
        return 4;
    }
    for (uint64_t i = 0; i < CACHE_SZ; i++) {
        d3_cache[i] = UNK;
    }
    d3_cache[1] = 3;
    d3_cache[2] = 1;

    const uint64_t mmax = 1ULL << 22;
    uint64_t n_c1 = 0;
    uint64_t n_c2 = 0;
    uint64_t min_c1 = 0;
    int witness_d0 = 0;
    int witness_g0 = 0;
    int witness_d1 = 0;
    int witness_q0 = 0;
    int witness_q1 = 0;

    u128 pow3[40];
    pow3[0] = 1;
    for (int i = 1; i < 40; i++) {
        pow3[i] = pow3[i - 1] * 3;
    }

    for (uint64_t m = 1; m <= mmax; m++) {
        int tz = __builtin_ctzll(m);
        int d0 = 13 + tz;
        uint64_t m_odd = m >> tz;
        u128 x_e0 = pow3[d0] * (u128)m_odd - 1;
        int q0 = compute_d3(x_e0);
        if (q0 >= 64 && q0 <= 5 * d0) {
            uint64_t x = (m << 13) - 1;
            n_c1++;
            if (min_c1 == 0) {
                min_c1 = x;
            }
            int g0 = 0;
            int d1 = 0;
            u128 tmp = x_e0;
            for (;;) {
                if (tmp & 1U) {
                    tmp = (3 * tmp + 1) >> 1;
                } else {
                    tmp >>= 1;
                }
                g0++;
                if (tmp & 1U) {
                    int a = v2_u128(tmp + 1);
                    if (3 * a - 2 * g0 == q0) {
                        d1 = a;
                        break;
                    }
                }
            }
            u128 x_e1 = tmp;
            for (int j = 0; j < d1; j++) {
                x_e1 = (3 * x_e1 + 1) >> 1;
            }
            int q1 = compute_d3(x_e1);
            if (q1 >= 64 && q1 <= 5 * d1) {
                n_c2++;
            }
            if (n_c1 == 1) {
                witness_d0 = d0;
                witness_g0 = g0;
                witness_d1 = d1;
                witness_q0 = q0;
                witness_q1 = q1;
            }
        }
    }

    printf("C1_COUNT=%" PRIu64 " C2_COUNT=%" PRIu64 " MIN_C1=%" PRIu64
           " D0=%d G0=%d D1=%d Q0=%d Q1=%d\n",
           n_c1, n_c2, min_c1, witness_d0, witness_g0, witness_d1,
           witness_q0, witness_q1);
    free(d3_cache);
    return 0;
}
