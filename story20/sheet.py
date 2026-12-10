import sys,glob
from PIL import Image
n=sys.argv[1];fs=sorted(glob.glob('ep/%s/stills/s_*.jpg'%n))
c=min(len(fs),8);r=(len(fs)+c-1)//c;W=Image.new('RGB',(240*c,427*r))
for i,f in enumerate(fs):W.paste(Image.open(f).resize((240,427)),((i%c)*240,(i//c)*427))
W.save('ep/%s/sheet.jpg'%n,quality=82);print(len(fs))
