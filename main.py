import os
from bisect import*
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
a=list(map(int,open(i+'/'+f).read().split()))
r=[];j=1
for _ in range(a[0]):
 n=a[j];j+=1;d=[]
 for x in a[j:j+n]:
  k=bisect_left(d,x);d[k:k+1]=[x]
 j+=n;r.append(str(len(d)))
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(r))
