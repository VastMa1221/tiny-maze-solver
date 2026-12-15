import os
for f in os.listdir('/input'):
 l=open('/input/'+f).read().split();i=1;o=''
 while i<len(l):
  r,c=map(int,l[i:i+2]);g=' '.join(l[i+2:i+r+2])+' '*101;i+=r+2;d={g.find('S'):0};q=[*d]
  for x in q:
   for y in x-1,x+1,x-c-1,x+c+1:
    if(g[y]in'.SE')>(y in d):d[y]=d[x]+1;q+=y,
  o+=f"{d.get(g.find('E'),-1)}\n"
 open('/output/'+f[:-3]+'.out','w').write(o)
