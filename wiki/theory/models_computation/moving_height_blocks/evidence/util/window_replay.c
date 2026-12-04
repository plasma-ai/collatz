/* Exact two-block candidate replay. 128-bit fast path, GMP fallback before
   overflow. Shortcut chunks carry both edge and valuation counts. */
#include <limits.h>
#define ENSURE(c) do { if (!(c)) { fprintf(stderr, "failed at line %d\n", __LINE__); exit(2); } } while (0)
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <gmp.h>
#if ULONG_MAX != UINT64_MAX
#error "64-bit unsigned long required for GMP interface"
#endif

typedef unsigned __int128 u128;
typedef struct { uint32_t p, end; unsigned t; } cell;
static cell tab[65536];
#ifndef FAST_BITS
#define FAST_BITS 128
#endif
static const u128 UMAX=((u128)-1) >> (128-FAST_BITS);
static uint64_t fallbacks=0;

static unsigned bits(u128 n) {
    uint64_t hi=n>>64;
    return hi ? 128-__builtin_clzll(hi) : 64-__builtin_clzll((uint64_t)n);
}
static unsigned ctz(u128 n) {
    uint64_t lo=n;
    ENSURE(n);
    return lo ? __builtin_ctzll(lo) : 64+__builtin_ctzll((uint64_t)(n>>64));
}
static void init(void) {
    for (unsigned r=0;r<65536;r++) {
        uint32_t n=r,p=1; unsigned t=0;
        for (unsigned i=0;i<16;i++) {
            if(n&1) { n=(3*n+1)/2; p*=3; t++; }
            else n/=2;
        }
        tab[r]=(cell){p,n,t};
    }
}
static int block128(u128 source,u128 *out,unsigned *t,unsigned *A) {
    unsigned K=bits(source),rem=K;
    u128 n=source; *t=0;
    while(rem>=16) {
        cell c=tab[(uint16_t)n]; u128 high=n>>16;
        if(high>(UMAX-c.end)/c.p) return 0;
        n=high*c.p+c.end; *t+=c.t; rem-=16;
    }
    while(rem--) {
        if(n&1) {
            if(n>(UMAX-1)/3) return 0;
            n=(3*n+1)/2; (*t)++;
        } else n/=2;
    }
    unsigned o=ctz(n); *A=K+o; *out=n>>o;
    return 1;
}
static int big_second(u128 source,uint64_t z,unsigned want_t,unsigned want_A) {
    fallbacks++;
    mpz_t n; mpz_init(n);
    uint64_t words[2]={(uint64_t)source,(uint64_t)(source>>64)};
    mpz_import(n,2,-1,sizeof(uint64_t),0,0,words);
    unsigned h=mpz_sizeinbase(n,2)-1,t=0,A=0;
    while(A<=h && mpz_cmp_ui(n,1)) {
        mpz_mul_ui(n,n,3); mpz_add_ui(n,n,1);
        unsigned a=mpz_scan1(n,0);
        mpz_fdiv_q_2exp(n,n,a); A+=a;t++;
    }
    int yes=t==want_t && A==want_A && mpz_cmp_ui(n,z)==0;
    mpz_clear(n);return yes;
}
static void selftest(void) {
    init();
    for(uint64_t x=3;x<(1<<18);x+=2) {
        u128 y,n=x;unsigned t,A,s=0,b=0,h=bits(n)-1;
        ENSURE(block128(x,&y,&t,&A));
        while(b<=h && n!=1) {
            n=3*n+1;unsigned a=ctz(n);n>>=a;b+=a;s++;
        }
        ENSURE(n==y);
        if(n!=1) ENSURE(t==s && A==b);
    }
    puts("SELFTEST 131071 odd sources: accelerated replay agrees with shortcut chunks");
}
int main(int argc,char **argv) {
    if(argc==2) {selftest();return 0;}
    ENSURE(argc==3);
    uint64_t z=strtoull(argv[1],0,10);
    FILE *f=fopen(argv[2],"r");ENSURE(f);init();
    uint64_t lo,hi,tested=0,unpaid=0,second=0,hits=0;
    unsigned T,A,rows=0,Lz=0;u128 p=1;
    while(p<((u128)z+2)) {p*=3;Lz++;}
    clock_t started=clock();
    while(fscanf(f,"%" SCNu64 " %" SCNu64 " %u %u",&lo,&hi,&T,&A)==4) {
        ENSURE(lo>1 && (lo&1) && (hi&1) && lo<=hi && hi<=z);
        for(uint64_t x=lo;x<=hi && x>=lo;x+=2) {
            tested++;u128 y,w;unsigned t1,a1,t2,a2;
            int ok=block128(x,&y,&t1,&a1);ENSURE(ok);
            if(y<x) continue;
            unpaid++;
            unsigned K2=bits(y);
            if(t1+Lz>T || t1+K2<T || a1+K2>A) continue;
            second++;
            int yes;
            if(block128(y,&w,&t2,&a2))
                yes=w==z && t1+t2==T && a1+a2==A;
            else yes=big_second(y,z,T-t1,A-a1);
            if(yes) {printf("HIT %" PRIu64 " T %u A %u\n",x,T,A);fflush(stdout);hits++;}
        }
        rows++;
        if(rows%100==0) {
            printf("PROGRESS rows %u tested %" PRIu64 " unpaid %" PRIu64
                   " second %" PRIu64 " cpu_seconds %.3f\n",rows,tested,unpaid,second,
                   (double)(clock()-started)/CLOCKS_PER_SEC);fflush(stdout);
        }
    }
    ENSURE(feof(f));fclose(f);
    printf("DONE target %" PRIu64 " rows %u tested %" PRIu64
           " unpaid %" PRIu64 " second %" PRIu64 " fallbacks %" PRIu64
           " hits %" PRIu64 " cpu_seconds %.3f\n",z,rows,tested,unpaid,second,
           fallbacks,hits,(double)(clock()-started)/CLOCKS_PER_SEC);
    return 0;
}
