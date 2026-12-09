/*
 * m11_exact_cert.c -- Standalone zero-float exact-integer exhaustive certifier
 * for L13719(d), proving M_11 = 3,118,956,667,413,107,126,283 via exact two-move
 * backward cutoff 326,629,611,646 and 438,710,165 branch-and-bound nodes.
 *
 * Build: cc -std=c11 -O3 -Wall -Wextra m11_exact_cert.c -o m11_exact_cert
 */

#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef uint64_t U;
typedef __uint128_t W;
typedef struct { U l, h; } I;
typedef struct { I *p; size_t n, cap; } Set;

static W P[24], B[12], L[12][24];
static U nodes;

static U fit(W x) {
    if (x > UINT64_MAX) exit(2);
    return (U)x;
}

static W up(W x, W y) { return x / y + (x % y != 0); }
static W left(W x) { return x <= 44 ? 1 : (x - 37) / 8; }

static int depth(W v) {
    U h = (U)(v >> 64);
    if (!v) exit(2);
    return (h ? 127 - __builtin_clzll(h) : 63 - __builtin_clzll((U)v)) / 3;
}

static I pay(I x, U c) {
    return (I){fit(left((W)c * x.l)), fit(((W)c * x.h + 44) / 8)};
}

static void put(Set *s, I x) {
    if (s->n == s->cap) {
        s->cap = s->cap ? 2 * s->cap : 32;
        s->p = (I *)realloc(s->p, s->cap * sizeof(I));
        if (!s->p) exit(2);
    }
    s->p[s->n++] = x;
}

static int cmp(const void *a, const void *b) {
    U l = ((const I *)a)->l, r = ((const I *)b)->l;
    return (l > r) - (l < r);
}

static void merge(Set *s) {
    qsort(s->p, s->n, sizeof(I), cmp);
    size_t n = 0;
    for (size_t i = 0; i < s->n; i++) {
        I x = s->p[i];
        if (n && x.l <= (W)s->p[n - 1].h + 1) {
            if (x.h > s->p[n - 1].h) s->p[n - 1].h = x.h;
        } else {
            s->p[n++] = x;
        }
    }
    s->n = n;
}

static W two_move_cutoff(W target) {
    W best = (W)1 << 39;
    for (int f = 0; f <= 14; f++) {
        for (int g = 0; g <= 23; g++) {
            W D = (W)8 << (3 * g), y = D * up(target, P[g]);
            for (U c = 9; c <= 81; c *= 3) {
                W K = c * P[f], inv = 1;
                for (int i = 1; i < 128; i *= 2) inv *= 2 - K * inv;
                for (int d = -44; d <= 44; d++) {
                    W t = up(y - (W)(int64_t)d, K);
                    if (!t) t = 1;
                    t += (-(W)(int64_t)d * inv - t) & (D - 1);
                    W nv = t << (3 * f + 3);
                    W x = nv <= 44 ? 1 : up(nv - 44, 81);
                    if (x < best) best = x;
                }
            }
        }
    }
    if (best != 326629611646ULL) exit(2);
    return best;
}

static void last_move(W l, W h) {
    nodes++;
    if (h >> 75) exit(2);
    for (U c = 9; c <= 81; c *= 3) {
        W a = left(c * l), b = (c * h + 44) / 8;
        int f = depth(b ^ (a - 1));
        if (f > 23) exit(2);
        if ((b >> (3 * f)) * P[f] >= B[11]) exit(1);
    }
}

static void visit(int j, I x) {
    nodes++;
    for (U c = 9; c <= 81; c *= 3) {
        I y = pay(x, c);
        int n = depth(y.h ^ (y.l - 1));
        if ((W)(y.h >> (3 * n)) * P[n] < B[j]) continue;
        for (int f = 0; f <= n; f++) {
            U d = (U)1 << (3 * f), h = y.h / d;
            W a = up(y.l, d);
            if (a < L[j][f]) a = L[j][f];
            if (a > h) continue;
            if (!f) {
                if (j == 10) last_move(a, h);
                else visit(j + 1, (I){(U)a, h});
            } else {
                for (U t = (U)a; t <= h; t++) {
                    W z = (W)t * P[f];
                    if (j == 10) last_move(z, z);
                    else {
                        U u = fit(z);
                        visit(j + 1, (I){u, u});
                    }
                }
            }
        }
    }
}

int main(void) {
    W V = (W)3118956667413107126ULL * 1000 + 283, x = 1;
    const int dd[] = {-25, 41, -12, 20, 41, 3, 30, -13, 15, -23, -24};
    const int ff[] = {0, 0, 2, 3, 1, 3, 1, 4, 1, 1, 4};
    P[0] = 1;
    for (int i = 1; i < 24; i++) P[i] = 27 * P[i - 1];
    for (int i = 0; i < 11; i++) {
        W nv = 81 * x + (W)(int64_t)dd[i], m = (W)8 << (3 * ff[i]);
        if (abs(dd[i]) > 44 || nv % m) exit(2);
        x = (nv / m) * P[ff[i]];
    }
    if (x != V) exit(2);
    B[11] = V + 1;
    for (int j = 11; j >= 8; j--) {
        W m = B[j];
        for (int f = 0; f < 24; f++) {
            W q = up(B[j], P[f]);
            L[j][f] = q;
            W t = q << (3 * f);
            if (t < m) m = t;
        }
        B[j - 1] = (j == 10) ? two_move_cutoff(V + 1) : (8 * m <= 44 ? 1 : up(8 * m - 44, 81));
    }
    Set r = {0, 0, 0};
    put(&r, (I){1, 1});
    for (int j = 1; j <= 7; j++) {
        Set p = {0, 0, 0}, s = {0, 0, 0};
        for (size_t i = 0; i < r.n; i++) {
            for (U c = 9; c <= 81; c *= 3) put(&p, pay(r.p[i], c));
        }
        free(r.p);
        merge(&p);
        for (size_t i = 0; i < p.n; i++) {
            I y = p.p[i];
            put(&s, y);
            int n = depth(y.h ^ (y.l - 1));
            for (int f = 1; f <= n; f++) {
                U d = (U)1 << (3 * f);
                for (U t = fit(up(y.l, d)); t <= y.h / d; t++) {
                    U z = fit((W)t * P[f]);
                    put(&s, (I){z, z});
                }
            }
        }
        free(p.p);
        merge(&s);
        r = s;
    }
    for (size_t i = 0; i < r.n; i++) {
        if (r.p[i].h >= B[7]) visit(8, r.p[i]);
    }
    free(r.p);
    if (nodes != 438710165ULL) exit(2);
    printf("M11 = 3118956667413107126283, cutoff = 326629611646, nodes = %" PRIu64 " PASS\n", nodes);
    return 0;
}
