// Convert packed RGBX scanlines to limited-range BT.601 YUV420P.
// The renderer owns the row pointers and FFmpeg owns the destination.
#include <cstdint>
using byte=unsigned char;
extern "C" void yuv(byte** rgb,byte* Y, byte* U,byte* V, int sy,int sc,int w,int h){
 for(int y=0;y<h;y+=2) {
  const byte * __restrict a=rgb[y],* __restrict b=rgb[y+1];
  byte * __restrict l=Y+y*sy,* __restrict m=l+sy,* __restrict u=U+(y/2)*sc,* __restrict v=V+(y/2)*sc;
  #pragma omp simd
  for(int i=0;i<w;i++) {
   l[i]=16+((66*a[4*i]+129*a[4*i+1]+25*a[4*i+2]+128)>>8);
   m[i]=16+((66*b[4*i]+129*b[4*i+1]+25*b[4*i+2]+128)>>8);
  }
  #pragma omp simd
  for(int i=0;i<w/2;i++){
   int k=8*i;
   int R=a[k]+a[k+4]+b[k]+b[k+4],G=a[k+1]+a[k+5]+b[k+1]+b[k+5],B=a[k+2]+a[k+6]+b[k+2]+b[k+6];
   u[i]=128+((-38*R-74*G+112*B+512)>>10);
   v[i]=128+((112*R-94*G-18*B+512)>>10);
  }
 }
}
extern "C" void crossfade(byte** a,byte** b,byte** dst,int t,int w,int h){
 for(int j=0;j<h;++j) {
  const byte* __restrict aa=a[j],* __restrict bb=b[j];
  byte* __restrict d=dst[j];
  if(!__builtin_memcmp(aa,bb,4*w)){ __builtin_memcpy(d,aa,4*w); continue;}
  #pragma omp simd
  for(int i=0;i<4*w;++i)
    d[i]=(aa[i]*(256-t)+bb[i]*t+128)>>8;
 }
}

// Analytic coverage for subpixel motion. Coordinates refer to pixel centres.
#include <cmath>
#include <algorithm>
using std::min;
using std::max;
static inline void paint(byte* p,int col,float a){
 if(a<=0)return;
 if(a>=1){p[0]=col>>16;p[1]=col>>8;p[2]=col;return;}
 int b=std::lround(a*256);
 p[0]+=(b*((col>>16)-p[0])+128)>>8;
 p[1]+=(b*(((col>>8)&255)-p[1])+128)>>8;
 p[2]+=(b*((col&255)-p[2])+128)>>8;
}
extern "C" void disc(byte** dst,float x,float y,float r,int col,int edge,float w){
 for(int j=max(0,int(y-r-1));j<=min(1079,int(y+r+1));++j){
  float dy=(j-y)*(j-y);
  for(int i=max(0,int(x-r-1));i<=min(1919,int(x+r+1));++i){
   float f=r+.5f-std::sqrt(dy+(i-x)*(i-x));
   if(f<=0)continue;
   byte *p=dst[j]+4*i;
   if(col>=0)paint(p,col,f);
   if(edge>=0)paint(p,edge,min(f,w+1.f-f));
  }
 }
}
extern "C" void boxfill(byte** dst,float x0,float y0,float x1,float y1,int col){
 if(x1<x0)std::swap(x0,x1);
 if(y1<y0)std::swap(y0,y1);
 int a=max(0,(int)std::floor(x0)), b=min(1919,(int)std::ceil(x1));
 if(a>b)return;
 for(int j=max(0,(int)std::floor(y0)); j<=min(1079,(int)std::ceil(y1));j++){
  float f=min(1.f,min(j-y0+1.f,y1-j+1.f));
  byte* row=dst[j];
  if(f>=1 && b>a+1)std::fill((uint32_t*)row+a+1,(uint32_t*)row+b,0xff000000|((col&255)<<16)|(col&65280)|(col>>16));
  else for(int i=a+1;i<b;i++)paint(row+4*i,col,f);
  paint(row+4*a,col,f*min(1.f,a-x0+1.f));
  if(b>a)paint(row+4*b,col,f*min(1.f,x1-b+1.f));
 }
}
extern "C" void stroke(byte** dst,float x,float y,float X,float Y,float width,int col){
 float u=X-x,v=Y-y,R=width*.5f;
 if(u==0.f){boxfill(dst,x-(width-1)*.5f,y,x+(width-1)*.5f,Y,col);return;}
 if(v==0.f){boxfill(dst,x,y-(width-1)*.5f,X,y+(width-1)*.5f,col);return;}
 float den=1.f/(u*u+v*v),k=u/v,span=(R+.8f)*std::sqrt(1.f+k*k);
 float left=min(x,X)-R-1,right=max(x,X)+R+1;
 for(int j=max(0,int(min(y,Y)-R-1));j<=min(1079,int(max(y,Y)+R+1));++j){
  float mid=x+(j-y)*k;
  int a=max(0,int(max(left,mid-span))),b=min(1919,int(min(right,mid+span)));
  for(int i=a;i<=b;i++){
   float t=max(0.f,min(1.f,((i-x)*u+(j-y)*v)*den));
   float dx=(i-x)-t*u,dy=(j-y)-t*v;
   paint(dst[j]+4*i,col,R+.5f-std::sqrt(dx*dx+dy*dy));
  }
 }
}
extern "C" void strokes(byte** dst,float* points,int n,float width,int col){
 for(int i=1;i<n;i++,points+=2)stroke(dst,points[0],points[1],points[2],points[3],width,col);
}
