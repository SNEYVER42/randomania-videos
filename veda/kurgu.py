# Ya Tutarsa veda kurgusu: BIRAZDAN -> 3 GUN ONCE -> K2 K3 K1 K4 K5 -> son kart. Muzik+efekt ffmpeg ile sentez.
import subprocess,sys,os
W,H=(int(x) for x in os.environ.get('BOY','1080x1920').split('x'))
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
seq=[('k2',8),('k3',8),('k1',8),('k4',8),('k5',8)]
I=2.0;E=2.6;T=I+sum(d for _,d in seq)+E   # 44.6
inp=[];fc=[]
def v(i,src,ss,d):
    inp.extend(['-ss',str(ss),'-t',str(d),'-i',src])
    fc.append(f'[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,format=yuv420p[v{i}]')
    fc.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={d}[a{i}]')
v(0,'k1.mp4',0.4,I)
for n,(k,d) in enumerate(seq,1):v(n,f'{k}.mp4',0,d)
fs=lambda s:int(s*W/1080)
# intro: siyah-beyaz + BIRAZDAN
fc.append(f"[v0]hue=s=0,eq=contrast=1.25,drawtext=fontfile={F}:text='BİRAZDAN':fontsize={fs(150)}:fontcolor=#FFD400:borderw={fs(8)}:bordercolor=black:x=(w-tw)/2:y=h*0.16,fade=t=out:st={I-0.12}:d=0.12:color=white[vi]")
fc.append(f"[v1]drawtext=fontfile={F}:text='3 GÜN ÖNCE':fontsize={fs(90)}:fontcolor=white:borderw={fs(6)}:bordercolor=black:x=(w-tw)/2:y=h*0.12:enable='lt(t,1.8)',fade=t=in:st=0:d=0.25:color=white[v1t]")
fc.append(f"color=black:s={W}x{H}:r=30:d={E},format=yuv420p,drawtext=fontfile={F}:text='BİZ HAZIRIZ.':fontsize={fs(96)}:fontcolor=white:x=(w-tw)/2:y=h*0.42:alpha='min(1,t/0.4)',drawtext=fontfile={F}:text='PEKİ YA SİZ?':fontsize={fs(96)}:fontcolor=#FFD400:x=(w-tw)/2:y=h*0.52:alpha='min(1,max(0,(t-0.7)/0.4))'[ve]")
fc.append('[vi][v1t][v2][v3][v4][v5][ve]concat=n=7:v=1:a=0[vout]')
fc.append(f'anullsrc=r=48000:cl=stereo:d={E}[ae]')
fc.append('[a0][a1][a2][a3][a4][a5][ae]concat=n=7:v=0:a=1[dia]')
# muzik: Am F C G ped (4 sn akor), K4'te yukselir, K5 sonunda kesilir
ch=[(220,261.63,329.63),(174.61,220,261.63),(261.63,329.63,392),(196,246.94,293.66)]
expr='+'.join(f"(between(mod(t,16),{4*i},{4*i+4}))*({'+'.join(f'sin(2*PI*{f}*t)+0.5*sin(2*PI*{2*f}*t)' for f in c)})" for i,c in enumerate(ch))
k4s=I+24;k5e=I+40
vol=f"if(lt(t,{I}),0,if(lt(t,{k4s}),0.05,if(lt(t,{k4s+8}),0.05+0.05*(t-{k4s})/8,if(lt(t,{k5e-0.3}),0.08,0))))"
fc.append(f"aevalsrc='{expr}':s=48000:d={T},lowpass=f=1400,tremolo=f=0.25:d=0.3,aecho=0.8:0.7:120:0.35,volume='{vol}':eval=frame,pan=stereo|c0=c0|c1=c0[mus]")
# yagmur: intro + K1 + K4
rain=f"between(t,0,{I})+between(t,{I+16},{I+24})+between(t,{k4s},{k4s+8})"
fc.append(f"anoisesrc=d={T}:c=pink:r=48000:a=0.5,highpass=f=500,lowpass=f=7000,volume='0.18*({rain})':eval=frame,pan=stereo|c0=c0|c1=c0[rain]")
# gumleme (intro sonu) + whoosh (gecisler)
fc.append(f"aevalsrc='0.9*sin(2*PI*(55+40*exp(-6*t))*t)*exp(-3*t)':s=48000:d=1.6,adelay={int((I-0.15)*1000)}|{int((I-0.15)*1000)},pan=stereo|c0=c0|c1=c0[boom]")
cuts=[I+8,I+16,I+24,I+32,I+40]
for j,c in enumerate(cuts):
    ms=int((c-0.25)*1000)
    fc.append(f"anoisesrc=d=0.5:c=white:r=48000:a=0.6,bandpass=f=1800:w=1500,afade=t=in:d=0.25,afade=t=out:st=0.25:d=0.25,volume=0.35,adelay={ms}|{ms},pan=stereo|c0=c0|c1=c0[w{j}]")
ws=''.join(f'[w{j}]' for j in range(len(cuts)))
fc.append(f"[dia][mus][rain][boom]{ws}amix=inputs={4+len(cuts)}:normalize=0:duration=first,alimiter=limit=0.95[aout]")
cmd=['ffmpeg','-loglevel','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-c:v','libx264','-crf',os.environ.get('CRF','18'),'-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[1]]
subprocess.run(cmd,check=True)
