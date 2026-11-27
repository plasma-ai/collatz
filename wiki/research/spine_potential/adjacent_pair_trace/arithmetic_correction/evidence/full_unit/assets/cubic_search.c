#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    uint64_t limit = argc > 1 ? strtoull(argv[1],NULL,10) : 10000000;
    long double worst = 0;
    uint64_t wm = 0, wy = 0;
    unsigned wt = 0, wa = 0;
    for (uint64_t m=3; m<=limit; m+=4) {
        __uint128_t x=m;
        unsigned t=0,a=0;
        do {
            if (x&1) {
                if (x > (~(__uint128_t)0-1)/3) {
                    fprintf(stderr,"overflow at %llu\n",(unsigned long long)m);
                    return 2;
                }
                x=(3*x+1)/2; a++;
            } else x/=2;
            if (++t>100000) {
                fprintf(stderr,"unresolved descent at %llu\n",(unsigned long long)m);
                return 3;
            }
        } while (x>=m);
        if (2*a<=t) continue;
        uint64_t y=(uint64_t)x;
        long double s=logl(m), delta=log1pl((long double)(m-y)/y);
        long double drop=delta*(3*s*s-3*s*delta+delta*delta);
        long double c=((long double)a-t/2.L)/drop;
        if(c>worst) {worst=c;wm=m;wy=y;wt=t;wa=a;}
        if(c>8.L) {
            printf("candidate failure m=%llu y=%llu t=%u A=%u coefficient=%.12Lf\n",
                   (unsigned long long)m,(unsigned long long)y,t,a,c);
            return 0;
        }
    }
    printf("range %llu maximum m=%llu y=%llu t=%u A=%u coefficient=%.12Lf\n",
           (unsigned long long)limit,(unsigned long long)wm,
           (unsigned long long)wy,wt,wa,worst);
    return 0;
}
