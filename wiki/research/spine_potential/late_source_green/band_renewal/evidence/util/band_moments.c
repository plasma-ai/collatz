/* Band q-moments of lambda_t=3^o_t/2^t for complete bands [2^K,2^(K+1)),
 * K=0..KMAX, all t until the orbit reaches 1 (exact tail of the 1-2 cycle
 * added analytically), and the one-stage transport data at t=K.
 * Map: plus  T(x)=x/2 even, (3x+1)/2 odd   (mode 0)
 *      minus T(x)=x/2 even, (3x-1)/2 odd   (mode 1, finite time cutoff)
 * Output (text): for each q, K, t: S[q][K][t] = sum_E lambda_t(E)^q, and
 * N[q][K][K'] = sum_E lambda_K(E)^q 1[floor log2 T^K(E) = K'].
 * Usage: band_moments KMAX TMAX mode out.txt
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

#define NQ 4
static const double QS[NQ] = {0.25, 0.49, 0.75, 1.0};

static int lg2(uint64_t x) { int k = -1; while (x) { x >>= 1; k++; } return k; }

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage\n"); return 2; }
  int KMAX = atoi(argv[1]), TMAX = atoi(argv[2]), mode = atoi(argv[3]);
  if(KMAX<1 || KMAX>28 || TMAX<100 || TMAX>10000 || (mode!=0 && mode!=1)) return 2;
  const char *out = argv[4];
  int NB = KMAX + 1, NKP = 2 * KMAX + 8;
  double *S = calloc((size_t)NQ * NB * TMAX, sizeof(double));
  double *TA = calloc((size_t)NQ * NB * TMAX, sizeof(double)); /* tail starts at 1 */
  double *N = calloc((size_t)NQ * NB * NKP, sizeof(double));
  if(!S || !TA || !N) return 3;
  double up[NQ], dn[NQ];
  for (int i = 0; i < NQ; i++) { up[i] = pow(1.5, QS[i]); dn[i] = pow(0.5, QS[i]); }
  long long overflow = 0, trunc = 0, minus_cycle = 0;
  uint64_t Emax = ((uint64_t)1) << (KMAX + 1);
  for (uint64_t E = 1; E < Emax; E++) {
    int K = lg2(E);
    uint64_t x = E;
    double lq[NQ];
    for (int i = 0; i < NQ; i++) lq[i] = 1.0;
    int t = 0;
    for (;;) {
      if (t == K) {
        int kp = lg2(x);
        if (kp >= NKP) return 4;
        for (int i = 0; i < NQ; i++) N[((size_t)i * NB + K) * NKP + kp] += lq[i];
      }
      if (mode == 0 && x == 1) {
        for (int i = 0; i < NQ; i++) TA[((size_t)i * NB + K) * TMAX + t] += lq[i];
        break;
      }
      if (mode == 1 && t >= TMAX - 1) { minus_cycle++;
        for (int i = 0; i < NQ; i++) S[((size_t)i * NB + K) * TMAX + t] += lq[i];
        break; }
      if (t >= TMAX - 1) { trunc++; break; }
      for (int i = 0; i < NQ; i++) S[((size_t)i * NB + K) * TMAX + t] += lq[i];
      if (x & 1) {
        if (x > (UINT64_MAX - 2) / 3) { overflow++; break; }
        x = (mode == 0) ? (3 * x + 1) / 2 : (3 * x - 1) / 2;
        for (int i = 0; i < NQ; i++) lq[i] *= up[i];
      } else {
        x >>= 1;
        for (int i = 0; i < NQ; i++) lq[i] *= dn[i];
      }
      t++;
    }
  }
  if (mode == 0) {
    /* tail of the 1-2 cycle: from 1 at t0 with weight w: t0+2m -> w c^m,
       t0+2m+1 -> w up c^m, c=(3/4)^q */
    for (int i = 0; i < NQ; i++) {
      double c = pow(0.75, QS[i]);
      for (int K = 0; K < NB; K++) {
        double *A = calloc(TMAX, sizeof(double));
        if(!A) return 3;
        double *ta = TA + ((size_t)i * NB + K) * TMAX;
        double *s = S + ((size_t)i * NB + K) * TMAX;
        for (int t = 0; t < TMAX; t++) {
          A[t] = ta[t] + (t >= 2 ? c * A[t - 2] : 0.0);
          s[t] += A[t] + (t >= 1 ? up[i] * A[t - 1] : 0.0);
        }
        free(A);
      }
    }
  }
  FILE *f = fopen(out, "w");
  if(!f) return 3;
  fprintf(f, "# KMAX %d TMAX %d mode %d overflow %lld trunc %lld minus_cut %lld\n",
          KMAX, TMAX, mode, overflow, trunc, minus_cycle);
  for (int i = 0; i < NQ; i++)
    for (int K = 0; K < NB; K++) {
      fprintf(f, "S %.2f %d", QS[i], K);
      for (int t = 0; t < TMAX; t++) fprintf(f, " %.17g", S[((size_t)i * NB + K) * TMAX + t]);
      fprintf(f, "\n");
      fprintf(f, "N %.2f %d", QS[i], K);
      for (int kp = 0; kp < NKP; kp++) fprintf(f, " %.17g", N[((size_t)i * NB + K) * NKP + kp]);
      fprintf(f, "\n");
    }
  fclose(f);
  fprintf(stderr, "done overflow=%lld trunc=%lld minus_cut=%lld\n", overflow, trunc, minus_cycle);
  free(S); free(TA); free(N);
  return (overflow || trunc) ? 4 : 0;
}
