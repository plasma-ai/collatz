/* Exact bounded-period native search, no height truncation. The Python driver
   supplies a certified integer bound for the minimum of every period <= cap.
   All arithmetic overflow causes failure, never an ignored trajectory. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
    if (argc != 4) return 2;
    unsigned long long d = strtoull(argv[1], NULL, 10);
    unsigned long long bound = strtoull(argv[3], NULL, 10);
    int cap = atoi(argv[2]), least = cap + 1;
    u128 umax = ~(u128)0;
    for (unsigned long long n = 1; n < bound; n += 2) {
        if (n % 3 == 0) continue;
        u128 x = n;
        int clock = 0;
        for (int k = 1; k <= cap && k <= least; k++) {
            if (x > (umax - d)/3) {
                fprintf(stderr, "overflow d=%llu n=%llu k=%d\n", d, n, k);
                return 3;
            }
            x = 3*x+d;
            int e = 0;
            while (!(x & 1)) { x >>= 1; e++; }
            clock += e;
            if (x == n) {
                if (!(k == 1 && clock == 2)) {
                    if (k < least) least = k;
                    printf("%llu %llu %d %d\n", d, n, k, clock);
                }
                break;
            }
            if (x < n) break;
        }
    }
    printf("least %llu %d\n", d, least <= cap ? least : 0);
    return 0;
}
