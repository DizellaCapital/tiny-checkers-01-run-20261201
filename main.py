import json,os,sys,urllib.request as u
# v4: MVV capture order + C25000 + aspiration window, king 170
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh";D=[(1,1),(1,-1),(-1,1),(-1,-1)];N=[0];C=25000;T={}
def _nb():
 o=[]
 for i in range(32):
  r=i//4;f=(i%4)*2+(r&1);t=[]
  for dr,df in D:
   a=r+dr;b=f+df;c=r+2*dr;d=f+2*df
   t.append((a*4+b//2 if 0<=a<8 and 0<=b<8 else -1,c*4+d//2 if 0<=c<8 and 0<=d<8 else -1,dr))
  o.append(tuple(t))
 return o
NB=_nb()
PM=[106]*4+[102]*4+[104]*4+[106]*4+[108]*4+[112]*4+[116]*4+[120]*4
PK=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);PK.append(170+2*(3-abs(f-3)))
MIR=[(7-i//4)*4+i%4 for i in range(32)]
def W(b,m):
 v=0
 for a,z in zip(m,m[1:]):
  r=a//4;f=(a%4)*2+(r&1);R=z//4;F=(z%4)*2+(R&1)
  if abs(R-r)==2:v+=170 if abs(b[(r+R)//2*4+(f+F)//4])==2 else 100
 return v
def J(b,i,p,s,h,o):
 g=0
 for m,l,dr in NB[i]:
  if abs(p)==1 and dr!=s:continue
  if m>=0 and l>=0 and b[m]*s<0 and b[l]==0:
   g=1;c=b[:];c[m]=0;c[i]=0;c[l]=p;r=l//4
   if abs(p)==1 and r==(7 if s==1 else 0):c[l]=2*s;o.append(h+[l])
   else:J(c,l,p,s,h+[l],o)
 if not g and len(h)>1:o.append(h)
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,i,p,s,[i],c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for l0,l1,dr in NB[i]:
    if abs(p)==1 and dr!=s:continue
    if l0>=0 and b[l0]==0:m.append([i,l0])
 return m
def A(b,m,s):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  ra=a//4;fa=(a%4)*2+(ra&1);rz=z//4;fz=(z%4)*2+(rz&1)
  if abs(rz-ra)==2:c[(ra+rz)//2*4+(fa+fz)//4]=0
 c[m[-1]]=p
 if abs(p)==1 and m[-1]//4==(7 if s==1 else 0):c[m[-1]]=2*s
 return c
def E(b):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   if p==1:t+=PM[i]
   elif p==2:t+=PK[i]
   elif p==-1:t-=PM[MIR[i]]
   else:t-=PK[MIR[i]]
 return t+(24-n)*2 if t>0 else t-(24-n)*2 if t<0 else t
class X(Exception):pass
def S(b,s,d,a,e):
 N[0]+=1
 if N[0]>C:raise X
 k=(tuple(b),s,d);z=T.get(k)
 if z:
  v,f,_=z
  if f==0:return v
  if f==1:a=max(a,v)
  else:e=min(e,v)
  if a>=e:return v
 ms=G(b,s)
 if not ms:return -100000-d
 j=len(ms[0])>2 or abs(ms[0][1]//4-ms[0][0]//4)==2
 if d<=0 and not j:return (E(b)+2*len(ms))*s
 a0=a;e0=e;v=-10**9;bm=None
 if z and z[2] in ms:ms.remove(z[2]);ms.insert(0,z[2])
 else:ms.sort(key=lambda m:(-len(m),-W(b,m),-(m[-1]//4 if s==1 else 7-m[-1]//4)))
 for m in ms:
  x=-S(A(b,m,s),-s,d-1,-e,-a)
  if x>v:v=x;bm=m
  if v>=e:break
  a=max(a,v)
 if len(T)>30000:T.clear()
 T[k]=(v,0 if v>a0 and v<e0 else 1 if v>=e0 else 2,bm)
 return v
def B(b,s,ms):
 if len(ms)==1:return ms[0]
 ms.sort(key=lambda m:(-len(m),-W(b,m),-(m[-1]//4 if s==1 else 7-m[-1]//4)))
 bm=ms[0];N[0]=0;pv=0
 try:
  for d in range(1,10):
   v=-10**9;a=-10**9;cur=bm
   ms.remove(bm);ms.insert(0,bm)
   for j,m in enumerate(ms):
    if j==0 and d>=4:
     x=-S(A(b,m,s),-s,d-1,-(pv+30),-(pv-30))
     if x<=pv-30 or x>=pv+30:x=-S(A(b,m,s),-s,d-1,-10**9,-a)
    else:x=-S(A(b,m,s),-s,d-1,-10**9,-a)
    if x>v:v=x;cur=m
    a=max(a,v)
   bm=cur;pv=v
 except X:pass
 return bm
def P(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
def V(z):
 b=[0]*32
 for i,c in enumerate(z.split()[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 return b
def nm(i):
 r=i//4;return F[(i%4)*2+(r&1)]+str(r+1)
def sq(w):return (int(w[1])-1)*4+(ord(w[0])-97)//2
def mv(z,legal):
 b=V(z);s=1 if z.split()[1]=='b' else -1
 ms=[[sq(L[i:i+2]) for i in range(0,len(L),2)] for L in legal]
 return "".join(nm(i) for i in B(b,s,ms))
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":mv(g["position"],g["legal_moves"])})
