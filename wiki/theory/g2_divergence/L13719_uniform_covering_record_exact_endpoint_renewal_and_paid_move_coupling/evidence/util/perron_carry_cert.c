/*
 * perron_carry_cert.c -- Standalone zero-float exact-integer 4-copy
 * nonzero-carry span-34 Perron expansion certifier for L13719(c),
 * certifying 284,842 states (10,584 auxiliary rows) expanding at h = 500/2263
 * with minimum floored ratio 1000000318 / 10^9 at sweep 731.
 *
 * Build: cc -std=c11 -O3 -Wall -Wextra perron_carry_cert.c -o perron_carry_cert
 * Usage: ./perron_carry_cert t8 t9 t10 t11 t12 t13 t14 t15 t16
 *        where t_j = floor(2^26 * (3^j / 8^4)^(500/2263)) verified by caller.
 */

#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef uint64_t U;
typedef __uint128_t W;

enum {
    WSPAN = 34,
    NS = 7770,
    QSCALE = 1 << 26,
    MAX_STATES = 300000,
    MAX_PROWS = 16000,
    HT_BITS = 20,
    HT_SIZE = 1 << HT_BITS
};

static int S_tup[NS][4];
static int S_idx[35][35][35];
static int64_t pow3[40];

typedef struct { int64_t z; uint32_t m; } HistEnt;
static HistEnt *hist_data;
static int hist_off[NS + 1];

/* Hash table for state (i, c) -> state id */
static int ht_i[HT_SIZE];
static int64_t ht_c[HT_SIZE];
static int ht_id[HT_SIZE];
static int n_states = 0;

static uint32_t hash_ic(int i, int64_t c) {
    U x = (U)c ^ ((U)(uint32_t)i * 0x9e3779b97f4a7c15ULL);
    x ^= x >> 33;
    x *= 0xff51afd7ed558ccdULL;
    x ^= x >> 33;
    return (uint32_t)(x & (HT_SIZE - 1));
}

static int state_find(int i, int64_t c) {
    uint32_t h = hash_ic(i, c);
    while (ht_id[h] != 0) {
        if (ht_i[h] == i && ht_c[h] == c) return ht_id[h] - 1;
        h = (h + 1) & (HT_SIZE - 1);
    }
    return -1;
}

static int state_insert(int i, int64_t c) {
    uint32_t h = hash_ic(i, c);
    while (ht_id[h] != 0) {
        if (ht_i[h] == i && ht_c[h] == c) return ht_id[h] - 1;
        h = (h + 1) & (HT_SIZE - 1);
    }
    if (n_states >= MAX_STATES) abort();
    ht_i[h] = i;
    ht_c[h] = c;
    ht_id[h] = n_states + 1;
    return n_states++;
}

static int cmp_hist(const void *a, const void *b) {
    int64_t za = ((const HistEnt *)a)->z, zb = ((const HistEnt *)b)->z;
    return (za > zb) - (za < zb);
}

typedef struct { int j; U w; } PEdge;
typedef struct { int j; uint32_t m; } TEdge;

static PEdge *p_edges;
static size_t p_cap = 0, p_len = 0;
static size_t p_off[MAX_PROWS + 1];
static int n_prows = 0;

static TEdge *t_edges;
static size_t t_cap = 0, t_len = 0;
static size_t t_off[MAX_STATES + 1];
static int n_trows = 0;

static void push_p(int j, U w) {
    if (p_len == p_cap) {
        p_cap = p_cap ? 2 * p_cap : 65536;
        p_edges = (PEdge *)realloc(p_edges, p_cap * sizeof(PEdge));
        if (!p_edges) abort();
    }
    p_edges[p_len++] = (PEdge){j, w};
}

static void push_t(int j, uint32_t m) {
    if (t_len == t_cap) {
        t_cap = t_cap ? 2 * t_cap : 262144;
        t_edges = (TEdge *)realloc(t_edges, t_cap * sizeof(TEdge));
        if (!t_edges) abort();
    }
    t_edges[t_len++] = (TEdge){j, m};
}

typedef struct { int j; int64_t f; U w; } EnvEnt;

typedef struct { int64_t a; int pid; } AuxEnt;

static int cmp_pedge(const void *a, const void *b) {
    int ja = ((const PEdge *)a)->j, jb = ((const PEdge *)b)->j;
    return (ja > jb) - (ja < jb);
}

static int cmp_tedge(const void *a, const void *b) {
    int ja = ((const TEdge *)a)->j, jb = ((const TEdge *)b)->j;
    return (ja > jb) - (ja < jb);
}

int main(int argc, char **argv) {
    if (argc != 10) return 1;
    U tilt[17] = {0};
    for (int j = 8; j <= 16; j++) {
        tilt[j] = strtoull(argv[j - 7], NULL, 10);
        if (tilt[j] == 0) return 1;
    }

    pow3[0] = 1;
    for (int k = 1; k < 40; k++) pow3[k] = pow3[k - 1] * 3;

    int ns = 0;
    for (int a = 0; a <= WSPAN; a++) {
        for (int b = a; b <= WSPAN; b++) {
            for (int c = b; c <= WSPAN; c++) {
                S_tup[ns][0] = 0;
                S_tup[ns][1] = a;
                S_tup[ns][2] = b;
                S_tup[ns][3] = c;
                S_idx[a][b][c] = ns;
                ns++;
            }
        }
    }
    if (ns != NS) abort();

    hist_data = (HistEnt *)malloc((size_t)NS * 81 * sizeof(HistEnt));
    if (!hist_data) abort();
    int hpos = 0;
    for (int i = 0; i < NS; i++) {
        hist_off[i] = hpos;
        int64_t wt[4];
        for (int k = 0; k < 4; k++) wt[k] = pow3[S_tup[i][3] - S_tup[i][k]];
        HistEnt tmp[81];
        int cnt = 0;
        for (int d0 = -1; d0 <= 1; d0++)
        for (int d1 = -1; d1 <= 1; d1++)
        for (int d2 = -1; d2 <= 1; d2++)
        for (int d3 = -1; d3 <= 1; d3++) {
            int64_t val = d0 * wt[0] + d1 * wt[1] + d2 * wt[2] + d3 * wt[3];
            uint32_t mult = 1;
            if (d0 == 0) mult *= 6;
            if (d1 == 0) mult *= 6;
            if (d2 == 0) mult *= 6;
            if (d3 == 0) mult *= 6;
            tmp[cnt++] = (HistEnt){val, mult};
        }
        qsort(tmp, 81, sizeof(HistEnt), cmp_hist);
        uint32_t sum_m = 0;
        for (int k = 0; k < 81; k++) {
            sum_m += tmp[k].m;
            if (hpos > hist_off[i] && hist_data[hpos - 1].z == tmp[k].z) {
                hist_data[hpos - 1].m += tmp[k].m;
            } else {
                hist_data[hpos++] = tmp[k];
            }
        }
        if (sum_m != 4096U) abort();
    }
    hist_off[NS] = hpos;

    for (int i = 0; i < NS; i++) {
        for (int k = hist_off[i]; k < hist_off[i + 1]; k++) {
            if (hist_data[k].z >= 0) {
                state_insert(i, hist_data[k].z);
            }
        }
    }

    EnvEnt env[256];
    PEdge ptmp[256];
    TEdge ttmp[128];
    AuxEnt aux[4096];
    for (int i = 0; i < NS; i++) {
        int nenv = 0;
        for (int b0 = 2; b0 <= 4; b0++)
        for (int b1 = 2; b1 <= 4; b1++)
        for (int b2 = 2; b2 <= 4; b2++)
        for (int b3 = 2; b3 <= 4; b3++) {
            int t[4] = {S_tup[i][0] + b0, S_tup[i][1] + b1, S_tup[i][2] + b2, S_tup[i][3] + b3};
            for (int u = 1; u < 4; u++) {
                int keyv = t[u], jj = u;
                while (jj > 0 && t[jj - 1] > keyv) { t[jj] = t[jj - 1]; jj--; }
                t[jj] = keyv;
            }
            if (t[3] - t[0] <= WSPAN) {
                int j = S_idx[t[1] - t[0]][t[2] - t[0]][t[3] - t[0]];
                int c3 = (b0 == 3) + (b1 == 3) + (b2 == 3) + (b3 == 3);
                U w = tilt[b0 + b1 + b2 + b3] << c3;
                env[nenv++] = (EnvEnt){j, pow3[t[3] - S_tup[i][3]], w};
            }
        }
        int naux = 0;
        for (int kc = hist_off[i]; kc < hist_off[i + 1]; kc++) {
            int64_t cv = hist_data[kc].z;
            if (cv < 0) continue;
            t_off[n_trows] = t_len;
            int nt = 0;
            for (int kz = hist_off[i]; kz < hist_off[i + 1]; kz++) {
                int64_t zv = hist_data[kz].z;
                int64_t s_cz = cv + zv;
                if ((s_cz & 7) != 0) continue;
                int64_t av = (s_cz >= 0 ? s_cz : -s_cz) >> 3;
                int pid = -2;
                for (int q = 0; q < naux; q++) {
                    if (aux[q].a == av) { pid = aux[q].pid; break; }
                }
                if (pid == -2) {
                    int np = 0;
                    for (int e = 0; e < nenv; e++) {
                        int st = state_find(env[e].j, env[e].f * av);
                        if (st >= 0) ptmp[np++] = (PEdge){st, env[e].w};
                    }
                    if (np == 0) {
                        pid = -1;
                    } else {
                        qsort(ptmp, (size_t)np, sizeof(PEdge), cmp_pedge);
                        if (n_prows >= MAX_PROWS) abort();
                        pid = n_prows;
                        p_off[n_prows] = p_len;
                        for (int q = 0; q < np; q++) {
                            if (p_len > p_off[n_prows] && p_edges[p_len - 1].j == ptmp[q].j) {
                                p_edges[p_len - 1].w += ptmp[q].w;
                            } else {
                                push_p(ptmp[q].j, ptmp[q].w);
                            }
                        }
                        n_prows++;
                        p_off[n_prows] = p_len;
                    }
                    if (naux >= 4096) abort();
                    aux[naux++] = (AuxEnt){av, pid};
                }
                if (pid >= 0) ttmp[nt++] = (TEdge){pid, hist_data[kz].m};
            }
            if (nt > 0) {
                qsort(ttmp, (size_t)nt, sizeof(TEdge), cmp_tedge);
                for (int q = 0; q < nt; q++) {
                    if (t_len > t_off[n_trows] && t_edges[t_len - 1].j == ttmp[q].j) {
                        t_edges[t_len - 1].m += ttmp[q].m;
                    } else {
                        push_t(ttmp[q].j, ttmp[q].m);
                    }
                }
            }
            n_trows++;
            t_off[n_trows] = t_len;
        }
    }
    if (n_trows != n_states) abort();

    const U U_INIT = 1ULL << 51;
    const U DIV_P = 256ULL * (U)QSCALE;
    U *v = (U *)malloc((size_t)n_states * sizeof(U));
    U *u = (U *)malloc((size_t)n_prows * sizeof(U));
    U *w = (U *)malloc((size_t)n_states * sizeof(U));
    if (!v || !u || !w) abort();
    for (int i = 0; i < n_states; i++) v[i] = U_INIT;

    int found = 0;
    for (int it = 0; it < 800; it++) {
        for (int p = 0; p < n_prows; p++) {
            W acc = 0;
            for (size_t k = p_off[p]; k < p_off[p + 1]; k++) {
                acc += (W)p_edges[k].w * (W)v[p_edges[k].j];
            }
            u[p] = (U)(acc / (W)DIV_P);
        }
        int all_gt = 1;
        U top = 0;
        for (int i = 0; i < n_states; i++) {
            W acc = 0;
            for (size_t k = t_off[i]; k < t_off[i + 1]; k++) {
                acc += (W)t_edges[k].m * (W)u[t_edges[k].j];
            }
            U wi = (U)(acc >> 12);
            w[i] = wi;
            if (v[i] == 0) abort();
            if (wi <= v[i]) all_gt = 0;
            if (wi > top) top = wi;
        }
        if (all_gt) {
            U min_ratio = UINT64_MAX;
            for (int i = 0; i < n_states; i++) {
                U r = (U)(((W)1000000000ULL * (W)w[i]) / (W)v[i]);
                if (r < min_ratio) min_ratio = r;
            }
            if (n_states != 284842 || n_prows != 10584 || it != 731 || min_ratio != 1000000318ULL) {
                fprintf(stderr, "unexpected: states=%d prows=%d it=%d min_ratio=%" PRIu64 "\n",
                        n_states, n_prows, it, min_ratio);
                return 3;
            }
            printf("states=%d prows=%d it=%d min_ratio_e9=%" PRIu64 " PASS\n",
                   n_states, n_prows, it, min_ratio);
            found = 1;
            break;
        }
        for (int i = 0; i < n_states; i++) {
            v[i] = (U)(((W)U_INIT * (W)w[i]) / (W)top);
        }
    }
    free(v);
    free(u);
    free(w);
    free(hist_data);
    free(p_edges);
    free(t_edges);
    return found ? 0 : 2;
}
