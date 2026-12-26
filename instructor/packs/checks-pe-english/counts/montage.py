import sys,pymupdf
from PIL import Image
f,out,dpi,cols,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); d=pymupdf.open(f); ims=[]
for p in list(d)[a-1:b]: x=p.get_pixmap(dpi=dpi); ims.append(Image.frombytes('RGB',(x.width,x.height),x.samples))
w,h=ims[0].size; r=(len(ims)+cols-1)//cols; m=Image.new('RGB',(cols*(w+6)-6,r*(h+6)-6),'#777')
for i,im in enumerate(ims): m.paste(im,((i%cols)*(w+6),(i//cols)*(h+6)))
m.save(out); print(m.size)
