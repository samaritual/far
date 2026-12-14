import json,base64,os,re,shutil
R='./';B=R+'build/';OUT=R+'far/';RES=OUT+'resonance-001/';A=RES+'assets/'
shutil.rmtree(OUT+'resonance-001',ignore_errors=True)
for d in ('tex','audio/clips','audio/snip','audio/vox'):os.makedirs(A+d,exist_ok=True)
def save(durl,path):
    open(path,'wb').write(base64.b64decode(durl.split(',',1)[1]))
tex=json.load(open(B+'tex.json'));T={}
for k,v in tex.items():save(v,A+f'tex/{int(k):02d}.jpg');T[k]=f'tex/{int(k):02d}.jpg'
def audio(name):
    j=json.load(open(B+name+'.json'));o={}
    for k,v in j.items():save(v,A+f'audio/{name}/{k}.mp3');o[k]=f'audio/{name}/{k}.mp3'
    return o
CL,SN,VX=audio('clips'),audio('snip'),audio('vox')
save(json.load(open(B+'bell.json')),A+'audio/bell.mp3')
t=open(B+'template2.html').read()
m=re.search(r'const STILL="(data:image/jpeg;base64,[^"]+)";',t);save(m.group(1),A+'still.jpg')
shutil.copy(R+'ancestor.mp4',A+'ancestor.mp4')
def page(base,room):
    pre=lambda o:{k:base+v for k,v in o.items()}
    s=t.replace(m.group(0),'const STILL="%sstill.jpg";'%base)
    rep={'DATA':open(B+'data2.json').read(),'TEX':json.dumps(pre(T)),'CLIPS':json.dumps(pre(CL)),'SNIP':json.dumps(pre(SN)),'VOX':json.dumps(pre(VX)),
         'BELL':json.dumps(base+'audio/bell.mp3'),'OBJ':json.dumps({'img':'','cell':1,'cols':1,'rows':1,'list':[]}),'ROOM':'true' if room else 'false'}
    for k,v in rep.items():
        assert '/*%s*/'%k in s,k;s=s.replace('/*%s*/'%k,v)
    s=s.replace("vid.src='ancestor.mp4'","vid.src='%sancestor.mp4'"%base)
    assert "%sancestor.mp4"%base in s
    title=s[s.index('<title>'):s.index('</title>')+8];s=s.replace(title,'',1)
    url='https://far.samaritual.com/resonance-001/'
    desc='A Future Ancestors artifact grown from one gathering between Brooklyn and Beirut. 44 sounds, 95 answers, one Future Ancestor. Future Ancestors Radio by Samar Younes.'
    head=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Resonance 001 · Brooklyn ↔ Beirut · Future Ancestors Radio</title>
<meta name="description" content="{desc}">
<meta name="author" content="Samar Younes">
{'<meta name="robots" content="noindex">' if room else f'<link rel="canonical" href="{url}">'}
<meta property="og:type" content="website">
<meta property="og:title" content="Resonance 001 · Brooklyn ↔ Beirut">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}assets/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121723">
'''
    j=s.index('</style>')+8
    return head+s[:j]+'\n</head>\n<body>\n'+s[j:]+'\n</body>\n</html>\n'
open(RES+'index.html','w').write(page('assets/',False))
os.makedirs(RES+'room',exist_ok=True);open(RES+'room/index.html','w').write(page('../assets/',True))
shutil.copy(R+'og.jpg',A+'og.jpg');print('ok')
