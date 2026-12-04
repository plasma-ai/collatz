#include <assert.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

/* Complete future, including the actual 1,2 cycle.  Rational decimal
 * brackets for a,b are checked in check_panel.py.  Every subsequent
 * multiplication and addition is rounded outwards with nextafter. */
typedef struct { double lo, hi; } interval;
static double down(double x) { return nextafter(x, -INFINITY); }
static double up(double x) { return nextafter(x, INFINITY); }
static interval add(interval x, interval y) {
    return (interval){down(x.lo+y.lo), up(x.hi+y.hi)};
}
static interval times(interval x, interval y) {
    return (interval){down(x.lo*y.lo), up(x.hi*y.hi)};
}
int main(int argc, char **argv) {
    assert(argc==2);
    const uint64_t L=1ULL<<21;
    interval a={down(.8408964152537145),up(.8408964152537146)};
    interval b={down(1.1066819197003215),up(1.1066819197003216)};
    interval one={1.,1.};
    interval ab=times(a,b);
    interval den={down(1.-ab.hi),up(1.-ab.lo)};
    interval nb=add(one,b);
    interval *g=calloc(L,sizeof(interval));assert(g);
    g[1]=(interval){down(nb.lo/den.hi),up(nb.hi/den.lo)};
    g[2]=add(one,times(a,g[1]));
    uint64_t path[10000];
    unsigned max_depth=0;
    double max_width=0;
    for(uint64_t x=3;x<L;x++) {
        if(g[x].hi)continue;
        uint64_t y=x;unsigned n=0;
        while(y>=L || !g[y].hi) {
            assert(n<10000);path[n++]=y;
            if(y&1) {assert(y<(UINT64_MAX-1)/3);y=(3*y+1)/2;}
            else y/=2;
        }
        if(n>max_depth)max_depth=n;
        interval val=g[y];
        while(n) {
            uint64_t z=path[--n];
            val=add(one,times((z&1)?b:a,val));
            if(z<L)g[z]=val;
        }
    }
    char name[4096];snprintf(name,sizeof(name),"%s/green.bin",argv[1]);
    FILE *f=fopen(name,"wb");assert(f);
    assert(fwrite(g,sizeof(interval),L,f)==L);fclose(f);
    snprintf(name,sizeof(name),"%s/balls.csv",argv[1]);
    f=fopen(name,"w");assert(f);
    fprintf(f,"K,j,modulus,max_lower,max_upper,argmax_upper,allodd_residue,allodd_ball_upper\n");
    for(unsigned K=0;K<=20;K++) {
        uint64_t N=1ULL<<K;
        unsigned mod=1;
        for(unsigned j=0;j<=13;j++,mod*=3) {
            interval *s=calloc(mod,sizeof(interval));assert(s);
            for(uint64_t x=N;x<2*N;x++)s[x%mod]=add(s[x%mod],g[x]);
            interval m={0,0};unsigned ar=0;
            for(unsigned z=0;z<mod;z++) {
                if(s[z].lo>m.lo)m.lo=s[z].lo;
                if(s[z].hi>m.hi){m.hi=s[z].hi;ar=z;}
            }
            unsigned allodd=(2*N-1)%mod;
            fprintf(f,"%u,%u,%u,%.17g,%.17g,%u,%u,%.17g\n",K,j,mod,m.lo,m.hi,ar,allodd,s[allodd].hi);
            free(s);
        }
    }
    fclose(f);
    for(uint64_t x=1;x<L;x++)if(g[x].hi-g[x].lo>max_width)max_width=g[x].hi-g[x].lo;
    printf("complete_green_sources=%llu max_unmemoized_path=%u max_interval_width=%.17g\n",(unsigned long long)(L-1),max_depth,max_width);
    free(g);return 0;
}
