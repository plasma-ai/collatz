#include <stdio.h>
#include <gmp.h>
#include <stdlib.h>
#include <time.h>

/* B-major exhaustive Euclidean scan. No stored maxima are inputs.
   Usage: cf_scan max_bits output.tsv. Exact GMP integer arithmetic throughout. */
int main(int argc, char **argv) {
    if (argc != 3) return 2;
    int cap = atoi(argv[1]);
    if (cap < 5 || cap > 100000) return 2;
    int nb = cap / 4 + 3;
    mpz_t *best = malloc(nb * sizeof(mpz_t));
    int *ba = calloc(nb, sizeof(int)), *bb = calloc(nb, sizeof(int));
    for (int k=0; k<nb; ++k) mpz_init(best[k]);
    mpz_t two, three, x, y, q, r;
    mpz_inits(two, three, x, y, q, r, NULL);
    mpz_set_ui(three, 1);
    unsigned long long count = 0, divisions = 0;
    clock_t started = clock();
    for (int b=1; ; ++b) {
        mpz_mul_ui(three, three, 3);
        int bits3 = (int)mpz_sizeinbase(three, 2);
        if (bits3 > cap) break;
        mpz_set_ui(two, 1);
        for (int a=1; a<=cap; ++a) {
            mpz_mul_2exp(two, two, 1);
            int k=0;
            while (a>4*k+5 || bits3>4*k+5) ++k;
            if (mpz_cmp(two, three) > 0) {
                mpz_set(y, three); mpz_mod(x, two, three);
            } else {
                mpz_set(y, two); mpz_mod(x, three, two);
            }
            while (mpz_sgn(x) != 0) {
                mpz_tdiv_qr(q, r, y, x); ++divisions;
                if (mpz_cmp(q, best[k]) > 0) {
                    mpz_set(best[k], q); ba[k]=a; bb[k]=b;
                }
                mpz_swap(y, x); mpz_swap(x, r);
            }
            ++count;
        }
    }
    FILE *out = fopen(argv[2], "w");
    if (!out) return 3;
    for (int k=0; k<nb; ++k) if (mpz_sgn(best[k])) {
        fprintf(out, "%d\t", k); mpz_out_str(out, 10, best[k]);
        fprintf(out, "\t%d\t%d\n", ba[k], bb[k]);
    }
    fclose(out);
    fprintf(stderr, "pairs=%llu divisions=%llu cpu_seconds=%.3f\n", count,
            divisions, (double)(clock()-started)/CLOCKS_PER_SEC);
    for (int k=0; k<nb; ++k) mpz_clear(best[k]);
    free(best); free(ba); free(bb); mpz_clears(two, three, x, y, q, r, NULL);
    return 0;
}
