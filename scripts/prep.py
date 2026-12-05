import pandas as pd, numpy as np, json, re, collections, math, sys
src=sys.argv[1]; out=sys.argv[2]
df=pd.read_csv(src)
G=[('fiction',['fiction']),('romance',['romance']),('fantasy',['fantasy','paranormal']),
   ('mystery',['mystery','thriller','crime']),('ya',['young-adult']),('history',['history','historical fiction','biography']),
   ('children',['children']),('comics',['comics','graphic']),('nonfiction',['non-fiction']),('poetry',['poetry'])]
tag2g={t:i for i,(k,ts) in enumerate(G) for t in ts}
def mask(s):
    m=0;first=-1
    for t in [x.strip() for x in s.split(',')]:
        if t in tag2g:
            m|=1<<tag2g[t]
            if first<0 and tag2g[t]!=0: first=tag2g[t]
    return m, (first if first>=0 else 0)
mm=df.genres.apply(mask)
df['gm']=[a for a,b in mm]; df['pg']=[b for a,b in mm]
print(df.pg.value_counts())
authors=sorted(df.author.unique()); aidx={a:i for i,a in enumerate(authors)}
idx={w:i for i,w in enumerate(df.work_id)}
sims=[]
for s in df.similar_books.fillna(''):
    l=[]
    for x in s.split(','):
        x=x.strip()
        if x and int(x) in idx: l.append(idx[int(x)])
    sims.append(l)
def nn(v): return None if pd.isna(v) else int(v)
cov=~df.image_url.str.contains('nophoto')
B={'id':df.work_id.tolist(),'t':df.original_title.tolist(),'a':[aidx[a] for a in df.author],
 'y':[nn(v) for v in df.original_publication_year],'p':[nn(v) for v in df.num_pages],
 'g':df.gm.tolist(),'pg':df.pg.tolist(),
 's5':df['5_star_ratings'].tolist(),'s4':df['4_star_ratings'].tolist(),'s3':df['3_star_ratings'].tolist(),'s2':df['2_star_ratings'].tolist(),'s1':df['1_star_ratings'].tolist(),
 'rv':df.reviews_count.tolist(),'tr':df.text_reviews_count.tolist(),
 'q':[ (1 if pd.notna(a) and a!='' else 0) | (2 if pd.notna(b) else 0) | (4 if isinstance(d,str) and d.strip() else 0) | (8 if c else 0) | (16 if len(s)>0 else 0)
       for a,b,d,c,s in zip(df.isbn,df.isbn13,df.description,cov,sims)],
 'sim':sims,'isbn':[ (str(v) if pd.notna(v) else '') for v in df.isbn]}
# description vocabulary by rating band (log-odds vs rest)
stop=set("""a about above after again against all am an and any are as at be because been before being below between both but by can could did do does doing down during each few for from further had has have having he her here hers herself him himself his how i if in into is it its itself just me more most my myself no nor not now of off on once only or other our ours out over own same she should so some such than that the their theirs them themselves then there these they this those through to too under until up very was we were what when where which while who whom why will with you your yours yourself one two new also even ever every first last life like make makes many may much must never now still way well would back know get got go goes going take takes time years year world book books novel series story author bestselling bestseller york times new into can will s t don ll re ve m d""".split())
df['avg']=(df['5_star_ratings']*5+df['4_star_ratings']*4+df['3_star_ratings']*3+df['2_star_ratings']*2+df['1_star_ratings'])/df.ratings_count
bands=[(0,3.5,'Under 3.5'),(3.5,3.8,'3.5 to 3.8'),(3.8,4.1,'3.8 to 4.1'),(4.1,4.4,'4.1 to 4.4'),(4.4,9,'4.4 and up')]
cnt=[collections.Counter() for _ in bands]
for d,a in zip(df.description.fillna(''),df.avg):
    ws=set(w for w in re.findall(r"[a-z]{3,}",d.lower()) if w not in stop)
    for i,(lo,hi,_) in enumerate(bands):
        if lo<=a<hi: cnt[i].update(ws)
tot=collections.Counter()
for c in cnt: tot.update(c)
words=[]
for i,c in enumerate(cnt):
    n=sum(c.values()); N=sum(tot.values())
    sc=[]
    for w,k in c.items():
        if tot[w]<25 or k<8: continue
        o=tot[w]-k
        lo=math.log((k+1)/(n-k+1))-math.log((o+1)/(N-n-o+1))
        sc.append((lo*math.sqrt(k),w,k))
    sc.sort(reverse=True)
    words.append({'band':bands[i][2],'n':int(((df.avg>=bands[i][0])&(df.avg<bands[i][1])).sum()),'w':[[w,k,round(s,2)] for s,w,k in sc[:45]]})
data={'genres':[k for k,_ in G],'genreTags':[ts for _,ts in G],'authors':authors,'books':B,'words':words,'n':len(df)}
json.dump(data,open(out+'/data.json','w'),separators=(',',':'),ensure_ascii=False)
desc=[ (d.strip()[:280] if isinstance(d,str) else '') for d in df.description]
json.dump(desc,open(out+'/desc.json','w'),separators=(',',':'),ensure_ascii=False)
print('ok')
