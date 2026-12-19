from PIL import Image,ImageFont,ImageDraw,ImageFilter,ImageOps,ImageChops,ImageColor
import sys,os,numpy as np,math,json,time,io,functools
from pathlib import Path
from math import pi,cos,sin
from functools import lru_cache as cache
def read(f):return json.loads(Path(f).read_text())
from chapters import *
import drawing as aa
W,H=1920,1080
F=60
# Neutral typography with material-specific colours.
ink='#101113';white='#f0f0f0';text='#d6d6d6';silver='#bababa';muted='#979797';sep='#444547'
cu='#d08958';ivory='#eac791';sage='#8dad9e';iron='#87939e';rust='#bc6750';cream='#ddccab';blue='#91aeba'
def fmt(v,n=2):return f'{v:,.{n}f}'
def sat(t):return min(1.,max(0.,t))
def ss(t):t=sat(t);return t*t*(3.-2.*t)
def interp(u,lo,hi):return lo+(hi-lo)*u

@cache(300)
def font(n,w='r'):
    name=dict(r='SF-Pro-Display-Regular',m='SF-Pro-Display-Medium',b='SF-Pro-Display-Semibold',t='SF-Pro-Text-Regular',u='SF-Mono-Regular',s='NewYorkExtraLarge-Regular',i='NewYorkExtraLarge-RegularItalic',h='NewYorkExtraLarge-Medium')[w]
    p=Path.home()/'.fonts'/(name+'.otf')
    if not p.exists():
        p='DejaVuSansMono.ttf' if w=='u' else 'DejaVuSerif.ttf' if w in ('s','h','i') else 'DejaVuSans.ttf'
    return ImageFont.truetype(str(p),n,layout_engine=ImageFont.Layout.BASIC)
def start(bg=None):
    global im,d,ptr
    im=bg if bg is not None else Image.new('RGB',(W,H),ink)
    d=ImageDraw.Draw(im)
    ptr=dict(im.im.unsafe_ptrs)['image32'] if aa.enabled and im.mode=='RGB' else None
@cache(1900)
def label(msg,n,w,limit):
    f=font(n,w)
    if limit and f.getlength(msg)>limit:
        n=int(n*limit/f.getlength(msg));f=font(n,w)
    l,b,r,t=f.getbbox(msg,anchor='lm')
    img=Image.new('L',(r-l,t-b))
    ImageDraw.Draw(img).text((-l,-b),msg,anchor='lm',font=f,fill=255)
    return img,l,b,f.getlength(msg)
def tx(x,y,msg,n=32,w='r',c=white,a='l',limit=0):
    img,l,b,width=label(str(msg),n,w,limit)
    x=int(x+l-(0 if a=='l' else width if a=='r' else width*.5))
    y=int(y+b)
    if x< -5 or x+img.width>W+5 or y<0 or y+img.height>H:raise ValueError((x,y,msg))
    im.paste(c,(x,y,x+img.width,y+img.height),img)
def ln(pts,c=sep,w=2):
    if ptr:return aa.line(ptr,pts,c,w)
    d.line([tuple(p[:2]) for p in pts],fill=c,width=w,joint='curve')
def rect(x,y,x1,y1,c):
    if ptr:return aa.box(ptr,x,y,x1,y1,aa.rgb(c))
    d.rectangle((x,y,x1,y1),fill=c)
def dot(x,y,r,c=white,stroke=None,w=2):
    if ptr:return aa.disc(ptr,x,y,r,aa.rgb(c),aa.rgb(stroke),w)
    d.ellipse((x-r,y-r,x+r,y+r),fill=c,outline=stroke,width=w)
def diamond(x,y,r,c):
    p=[(x,y-r),(x+r,y),(x,y+r),(x-r,y),(x,y-r)]
    d.polygon(p,fill=ink);ln(p,c,4)
def textblock(x,y,s,size=32,limit=675,c=text,w='r'):
    f=font(size,w);rows=[]
    for seg in s.split('~'):
        r=''
        for word in seg.split():
            if r and f.getlength(r+' '+word)>limit:
                rows.append(r);r=''
            r=(r+' '+word).strip()
        rows.append(r)
    for v in rows:tx(x,y,v,size,w,c,limit=limit);y+=round(size*1.30)
    return y
@cache(320)
def equation(t,n,limit):
    import matplotlib as mpl
    from matplotlib.mathtext import math_to_image
    from matplotlib.font_manager import FontProperties
    mpl.rcParams['mathtext.fontset']='stix'
    f=io.BytesIO();math_to_image('$'+t+'$',f,prop=FontProperties(size=48),dpi=150,format='png',color='black');f.seek(0)
    a=ImageOps.invert(Image.open(f).convert('L'));a=a.crop(a.getbbox())
    r=min(n/100,limit/a.width)
    return a.resize((round(r*a.width),round(r*a.height)),Image.Resampling.LANCZOS)
def eq(x,y,t,n=56,limit=738,a='l'):
    m=equation(t,n,limit);left=round(x-{'l':0,'r':1,'c':.5}[a]*m.width);top=round(y-m.height*.5)
    assert 0<=left and 0<=top and left+m.width<=W and top+m.height<=H,(t,m.size,x,y)
    im.paste(white,(left,top,left+m.width,top+m.height),m)
def top(k,src='',small=False):
    i,sec=section_id(k)
    cap=src if k==8 and small and src else cards[k][1]
    tx(90,66,f'{i:02}    {sec}',25,'m',silver,limit=676)
    tx(1830,66,cap,25,'r',text,'r',1016)
    ln([(90,112),(1830,112)],sep)
    if not small:tx(87,184,titles[k],59,'m',white,limit=1340 if k<6 else 1728)
def footer(k,txt):
    ln([(90,953),(1830,953)],sep)
    tx(91,1007,txt,25,'t',silver,limit=1590)
    tx(1831,1008,f'{k+1:02d}   /   44',22,'u',text,'r')
def rule(x,y,w=650):ln([(x,y),(x+w,y)],sep)
def leader(x,y,xx,yy,txt,color=white,side='l',lim=400):
    offset=14 if side=='l' else -14
    ln([(x,y),(xx,yy),(xx+offset,yy)],'#cccccc',2)
    dot(x,y,7,color,ink,2);tx(xx+offset*1.5,yy,txt,27,'m',white,side,lim)
def info(x,y,tit,cap,sz=43,lim=700):
    if tit.startswith('$'):
        nn=sz+7
        if 'B(B-1)' in tit:nn=39
        eq(x,y,tit[1:],nn,lim)
    else:tx(x,y,tit,sz,'m',white,limit=lim)
    if cap:textblock(x,y+70,cap,30,lim,silver)
def side(j,items,x=92,lim=710):
    for i,(tit,cap) in enumerate(items[:j+1]):
        y=337+211*i
        if i:rule(x,y-86,lim)
        info(x,y,tit,cap,47,lim)
def legend(x,y,label,color,n=27):
    rect(x,y-8,x+28,y+8,color);tx(x+42,y,label,n,'r',text)
def stamp(x,y,num,unit,cap,lim=690):
    tx(x,y,num,90,'s',white,limit=lim)
    tx(x,y+83,unit,32,'m',text,limit=lim)
    textblock(x,y+154,cap,32,lim,silver)
def drawline(x,y,l,h,xx,yy,xc,yc,xlabel,ylabel,xxfmt=None,yyfmt=None):
    def map1(a,b):return (x+(a-xx[0])/(xx[1]-xx[0])*l,y+h-(b-yy[0])/(yy[1]-yy[0])*h)
    for j,a in enumerate(yc):
        X,Y=map1(xx[0],a);ln([(x,Y),(x+l,Y)],sep if j==0 else '#303134',2)
        tx(x-20,Y,yyfmt[j] if yyfmt else fmt(a,0),24,'u',silver,'r')
    for j,a in enumerate(xc):
        X,Y=map1(a,yy[0]);ln([(X,Y),(X,Y+9)],muted,2)
        tx(X,Y+37,xxfmt[j] if xxfmt else fmt(a,0),24,'u',silver,'c')
    tx(x,y-52,ylabel,28,'m',text,limit=l)
    tx(x+l,y+h+92,xlabel,26,'t',silver,'r',l)
    return map1
def path(f,x,y,p=1,c=cu,w=5):
    q=sat(p)*(len(x)-1)
    n=int(q)+1
    pts=[f(a,b) for a,b in zip(x[:n],y[:n])]
    if n<len(x):pts.append(f(interp(q%1,x[n-1],x[n]),interp(q%1,y[n-1],y[n])))
    ln(pts,c,w);dot(*pts[-1],6,c)
def rowbar(x,y,w,label,value,r,col):
    tx(x,y,label,29,'m',text,limit=170);rect(x+186,y-11,x+186+(w-362)*r,y+11,col);tx(x+w,y,value,28,'u',white,'r',175)
@cache(12)
def still(n):
    p=Path('assets/'+n+'.png')
    return Image.open(p).convert('RGB')
@cache(6)
def grade(w,h,src):
    y,x=np.mgrid[0:h:4,0:w:4]
    c=np.clip(np.minimum((x/w-.245)*2.6,1.)*np.minimum(1,(1.02-y/h)*4.8)*np.minimum(1.,y/h*9),0,1)
    if src==1:c=np.clip(np.minimum((x/w-.35)*4.5,1.)*np.minimum(1,(.965-y/h)*5.1)*np.minimum(1.,(y/h-.188)*7.6),0,1)
    if src==2:c=np.clip(np.minimum((x/w-.07)*1.31,1.)*np.minimum(1,(1.10-y/h)*3)*np.minimum(1.,y/h*6),0,1)
    if src==3:c=np.clip(np.minimum((x/w-.419)*4.13,1.)*np.minimum(1,(.94-y/h)*3.2)*np.minimum(1.,y/h*5),0,1)
    return Image.fromarray((255*c).astype('uint8')).resize((w,h),Image.Resampling.BILINEAR)
@cache(7)
def photo(n,z=1.0,x=1265,y=507,src=0):
    a=still(n);size=a.width/(z*W)
    v=a.transform((W,H),Image.Transform.AFFINE,(size,0,a.width/2-x*size,0,size,a.height/2-y*size),Image.Resampling.BILINEAR,fillcolor=ink)
    return Image.composite(v,Image.new('RGB',(W,H),ink),grade(W,H,src))
Y,X=np.mgrid[0:H:4,0:W:4]
shade=Image.fromarray((255*np.clip(np.minimum(np.minimum((Y/H-.06)*5.4,(.93-Y/H)*5.7),1),0,1)).astype('uint8')).resize((W,H),Image.Resampling.BILINEAR)
def frame(n,fase=None):
    a=Image.open('assets/flight/%03d.jpg'%n).convert('RGB')
    if n<130:
        z=Image.open('assets/emission/%03d.jpg'%((n+31 if fase is None else fase+89)%144))
        box=(347+n,62,883+n,354)
        fog=z.crop(box).filter(ImageFilter.GaussianBlur(6)).resize(a.size,Image.Resampling.BILINEAR)
        a=Image.blend(a,ImageChops.screen(a,fog),.39*(1-ss((n-69)/61)))
    glow=a.resize((384,216)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.Resampling.BILINEAR)
    return Image.composite(ImageChops.add(a.resize((W,H),Image.Resampling.BILINEAR),glow,scale=1.13),Image.new('RGB',(W,H),ink),shade)
