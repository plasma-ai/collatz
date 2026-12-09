/*
 * ternary_decoder_cert.c -- Standalone zero-float exact-integer 4-place
 * ternary backward decoder for L13719(c), certifying strict contraction at
 * d=4 (u_4 = 57040/10^5 -> max ratio 999663128907 / 10^12) and
 * d=5 (u_5 = 67465/10^5 -> max ratio 998692279404 / 10^12).
 *
 * Build: cc -std=c11 -O3 -Wall -Wextra ternary_decoder_cert.c -o ternary_decoder_cert
 * Usage: ./ternary_decoder_cert 4 57040 768
 *        ./ternary_decoder_cert 5 67465 650
 */

#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint64_t W;
typedef __uint128_t Wide;
enum { N = 75000, E = 2000000, H = 1 << 18, Q = 1 << 25 };

static int d, n, ne, slot[H], first[N + 1], group[N], rot[9][14], groups;
static unsigned key[N], active[2003], mat[2003][42][14];
static unsigned char states[N][5];
static struct { int j, k, w; } edge[E];
static W v[N][14], z[N][14];

static int fold(int k) {
    k = (k % 27 + 27) % 27;
    return k < 14 ? k : 27 - k;
}

static unsigned encode(const unsigned char *a, int len) {
    unsigned x = 1;
    for (int i = 0; i < len; i++) x = 36U * x + a[i];
    return x;
}

static int address(unsigned x) {
    int h = (int)((x * 2654435761U) >> (32 - 18));
    while (slot[h] && key[slot[h] - 1] != x) h = (h + 1) & (H - 1);
    return h;
}

static void generate(int i, int low, int sum, unsigned char *a) {
    if (i == d) {
        if (sum % 9 == 0) {
            if (n == N) abort();
            unsigned x = encode(a, d);
            int h = address(x);
            key[n] = x;
            slot[h] = n + 1;
            memcpy(states[n++], a, (size_t)d);
        }
        return;
    }
    for (int j = low; j < 36; j++) {
        a[i] = (unsigned char)j;
        generate(i + 1, j, sum + j % 9, a);
    }
}

static void build(int U_val, int D_val) {
    unsigned char tmp[5];
    generate(0, 0, 0, tmp);
    for (int i = 0; i < n; i++) {
        unsigned char *s = states[i];
        int a = 0;
        while (a < d && s[a] < 9) a++;
        unsigned k0 = encode(s, a);
        int g = 0;
        while (g < groups && active[g] != k0) g++;
        if (g == groups) {
            if (g == 2003) abort();
            active[groups++] = k0;
            unsigned p[81] = {1}, b[81];
            for (int l = 0; l < a; l++) {
                unsigned u = 1;
                for (int j = 0; j < s[l]; j++) u = (u * 71U) % 81U;
                for (int j = 0; j < 81; j++) {
                    b[j] = 6U * p[j] + p[(j + (int)u) % 81] + p[(81 + j - (int)u) % 81];
                }
                memcpy(p, b, sizeof p);
            }
            for (int t = 0; t < 14; t++) {
                for (int h = 0; h < 3; h++) {
                    for (int c = 0; c < 81; c++) {
                        int k = (t + 27 * h + c) % 81;
                        if (k % 3 == 0) {
                            mat[g][3 * t + h][fold(k / 3)] += 3U * p[c] * (1U << (3 * (d - a)));
                        }
                    }
                }
            }
        }
        group[i] = g;
        first[i] = ne;
        int ng = 1;
        Wide num = Q, den = 1;
        for (int j = 0; j < a; j++) {
            ng *= 3;
            num *= (Wide)U_val;
            den *= (Wide)(4 * D_val);
        }
        int shift = a * (d == 4 ? 7 : 2) % 9;
        for (int code = 0; code < ng; code++) {
            int t = code, w = 1;
            unsigned char r[5];
            for (int j = 0; j < d; j++) {
                int k = s[j], delay = k / 9, phase = k % 9;
                if (j < a) {
                    int bv = t % 3;
                    t /= 3;
                    w *= 1 + (bv == 1);
                    delay = 1 + bv;
                    phase++;
                } else {
                    delay--;
                }
                r[j] = (unsigned char)(9 * delay + (phase + 9 - shift) % 9);
            }
            for (int u = 1; u < d; u++) {
                unsigned char bv = r[u];
                int j = u;
                while (j && r[j - 1] > bv) {
                    r[j] = r[j - 1];
                    j--;
                }
                r[j] = bv;
            }
            int dest = slot[address(encode(r, d))] - 1;
            if (dest < 0) abort();
            int j = first[i];
            while (j < ne && edge[j].j != dest) j++;
            if (j == ne) {
                if (ne == E) abort();
                edge[j].j = dest;
                edge[j].k = shift;
                edge[j].w = 0;
                ne++;
            }
            edge[j].w += w;
        }
        for (int j = first[i]; j < ne; j++) {
            edge[j].w = (int)((num * (Wide)edge[j].w + den - 1) / den);
        }
    }
    first[n] = ne;
    for (int h = 0, u = 1; h < 9; h++, u = (u * 8) % 27) {
        for (int t = 0; t < 14; t++) rot[h][t] = fold(u * t);
    }
}

static void apply(void) {
    for (int i = 0; i < n; i++) {
        W y[14] = {0};
        unsigned (*m)[14] = mat[group[i]];
        for (int j = first[i]; j < first[i + 1]; j++) {
            W ew = (W)(unsigned)edge[j].w;
            const W *vj = v[edge[j].j];
            const int *rk = rot[edge[j].k];
            for (int r = 0; r < 14; r++) {
                y[r] += ew * vj[rk[r]];
            }
        }
        for (int r = 0; r < 14; r++) y[r] = (y[r] + (W)Q - 1ULL) / (W)Q;
        for (int r = 0; r < 14; r++) {
            W peak = 0;
            for (int h = 0; h < 3; h++) {
                W x = 0;
                for (int j = 0; j < 14; j++) x += y[j] * (W)m[3 * r + h][j];
                if (x > peak) peak = x;
            }
            z[i][r] = (peak + (1ULL << (3 * d)) - 1ULL) >> (3 * d);
        }
    }
}

int main(int argc, char **argv) {
    if (argc != 4) return 1;
    d = atoi(argv[1]);
    int U_val = atoi(argv[2]), steps = atoi(argv[3]);
    if (!((d == 4 && U_val == 57040 && steps == 768) ||
          (d == 5 && U_val == 67465 && steps == 650))) {
        return 1;
    }
    build(U_val, 100000);
    for (int i = 0; i < n; i++) {
        for (int r = 0; r < 14; r++) v[i][r] = 1ULL << 27;
    }
    for (int k = 0; k < steps; k++) {
        apply();
        W top = 1;
        for (int i = 0; i < n; i++) {
            for (int r = 0; r < 14; r++) {
                if (z[i][r] + 1ULL > top) top = z[i][r] + 1ULL;
            }
        }
        W div = (k == 31 && top > (1ULL << 33)) ? top / (1ULL << 33) : 1ULL;
        for (int i = 0; i < n; i++) {
            for (int r = 0; r < 14; r++) {
                v[i][r] = (z[i][r] + 1ULL) / div + (W)(k == 31);
                if (!v[i][r] || v[i][r] > (1ULL << 36)) abort();
            }
        }
    }
    apply();
    W mx = 0;
    for (int i = 0; i < n; i++) {
        for (int r = 0; r < 14; r++) {
            if (z[i][r] >= v[i][r]) return 2;
            W a = (W)((Wide)1000000000000ULL * (Wide)z[i][r] / (Wide)v[i][r]);
            if (a > mx) mx = a;
        }
    }
    if (d == 4 && (n != 9139 || ne != 43890 || mx != 999663128907ULL)) return 3;
    if (d == 5 && (n != 73112 || ne != 509124 || mx != 998692279404ULL)) return 3;
    printf("d=%d states=%d edges=%d max_ratio_e12=%" PRIu64 " PASS\n", d, n, ne, mx);
    return 0;
}
