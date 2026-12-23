// Upper bounds for E[(log2(1+S) - i/2)_+] and the terminal density penalty.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cassert>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
constexpr int Q=1<<20,J=96,M=6561,N=177147;
using I=long long;
using Row=array<int,J+1>;
int F[J+1],p[M],cost[M],lim[J+1];
Row cf[J+1];
int mix(int a,int b,int prob){
    I d=I(b)-a;
    return a+int((d*(prob+(d>0))+160LL*Q*Q+Q-1)/Q-160*Q);
}
void load(){
    for(int &x:F)assert(scanf("%d",&x)==1&&x>=0&&x<=J*Q/2);
    for(int x=0;x<M;x++)assert(scanf("%d%d",&p[x],&cost[x])==2&&p[x]>=0&&p[x]<=Q&&cost[x]>=0&&cost[x]<=3*Q);
    for(int i=0;i<=J;i++){
        int prev=0;
        for(int j=0;j<=J;j++){
            int f=max(0,F[j]-i*Q/2);
            int slope=j==J?Q:2*(max(0,F[j+1]-i*Q/2)-f);
            assert(slope>=0&&slope<=2*Q);
            cf[i][j]=max(0,slope-prev);
            prev=slope;
        }
        lim[i]=9*Q/(1<<(i/8));
    }
}
int main(){
    load();
    vector<Row>f(N),g(N),u(N/3);
    for(int x=1;x<N;x++)if(x%3)copy_n(lim,J+1,f[x].begin());
    for(int k=0;k<210;k++){
        for(int i=0;i<N/3;i++)for(int j=0;j<=J;j++)
            u[i][j]=max({f[i][j],f[i+N/3][j],f[i+2*N/3][j]});
        for(int x=1;x<N;x++)if(x%3){
            int y=2*x%N;
            const auto&a=f[y];const auto&b=u[y/3];
            for(int i=0;i<=J;i++){
                I s=0;
                for(int j=0;j<=J;j++)s+=I(cf[i][j])*a[j];
                int A=(s+Q-1)/Q;
                int B=i<2?b[0]+(585*Q+999)/1000-i*Q/2:
                    (I(17)*b[i-2]+I(83)*b[i-1]+99)/100;
                assert(0<=A&&A<80*Q);
                g[x][i]=min(lim[i],mix(A,B,p[x%M]));
            }
        }
        f.swap(g);
    }
    constexpr int H=129140163;
    int start[M];
    for(int&x:start)assert(scanf("%d",&x)==1 && x>=0 && x<80*Q);
    vector<int>a(H),b(H),c(H/3);
    for(int r:{200}){
        for(int x=1;x<H;x++)if(x%3){
            const auto& v=f[x%N];
            a[x]=start[x%M]+(846LL*cost[x%M]+999)/1000+(r*(75LL*v[0]+290LL*v[1]+380LL*v[2]+750LL*v[3])+99999)/100000;
        }
        for(int k=0;k<60;k++){
            for(int i=0;i<H/3;i++)c[i]=max({a[i],a[i+H/3],a[i+2*H/3]});
            for(int x=1;x<H;x++)if(x%3){
                int y=2*x%H;
                b[x]=mix(a[y],c[y/3],p[x%M]);
            }
            a.swap(b);
        }
        assert(*max_element(a.begin(),a.end())<=Q+7457071);
        printf("power %d full joint cost %d / %d\n",r,*max_element(a.begin(),a.end()),Q);fflush(stdout);
    }
}
