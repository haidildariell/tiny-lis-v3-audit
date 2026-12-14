import bisect,glob
f,=glob.glob('/input/*')
o=open('/output/'+f[7:-2]+'out','w')
for l in[*open(f)][2::2]:
 t=[]
 for x in map(int,l.split()):t[(j:=bisect.bisect_left(t,x)):j+1]=x,
 print(len(t),file=o)