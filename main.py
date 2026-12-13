from glob import*
import re
p=glob('/input/*')[0]
a=[]
for g in re.split(r'\d+ \d+\n',open(p).read())[1:]:
 w=g.find('\n')+1;g+='\n'*w;d={g.find('S'):0};q=[*d]
 for x in q:
  for j in x+1,x-1,x+w,x-w:
   if g[j]>'#'and j not in d:d[j]=d[x]+1;q+=j,
 a+=d.get(g.find('E'),-1),
open(p.replace('in','out'),'w').write('\n'.join(map(str,a)))
