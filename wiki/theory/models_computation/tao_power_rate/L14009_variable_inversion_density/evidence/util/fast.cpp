// Generate the coarse grid once for all native precisions.
#define QUANTILE_GRID
#include "coarse.cpp"


// Incorporate the independent 41-trit starts before running both growth laws.
constexpr int depth=510,ticks=200;
int first=28;
I support[ticks+1][depth+1];

void prepare() {
    int n,i;
    long long p;
    while(true) {
        assert(scanf("%d",&n)==1);
        if(!n)break;
        assert(scanf("%d%lld",&i,&p)==2 && 12<=i && i<=ticks);
        assert(n>=155 && n<=depth && p>0 && p<=T);
        a[i][n]=max<I>(p,a[i][n]);
        first=min(first,i);
    }
    extend(155,depth,ticks,0,first);
    for(i=first;i<=ticks;i++)for(n=155;n<=depth;n++)
        support[i][n]=a[i][n];
}

void selective(I p) {
    assert(0<p&&p<=1LL<<40);
    for(auto& r:a)fill(begin(r),end(r),0);
    for(int i=first;i<=ticks;i++)for(int n=155;n<=depth;n++)
        a[i][n+559]=(H(p)*support[i][n])>>40;
    extend(L,M,C,0,first);
}

int main(int argc,char **argv) {
    assert(argc==2||argc==3);
    readCurves(argv[1]);
    if(argc==3)prepare();
    int count;
    assert(scanf("%d",&count)==1 && count>=2);
    const int stride=3,step=2;
    int width=(C-28)/step+1;
    int size=((M-L)/stride+1)*width;
    vector<I> cells(count*size,Q);
    for(int j=1;j<count;j++) {
        long long p;
        assert(scanf("%lld",&p)==1);
        if(argc==3)selective(p);else layer(p,0);
        int t=0;
        for(int n=L;n<=M;n+=stride)
            for(int i=28;i<=C;i+=step) {
                cells[size*j+t]=Q-(a[i][n]<<16);
                assert(0<cells[size*j+t]&&cells[size*j+t]<=Q);
                t++;
            }
        assert(t==size);
    }
    vector<int> used;
    for(int t=0;t<size;t++)if(cells[size*(count-1)+t]<Q/16)used.push_back(t);
    printf("%d %d\n",count,int(used.size()));
    for(int t:used)printf("%d %d\n",L+stride*(t/width),31*(28+step*(t%width)));
    for(int j=0;j<count;j++){
        for(int t:used)printf("%lld ",(long long)cells[size*j+t]);
        puts("");
    }
}
