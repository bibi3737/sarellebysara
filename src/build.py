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
 title='Sarélle by Sara · haljine koje bira i nosi Sara',
 desc='Sarélle by Sara: haljine i kompleti koje Sara sama bira, isprobava i nosi. Odaberi model i pošalji upit.',
 ogdesc='Haljine i kompleti koje Sara sama bira i nosi.',
 a_nav='Glavna navigacija',a_home='Sarélle, početna',nav1='Modeli',nav2='Kako naručiti',nav3='Pitanja',
 alt_h1='Sara u krem maxi haljini dugih rukava s čipkom uz izrez',alt_h2='Sara u čokoladnoj čipkastoj midi haljini',
 hero_cta='Pogledaj modele',band_items=['Odabrala Sara','Nosi Sara','Sarélle by Sara'],
 say='Svaki Sarélle komad Sara je sama <em>odabrala</em>, isprobala i nosi ga na ovim fotografijama.',
 sec_models='Modeli',sec_models_n='Četiri komada',go='Pogledaj',price='Cijena na upit',
 names=['Krem maxi haljina','Bijela haljina s čipkastim strukom','Čokoladna čipkasta haljina','Bijeli komplet s volanima'],
 opis=['Čipka uz V-izrez, dugi rukav i traka na leđima koju stegneš koliko želiš. Uska do koljena, pa pada do poda.',
  'Crna čipka crta struk, a suknja pada do poda. Dubok V-izrez i gola leđa.',
  'Zatvorena do vrata, prozirna na rukavima, čipka od ovratnika do ruba. Midi dužina.',
  'Top širokih rukava s vezanjem sprijeda i donji dio na volane. Nosiš ih zajedno ili odvojeno. Pitaj koje su boje dostupne.'],
 shotalt=[['sprijeda','profil','s leđa, vezanje u struku'],['sjedeći kadar','cijela dužina','s boka'],['sprijeda','s boka','s leđa'],['uz iste komade u drugim bojama','sjedeći kadar']],
 alt_s1='Krem haljina s leđa, traka vezana u struku',alt_s2='Čokoladna čipkasta haljina s boka',
 sara_h='Ako je Sara ne bi nosila, nije ovdje.',
 sara_p='Sarélle je Sarin izbor. Svaki komad prođe kroz njezine ruke: bira ga, isprobava i nosi prije nego što ga vidiš ovdje. Zato je ponuda mala, a svaka haljina ima razlog.',
 sara_a='Piši Sari na Instagram',look_hint='Povuci u stranu',
 s1='Otvori model koji ti se sviđa.',
 s2='Odaberi veličinu. <span class="g">Nisi sigurna? Upiši mjere i Sara ti preporuči veličinu.</span>',
 s3='Pošalji gotovu poruku na Instagram. <span class="g">Javimo ti dostupnost, cijenu i dostavu.</span>',
 s4='Potvrdiš i šaljemo. <span class="g">Ništa ne plaćaš prije potvrde.</span>',
 q1='Tko bira komade?',a1='Sara. Svaki model sama odabere, isproba i nosi na fotografijama, pa točno vidiš kako stoji na stvarnoj osobi.',
 q2='Kako znam koja mi je veličina?',a2='Odaberi svoju uobičajenu veličinu ili upiši grudi, struk, bokove i visinu. Sara ti u poruci kaže koja ti veličina najbolje odgovara.',
 q3='Kako da se izmjerim?',a3='Krojačkim metrom izmjeri opseg grudi na najširem dijelu, struk na najužem i bokove na najširem dijelu. Dodaj visinu.',
 q4='Koliko košta i kako plaćam?',a4='Dostupnost, cijenu i način plaćanja potvrđujemo u poruci. Ne plaćaš ništa dok ne potvrdiš.',
 noscript='Za narudžbu nam piši na Instagram:',
 J=dict(MJ=[['grudi','Grudi'],['struk','Struk'],['bokovi','Bokovi'],['visina','Visina']],
  TAB=dict(mjere='Krojačkim metrom izmjeri opseg grudi na najširem dijelu, struk na najužem i bokove na najširem dijelu. Dodaj visinu. Mjere upisuješ u centimetrima, a Sara ti prema njima preporuči veličinu.',
           izrada='Pošalji poruku s modelom i veličinom. Dostupnost, cijenu i dostavu potvrđujemo u poruci, a ništa ne plaćaš prije potvrde.'),
  back='Svi modeli',price='Cijena na upit',tab1='Opis',tab2='Mjere',tab3='Narudžba i plaćanje',size='Veličina',help='Pomozi mi s veličinom',
  note='Boja i napomena',noteph='npr. boja, treba mi do 15. siječnja',order='Naruči ovaj model',yourmsg='Tvoja poruka za Sarélle',copy='Kopiraj poruku',openig='Otvori Instagram',
  paste='Kopiraj poruku i zalijepi je u naš DM. Javimo ti dostupnost i cijenu.',it='Odabrala i nosi Sara.',
  err1='Odaberi veličinu ili "Pomozi mi s veličinom".',err2='Upiši sve četiri mjere u centimetrima, samo brojeve.',
  m_hi='Bok! Zanima me:',m_model='Model: ',m_meas='Trebam pomoć s veličinom. Moje mjere: ',m_size='Veličina: ',m_note='Boja i napomena: ',m_end='Molim dostupnost, cijenu i dostavu. Hvala!',
  copied='Kopirano',selected='Označeno, kopiraj ručno')),
'en':dict(lang='en',olang='hr',b='../',canon='https://sarellebysara.com/en/',langhref='../',langlabel='HR',a_lang='Hrvatska verzija',
 title='Sarélle by Sara · dresses chosen and worn by Sara',
 desc='Sarélle by Sara: dresses and sets that Sara picks, tries on and wears herself. Choose a piece and send your request.',
 ogdesc='Dresses and sets that Sara picks and wears herself.',
 a_nav='Main navigation',a_home='Sarélle, home',nav1='Pieces',nav2='How to order',nav3='Questions',
 alt_h1='Sara in a cream long-sleeved maxi dress with lace along the neckline',alt_h2='Sara in a chocolate lace midi dress',
 hero_cta='View the pieces',band_items=['Chosen by Sara','Worn by Sara','Sarélle by Sara'],
 say='Every Sarélle piece is <em>chosen</em>, tried on and worn by Sara herself, in every photo here.',
 sec_models='Pieces',sec_models_n='Four pieces',go='View',price='Price on request',
 names=['Cream maxi dress','White dress with a lace waist','Chocolate lace dress','White ruffle set'],
 opis=['Lace along the V-neck, long sleeves and a tie at the back you pull as tight as you like. Fitted to the knee, then it falls to the floor.',
  'Black lace traces the waist and the skirt falls to the floor. Deep V-neck and an open back.',
  'Closed to the neck, sheer on the sleeves, lace from collar to hem. Midi length.',
  'A wide-sleeved top that ties at the front and a ruffled bottom. Wear them together or apart. Ask which colours are available.'],
 shotalt=[['front','profile','back, tied at the waist'],['seated','full length','side'],['front','side','back'],['next to the same pieces in other colours','seated']],
 alt_s1='Cream dress from the back, tie fastened at the waist',alt_s2='Chocolate lace dress from the side',
 sara_h='If Sara wouldn’t wear it, it isn’t here.',
 sara_p='Sarélle is Sara’s edit. Every piece passes through her hands: she picks it, tries it on and wears it before you see it here. That is why the selection is small and every dress has a reason to be in it.',
 sara_a='Message Sara on Instagram',look_hint='Drag sideways',
 s1='Open the piece you like.',
 s2='Choose a size. <span class="g">Not sure? Enter your measurements and Sara will recommend one.</span>',
 s3='Send the ready-made message on Instagram. <span class="g">We reply with availability, price and delivery.</span>',
 s4='You confirm and we ship. <span class="g">You pay nothing before you confirm.</span>',
 q1='Who chooses the pieces?',a1='Sara. She picks every piece herself, tries it on and wears it in the photos, so you see exactly how it sits on a real person.',
 q2='How do I know my size?',a2='Choose your usual size or enter your bust, waist, hips and height. Sara will tell you in a message which size suits you best.',
 q3='How do I measure myself?',a3='With a tailor’s tape, measure your bust at the fullest part, your waist at the narrowest and your hips at the widest. Add your height.',
 q4='How much does it cost and how do I pay?',a4='We confirm availability, price and payment in a message. You pay nothing until you confirm.',
 noscript='To order, message us on Instagram:',
 J=dict(MJ=[['grudi','Bust'],['struk','Waist'],['bokovi','Hips'],['visina','Height']],
  TAB=dict(mjere='With a tailor’s tape, measure your bust at the fullest part, your waist at the narrowest and your hips at the widest. Add your height. Enter the measurements in centimetres and Sara will recommend a size from them.',
           izrada='Send a message with the piece and your size. We confirm availability, price and delivery in a message, and you pay nothing before you confirm.'),
  back='All pieces',price='Price on request',tab1='Description',tab2='Measurements',tab3='Ordering and payment',size='Size',help='Help me with sizing',
  note='Colour and note',noteph='e.g. colour, I need it by 15 January',order='Order this piece',yourmsg='Your message for Sarélle',copy='Copy message',openig='Open Instagram',
  paste='Copy the message and paste it into our DM. We will reply with availability and price.',it='Chosen and worn by Sara.',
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
