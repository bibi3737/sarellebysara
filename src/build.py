#!/usr/bin/env python3
"""Builds ../index.html (HR) and ../en/index.html (EN) from template.html. Run: python3 src/build.py"""
import json,os,re
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(here)
tpl=open(os.path.join(here,'template.html'),encoding='utf-8').read()
wmvb,wmd=open(os.path.join(here,'wordmark.txt')).read().split('\n',1)
SHOTS=[['krem-front','krem-profil','krem-ledja'],['struk-sjedi','struk-stoji','struk-bok'],['cipka-front','cipka-bok','cipka-okret'],['volani-boje','volani-sjedi']]
IDS=['krem-maxi','bijela-cipka','cokoladna-cipka','komplet-volani']
STRIP=['krem-front','cipka-okret','struk-stoji','volani-boje','krem-ledja','cipka-front','struk-sjedi','krem-profil','cipka-bok','volani-sjedi','struk-bok']
L={
'hr':dict(lang='hr',olang='en',b='',canon='https://sarellebysara.com/',langhref='en/',langlabel='EN',a_lang='English version',
 title='Sarélle · haljine iz Milana, birane komad po komad',
 desc='Sarélle je mala kolekcija haljina i kompleta iz Milana, birana komad po komad. Odaberi model i pošalji upit.',
 ogdesc='Mala kolekcija haljina iz Milana, birana komad po komad.',
 a_nav='Glavna navigacija',a_home='Sarélle, početna',nav1='Modeli',nav2='Kako naručiti',nav3='Pitanja',
 alt_h1='Krem maxi haljina dugih rukava s čipkom uz izrez',alt_h2='Čokoladna čipkasta midi haljina',
 hero_cta='Pogledaj modele',band_items=['Odabrano u Milanu','Sarélle by Sara','Kolekcija 01'],
 say='Sarélle je mala kolekcija haljina iz <em>Milana</em>, birana komad po komad.',
 sec_models='Kolekcija 01',sec_models_n='Četiri modela',go='Pogledaj',price='Cijena na upit',
 names=['Krem maxi haljina','Bijela haljina s čipkastim strukom','Čokoladna čipkasta haljina','Bijeli komplet s volanima'],
 opis=['Čipka uz V-izrez, dugi rukav i traka na leđima koju stegneš koliko želiš. Uska do koljena, pa pada do poda.',
  'Crna čipka crta struk, a suknja pada do poda. Dubok V-izrez i gola leđa.',
  'Zatvorena do vrata, prozirna na rukavima, čipka od ovratnika do ruba. Midi dužina.',
  'Top širokih rukava s vezanjem sprijeda i donji dio na volane. Nosiš ih zajedno ili odvojeno. Pitaj koje su boje dostupne.'],
 shotalt=[['sprijeda','profil','s leđa, vezanje u struku'],['sjedeći kadar','cijela dužina','s boka'],['sprijeda','s boka','s leđa'],['uz iste komade u drugim bojama','sjedeći kadar']],
 alt_s1='Krem haljina s leđa, traka vezana u struku',alt_s2='Čokoladna čipkasta haljina s boka',
 sara_h='Milano, komad po komad.',
 sara_p='Svaka Sarélle haljina dolazi iz Milana. Biramo ih osobno, jednu po jednu: zbog kroja, tkanine i detalja koji se ne viđa na svakom koraku. Zato je kolekcija mala, a svaki komad ima svoje mjesto u njoj.',
 sara_a='Piši nam na Instagram',look_hint='Povuci u stranu',
 s1='Otvori model koji ti se sviđa.',
 s2='Odaberi veličinu. <span class="g">Nisi sigurna? Upiši mjere i preporučimo ti veličinu.</span>',
 s3='Pošalji gotovu poruku na Instagram. <span class="g">Javimo ti dostupnost, cijenu i dostavu.</span>',
 s4='Potvrdiš i šaljemo. <span class="g">Ništa ne plaćaš prije potvrde.</span>',
 q1='Odakle su haljine?',a1='Iz Milana. Svaku biramo osobno, komad po komad, a na fotografijama ih nosi Sara, pa točno vidiš kako stoje.',
 q2='Kako znam koja mi je veličina?',a2='Odaberi svoju uobičajenu veličinu ili upiši grudi, struk, bokove i visinu. U poruci ti kažemo koja ti veličina najbolje odgovara.',
 q3='Kako da se izmjerim?',a3='Krojačkim metrom izmjeri opseg grudi na najširem dijelu, struk na najužem i bokove na najširem dijelu. Dodaj visinu.',
 q4='Koliko košta i kako plaćam?',a4='Dostupnost, cijenu i način plaćanja potvrđujemo u poruci. Ne plaćaš ništa dok ne potvrdiš.',
 noscript='Za narudžbu nam piši na Instagram:',credit='Izrada weba:',
 J=dict(MJ=[['grudi','Grudi'],['struk','Struk'],['bokovi','Bokovi'],['visina','Visina']],
  TAB=dict(mjere='Krojačkim metrom izmjeri opseg grudi na najširem dijelu, struk na najužem i bokove na najširem dijelu. Dodaj visinu. Mjere upisuješ u centimetrima, a mi ti prema njima preporučimo veličinu.',
           izrada='Pošalji poruku s modelom i veličinom. Dostupnost, cijenu i dostavu potvrđujemo u poruci, a ništa ne plaćaš prije potvrde.'),
  back='Svi modeli',price='Cijena na upit',tab1='Opis',tab2='Mjere',tab3='Narudžba i plaćanje',size='Veličina',help='Pomozi mi s veličinom',
  note='Boja i napomena',noteph='npr. boja, treba mi do 15. siječnja',order='Naruči ovaj model',yourmsg='Tvoja poruka za Sarélle',copy='Kopiraj poruku',openig='Otvori Instagram',
  paste='Kopiraj poruku i zalijepi je u naš DM. Javimo ti dostupnost i cijenu.',it='Odabrano u Milanu.',
  err1='Odaberi veličinu ili "Pomozi mi s veličinom".',err2='Upiši sve četiri mjere u centimetrima, samo brojeve.',
  m_hi='Bok! Zanima me:',m_model='Model: ',m_meas='Trebam pomoć s veličinom. Moje mjere: ',m_size='Veličina: ',m_note='Boja i napomena: ',m_end='Molim dostupnost, cijenu i dostavu. Hvala!',
  copied='Kopirano',selected='Označeno, kopiraj ručno')),
'en':dict(lang='en',olang='hr',b='../',canon='https://sarellebysara.com/en/',langhref='../',langlabel='HR',a_lang='Hrvatska verzija',
 title='Sarélle · dresses from Milano, chosen piece by piece',
 desc='Sarélle is a small collection of dresses and sets from Milano, chosen piece by piece. Choose a piece and send your request.',
 ogdesc='A small collection of dresses from Milano, chosen piece by piece.',
 a_nav='Main navigation',a_home='Sarélle, home',nav1='Pieces',nav2='How to order',nav3='Questions',
 alt_h1='Cream long-sleeved maxi dress with lace along the neckline',alt_h2='Chocolate lace midi dress',
 hero_cta='View the pieces',band_items=['Selected in Milano','Sarélle by Sara','Collection 01'],
 say='Sarélle is a small collection of dresses from <em>Milano</em>, chosen piece by piece.',
 sec_models='Collection 01',sec_models_n='Four pieces',go='View',price='Price on request',
 names=['Cream maxi dress','White dress with a lace waist','Chocolate lace dress','White ruffle set'],
 opis=['Lace along the V-neck, long sleeves and a tie at the back you pull as tight as you like. Fitted to the knee, then it falls to the floor.',
  'Black lace traces the waist and the skirt falls to the floor. Deep V-neck and an open back.',
  'Closed to the neck, sheer on the sleeves, lace from collar to hem. Midi length.',
  'A wide-sleeved top that ties at the front and a ruffled bottom. Wear them together or apart. Ask which colours are available.'],
 shotalt=[['front','profile','back, tied at the waist'],['seated','full length','side'],['front','side','back'],['next to the same pieces in other colours','seated']],
 alt_s1='Cream dress from the back, tie fastened at the waist',alt_s2='Chocolate lace dress from the side',
 sara_h='Milano, piece by piece.',
 sara_p='Every Sarélle dress comes from Milano. We pick them in person, one by one, for the cut, the fabric and the detail you don’t see everywhere. That is why the collection is small and every piece has its place in it.',
 sara_a='Message us on Instagram',look_hint='Drag sideways',
 s1='Open the piece you like.',
 s2='Choose a size. <span class="g">Not sure? Enter your measurements and we will recommend one.</span>',
 s3='Send the ready-made message on Instagram. <span class="g">We reply with availability, price and delivery.</span>',
 s4='You confirm and we ship. <span class="g">You pay nothing before you confirm.</span>',
 q1='Where are the dresses from?',a1='From Milano. We pick each one in person, piece by piece, and Sara wears them in the photos, so you see exactly how they sit.',
 q2='How do I know my size?',a2='Choose your usual size or enter your bust, waist, hips and height. We will tell you in a message which size suits you best.',
 q3='How do I measure myself?',a3='With a tailor’s tape, measure your bust at the fullest part, your waist at the narrowest and your hips at the widest. Add your height.',
 q4='How much does it cost and how do I pay?',a4='We confirm availability, price and payment in a message. You pay nothing until you confirm.',
 noscript='To order, message us on Instagram:',credit='Website by',
 J=dict(MJ=[['grudi','Bust'],['struk','Waist'],['bokovi','Hips'],['visina','Height']],
  TAB=dict(mjere='With a tailor’s tape, measure your bust at the fullest part, your waist at the narrowest and your hips at the widest. Add your height. Enter the measurements in centimetres and we will recommend a size from them.',
           izrada='Send a message with the piece and your size. We confirm availability, price and delivery in a message, and you pay nothing before you confirm.'),
  back='All pieces',price='Price on request',tab1='Description',tab2='Measurements',tab3='Ordering and payment',size='Size',help='Help me with sizing',
  note='Colour and note',noteph='e.g. colour, I need it by 15 January',order='Order this piece',yourmsg='Your message for Sarélle',copy='Copy message',openig='Open Instagram',
  paste='Copy the message and paste it into our DM. We will reply with availability and price.',it='Selected in Milano.',
  err1='Choose a size or "Help me with sizing".',err2='Enter all four measurements in centimetres, numbers only.',
  m_hi='Hi! I am interested in:',m_model='Piece: ',m_meas='I need help with sizing. My measurements: ',m_size='Size: ',m_note='Colour and note: ',m_end='Please send me availability, price and delivery. Thank you!',
  copied='Copied',selected='Selected, copy manually')),
}
for k,d in L.items():
    d=dict(d); J=d.pop('J'); b=d['b']
    J['P']=[dict(id=IDS[i],name=d['names'][i],opis=d['opis'][i],shots=[[n,d['shotalt'][i][j]]+([1] if n.startswith('volani') else []) for j,n in enumerate(SHOTS[i])]) for i in range(4)]
    alt={n:d['names'][i]+', '+d['shotalt'][i][j] for i in range(4) for j,n in enumerate(SHOTS[i])}
    def im(n):
        if n.startswith('volani'): return f'<img src="{b}img/{n}.jpg" width="718" height="1280" loading="lazy" draggable="false" alt="{alt[n]}">'
        return f'<img src="{b}img/{n}.jpg" srcset="{b}img/{n}.jpg 800w, {b}img/{n}-1600.jpg 1600w, {b}img/{n}-2400.jpg 2400w" sizes="58vh" width="800" height="1067" loading="lazy" draggable="false" alt="{alt[n]}">'
    d['strip']=''.join(im(n) for n in STRIP)
    d['band']=''.join(f'<span>{t}</span><i>·</i>' for t in d['band_items']*4)
    for i in range(4): d[f'p{i+1}']=d['names'][i]
    d['json']=json.dumps(J,ensure_ascii=False).replace('</','<\\/')
    d['wmvb']=wmvb; d['wmd']=wmd
    out=re.sub(r'\[\[(\w+)\]\]',lambda m:str(d[m.group(1)]),tpl)
    assert not re.findall(r'\[\[\w+\]\]',out)
    path=os.path.join(root,'index.html' if k=='hr' else 'en/index.html')
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w',encoding='utf-8').write(out); print(path,len(out))
