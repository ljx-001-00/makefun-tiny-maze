import os;f=os.listdir('/input')[0];t=open('/input/'+f).read().split()[1:];F=open('/output/'+f[:-2]+'out','w')
while t:
 r,c=map(int,t[:2]);g='#'.join(t[2:2+r]);t=t[2+r:];op={j for j,x in enumerate(g)if x>'#'};cur={g.find('S')};d=0
 while cur and g.find('E')not in cur:
  op-=cur;cur=op&{x+v for x in cur for v in(1,-1,-~c,~c)};d+=1
 print(d if cur else-1,file=F)
