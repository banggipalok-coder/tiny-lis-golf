import bisect,glob,os
def f(b=bisect.bisect_left,g=os.getenv):
 I=g("MAKEFUN_INPUT_DIR","/input");O=g("MAKEFUN_OUTPUT_DIR","/output")
 for p in glob.glob(I+"/*.in"):
  d=[*map(int,open(p).read().split())];o=open(O+p[len(I):-2]+"out","w");i=1
  for _ in[0]*d[0]:
   t=[]
   for x in d[i+1:(i:=i+1+d[i])]:
    j=b(t,x);t[j:j+1]=x,
   print(len(t),file=o)
f()