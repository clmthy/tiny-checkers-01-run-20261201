import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh";W=10000
A=[];B=[]
for q in range(32):
 r=q>>2;c=(q&3)*2+(r&1);a=[];b=[]
 for w in range(4):
  d=w//2*2-1;v=w%2*2-1
  x=r+d;y=c+v;a.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  x=r+2*d;y=c+2*v;b.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
 A.append(tuple(a));B.append(tuple(b))
P=[];K=[];R=[]
for i in range(32):
 r=i>>2;c=(i&3)*2+(r&1)
 P.append(100+r*5+(2<=c<=5)*4+(r==0)*6)
 K.append(165+7-abs(c-3)-abs(r-3))
 R.append((7-r)*4+(7-c)//2)
T=tuple(tuple(-(K,P)[j][R[i]] for i in range(32)) for j in (0,1))+((0,)*32,tuple(P),tuple(K))
def p(a,b):
 q=u.Request(U+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as w:return json.load(w)
 except e.HTTPError as x:sys.exit(x.code)
def f(i):
 q=i>>2;return F[(i&3)*2+(q&1)]+str(q+1)
def D(z,s):return (0,1,2,3) if abs(z)==2 else ((2,3) if s>0 else (0,1))
def j(b,s,q,t,o):
 z=b[q]
 for w in D(z,s):
  l=B[q][w]
  if l<0 or b[l]:continue
  m=A[q][w];y=b[m]
  if y and y*s<0:
   a=b[:];a[l]=z;a[q]=0;a[m]=0;r=l>>2
   if abs(z)==1 and r==(7 if s>0 else 0):a[l]=2*s;o.append(t+(l,));continue
   k=len(o);j(a,s,l,t+(l,),o)
   if len(o)==k:o.append(t+(l,))
def C(b,v):
 s=(len(v)-1)*100
 if v[1] in B[v[0]]:
  for a,z in zip(v,v[1:]):
   for w in range(4):
    if B[a][w]==z:s+=165 if abs(b[A[a][w]])==2 else 100;break
 if abs(b[v[0]])==1 and v[-1]>>2 in (0,7):s+=50
 return s
def h(b,s):
 o=[]
 for i,z in enumerate(b):
  if z*s<=0:continue
  for w in D(z,s):
   l=B[i][w]
   if l>=0 and not b[l]:
    y=b[A[i][w]]
    if y and y*s<0:j(b,s,i,(i,),o);break
 return [(C(b,v),v) for v in o]
def g(b,s):
 o=h(b,s)
 if o:return o
 o=[]
 for i,z in enumerate(b):
  if z*s<=0:continue
  for w in D(z,s):
   k=A[i][w]
   if k>=0 and b[k]==0:o.append((50 if abs(z)==1 and k>>2 in (0,7) else 0,(i,k)))
 return o
def y(b,v):
 a=b[:];z=a[v[0]];a[v[0]]=0;c=False
 for x,w in zip(v,v[1:]):
  for d in range(4):
   if B[x][d]==w:a[A[x][d]]=0;c=True;break
 r=v[-1]>>2
 if abs(z)==1 and r%7==0:z=2 if z>0 else -2
 a[v[-1]]=z;return a,c
def E(b,s):
 t=0
 for i,z in enumerate(b):
  if z:t+=T[z+2][i]
 t+=t*abs(t)//2500;return t*s
N=[0];TT={};G=[12000]
class X(Exception):pass
def Q(b,s,a,l,k,q):
 N[0]+=1
 if N[0]>G[0]:raise X
 t=E(b,s)
 if t>=l:return l
 if t>a:a=t
 if q>16:return a
 o=h(b,s)
 if not o:return a
 o.sort(reverse=True)
 for _,v in o:
  x,_=y(b,v);w=-Q(x,-s,-l,-a,0,q+1)
  if w>=l:return l
  if w>a:a=w
 return a
def S(b,s,d,a,l,k,u):
 N[0]+=1
 if N[0]>G[0]:raise X
 if k>=40:return 0
 t=(tuple(b),s);e=TT.get(t)
 if e is not None and e[0]>=d:
  _,v,f,_=e
  if f==0:return v
  if f==1 and v>=l:return v
  if f==2 and v<=a:return v
 if d<=0:return Q(b,s,a,l,k,0)
 m=g(b,s)
 if not m:return -W+u
 m.sort(reverse=True)
 if e is not None:
  for i,(_,v) in enumerate(m):
   if v==e[3]:m.insert(0,m.pop(i));break
 o=None;z=a
 for n,(_,v) in enumerate(m):
  x,c=y(b,v)
  if n==0:w=-S(x,-s,d-1,-l,-a,0 if c else k+1,u+1)
  else:
   w=-S(x,-s,d-1,-a-1,-a,0 if c else k+1,u+1)
   if a<w<l:w=-S(x,-s,d-1,-l,-a,0 if c else k+1,u+1)
  if w>a:a=w;o=v
  if a>=l:break
 TT[t]=(d,a,0 if z<a<l else (1 if a>=l else 2),o)
 return a
def Y(b,s,k):
 m=g(b,s)
 if len(m)==1:return m[0][1]
 G[0]=12000+(24-sum(1 for z in b if z))*700
 m.sort(reverse=True);o=m[0][1]
 for d in range(1,13):
  N[0]=0;a=-W-1;l=W+1;u=None
  try:
   for n,(_,v) in enumerate(m):
    x,c=y(b,v)
    if n==0:w=-S(x,-s,d-1,-l,-a,0 if c else k+1,1)
    else:
     w=-S(x,-s,d-1,-a-1,-a,0 if c else k+1,1)
     if a<w<l:w=-S(x,-s,d-1,-l,-a,0 if c else k+1,1)
    if w>a:a=w;u=v
  except X:break
  if u is not None:
   o=u;m=[(t,v) for t,v in m if v!=u];m.insert(0,(999,u))
  if a>=W-20:break
 return o
def r(z):
 q=z.split();d={".":0,"b":1,"B":2,"w":-1,"W":-2}
 return [d[i] for i in q[0]],1 if q[1]=="b" else -1,int(q[2])
while True:
 z=p("/game",{})
 if z["status"]=="done":break
 TT.clear()
 while z["status"]=="your_move":
  b,s,k=r(z["position"]);v=Y(b,s,k)
  z=p("/move",{"game":z["game"],"move":"".join(f(i) for i in v)})
