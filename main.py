import os,json,urllib.request
U=os.environ['MAKEFUN_ENV_URL']
def P(p,o):
 q=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.load(urllib.request.urlopen(q,timeout=9))
NM=[];NB=[]
for i in range(32):
 f=2*(i%4)+(i//4)%2;r=i//4+1
 NM.append(chr(97+f)+str(r))
 t=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=f+a,r+b
  if 0<=x<8 and 1<=y<=8:
   m=(y-1)*4+(x-(1-y%2))//2;X,Y=f+2*a,r+2*b
   l=(Y-1)*4+(X-(1-Y%2))//2 if 0<=X<8 and 1<=Y<=8 else -1
   t.append((m,l))
  else:t.append((-1,-1))
 NB.append(t)
def jp(B,i,v,ph,cp):
 o=[]
 for d in((0,2) if v==1 else(1,3) if v==-1 else(0,1,2,3)):
  m,l=NB[i][d]
  if l>=0 and B[m]*v<0 and not B[l]:
   w=B[m];B[m]=0;B[i]=0
   cr=(v==1 and l>27)or(v==-1 and l<4)
   n=2*v if cr else v
   B[l]=n
   s=jp(B,l,n,ph+[l],cp+[(m,abs(w))]) if not cr else[]
   B[l]=0;B[i]=v;B[m]=w
   if s:o+=s
   else:o.append((ph+[l],cp+[(m,abs(w))]))
 return o
def gn(B,s):
 c=[]
 for i,v in enumerate(B):
  if v*s>0:c+=jp(B,i,v,[i],[])
 if c:return c
 q=[]
 for i,v in enumerate(B):
  if v*s>0:
   for d in((0,2) if v==1 else(1,3) if v==-1 else(0,1,2,3)):
    m,l=NB[i][d]
    if m>=0 and not B[m]:q.append(([i,m],[]))
 return q
def ev(B,s):
 m=0;p=0;n=0
 for i,v in enumerate(B):
  if v:
   n+=1;g=1 if v*s>0 else-1
   if v*v==4:m+=170*g;f=2*(i%4)+(i//4)%2;p+=(8-abs(f-3)-abs(i//4-3))*g
   else:m+=100*g;r=i//4+1;p+=((r-1) if v==1 else(8-r))*5*g
 return m+p+(24-n)*m//24
C=25000;N=0;TT={}
class X(Exception):pass
def ap(B,mv):
 D=B[:];p=D[mv[0][0]];D[mv[0][0]]=0
 for m,a in mv[1]:D[m]=0
 z=mv[0][-1]
 D[z]=2*(1 if p>0 else-1) if(p==1 and z>27)or(p==-1 and z<4) else p
 return D
def qs(B,s,al,be,qd):
 global N
 x=ev(B,s)
 if x>=be:return be
 if x>al:al=x
 if qd<=0:return al
 ms=gn(B,s)
 if not ms:return -10000
 if not ms[0][1]:return al
 ms.sort(key=lambda mv:-sum(170 if a==2 else 100 for _,a in mv[1]))
 for mv in ms:
  N+=1
  if N>C:raise X
  v=-qs(ap(B,mv),-s,-be,-al,qd-1)
  if v>=be:return be
  if v>al:al=v
 return al
def sr(B,s,d,al,be):
 global N
 N+=1
 if N>C:raise X
 if d<=0:return qs(B,s,al,be,12)
 k=(tuple(B),s);e=TT.get(k)
 if e and e[0]>=d:
  _,v,f,bm=e
  if f==0:return v
  if f==1:
   if v>=be:return v
   al=v if v>al else al
  elif f==2:
   if v<=al:return v
   be=v if v<be else be
 ms=gn(B,s)
 if not ms:return -10000-d
 bm=e[3] if e else None
 ms.sort(key=lambda mv:(-(mv[0]==bm),-sum(170 if a==2 else 100 for _,a in mv[1])))
 a0=al;bv=-10**9;bb=None
 for mv in ms:
  v=-sr(ap(B,mv),-s,d-1,-be,-al)
  if v>bv:bv=v;bb=mv[0]
  if v>al:al=v
  if al>=be:break
 TT[k]=(d,bv,0 if bv>a0 and bv<be else 1 if bv>=be else 2,bb)
 return bv
def rt(B,s,d,al,be):
 ms=gn(B,s)
 if not ms:return -10000-d,None
 ms.sort(key=lambda mv:-sum(170 if a==2 else 100 for _,a in mv[1]))
 bv=-10**9;bb=None
 for mv in ms:
  v=-sr(ap(B,mv),-s,d-1,-be,-al)
  if v>bv:bv=v;bb=mv[0]
  if v>al:al=v
  if al>=be:break
 return bv,bb
def ch(B,s,lg):
 global N
 N=0
 if len(TT)>300000:TT.clear()
 ms=gn(B,s)
 if not ms:return lg[0] if lg else None
 bm=ms[0][0];sc=0
 for d in range(1,40):
  try:
   al,be=(sc-30,sc+30) if d>1 else(-10**9,10**9)
   v,b=rt(B,s,d,al,be)
   if v<=al or v>=be:v,b=rt(B,s,d,-10**9,10**9)
   sc,bm=v,b
  except X:break
 r=''.join(NM[x] for x in bm)
 return r if not lg or r in lg else lg[0]
def main():
 while True:
  g=P('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   ps=g['position'].split();B=[0]*32
   mp={'.':0,'b':1,'B':2,'w':-1,'W':-2}
   for i,y in enumerate(ps[0][:32]):B[i]=mp[y]
   s=1 if ps[1]=='b' else-1
   lg=g.get('legal_moves') or[]
   try:mv=ch(B,s,lg)
   except Exception:mv=lg[0] if lg else None
   if not mv:break
   try:g=P('/move',{'game':g['game'],'move':mv})
   except Exception:
    try:g=P('/move',{'game':g['game'],'move':lg[0]})
    except Exception:
     try:P('/resign',{'game':g['game']})
     except Exception:pass
     break
if __name__=='__main__':main()
