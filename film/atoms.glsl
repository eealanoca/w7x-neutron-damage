#version 330
in vec2 st;
in vec4 mat;
in float depth;
out vec4 f;
void main(){
 float a=dot(st,st);
 if(a>1.)discard;
 float halfw=max(0.003,fwidth(a));
 float z=sqrt(1.-a);
 vec3 n=vec3(st,z),v=vec3(0.,0.,1.);
 vec3 r=reflect(-v,n);
 vec3 L=normalize(vec3(-.49,.72,.58));
 float NL=max(0.,dot(n,L));
 float G=clamp(.36+.69*r.y+.31*r.x,0.,1.);
 float spec=pow(max(0.,dot(r,L)),24.)+.49*pow(max(0.,dot(r,normalize(vec3(.8,-.25,-.6)))),32.);
 float rim=pow(1.-z,2.);
 vec3 clr=mat.rgb*(.14+.56*NL+.46*G+.23*max(r.x,0.)+.15*max(r.y,0.));
 clr+=vec3(.98,.94,.87)*spec*.88+(.66*mat.rgb+vec3(.092,.115,.125))*rim;
 clr+=mat.rgb*mat.a;
 f=vec4(clr,(1.-smoothstep(1.-halfw*.75,1.,a)));
 gl_FragDepth=gl_FragCoord.z-z*depth;
}
