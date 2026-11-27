#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <inttypes.h>
typedef unsigned __int128 U128;
int main(int argc, char **argv) {
    if (argc != 2) return 2;
    FILE *fp = fopen(argv[1], "rb");
    if (!fp) return 2;
    uint64_t header[3];
    if (fread(header, sizeof(uint64_t), 3, fp) != 3) return 3;
    uint64_t np = header[0], nh = header[1], mod = header[2];
    uint64_t *patterns = malloc(np*5*sizeof(uint64_t));
    uint64_t *high = malloc(nh*4*sizeof(uint64_t));
    if (!patterns || !high) return 4;
    if (fread(patterns, sizeof(uint64_t), np*5, fp) != np*5) return 3;
    if (fread(high, sizeof(uint64_t), nh*4, fp) != nh*4) return 3;
    fclose(fp);
    uint64_t zeros2 = 0, zeros3 = 0;
    for (uint64_t i=0; i<np; ++i) {
        uint64_t *p = patterns+5*i;
        U128 e2 = ((U128)p[4] << 64) | p[3];
        for (uint64_t j=0; j<nh; ++j) {
            uint64_t *h = high+4*j;
            U128 n2 = ((U128)h[3] << 64) | h[2];
            if (e2+(U128)p[0]*n2 == 0) ++zeros2;
            uint64_t value3 = ((U128)p[1]*h[0]+(U128)p[0]*h[1]+p[2]) % mod;
            if (!value3) ++zeros3;
        }
    }
    printf("{\"patterns\":%" PRIu64 ",\"high_labels\":%" PRIu64
           ",\"presentations\":%" PRIu64 ",\"zero_mod2_128\":%" PRIu64
           ",\"zero_mod3_39\":%" PRIu64 "}\n", np,nh,np*nh,zeros2,zeros3);
    free(patterns); free(high);
    return 0;
}
