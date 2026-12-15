import glob,bisect
f=glob.glob('/input/*')[0]
o=open(f.replace('in','out'),'w')
for s in[*open(f)][2::2]:
 b=[]
 for x in map(int,s.split()):
  j=bisect.bisect_left(b,x);b[j:j+1]=x,
 print(len(b),file=o)