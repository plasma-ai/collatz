/* Exact first-descent survivor counts and floating weights, no killed tails.
 * For m>1 every scanned trajectory must half-descend within MAXG and stay uint64.
 * Any violation fails. Band feeder matrix records all record lows, once each.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define MAXG 4096
#define NB 30
static unsigned ell(uint64_t x) { unsigned k=63-__builtin_clzll(x); return k?k:1; }
static uint64_t win(uint64_t x, unsigned *t, unsigned *o) {
    *t=ell(x);*o=0;
    for (unsigned j=0;j<*t;j++) {
        if (x&1) {if (x>(UINT64_MAX-1)/3) {fputs("overflow\n",stderr);exit(1);}x=(3*x+1)/2;(*o)++;}
        else x/=2;
    }
    return x;
}
static double seed(uint64_t x) {uint64_t y=x+1;unsigned a=0;while(y%3==0){y/=3;a++;}return exp2(1.4*a)*pow((double)(x+1),-1.75);}
int main(int argc,char **argv) {
    if(argc!=2)return 2;int hmax=atoi(argv[1]);if(hmax<2||hmax>24)return 2;
    for (int H=2;H<=hmax;H++) {
        uint64_t count[MAXG]={0},arg[MAXG]={0},mg=0,am=0;
        double mass[MAXG]={0},feeder[NB]={0},sw=0,aw=0;
        uint64_t visits[NB]={0},excmax=0;
        for(uint64_t m=1ULL<<H;m<(2ULL<<H);m++) {
            double w=seed(m);sw+=w;uint64_t x=m,low=m;double lg=0;
            unsigned g=0;uint64_t gamma=0;double A=1;
            feeder[H]+=w;visits[H]++;
            while(x>1) {
                unsigned t,o;x=win(x,&t,&o);lg+=o*log(3.)-t*log(2.);g++;
                if(g>=MAXG){fprintf(stderr,"unpaid horizon at %llu\n",(unsigned long long)m);return 1;}
                if(!gamma) {
                    if(x<=m/2)gamma=g;
                    else {count[g]++;if(!arg[g])arg[g]=m;mass[g]+=w*exp(.35*lg);A+=exp(.35*lg);}
                }
                if(x<=low/2){low=x;unsigned b=63-__builtin_clzll(x);if(b>=NB)return 1;feeder[b]+=w*exp(.35*lg);visits[b]++;}
            }
            if(!gamma)return 1;aw+=w*(A-1);
            if(gamma>mg){mg=gamma;am=m;}
            if(A>excmax)excmax=(uint64_t)A;
        }
        printf("BAND %d sources %llu V %.12g maxgamma %llu at %llu excess_mean %.9g\n",H,(unsigned long long)(1ULL<<H),sw,(unsigned long long)mg,(unsigned long long)am,aw/sw);
        double q=(double)count[1]/(1ULL<<H);
        for(unsigned g=1;g<mg;g++) printf("SURV %d %u %llu witness %llu independent %.9g mass/V %.9g\n",H,g,(unsigned long long)count[g],(unsigned long long)arg[g],(1ULL<<H)*pow(q,g),mass[g]/sw);
        for(int J=0;J<=H;J++)printf("FEED %d %d count %llu mass/V %.9g\n",H,J,(unsigned long long)visits[J],feeder[J]/sw);
    }
    return 0;
}
