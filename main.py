from bisect import*
from glob import*
f,=glob('/input/*')
a=map(int,open(f).read().split())
o='';next(a)
for n in a:
 d=[]
 for _ in range(n):
  x=next(a);i=bisect(d,x-1);d[i:i+1]=[x]
 o+=f'{len(d)}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
