import os
from bisect import*
f=os.listdir('/input')[0]
g=map(int,open('/input/'+f).read().split())
o=[]
for _ in[0]*next(g):
 d=[]
 for _ in[0]*next(g):
  x=next(g);j=bisect_left(d,x);d[j:j+1]=[x]
 o+=len(d),
print(*o,sep='\n',file=open('/output/'+f[:-2]+'out','w'))
