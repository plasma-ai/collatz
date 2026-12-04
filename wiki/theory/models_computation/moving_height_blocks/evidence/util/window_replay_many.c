/* Fixed-J version of the exact shortcut replay, with GMP overflow fallback. */
#define main two_block_main
#include "window_replay.c"
#undef main

static int finish_big(u128 source,uint64_t x,uint64_t z,unsigned left,
                      unsigned t,unsigned A,unsigned T,unsigned targetA) {
    fallbacks++;
    mpz_t n;mpz_init(n);
    uint64_t words[2]={(uint64_t)source,(uint64_t)(source>>64)};
    mpz_import(n,2,-1,sizeof(uint64_t),0,0,words);
    while(left--) {
        unsigned h=mpz_sizeinbase(n,2)-1,localA=0;
        while(localA<=h && mpz_cmp_ui(n,1)) {
            mpz_mul_ui(n,n,3);mpz_add_ui(n,n,1);
            unsigned a=mpz_scan1(n,0);
            mpz_fdiv_q_2exp(n,n,a);localA+=a;t++;
        }
        A+=localA;
        if(mpz_cmp_ui(n,x)<0 || t>T || A>targetA) {mpz_clear(n);return 0;}
    }
    int yes=t==T && A==targetA && mpz_cmp_ui(n,z)==0;
    mpz_clear(n);return yes;
}
int main(int argc,char **argv) {
    ENSURE(argc==4);
    uint64_t z=strtoull(argv[1],0,10);
    unsigned J=atoi(argv[3]);ENSURE(J>=1);
    FILE *f=fopen(argv[2],"r");ENSURE(f);init();
    uint64_t lo,hi,tested=0,hits=0,completed=0;
    unsigned T,A,rows=0;
    clock_t started=clock();
    while(fscanf(f,"%" SCNu64 " %" SCNu64 " %u %u",&lo,&hi,&T,&A)==4) {
        ENSURE(lo>1 && (lo&1) && (hi&1) && lo<=hi && hi<=z);
        unsigned K=bits(lo);
        for(uint64_t x=lo;x<=hi && x>=lo;x+=2) {
            tested++;u128 n=x;unsigned t=0,a=0;int yes=1;
            for(unsigned j=0;j<J;j++) {
                u128 next;unsigned tj,aj;
                if(!block128(n,&next,&tj,&aj)) {
                    yes=finish_big(n,x,z,J-j,t,a,T,A);
                    if(yes) n=z,t=T,a=A;
                    break;
                }
                n=next;t+=tj;a+=aj;
                if(n<x || t>T || a+(J-j-1)*K>A) {yes=0;break;}
            }
            if(yes) completed++;
            if(yes && n==z && t==T && a==A) {
                printf("HIT %" PRIu64 " J %u T %u A %u\n",x,J,T,A);
                fflush(stdout);hits++;
            }
        }
        rows++;
        if(rows%500==0) {
            printf("PROGRESS rows %u tested %" PRIu64 " completed %" PRIu64
                   " cpu_seconds %.3f\n",rows,tested,completed,
                   (double)(clock()-started)/CLOCKS_PER_SEC);fflush(stdout);
        }
    }
    ENSURE(feof(f));fclose(f);
    printf("DONE target %" PRIu64 " J %u rows %u tested %" PRIu64
           " completed %" PRIu64 " fallbacks %" PRIu64
           " hits %" PRIu64 " cpu_seconds %.3f\n",z,J,rows,tested,completed,
           fallbacks,hits,(double)(clock()-started)/CLOCKS_PER_SEC);
    return 0;
}
