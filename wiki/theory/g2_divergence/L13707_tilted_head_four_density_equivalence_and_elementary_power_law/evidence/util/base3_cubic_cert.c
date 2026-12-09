/* Exact-integer zero-float Base-3 cubic (l^3) gap-operator certifier for L13707(b).
 *
 * Certifies an upper bound Lambda on the l^3 spectral norm of the reversed-gap
 * Markov recurrence X_a = 2^(-g) (1 + 3 X_(a-1)) mod 3^a with geometric gap law
 * P(g = j) = (1 - y) y^(j - 1), y = u / v = 37 / 100. Every averaging step,
 * tail truncation, three-way l^3 norm, and final componentwise ratio rounds
 * strictly upward in exact integer arithmetic (zero floating-point operations).
 *
 * Usage:
 *   base3_cubic_cert [d_max [nthreads]]
 * Default: d_max = 8 (prints 48372880 in units of 10^-8), nthreads = 10.
 */

#include <inttypes.h>
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void build_cubic_tables(uint64_t D, uint32_t **J_out, uint32_t **K_out) {
    /* J[i] = ceil(i^3 / D^2) for 0 <= i <= D (so J[i]/D >= (i/D)^3). */
    uint32_t *J = (uint32_t *)malloc((D + 1) * sizeof(uint32_t));
    if (!J) exit(2);
    __uint128_t D2 = (__uint128_t)D * D;
    for (uint64_t i = 0; i <= D; i++) {
        __uint128_t i3 = (__uint128_t)i * i * i;
        J[i] = (uint32_t)((i3 + D2 - 1) / D2);
    }
    /* K[t] = ceil((t * D^2)^(1/3)) for 0 <= t <= 3 * J[D] (so K[t]/D >= (t/D)^(1/3)). */
    uint64_t max_t = 3ULL * J[D];
    uint32_t *K = (uint32_t *)malloc((max_t + 1) * sizeof(uint32_t));
    if (!K) exit(2);
    uint64_t k = 0;
    __uint128_t k3 = 0;
    for (uint64_t t = 0; t <= max_t; t++) {
        __uint128_t rhs = (__uint128_t)t * D2;
        while (k3 < rhs) {
            k++;
            k3 = (__uint128_t)k * k * k;
        }
        K[t] = (uint32_t)k;
    }
    *J_out = J;
    *K_out = K;
}

typedef struct {
    uint32_t Q, P, mod3Q, h0, M;
    uint64_t u, v;
    uint64_t D_rat;
    const uint32_t *J_rat;
    const uint32_t *K_rat;
    const uint32_t *V;
    uint32_t *T;
    const uint32_t *pow2;
    const uint32_t *w_of_even_i;
    const int32_t *ind2;
    int tile_start, tile_end, n_tiles, tile_w;
} B3Task;

static inline uint32_t cubic_norm_up(uint64_t x0, uint64_t x1, uint64_t x2,
                                     uint64_t D, const uint32_t *J, const uint32_t *K) {
    uint64_t m = x0 > x1 ? x0 : x1;
    if (x2 > m) m = x2;
    if (m == 0) return 0;
    uint64_t i0 = (D * x0 + m - 1) / m;
    uint64_t i1 = (D * x1 + m - 1) / m;
    uint64_t i2 = (D * x2 + m - 1) / m;
    uint64_t s = (uint64_t)J[i0] + (uint64_t)J[i1] + (uint64_t)J[i2];
    __uint128_t val = ((__uint128_t)m * K[s] + D - 1) / D;
    if (val > 4000000000ULL) {
        fprintf(stderr, "cubic_norm_up uint32 overflow\n");
        exit(3);
    }
    return (uint32_t)val;
}

static void *b3_worker(void *arg) {
    B3Task *tk = (B3Task *)arg;
    uint32_t Q = tk->Q, P = tk->P, mod3Q = tk->mod3Q, h0 = tk->h0, M = tk->M;
    uint64_t u = tk->u, v = tk->v, vu = v - u;
    const uint32_t *V = tk->V;
    uint32_t *T = tk->T;
    const uint32_t *pow2 = tk->pow2;
    const uint32_t *w_even = tk->w_of_even_i;
    const int32_t *ind2 = tk->ind2;

    uint32_t n_store = (uint32_t)tk->tile_w + h0;
    uint32_t *E_buf = (uint32_t *)malloc((size_t)n_store * P * sizeof(uint32_t));
    uint32_t *E_tmp = (uint32_t *)malloc((size_t)P * sizeof(uint32_t));
    uint32_t *E_cur = (uint32_t *)malloc((size_t)P * sizeof(uint32_t));
    uint32_t *Z = (uint32_t *)malloc((size_t)mod3Q * sizeof(uint32_t));
    if (!E_buf || !E_tmp || !E_cur || !Z) exit(2);

    for (int tile = tk->tile_start; tile < tk->tile_end; tile++) {
        int a = tile * tk->tile_w;
        int b = a + tk->tile_w;
        if (b > (int)P) b = (int)P;
        int t_lo = a - (int)h0 - 1;
        int t_hi = b - 1 + (int)h0;

        for (uint32_t i = 0; i < P; i++) E_cur[i] = M;

        for (int t = t_hi - 1; t >= t_lo; t--) {
            uint32_t r_next = (uint32_t)(((t + 1) % (int)P + (int)P) % (int)P);
            const uint32_t *Vr = V + (size_t)r_next * Q;
            for (uint32_t i = 0; i < P; i++) {
                uint32_t ip1 = (i + 1u == P) ? 0u : (i + 1u);
                uint64_t bval = (ip1 & 1u) ? 0ULL : (uint64_t)Vr[w_even[ip1]];
                uint64_t num = vu * bval + u * (uint64_t)E_cur[ip1];
                E_tmp[i] = (uint32_t)((num + v - 1) / v);
            }
            memcpy(E_cur, E_tmp, (size_t)P * sizeof(uint32_t));
            if (t <= b - 2) {
                memcpy(E_buf + (size_t)(t - t_lo) * P, E_cur, (size_t)P * sizeof(uint32_t));
            }
        }

        for (uint32_t x = 0; x < mod3Q; x++) Z[x] = M;
        for (int t = a - (int)h0; t <= b - 1; t++) {
            int tm1 = t - 1;
            const uint32_t *E_prev = E_buf + (size_t)(tm1 - t_lo) * P;
            uint32_t r_prev = (uint32_t)((tm1 % (int)P + (int)P) % (int)P);
            uint32_t p2t = pow2[r_prev];
            for (uint32_t x = 0; x < mod3Q; x++) {
                uint32_t s = p2t + x;
                if (s >= mod3Q) s -= mod3Q;
                int32_t id = ind2[s];
                uint64_t aval = (id >= 0) ? (uint64_t)E_prev[id] : 0ULL;
                uint64_t num = vu * aval + u * (uint64_t)Z[x];
                Z[x] = (uint32_t)((num + v - 1) / v);
            }
            if (t >= a) {
                uint32_t *Tr = T + (size_t)t * Q;
                for (uint32_t w = 0; w < Q; w++) {
                    Tr[w] = cubic_norm_up(Z[w], Z[w + Q], Z[w + 2u * Q],
                                          tk->D_rat, tk->J_rat, tk->K_rat);
                }
            }
        }
    }

    free(E_buf);
    free(E_tmp);
    free(E_cur);
    free(Z);
    return NULL;
}

static uint64_t run_base3_cubic(int d_max, uint64_t u, uint64_t v,
                                uint32_t M, uint32_t h0, uint64_t D_rat,
                                const int *sweeps, int nthreads) {
    uint32_t *J_rat = NULL, *K_rat = NULL;
    build_cubic_tables(D_rat, &J_rat, &K_rat);

    uint32_t *V = NULL, *T = NULL;
    uint32_t Q = 1;
    size_t sz = 0;
    for (int d = 3; d <= d_max; d++) {
        Q = 1;
        for (int i = 0; i < d; i++) Q *= 3u;
        uint32_t P = 2u * Q;
        uint32_t mod3Q = 3u * Q;
        size_t new_sz = (size_t)P * Q;
        uint32_t *newV = (uint32_t *)malloc(new_sz * sizeof(uint32_t));
        if (!newV) exit(2);
        if (d == 3) {
            for (size_t i = 0; i < new_sz; i++) newV[i] = M;
        } else {
            uint32_t oldQ = Q / 3u;
            uint32_t oldP = P / 3u;
            for (uint32_t r = 0; r < P; r++) {
                const uint32_t *src = V + (size_t)(r % oldP) * oldQ;
                uint32_t *dst = newV + (size_t)r * Q;
                memcpy(dst, src, oldQ * sizeof(uint32_t));
                memcpy(dst + oldQ, src, oldQ * sizeof(uint32_t));
                memcpy(dst + 2u * oldQ, src, oldQ * sizeof(uint32_t));
            }
            free(V);
        }
        V = newV;
        sz = new_sz;
        free(T);
        T = (uint32_t *)malloc(sz * sizeof(uint32_t));
        if (!T) exit(2);

        uint32_t *pow2 = (uint32_t *)malloc(P * sizeof(uint32_t));
        uint32_t *w_even = (uint32_t *)malloc(P * sizeof(uint32_t));
        int32_t *ind2 = (int32_t *)malloc(mod3Q * sizeof(int32_t));
        if (!pow2 || !w_even || !ind2) exit(2);
        for (uint32_t x = 0; x < mod3Q; x++) ind2[x] = -1;
        uint32_t p2 = 1;
        for (uint32_t i = 0; i < P; i++) {
            pow2[i] = p2;
            ind2[p2] = (int32_t)i;
            w_even[i] = (i & 1u) ? 0u : ((p2 - 1u) / 3u);
            p2 = (2u * p2) % mod3Q;
        }

        int tile_w = (int)(P / 8u);
        if (tile_w > 128) tile_w = 128;
        if (tile_w < 8) tile_w = 8;
        int n_tiles = ((int)P + tile_w - 1) / tile_w;
        int nt = nthreads;
        if (nt > n_tiles) nt = n_tiles;
        pthread_t *ths = (pthread_t *)malloc(nt * sizeof(pthread_t));
        B3Task *tasks = (B3Task *)malloc(nt * sizeof(B3Task));
        if (!ths || !tasks) exit(2);

        int nsw = sweeps[d - 3];
        for (int sw = 0; sw < nsw; sw++) {
            for (int ti = 0; ti < nt; ti++) {
                tasks[ti] = (B3Task){Q, P, mod3Q, h0, M, u, v, D_rat,
                                     J_rat, K_rat, V, T, pow2, w_even, ind2,
                                     (ti * n_tiles) / nt, ((ti + 1) * n_tiles) / nt,
                                     n_tiles, tile_w};
                pthread_create(&ths[ti], NULL, b3_worker, &tasks[ti]);
            }
            for (int ti = 0; ti < nt; ti++) pthread_join(ths[ti], NULL);

            uint32_t maxT = 0;
            for (size_t i = 0; i < sz; i++) if (T[i] > maxT) maxT = T[i];
            for (size_t i = 0; i < sz; i++) {
                uint64_t nv = (uint64_t)(((__uint128_t)M * T[i]) / maxT);
                V[i] = nv >= 1 ? (uint32_t)nv : 1u;
            }
        }
        if (d == d_max) {
            for (int ti = 0; ti < nt; ti++) {
                tasks[ti] = (B3Task){Q, P, mod3Q, h0, M, u, v, D_rat,
                                     J_rat, K_rat, V, T, pow2, w_even, ind2,
                                     (ti * n_tiles) / nt, ((ti + 1) * n_tiles) / nt,
                                     n_tiles, tile_w};
                pthread_create(&ths[ti], NULL, b3_worker, &tasks[ti]);
            }
            for (int ti = 0; ti < nt; ti++) pthread_join(ths[ti], NULL);
        }
        free(ths);
        free(tasks);
        free(pow2);
        free(w_even);
        free(ind2);
    }

    uint64_t max_num = 0;
    for (size_t i = 0; i < sz; i++) {
        uint64_t q = ((__uint128_t)100000000ULL * T[i] + V[i] - 1) / V[i];
        if (q > max_num) max_num = q;
    }
    free(V);
    free(T);
    free(J_rat);
    free(K_rat);
    return max_num;
}

int main(int argc, char **argv) {
    int d_max = (argc >= 2) ? atoi(argv[1]) : 8;
    int nthreads = (argc >= 3) ? atoi(argv[2]) : 10;
    if (d_max < 3 || d_max > 8) {
        fprintf(stderr, "d_max must be in [3, 8]\n");
        return 1;
    }
    if (nthreads < 1) nthreads = 1;
    if (nthreads > 16) nthreads = 16;
    const int sw[] = {23, 16, 14, 24, 34, 18};
    uint64_t res = run_base3_cubic(d_max, 37, 100, 100000000u, 27u, 262144ULL, sw, nthreads);
    printf("%" PRIu64 "\n", res);
    return 0;
}
