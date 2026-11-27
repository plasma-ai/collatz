/* Actual geometric-reset incoming law from all originals m<2^N, applied
 * to complete half-heads rooted at z<2^H. Omitted originals stay omitted;
 * this is a finite-source diagnostic, not the infinite incoming law. */
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
#include <math.h>
#define NG 4096
#define NH 26
static uint64_t win(uint64_t x,double *lg){
    unsigned h=63-__builtin_clzll(x);if(!h)h=1;unsigned o=0;
    for(unsigned j=0;j<h;j++) {
        if(x&1){if(x>(UINT64_MAX-1)/3){fputs("overflow\n",stderr);exit(1);}x=(3*x+1)/2;o++;}
        else x/=2;
    }
    *lg=o*log(3.)-h*log(2.);return x;
}
static double w(uint64_t m){uint64_t x=m+1;int a=0;while(x%3==0){x/=3;a++;}return exp2(1.4*a)*pow((double)(m+1),-1.75);}
int main(int argc,char**argv){
    if(argc!=3)return 2;int N=atoi(argv[1]),H=atoi(argv[2]);if(H<2||H>N||N>25)return 2;
    uint64_t Z=1ULL<<H,M=1ULL<<N;double *b=calloc(Z,sizeof(double));if(!b)return 1;
    static double U[NH][NG],V[NH];static unsigned maxg[NH];
    for(uint64_t m=1;m<M;m++) {
        double wm=w(m),lg=0;uint64_t x=m,z=m;unsigned g=0;
        if(m<Z)b[m]+=wm;
        while(x>1){double v;x=win(x,&v);lg+=v;if(++g==NG){fputs("unpaid source\n",stderr);return 1;}
            if(x<=z/2){z=x;if(z<Z)b[z]+=wm*exp(.35*lg);}
        }
    }
    for(uint64_t z=2;z<Z;z++){
        unsigned h=63-__builtin_clzll(z);V[h]+=w(z);uint64_t x=z;double lg=0;unsigned g=0;
        while(x>z/2){U[h][g]+=b[z]*exp(.35*lg);if(g>maxg[h])maxg[h]=g;
            double v;x=win(x,&v);lg+=v;if(++g==NG){fputs("unpaid head\n",stderr);return 1;}
        }
    }
    printf("# Original sources m<2^%d; roots z<2^%d; future complete per root; omitted originals not bounded here.\n",N,H);
    for(int h=1;h<H;h++){
        double sum=0,mr=0;unsigned mg=0;for(unsigned g=0;g<=maxg[h];g++){sum+=U[h][g];if(g<maxg[h]&&U[h][g+1]/U[h][g]>mr){mr=U[h][g+1]/U[h][g];mg=g;}}
        printf("B %d b/V %.9g head_mean %.9g max_ratio %.9g age %u\n",h,U[h][0]/V[h],sum/U[h][0],mr,mg);
        for(unsigned g=0;g<=maxg[h];g++)printf("U %d %u %.12g\n",h,g,U[h][g]);
    }
    free(b);return 0;
}
