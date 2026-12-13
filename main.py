import os,re
p='/input/';f,=os.listdir(p);o=open('/output/'+f[:-2]+'out','w')
for g in re.split(r'\d+',open(p+f).read())[3::2]:
 c=g.find('\n',1);g+='#'*c;q=[g.find('S')];d=[0]*14641
 for x in q:
  for z in 1,-1,c,-c:
   if g[y:=x+z]>'#'and d[y]<1:d[y]=d[x]+1;q+=[y]
 print(d[g.find('E')]or-1,file=o)