from pathlib import Path
from html import escape as esc
import json, os
from inhoud import projects as P, services as S, alt
root=Path('dist')
url=os.environ.get('SITE_URL','https://schilderwerken-isabelle-heyse.pages.dev').rstrip('/')
live=os.environ.get('INDEX_SITE')=='1'
facebook="https://www.facebook.com/profile.php?id=100042811555943&locale=nl_BE"
instagram="https://www.instagram.com/schilderwerken_heyse_isabelle/"
maps="https://www.google.com/maps/search/?api=1&query=Aaltersesteenweg%2019%2C%209800%20Deinze%2C%20Belgi%C3%AB"
reviews="https://www.facebook.com/profile.php?id=100042811555943&sk=reviews"
gids='https://www.goudengids.be/bedrijf/Deinze/L13309914/Isabelle+Marie-Therese+Heyse/'
mail='info@isabelleheyse.be'
wa='https://wa.me/32474655064'
tel='tel:+32474655064'
nav={'':'Home','realisaties':'Realisaties','diensten':'Diensten','kleuren':'Kleuren','over-isabelle':'Over Isabelle','contact':'Contact'}
info={'privacy':'Privacybeleid','cookies':'Cookiebeleid','algemene-voorwaarden':'Algemene voorwaarden'}
external='target="_blank" rel="noopener noreferrer"'
def ico(key):
 paths={
 'insta':'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.3"/><circle cx="17.4" cy="6.8" r="1" stroke="none" fill="currentColor"/>',
 'fb':'<path stroke="none" fill="currentColor" d="M14 22V13h3l.5-3.5H14V7.2c0-1 .4-1.9 1.9-1.9H18V2.2c-.5-.1-1.5-.2-3-.2-3.1 0-5.1 1.9-5.1 5.3v2.2H7V13h2.9v9z"/>',
 'pin':'<path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="2.7"/>',
 'wa':'<path d="M3 21l1.3-4.8A9.2 9.2 0 1 1 8 19.8Z"/><path fill="currentColor" stroke="none" d="M8.2 7.2c1.4-1 1.5.3 2.4 2.2.3.8-.5 1.1-.9 1.8.8 1.5 2 2.4 3.4 3l1-1.1c.4-.5 2.4.6 2.8 1 .3 2.1-1.6 2.9-3.5 2.2-3.7-1.3-8-6.2-5.2-9.1"/>',
 'next':'<path d="m9 5 7 7-7 7"/>','prev':'<path d="m15 5-7 7 7 7"/>',
 'close':'<path d="M5 5l14 14m0-14L5 19"/>',
 'open':'<path d="M4 10V4h6m4 0h6v6m0 4v6h-6m-4 0H4v-6"/>',
 'mail':'<rect x="2" y="5" width="20" height="14" rx="1"/><path d="m3 6 9 7 9-7"/>',
 'call':'<path d="M8 3H4c-4 6 10 21 17 17v-4l-5-2-2 2q-4-2-6-6l2-2z"/>'}
 return f'<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[key]}</svg>'
def social():
 return '<div class="social">'+''.join(f'<a href="{esc(h)}" aria-label="{label}" title="{label}" {external}>{ico(i)}</a>' for i,h,label in [('insta',instagram,'Instagram'),('fb',facebook,'Facebook'),('wa',wa,'WhatsApp'),('pin',maps,'Google Maps')])+'</div>'
def brand(dark=False):
 return f'<img class="brand" width="1044" height="510" alt="Heyse Isabelle – Schilder- en decoratiewerken" src="/assets/heyse{"-zwart" if dark else ""}.png">'
def dimensions(i,small=''):
 # Our portfolio export consists of VP8 WebP photographs.
 with (root/f'assets/werk/{i}{small}.webp').open('rb') as f:
  header=f.read(40)
  k=header.index(b'\x9d\x01\x2a')+3
  return int.from_bytes(header[k:k+2],'little')&16383,int.from_bytes(header[k+2:k+4],'little')&16383
def image(i,sizes='(max-width: 840px) 100vw, 52vw',eager=False):
 w,h=dimensions(i)
 sw=dimensions(i,'-s')[0]
 attrs='loading="lazy" decoding="async"' if not eager else 'fetchpriority="high"'
 return f'<img {attrs} width="{w}" height="{h}" alt="{esc(alt[i])}" src="/assets/werk/{i}.webp" srcset="/assets/werk/{i}-s.webp {sw}w, /assets/werk/{i}.webp {w}w" sizes="{sizes}">'
def btn(link,txt,cls=''):
 return f'<a class="btn {cls}" href="{link}"><span>{txt}</span></a>'
def textlink(h,t):
 return f'<a class="textlink" href="{h}">{t}</a>'
def mark(t):
 return f'<span class="eyebrow">{t}</span>'
def laurel():
 return '''<svg class="laurel" viewBox="0 0 64 58" fill="currentColor" aria-hidden="true">
 <g id="leaf"><path d="M36 55C7 50 0 24 21 7" fill="none" stroke="currentColor" stroke-width="1.1"/>
 <path d="M16 12Q18 4 25 3q-2 6-9 9M12 17Q9 11 15 6q.4 6-3 11m-2 5q-5-4-2-11 3 6 2 11M8 29q-6-3-5-11 5 5 5 11m1 8q-7-3-8-11 6 4 8 11m4 7Q5 43 3 35q7 2 10 9m6 5Q11 51 7 43q7 1 12 6m8 4q-7 5-13-1 6-2 13 1m-2-1q-6-4-6-11 6 4 6 11m-8-5q-4-5-2-12 5 6 2 12m-5-7q-2-7 3-12 2 7-3 12m-3-9q0-6 7-10-1 7-7 10m2-9q2-6 9-8-3 6-9 8m5-8q3-5 10-5-4 5-10 5"/></g>
 <use href="#leaf" transform="translate(64,0) scale(-1,1)"/><path d="m32 18 2.5 7 7.5.3-6 4.7 2 7-6-4-6 4 2-7-6-4.7 7.5-.3Z"/></svg>'''
def award():
 return f'<a class="prize" href="/over-isabelle/#decoratie-awards">{laurel()}<span><b>Beste Vakvrouw</b><small>Decoratie Awards 2023</small></span></a>'
def header(key):
 active=key.split('/')[0]
 links=''
 for pos,(k,t) in enumerate(nav.items()):
  current=' aria-current="page"' if k==active else ''
  href=f'/{k}/' if k else '/'
  cls=' class="nav-contact"' if k=='contact' else ''
  links+=f'<a href="{href}"{current}{cls} style="--step:{pos}">{t}</a>'
 return f'''<a href="#inhoud" class="skip">Naar inhoud</a>
 <div class="top-anchor"></div><header class="top {'transparent' if not key else ''}"><div class="shell">
 <a href="/" class="home-logo" aria-label="Isabelle Heyse, home">{brand(bool(key))}</a>
 <nav id="navigation" aria-label="Hoofdnavigatie">{links}<div class="mobile-foot">{social()}</div></nav>
 <a class="call-short" href="/contact/">Contact</a>
 <button class="burger" aria-controls="navigation" aria-expanded="false" aria-label="Menu openen"><span></span><span></span></button>
 </div></header>'''
def footlinks(links):
 return ''.join(f'<a href="/{k}/">{t}</a>' for k,t in links.items() if k)
def footer(key):
 cta='' if key=='contact' else f'''<aside class="cta"><div class="shell"><h2>Een project in gedachten?</h2>{btn('/contact/','Bespreek je project','ink')}</div></aside>'''
 return cta+f'''<footer><div class="shell">
 <div class="foot-top"><div><a href="/" class="home-logo" aria-label="Isabelle Heyse, startpagina">{brand()}</a>{social()}</div>
 <div><h3>Ontdek</h3>{footlinks(nav)}</div>
 <div><h3>Vakwerk</h3>{footlinks({'diensten/'+s[0]:s[1] for s in S})}</div>
 <div><h3>Contact</h3><a href="{tel}">0474 65 50 64</a><a href="mailto:{mail}">{mail}</a>
 <a href="{maps}" {external}>Aaltersesteenweg 19<br>9800 Deinze</a><span>BE 0697.738.024</span></div></div>
 <div class="foot-base"><span>© 2026 Isabelle Heyse</span><div>{footlinks(info)}</div>
 <a class="marleo" href="https://marleo.tech/" {external}>Gemaakt door <img src="/assets/marleo-tech.svg" alt="Marleo Tech" width="120" height="26"></a></div>
 <p class="notice">Dit is een voorbeeldwebsite van Marleo Tech. Gebruik of overname zonder voorafgaande toestemming van Marleo Tech is niet toegestaan.</p>
 </div></footer>'''
def path(key):
 return '/'+key+'/' if key else '/'
allpages=[]
def intro():
 return '''<div class="intro" aria-hidden="true">
 <div class="drape a"><div class="signature">
 <svg viewBox="0 0 1044 510" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
 <g stroke="currentColor" fill="none">
 <path class="stroke stem" pathLength="1" d="M15.5 505V6" stroke-width="21"/>
 <path class="stroke bar" pathLength="1" d="M26 285H236" stroke-width="8"/>
 </g></svg></div></div>
 <div class="drape b"><div class="signature">
 <svg viewBox="0 0 1044 510" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
 <g stroke="currentColor" stroke-width="21" fill="none">
 <path class="stroke second" pathLength="1" d="M270.5 86V505"/>
 <path class="stroke dot" pathLength="1" d="M270.5 42V6"/>
 </g></svg>
 <div class="signature-name"></div><div class="signature-first"></div>
 <div class="signature-tag"></div></div></div></div>'''
def make(key,title,desc,content,cover=9,classes=''):
 full=title+' | Isabelle Heyse' if key else title
 robots='index,follow,max-image-preview:large' if live and key!='404' else 'noindex,nofollow'
 ld={'@context':'https://schema.org','@type':'HousePainter','name':'Schilderwerken Isabelle Heyse','url':url+'/','telephone':'+32474655064','email':mail,'vatID':'BE0697738024','image':url+f'/assets/werk/{cover}.webp','logo':url+'/assets/heyse-zwart.png','address':{'@type':'PostalAddress','streetAddress':'Aaltersesteenweg 19','addressLocality':'Deinze','postalCode':'9800','addressCountry':'BE'},'award':'Decoratie Awards 2023 – Beste Vakvrouw','sameAs':[facebook,instagram],'hasMap':maps}
 startup=intro() if not key else ''
 preload='<link rel="preload" href="/assets/heyse.png" as="image">' if not key else ''
 body=f'''<!doctype html>
<html lang="nl-BE"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="{url+path(key)}"><meta name="theme-color" content="#181714">
<meta property="og:url" content="{url+path(key)}"><meta property="og:locale" content="nl_BE"><meta property="og:type" content="website">
<meta property="og:title" content="{esc(full)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{url}/assets/werk/{cover}.webp">
<link rel="icon" sizes="16x16 32x32 48x48" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="icon" type="image/svg+xml" sizes="any" href="/assets/hi.svg?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest"><link rel="preload" href="/assets/jost.woff2" as="font" type="font/woff2" crossorigin>
{preload}<link rel="stylesheet" href="/assets/site.css?v={'monogram' if not key else 'studio'}"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<script>if(location.pathname=='/'&&!location.hash&&(!document.referrer.startsWith(location.origin+'/')||performance.getEntriesByType('navigation')[0]?.type==='reload')&&!matchMedia('(prefers-reduced-motion: reduce)').matches) document.documentElement.classList.add('first')</script>
<script defer src="/assets/site.js?v=studio"></script></head>
<body class="{classes}">{startup}{header(key)}<main id="inhoud">{content}</main>{footer(key)}</body></html>'''
 target=root/key/'index.html' if key!='404' else root/'404.html'
 target.parent.mkdir(exist_ok=True,parents=True)
 target.write_text(body)
 if key!='404':allpages.append(url+path(key))
def sample(palette):
 return ''.join(f'<i style="--paint:#{x.split(":")[1]}"></i>' for x in palette.split('|'))
def tile(p,eager=False):
 slug,name,cat,kind,images,desc,palette=p
 return f'''<a class="tile" href="/realisaties/{slug}/" data-filter="{cat}" data-rise>
 <div class="frame">{image(images[0],eager=eager)}<span class="look">Bekijk project</span>
 <span class="material" aria-hidden="true">{sample(palette)}</span></div>
 <div class="caption"><h3>{name}</h3><span>{kind}</span></div></a>'''
def grid(numbers,cls=''):
 return '<div class="grid '+cls+'">'+''.join(tile(P[i],j<2 and cls=='portfolio') for j,i in enumerate(numbers))+'</div>'
def controls():
 return f'''<div class="steer"><button type="button" class="circle prev" aria-label="Vorige foto">{ico('prev')}</button><button type="button" class="circle next" aria-label="Volgende foto">{ico('next')}</button></div>'''
def comments():
 return f'''<section class="review shell" data-rise><div>{mark('Aanbevolen op Facebook')}
 <blockquote>“Top schilder! Voor al uw binnen en buiten schilderwerken.”</blockquote>
 <a href="{esc(reviews)}" {external} class="source">Björn Lambert op Facebook</a></div>
 <a class="rating" href="{gids}" {external}><span class="stars" aria-hidden="true">★★★★★</span><span>5 op 5 op Gouden Gids</span><small>1 beoordeling</small></a></section>'''
def services():
 return ''.join(f'<a class="row" href="/diensten/{s[0]}/" data-img="{s[2]}"><span class="swatch-image" aria-hidden="true"><img src="/assets/werk/{s[2]}-s.webp" loading="lazy" alt=""></span><span>{s[1]}</span><i aria-hidden="true"></i></a>' for s in S)

# A selection of actual finishes. Colours are visual references, not manufacturer codes.
studies=[
 (1,'Olijf','Het zachte groen sluit aan bij de nerf van de eik. Het kalkwit op de deur maakt de overgang naar de volgende kamer helder.'),
 (0,'Zand','Dezelfde zandtint krijgt op de schuine wand meer schaduw dan bij de douche. Het zwarte staal tekent de contouren van de ruimte.'),
 (10,'Poeder','Een geschilderde lijn over de kastdeuren verdeelt het vlak in poederroze en saliegroen. Het licht van de pendels verzacht de overgang.'),
 (2,'Walnoot','De roodbruine gloed van de achterwand komt terug in de houtnerf. Een lichte tint op het plafond laat de keuken ruimer ogen.'),
 (7,'Groen','Een smalle blauwe rand volgt de boog in de groene muur. Door het kleuraccent aan de binnenkant van de opening zie je het vooral wanneer je de hal doorloopt.'),
 (5,'Brons','De fijne lijnen van het visgraatmotief vangen het licht boven de eettafel. Het diepe grafiet van de deur houdt de warme tinten in evenwicht.')]
def study(index,note):
 key,name,cat,kind,images,desc,palette=P[index]
 cols=''.join(f'<li><i style="--paint:#{code}"></i>{tone}</li>' for tone,code in (t.split(':') for t in palette.split('|')))
 return f'''<article class="study" data-study="{key}">
 <div class="study-photo"><a href="/realisaties/{key}/" aria-label="Bekijk project {name}">{image(images[0],eager=index==1)}</a></div>
 <div class="study-text"><h2>{name}</h2><p>{note}</p>
 <ul aria-label="Tinten in de foto">{cols}</ul>
 <div class="study-links">{textlink('/realisaties/'+key+'/','Bekijk dit project')}{textlink('/contact/?dienst=kleuradvies&amp;inspiratie='+key,'Vraag kleuradvies')}</div></div></article>'''
def study_links():
 return ''.join(f'''<a href="/kleuren/?palet={P[n][0]}" style="--tone:#{P[n][6].split('|')[0].split(':')[1]}">
 <div class="frame">{image(P[n][4][0], '(max-width: 740px) 50vw, 25vw')}</div><span>{name}</span></a>''' for n,name,_ in (studies[x] for x in (4,2,1,5)))
def study_nav():
 return ''.join(f'''<a href="/kleuren/?palet={P[n][0]}" data-pick="{P[n][0]}" style="--tone:#{P[n][6].split('|')[0].split(':')[1]}"><i></i><span>{name}</span></a>''' for n,name,_ in studies)
slides=[P[n] for n in (2,0,5,6)]
hero=''.join(f'''<div class="slide {"selected" if j==0 else ""}" data-title="{proj[1]}" data-slug="{proj[0]}" aria-hidden="{str(j!=0).lower()}">{image(proj[4][0],"100vw",j==0)}</div>''' for j,proj in enumerate(slides))
make('','Isabelle Heyse | Schilder- en decoratiewerken in Deinze','Schilderwerken binnen en buiten, decoratieve technieken, behang, kleuradvies en gyprocwerken in Deinze. Ontdek het werk van Isabelle Heyse, Beste Vakvrouw 2023.',f'''
<section class="hero" aria-label="Uitgelichte realisaties" aria-roledescription="carrousel">
 <div class="hero-pics">{hero}</div>
 <div class="shell hero-text"><div class="location">Isabelle Heyse <i></i> Deinze</div>
 <h1><span>Schilder- en</span><span>decoratiewerken</span></h1>
 {btn('/realisaties/','Ontdek mijn werk','white')}</div>
 <div class="shell hero-base">{award()}
 <a class="scroll" href="#selectie" aria-label="Scroll naar de realisaties"><i></i></a>
 <div class="panel"><div class="shot-title"><a href="/realisaties/{slides[0][0]}/">{slides[0][1]}</a>
 <div class="meter" aria-hidden="true"><span class="num">01</span><div class="track"><i></i></div><span>04</span></div></div>{controls()}<span class="sr" aria-live="polite"></span></div></div>
</section>
<section class="shell selection section" id="selectie"><div class="section-title" data-rise><div>{mark('Uit het portfolio')}<h2>Realisaties</h2></div>{textlink('/realisaties/','Alle realisaties')}</div>{grid([0,1,6,9],'selection-grid')}</section>
<section class="expert section" id="vakwerk"><div class="shell expert-split">
 <div class="frame expert-frame" data-rise>{image(22)}</div>
 <div data-rise>{mark('Diensten')}<h2>Mijn vak</h2>
 <div class="list">{services()}</div></div></div></section>
<section class="section story-colors shell">
 <div class="section-title" data-rise><div>{mark('Kleuradvies')}<h2>Kleur in huis</h2></div>{textlink('/kleuren/','Ontdek de paletten')}</div>
 <div class="study-ribbon" data-rise>{study_links()}</div></section>
<section class="shell bio section"><div class="bio-text" data-rise>{mark('Over Isabelle')}<h2>Ik ben Isabelle Heyse.</h2>
 <p>Ik ben schilder en decorateur uit Deinze. In een ruimte kijk ik eerst waar het daglicht valt. Soms is één groene wand naast een eiken trap al genoeg om een hal een heel ander karakter te geven.</p>
 <p>In 2023 kreeg ik op de Decoratie Awards de titel Beste Vakvrouw.</p>
 {textlink('/over-isabelle/','Lees mijn verhaal')}</div>
 <a href="/over-isabelle/" class="frame portrait" data-rise>{image(53)}</a></section>
{comments()}''',cover=slides[0][4][0],classes='home')
make('kleuren','Kleurpaletten voor je interieur','Verken zes kleurcombinaties uit echte projecten van Isabelle Heyse. Bekijk hoe hout, licht en textuur een kleur veranderen.',f'''
 <section class="shell book section">
 <div class="book-top"><div>{mark('Uit mijn projecten')}<h1>Kleurpaletten</h1></div>
 <nav class="chooser" aria-label="Kies een kleurpalet">{study_nav()}</nav></div>
 <div class="studies" aria-live="polite">{''.join(study(n,note) for n,_,note in studies)}</div>
 <p class="color-note">De kleuren zijn een impressie van de foto. Bekijk voor je definitieve keuze een staal in de ruimte zelf.</p>
 </section>''',52,'colours')
cats=['Alle','Binnen','Buiten','Kleur','Behang']
buttons=''.join(f'<button type="button" class="filter" data-category="{c}" aria-pressed="{str(c=="Alle").lower()}">{c}</button>' for c in cats)
make('realisaties','Realisaties in beeld','Bekijk projecten van Isabelle Heyse, van een zachte kalktint in een badkamer tot een geschilderde baksteengevel en behang vol detail.',f'''
<section class="shell page section"><div class="pagetop">{mark('Schilder- en decoratiewerken')}<h1>Realisaties</h1>
 <div class="filters" role="group" aria-label="Toon realisaties per soort">{buttons}<span class="result" aria-live="polite">{len(P)} reeksen</span></div></div>
 {grid(range(len(P)),'portfolio')}</section>''',49)
def gallery(images):
 return f'''<div class="images {"odd" if len(images)%2 else ""}">'''+''.join(f'''<button class="frame zoom" type="button" aria-label="Vergroot foto {j+1}. {esc(alt[i])}" data-rise>{image(i)}<span>{ico('open')}</span></button>''' for j,i in enumerate(images))+f'''</div>
 <dialog id="gallery" aria-label="Foto’s op volledig scherm"><button class="circle close" type="button" aria-label="Sluiten">{ico('close')}</button><div class="big"><img alt=""></div>
 <div class="legend"><span aria-live="polite"></span>{controls()}</div></dialog>'''
for j,(slug,name,cat,kind,images,desc,palette) in enumerate(P):
 nxt=P[(j+1)%len(P)]
 colors=''.join(f'<li><i style="background:#{co}"></i>{cn}</li>' for cn,co in (i.split(':') for i in palette.split('|')))
 make('realisaties/'+slug,name+' · '+kind,desc[:155].rsplit(' ',1)[0]+'…' if len(desc)>155 else desc,f'''
 <article class="shell project"><div class="split">
 <button type="button" class="frame lead-photo open-lead" aria-label="Vergroot {name}">{image(images[0],eager=True)}<span>{ico("open")}</span></button><div class="project-text">
 <a class="crumb" href="/realisaties/">Alle realisaties</a>
 <h1>{name}</h1>{mark(kind)}<p>{desc}</p>
 <ul aria-label="Kleuren in beeld" class="palette">{colors}</ul>
{textlink('/kleuren/?palet='+slug,'Ontdek dit kleurenpalet') if any(P[n][0]==slug for n,_,_ in studies) else ''}
 {btn('/contact/?inspiratie='+slug,'Bespreek een gelijkaardig project','ink')}</div></div>
 {gallery(images)}
 <div class="next-work"><div>{textlink('/realisaties/','Alle realisaties')}</div><a href="/realisaties/{nxt[0]}/">{mark('Volgende reeks')}<h2>{nxt[1]}</h2></a></div>
 </article>''',images[0])
make('diensten','Diensten','Ontdek binnen- en buitenschilderwerken, kleuradvies, behang, gyproc en decoratieve technieken door Isabelle Heyse in Deinze.',f'''
 <section class="page shell section">{mark('Schilder en decorateur in Deinze')}<h1>Diensten</h1>
 <div class="services">'''+''.join(f'''<a href="/diensten/{slug}/" class="service" data-rise><div class="frame">{image(photo,eager=i<2)}</div><h2>{name}</h2><p>{intro}</p><span class="textlink">Meer over {name.lower()}</span></a>''' for i,(slug,name,photo,intro,*_) in enumerate(S))+'''</div></section>''',22)
for j,(slug,name,photo,intro,p1,p2,images,related) in enumerate(S):
 others=''.join(f'<a href="/diensten/{s[0]}/" class="textlink">{s[1]}</a>' for s in S if s[0]!=slug)
 more=f'<section class="related"><h2>Uit het portfolio</h2>{grid(related,"compact")}</section>' if related else ''
 make('diensten/'+slug,name+' in Deinze',intro+ ' Isabelle Heyse in Deinze.',f'''
 <article class="shell project detail"><div class="split"><button type="button" class="frame lead-photo open-lead" aria-label="Vergroot {name}">{image(photo,eager=True)}<span>{ico("open")}</span></button>
 <div class="project-text"><a class="crumb" href="/diensten/">Alle diensten</a><h1>{name}</h1>
 <p>{p1}</p><p>{p2}</p>{btn('/contact/?dienst='+slug,'Vraag een offerte','ink')}</div></div>
 {gallery([photo]+[im for im in images if im!=photo])}{more}<div class="others">{mark('Andere diensten')}<div>{others}</div></div>
 </article>''',photo)
make('over-isabelle','Over Isabelle en de Decoratie Awards','Maak kennis met Isabelle Heyse, schilder en decorateur uit Deinze. In 2023 won zij de titel Beste Vakvrouw op de Decoratie Awards.',f'''
 <div class="shell project about"><div class="split">
 <div class="frame lead-photo">{image(20,eager=True)}</div>
 <div class="project-text">{mark('Over mij')}<h1>Isabelle Heyse</h1>
 <p>Bij het kiezen van een kleur neem ik de stalen het liefst mee naar de ruimte zelf. Hoe valt het licht op de muur? Welke tint heeft de vloer? En wat zie je door de open deur?</p>
 <p>Ik werk vanuit Deinze en ben sinds 2018 zelfstandig schilder en decorateur. Kleuradvies en decoratieve technieken zijn mijn specialiteit. Ik schilder ook buiten, plaats behang en werk wanden en plafonds af met gyproc.</p>
 {textlink('/diensten/','Mijn diensten')}</div></div></div>
 <section class="award-story section" id="decoratie-awards"><div class="shell split"><div class="frame" data-rise>{image(21)}</div>
 <div data-rise>{laurel()}{mark('Decoratie Awards 2023')}<h2>Beste Vakvrouw</h2>
 <p>In 2023 kreeg ik de titel Beste Vakvrouw op de Decoratie Awards. Bij mijn nominatie ging het over kleuradvies, bijzondere technieken en de kunst om op de juiste plek een accent te leggen.</p>
 <p>Dat zie je bijvoorbeeld in de hal met de eiken trap. De groene wand volgt de treden tot in de kleinste hoek.</p>
 {textlink('/realisaties/groen-en-eik/','Bekijk de traphal')}</div></div></section>
 <section class="shell method section"><div class="frame" data-rise>{image(53)}</div><div data-rise>{mark("Werkwijze")}<h2>Voor de eerste verflaag</h2>
 <details open><summary>Licht en kleur</summary><p>Een staal naast het raam vertelt maar de helft van het verhaal. Bekijk het ook eens in de donkerste hoek en ’s avonds bij de lampen die je elke dag gebruikt.</p>{textlink('/kleuren/','Bekijk de kleurpaletten')}</details>
 <details><summary>De ondergrond</summary><p>Een oude verflaag, nieuw pleisterwerk en houten deuren vragen elk een andere voorbereiding. Bij het bekijken van de ruimte let ik op de hechting, kleine beschadigingen en de plekken waar strijklicht over de muur valt.</p>{textlink('/diensten/binnenschilderwerken/','Meer over binnenwerk')}</details>
 <details><summary>De juiste afwerking</summary><p>Een matte wand houdt het licht zacht. Een fijn patroon of een subtiele glans laat net meer textuur zien. Welke afwerking past, hangt ook af van hoe vaak je het oppervlak aanraakt en schoonmaakt.</p>{textlink('/diensten/decoratieve-technieken/','Ontdek de technieken')}</details></div></section>{comments()}''',20)

options=''.join(f'<option value="{s[0]}">{s[1]}</option>' for s in S)
suggestions=esc(json.dumps({p[0]:p[1] for p in P}))
make('contact','Contact en offerte','Neem contact op met Isabelle Heyse in Deinze. Bel 0474 65 50 64 of bespreek je schilderwerken via e-mail of WhatsApp.',f'''
 <section class="page shell section contact"><div>
 {mark('Contact')}<h1>Vertel me over je project.</h1>
 <p>Heb je al een kleur in gedachten of twijfel je nog over de afwerking? Bel me gerust of stuur enkele foto’s van de ruimte mee.</p>
 <div class="reach"><a href="{tel}">{ico('call')}0474 65 50 64</a><a href="mailto:{mail}">{ico('mail')}{mail}</a>
 <a href="{maps}" {external}>{ico('pin')}<span>Aaltersesteenweg 19, 9800 Deinze<br><small>Bekijk op Google Maps</small></span></a></div>
 {social()}</div>
 <div class="form-area"><h2>Offerte aanvragen</h2>
 <form id="aanvraag" data-projects="{suggestions}" hidden>
 <label>Je naam<input name="naam" required maxlength="80" autocomplete="name" placeholder="Voornaam en naam"></label>
 <label>Gemeente<input name="stad" required maxlength="70" autocomplete="address-level2" placeholder="Waar zijn de werken?"></label>
 <label>Soort werk<select name="dienst"><option value="">Nog te bespreken</option>{options}<option value="combi">Meerdere diensten</option></select></label>
 <label>Je project<textarea name="vraag" rows="4" required placeholder="Om welke ruimtes of oppervlakken gaat het?" maxlength="850"></textarea></label>
 <p class="hint">Open je bericht in je mailapp of WhatsApp. Daar kan je foto’s toevoegen en het zelf versturen. <a href="/privacy/">Privacybeleid</a></p>
 <div class="send"><button class="btn ink" type="submit" value="mail"><span>{ico("mail")}Open e-mail</span></button>
 <button class="btn" type="submit" value="whatsapp"><span>{ico("wa")}WhatsApp</span></button></div><div class="fallback" hidden role="status">Opent je app niet? <button type="button" class="copy">Kopieer je bericht</button> en stuur het naar {mail}.</div>
 </form><noscript><p>Mail een korte beschrijving en je gemeente naar <a href="mailto:{mail}">{mail}</a> of stuur me een <a href="{wa}">WhatsApp-bericht</a>.</p></noscript></div>
 </section><div class="contact-strip">{image(8)}{image(2)}{image(41)}</div>''',2)
legal=json.loads(Path('legal.json').read_text())
for k,title in info.items():
 rows=''.join(f'<section><h2>{head}</h2><p>{paragraph}</p></section>' for head,paragraph in legal[k])
 make(k,title,title+' voor de website van Schilderwerken Isabelle Heyse, Deinze.',f'''<div class="shell page section legal">
 <aside>{mark('Informatie')}{footlinks(info)}</aside><article><h1>{title}</h1>{rows}</article></div>''')
make('404','Pagina niet gevonden','Deze pagina is niet beschikbaar.',f'''<section class="page section shell"><h1>Pagina niet gevonden</h1>{btn('/','Naar de homepage','ink')}</section>''')
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+p+'</loc></url>' for p in allpages)+'</urlset>')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+url+'/sitemap.xml\n')
(root/'_headers').write_text('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: microphone=(), camera=(), geolocation=()
'''+('' if live else '  X-Robots-Tag: noindex, nofollow\n')+'''/assets/werk/*
  Cache-Control: public, max-age=604800
''')
print(len(allpages),'pagina’s en een foutpagina aangemaakt.')

