// Biot-Savart midpoint sum and fourth-order Runge-Kutta field-line integration.
#include <cstdio>
#include <cmath>
#include <vector>
struct V{
 double x,y,z;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(double a)const{return {a*x,a*y,a*z};}
};
struct S{V x,dl;};
std::vector<S> seg;
V field(V v){
 V f{};for(const S &s:seg){V d=v-s.x,l=s.dl; double r=d.x*d.x+d.y*d.y+d.z*d.z,k=1./(r*sqrt(r));
 f.x+=(l.y*d.z-l.z*d.y)*k; f.y+=(l.z*d.x-l.x*d.z)*k;f.z+=(l.x*d.y-l.y*d.x)*k;}
 return f;
}
V unit(V x){V a=field(x);return a*(1/sqrt(a.x*a.x+a.y*a.y+a.z*a.z));}
int main(){S s;while(scanf("%lf%lf%lf%lf%lf%lf",&s.x.x,&s.x.y,&s.x.z,&s.dl.x,&s.dl.y,&s.dl.z)==6)seg.push_back(s);
 double ds=.060;
 printf("line,s_m,x_m,y_m,z_m,B_T\n");
 for(int k=0;k<5;k++){
 V x={5.98639+k*.04,0,0};
 for(int j=0;j<=1210;j++){
 V b=field(x);printf("%d,%.4f,%.8f,%.8f,%.8f,%.8f\n",k,j*ds,x.x,x.y,x.z,sqrt(b.x*b.x+b.y*b.y+b.z*b.z));
 V a1=unit(x),a2=unit(x+a1*(ds*.5)),a3=unit(x+a2*(ds*.5)),a4=unit(x+a3*ds);
 x=x+(a1+(a2+a3)*2+a4)*(ds/6);
 }}}
