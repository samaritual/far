import json,re,sys
import numpy as np
A="./session/"  # the session chat, transcript and audio, kept private
env=np.array(json.load(open('env.json')))
T=len(env)
OFF=1098
def S(m,s=0): return m*60+s
# id, start, end, kind, title, artist, side(B/L/F/V), conf, prompt
segs=[
['arrive',0,635,'voice','Arrival and invocation','Samar, over city ambience','V','','You arrived into sound'],
['walk',635,759,'track','That We Walk Under','Field Works, with Youmna Saba and Fadi Tabbal','F','by ear and playlist','Eyes closed. Just receive'],
['sun',819,931,'track','Staring at the Sun','TV on the Radio','B','by ear and lyric','Eyes only'],
['hhz',931,1027,'track','Hip hop zajal','Allabakash Khan, Mr kallar','L','named by Samar','Shoulders'],
['story',1031,1111,'track','I Got a Story to Tell','The Notorious B.I.G.','B','by ear and lyric','Hands'],
['yanas',1111,1220,'track','Ya Nas','Bachar Mar-Khalifé','L','by playlist order','Free form from here'],
['horns',1220,1262,'field','Car horns','field recording','F','by playlist order',''],
['storm',1262,1367,'track','Quiet Storm (Remix)','Mobb Deep, Lil’ Kim','B','by ear and lyric',''],
['ziad',1367,1489,'track','Aayesh Wahda Balak','Ziad Rahbani','L','by playlist order',''],
['kick',1489,1570,'track','Can I Kick It?','A Tribe Called Quest','B','by ear and lyric',''],
['aersan',1577,1651,'track','Wouslou El Aersan','Fares Karam','L','by ear and caption',''],
['deep',1651,1777,'track','How Deep Is Your Love?','The Rapture','B','by lyric, to confirm',''],
['night',1777,1825,'track','For the Night','Pop Smoke','B','by ear and lyric',''],
['hebb',1825,1944,'track','Hebb Lubnan (Edit)','Ninetoes','L','to confirm',''],
['bk',1980,2050,'track','Brooklyn','Fabolous, JAY-Z, Uncle Murda','B','by ear and lyric',''],
['prayer',2050,2164,'track','A call to prayer, then a track not yet named','','L','not yet named',''],
['chacha',2164,2216,'track','Cha Cha Cha','MC Lyte','B','by ear and lyric',''],
['samar',2216,2264,'track','Samar','Yasmine Hamdan','L','to confirm',''],
['shadow',2264,2290,'track','Shadowboxin’','GZA, Method Man','B','by ear and lyric',''],
['un1',2290,2345,'track','A track not yet named','','L','not yet named',''],
['hood',2345,2400,'track','Hood Scriptures','Foxy Brown','B','by ear and lyric','Last song before the interlude'],
# interlude sounds: reveal as title
['s_dabke',2459,2500,'sound','Dabke at Metro al Madina','Beirut','L','revealed by Samar','What is this sound from?'],
['s_bells',2515,2565,'sound','Church bells from her parents’ window','Beirut','L','revealed by Samar',''],
['s_vendor',2572,2612,'sound','A street vendor selling fruit and vegetables','Beirut','L','revealed by Samar',''],
['s_parade',2620,2652,'sound','The Caribbean parade by the Brooklyn Museum','Brooklyn','B','revealed by Samar',''],
['s_coney',2660,2688,'sound','Coney Island','Brooklyn','B','revealed by Samar',''],
['s_rain',2690,2708,'sound','Rain','Beirut','L','revealed by Samar',''],
['s_concert',2712,2726,'sound','A concert','Brooklyn','B','revealed by Samar',''],
['s_instr',2730,2746,'sound','An antique instrument','not placed','F','revealed by Samar',''],
['s_adhan',2750,2766,'sound','The adhan, heard from the Corniche','Beirut','L','revealed by Samar',''],
['s_hiphop',2790,2806,'sound','A concert in Brooklyn','Brooklyn','B','revealed by Samar',''],
['s_beach',2812,2826,'sound','A conversation, the beach under it','not placed','F','revealed by Samar',''],
['s_fire',2832,2852,'sound','Fireworks','Beirut','L','revealed by Samar',''],
['s_drones',2858,2882,'sound','A man humorously directing the war drones overhead','Beirut','L','revealed by Samar','Listen deeper'],
['reveal',2938,3280,'voice','The same sounds, now with their images','Samar, sharing her screen','V','',''],
['talk',3280,3445,'voice','What changed once you could see it','Samar and Akash','V','',''],
['warda',3445,3630,'track','Batwanes Beek','Warda','L','named in the room',''],
['kane',3678,3740,'track','Ain’t No Half-Steppin’','Big Daddy Kane','B','by ear and lyric',''],
['un2',3749,3797,'track','A track not yet named','','L','not yet named',''],
['props',3797,3832,'track','Who Got Da Props','Black Moon','B','by ear and lyric',''],
['un3',3832,3950,'track','A track not yet named','','L','not yet named',''],
['relax',3950,3988,'track','Electric Relaxation','A Tribe Called Quest','B','by ear and lyric',''],
['from',4036,4069,'track','Where I’m From','Digable Planets','B','by ear and lyric',''],
['un4',4069,4138,'track','A track not yet named','','L','not yet named',''],
['just',4138,4162,'track','Just Relax','Lola Brooke','B','by ear and lyric',''],
['sham',4162,4249,'track','Intro to Shamstep','47SOUL','L','named in the room',''],
['last',4249,4505,'track','The closing tune, not yet named','','L','not yet named','Get lost in this one'],
['close',4505,4608,'voice','How are you feeling in your body?','the room answers','V','','One word, or just breathe'],
['second',4608,4944,'voice','The second presence','Samar','V','',''],
]
idx={s[0]:i for i,s in enumerate(segs)}
# machine notes (verbatim captions that are not song lyrics)
mach={
'arrive':dict(langs=['Portuguese'],quote=['O pai. Por quê? Oxe.','Reclamar. Olha. Hamdulla Anti Isaiac.','Sim, sim. Eu tenho alguns texturas.'],note='Samar and Soha greet each other in Arabic. Akash answers in English. The live captions write all three in Portuguese.'),
'yanas':dict(langs=['Ukrainian'],quote=['Привіт. Партнери. То тут у нас.','Земельний рух і Івано-Франківську.','У нас в Україні. Найголовніше.'],note='An Arabic song. The live captions write Ukrainian, with a land movement in Ivano-Frankivsk.'),
'ziad':dict(langs=['Portuguese','English'],quote=['E aí? Legenda: Adriana Zanotto.','How’s it going? I see waffles.'],note='Ziad Rahbani sings. The captions credit a subtitler who was never there, file it under Mira’s name, then see waffles.'),
'aersan':dict(langs=['Arabic'],quote=[],note='The one time the captions write Arabic as Arabic.'),
'prayer':dict(langs=['Ukrainian','Chinese'],quote=['Мені подобається. Ліби. Мінімум. 10 років.','Юнеско. Дякую.','對著。'],note='Samar types “prayer”. Mira types “So much grief”. The captions write “I like it”, “UNESCO” and “thank you” in Ukrainian.'),
'shadow':dict(langs=['Chinese'],quote=['艾迪士尼。'],note='A Wu-Tang verse becomes, in Chinese characters, something close to “Disney”.'),
'talk':dict(langs=['Portuguese'],quote=['Depende da. Sou uma disciplinar aqui.','É difícil. É uma grande pergunta.'],note='Akash speaks English through a weak connection. The captions answer in Portuguese: “It’s hard. It’s a big question.”'),
'warda':dict(langs=['English'],quote=['But when this be… I don’t want this bee.'],note='Warda sings in Arabic. The transcript hears a bee.'),
'un4':dict(langs=['Ukrainian'],quote=['Оператори Павло Пашко. Продюсер.','Монтажерка. Увага на екран.'],note='Music plays. The captions roll film credits: camera Pavlo Pashko, a producer, an editor, “attention to the screen”.'),
'last':dict(langs=['English'],quote=['Oh, unicorn. Good luck! Anyway…'],note='The room has its eyes closed. The transcript hears a unicorn.'),
'second':dict(langs=[],quote=[],note='Samar names the second presence in the room. Zoom’s own AI summary of this session came back empty.'),
'close':dict(langs=[],quote=[],note='The transcript records Samar reading the room’s words aloud. It files all of them under her name.'),
}
# VTT word counts
vtt=open(A+'43fb62d1-GMT20260419-150722_Recording.transcript.vtt').read()
cues=[]
for m in re.finditer(r'(\d\d):(\d\d):(\d\d)\.\d+ --> .*?\n(.*?)\n\n',vtt,re.S):
    t=int(m[1])*3600+int(m[2])*60+int(m[3]); txt=m[4]
    sp,_,body=txt.partition(': ')
    cues.append((t,sp,body))
masked={'sun','story','storm','kick','deep','night','bk','chacha','hood','kane','props','relax','from','just'}
def words_in(s,e):
    return sum(len(b.split()) for t,sp,b in cues if s<=t<e)
# chat
chat=open(A+'30ea3b2d-GMT20260419-150722_RecordingnewChat.txt').read().split('\n')
msgs=[]
for ln in chat:
    m=re.match(r'(\d\d):(\d\d):(\d\d)\t(.*?):\t(.*)',ln)
    if m: msgs.append([int(m[1])*3600+int(m[2])*60+int(m[3]),m[4],m[5].strip()])
    elif ln.strip() and msgs: msgs[-1][2]=(msgs[-1][2]+' '+ln.strip()).strip()
first={'Nancy Baker Cahill':'Nancy','Mira Kaddoura':'Mira','Akash Das':'Akash','danielaholban':'Daniela','Soha':'Soha'}
inter=[('s_dabke',0,3630),('s_bells',3631,3670),('s_vendor',3671,3710),('s_parade',3711,3730),('s_coney',3731,3780),('s_rain',3781,3800),('s_concert',3801,3825),('s_instr',3826,3845),('s_adhan',3846,3870),('s_hiphop',3871,3905),('s_beach',3906,3925),('s_fire',3926,3950),('s_drones',3951,3975)]
resp={s[0]:[] for s in segs}
for ct,who,txt in msgs:
    if txt.startswith('Reacted to') or 'Type your name' in txt: continue
    if re.search(r' - (Austin|Brooklyn)',txt) or txt.startswith('Hi everyone'): continue
    reply=False
    m=re.match(r'Replying to ".*?"\s*(.*)',txt)
    if m: txt=m[1]; reply=True
    name='Samar' if who.startswith('Samar') else first.get(who,who)
    t=ct-OFF
    sid=None
    if 3560<=ct<=3975:
        for k,a,b in inter:
            if a<=ct<=b: sid=k
        if reply and txt=='Same': sid='s_parade'
    elif 'link to that previous song' in txt or txt=='me too!': sid='hhz'
    elif txt.startswith('I think what I was'): sid='talk'
    else:
        tt=t-6; sid='arrive'
        for s in segs:
            if s[3]=='sound': continue
            if s[1]<=tt: sid=s[0]
    resp[sid].append(dict(n=name,w=txt,t=max(0,t)))
def res(a,n):
    x=np.linspace(0,len(a)-1,n); return np.interp(x,np.arange(len(a)),a)
out=[]
for s in segs:
    sl=env[s[1]:s[2]]
    e64=res(sl[:,0],64)
    d=dict(id=s[0],s=s[1],e=s[2],kind=s[3],title=s[4],artist=s[5],side=s[6],conf=s[7],prompt=s[8],
      env=[round(float(v),2) for v in e64],lo=round(float(sl[:,1].mean()),3),hi=round(float(sl[:,2].mean()),3),loud=round(float(sl[:,0].mean()),3),
      resp=resp[s[0]])
    if s[0] in mach: d['mach']=mach[s[0]]
    if s[0] in masked:
        d['mach']=dict(langs=['English'],quote=[],masked=words_in(s[1],s[2]),note='The transcript writes the verse out and files every word under “Samar | سَمَر”.')
    out.append(d)
people=[dict(n='Soha',c='Madrid, via Egypt'),dict(n='Mira',c='Austin'),dict(n='Nancy',c='Germantown, New York'),dict(n='Akash',c='Toronto'),dict(n='Daniela',c='Brooklyn'),dict(n='Samar',c='Brooklyn, hosting')]
outside=['Angel','Mariam','Caitlin','Rumi','Fabio','Keely','Chloé']
e2=env[:T//2*2,0].reshape(-1,2).mean(1)
data=dict(T=T,env=[round(float(v),2) for v in e2],segs=out,people=people,outside=outside)
json.dump(data,open('build/data.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(json.dumps(data)), sum(len(v) for v in resp.values()))
for d in out: print(d['id'],d['s'],d['loud'],[r['n']+':'+r['w'][:28] for r in d['resp']], d.get('mach',{}).get('masked',''))
