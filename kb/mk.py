# beats -> project.json (sahne sınırları duraklamalardan, altyazı kelimeleri tahmini)
import json,sys,re
sys.path.insert(0,'/home/claude/gvid')
from build import words_from_align
def sentences(text):
    out=[];cur=[]
    for t in text.split():
        cur.append(t)
        if re.search(r'[.?!:]["”]?$',t):out.append(cur);cur=[]
    if cur:out.append(cur)
    return out
def make(name,title,beats,style='merak',zoom=.05,tail=.3):
    text=json.load(open('/home/claude/replik/final.json'))[name]
    al=json.load(open(f'/home/claude/randomania-videos/align/{name}.json'))
    words,pb=words_from_align(text,al);S=sentences(text);dur=al['duration']+tail
    assert sum(n for _,n in beats)==len(S),(sum(n for _,n in beats),len(S))
    cuts=[0.0];k=0
    for _,n in beats:
        k+=n;cuts.append(pb[k-1] if k<len(S) else dur)
    cuts[-1]=dur;sc=[]
    for (sid,n),a,b in zip(beats,cuts,cuts[1:]):
        ws=[dict(text=w[0],start=round(max(0,w[1]-a),3),end=round(min(b-a,w[2]-a),3)) for w in words if a<=w[1]<b-.05]
        ws=[w for w in ws if w['end']>w['start']+.02]
        sc.append(dict(text=' '.join(w['text'] for w in ws) or '...',duration=round(b-a,3),kind='custom',id=sid,words=ws,sfx=[{'at':0,'type':'whoosh'}],zoom=zoom))
    json.dump(dict(title=title,style=style,language='tr',scenes=sc),open(f'{name}/project.json','w'),ensure_ascii=False)
    print(name,len(sc),round(dur,2),[round(c,1) for c in cuts])
if __name__=='__main__':pass
