import os,bisect
i=os.listdir('/input')[0]
t=[*map(int,open('/input/'+i).read().split())]
p=1;o=''
for _ in[0]*t[0]:
 n=t[p];p+=1;d=[]
 for x in t[p:p+n]:
  j=bisect.bisect_left(d,x);d[j:j+1]=[x]
 p+=n;o+=f'{len(d)}\n'
open('/output/'+i[:-2]+'out','w').write(o)
