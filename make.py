import pathlib
OUT=pathlib.Path(__file__).resolve().parent  # tutto nella stessa cartella
MAIL='info@alessandroterreno.it'
# URL dell'app web Apps Script (vedi feedback-backend/ISTRUZIONI.md). Vuoto = email + feedback.json
FEEDBACK_URL=''
ARROW='<svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M2 9h13M10 4l5 5-5 5" stroke="currentColor" stroke-width="1.8"/></svg>'
ARROW_UP='<svg viewBox="0 0 18 18" fill="none" aria-hidden="true"><path d="M4 14L14 4M6 4h8v8" stroke="currentColor" stroke-width="1.6"/></svg>'

def L(txt,i=0,cls=''):
    return f'<span class="line{(" "+cls) if cls else ""}"><span style="--i:{i}">{txt}</span></span>'

def head(title,desc):
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Sito personale in italiano di un assessore comunale, consulente assicurativo e organizzatore di eventi. Quattro pagine scure con foto a tutto schermo, titoli maiuscoli larghi, un accento arancio, animazioni allo scroll e un box per lasciare un feedback.">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0d0d0c">
<script>document.documentElement.classList.add('js')</script>
<link rel="preload" href="archivo-latin-wdth-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#contenuto">Vai al contenuto</a>
'''

def header(active):
    items=[('assessore.html','Assessore'),('consulenza.html','Consulenza'),('eventi.html','Eventi')]
    li=''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==active else ""}>{t}</a></li>' for h,t in items)
    return f'''<header class="site-header">
  <div class="wrap">
    <a class="wordmark" href="index.html"{' aria-current="page"' if active=='index.html' else ''}>Alessandro Terreno</a>
    <nav class="nav" aria-label="Principale"><ul>{li}<li><a href="mailto:{MAIL}">Scrivimi</a></li></ul></nav>
  </div>
</header>
<main id="contenuto">
'''

def footer(cta='Scrivimi'):
    return f'''</main>
<footer class="site-footer night">
  <div class="wrap">
    <a class="footer__cta" href="mailto:{MAIL}">
      <span class="tag">Un progetto, una domanda, un’idea</span>
      <span class="mega" data-lines>{L(cta)}{ARROW_UP}</span>
    </a>
    <p class="footer__mail">{MAIL}</p>
    <div class="grid footer__grid">
      <p class="footer__motto">Ascoltare prima,<br>costruire poi.</p>
      <div class="footer__col">
        <h2>Pagine</h2>
        <ul>
          <li><a href="index.html">Chi sono</a></li>
          <li><a href="assessore.html">Assessore</a></li>
          <li><a href="consulenza.html">Consulenza</a></li>
          <li><a href="eventi.html">Eventi</a></li>
        </ul>
      </div>
      <div class="footer__col">
        <h2>Dove</h2>
        <ul><li>Mondovì</li><li>Piemonte, Italia</li></ul>
      </div>
    </div>
    <div class="footer__base"><span>© 2026 Alessandro Terreno</span><span>Mondovì — Cuneo</span></div>
  </div>
</footer>
<script src="site.js" defer></script>
</body>
</html>
'''

def page(name,title,desc,body,cta='Scrivimi'):
    (OUT/name).write_text(head(title,desc)+header(name)+body+footer(cta),encoding='utf-8')

def ruolo(href,img,cap,t,desc,alt,i):
    return f'''<li data-reveal style="--i:{i}"><a class="ruolo" href="{href}">
        <span class="ruolo__img" data-wipe><img src="{img}" width="740" height="630" alt="{alt}" loading="lazy" decoding="async"></span>
        <span class="ruolo__top"><span class="ruolo__cap">{cap}</span><span class="ruolo__t">{t}</span></span>
        <span class="ruolo__bottom"><span class="ruolo__desc">{desc}</span><span class="ruolo__go">{ARROW}</span></span></a></li>'''

_old_giovani=['MonregalYOU e OMG','Parkout','Visionary — Mondovì + Giovani','Dialog City','Cu.Be — Cultura e benessere','Spazio Giovani e GIFT','Tavolo Giovani']
sport=['Il rapporto con le associazioni sportive','Sostegno alle società sportive','Sport in piazza','Mondovì Music Run','FeelGood — Sport per tutti','Granfondo Alpi del Mare 2025','Beach volley e piscina scoperta a Sant’Anna','Nuovo polo dell’atletica al Beila','Sede SubMondovì','L’Étape Mondovì 2026','Mondovì Sport &amp; Culture Festival 2026']
manif=['Movì — Mondovì Music Festival','Movì 2024','Movì 2025','Movì 2026']

# ================= HOME =================
marq=['Movì','Mondovì Music Run','Parkout','L’Étape Mondovì 2026','Sport in piazza','Dialog City','Granfondo Alpi del Mare','Tavolo Giovani','FeelGood','Visionary']
mtrack=''.join(f'<span>{m}</span>' for m in marq)
home=f'''
<section class="hero hero--home night" aria-labelledby="titolo">
  <div class="hero__photo"><img src="ritratto-sorriso.jpg" width="1162" height="900" alt="Alessandro Terreno sorride mentre ascolta qualcuno seduto accanto a lui."></div>
  <div class="wrap">
    <h1 id="titolo" class="mega hero__title" aria-label="Ascoltare prima, costruire poi.">
      {L('Ascoltare',0)}
      {L('prima,',1,'indent')}
      {L('costruire',2)}
      {L('poi<span style="color:var(--fire-lit)">.</span>',3,'indent')}
    </h1>
    <div class="grid hero__foot">
      <div class="hero__intro" data-reveal style="--i:4">
        <span class="tag">Alessandro Terreno, Mondovì</span>
        <p class="lead">Assessore nella mia città, consulente sul rischio per famiglie e imprese, e dal 2012 porto eventi in piazza con NOCOMMENT EVENTS.</p>
        <a class="btn" href="mailto:{MAIL}">Scrivimi <span class="dot">{ARROW}</span></a>
      </div>
    </div>
    <div class="scroll-cue" data-reveal style="--i:7"><span>Mondovì, Piemonte</span><span>Scorri</span></div>
  </div>
</section>

<div class="marquee night" aria-label="Alcuni progetti in città">
  <div class="marquee__track" aria-hidden="true">{mtrack}{mtrack}</div>
</div>

<section class="section night" aria-labelledby="ruoli">
  <div class="wrap grid">
    <div class="roles__head">
      <div>
        <span class="tag">Cosa faccio</span>
        <h2 id="ruoli" class="h2" style="margin-top:1.4rem" data-lines>{L('Tre lavori,',0)}{L('<span class="dim">a Mondovì.</span>',1)}</h2>
      </div>
      <p class="muted" data-reveal>Il Comune, la consulenza assicurativa e gli eventi: tre attività che porto avanti in parallelo.</p>
    </div>
    <ul class="ruoli">
      {ruolo('assessore.html','mongolfiere.jpg','Dal 2022 · Comune di Mondovì','Assessore','Giovani, sport e grandi eventi: progetti costruiti con le persone.','Mongolfiere colorate in volo sopra la piazza durante una manifestazione a Mondovì.',0)}
      {ruolo('consulenza.html','microfono.jpg','Dal 2015 · Gastaldi Assicurazioni','Consulenza','Coperture assicurative per privati e imprese, tutele che restano nel tempo.','Alessandro Terreno parla al microfono durante un incontro.',1)}
      {ruolo('eventi.html','palco-regia.jpg','Dal 2012 · NOCOMMENT EVENTS','Eventi','Regia, palco, luci, audio e video: la direzione completa dello spazio.','Di spalle, Alessandro Terreno osserva dal lato del palco una folla durante un concerto.',2)}
    </ul>
  </div>
</section>

<section class="section day" aria-labelledby="storia">
  <div class="wrap grid">
    <div class="story__cols">
      <div class="story__text">
        <h2 id="storia" class="tag story__tag">La mia storia</h2>
        <p class="story__big ignite">Da ragazzo ero timido. Più che parlare, ascoltavo e osservavo. Con il tempo ho capito che era il mio punto di forza.</p>
        <div class="story__body" data-reveal>
        <p>La svolta è arrivata con un periodo di studio a Parigi: mi ha aperto la testa e mi ha mostrato quanto il mondo fosse più grande di come lo immaginavo.</p>
        <p>Poi sono arrivate anche le difficoltà. Ho scelto di non fermarmi: mi sono rimboccato le maniche e ho costruito il mio percorso nel mondo finanziario e assicurativo, giorno dopo giorno, senza mai perdere di vista il territorio in cui vivo e lavoro.</p>
        </div>
      </div>
      <figure class="story__img" data-wipe>
        <img src="con-amico.jpg" width="469" height="602" alt="Alessandro Terreno all’aperto, abbracciato a un amico, entrambi in camicia azzurra." loading="lazy">
      </figure>
    </div>
  </div>
</section>

<section class="section day" aria-labelledby="percorso" style="padding-top:0">
  <div class="wrap grid">
    <div class="reg__head">
      <div>
        <span class="tag">Percorso</span>
        <h2 id="percorso" class="h2" style="margin-top:1.4rem" data-lines>{L('Esperienza',0)}{L('<span class="dim">e formazione.</span>',1)}</h2>
      </div>
      <p class="muted" data-reveal>Assicurazioni, politiche pubbliche, eventi, formazione: ogni tappa ha aggiunto uno strumento.</p>
    </div>
    <div class="reg" data-reveal>
      <h3>Esperienza</h3>
      <ol>
        <li><span class="date">Giu 2022 — oggi</span><span class="what">Assessore alle Manifestazioni, allo Sport e alle Politiche Giovanili</span><span class="where">Comune di Mondovì<small>Tempo pieno · Mondovì</small></span><span class="mark"></span></li>
        <li><span class="date">Feb 2015 — oggi</span><span class="what">Account Manager Assicuraci</span><span class="where">Gastaldi Assicurazioni<small>Autonomo · Mondovì</small></span><span class="mark"></span></li>
        <li><span class="date">Ott 2020 — oggi</span><span class="what">Membro associato</span><span class="where">Italian Insurtech Association — IIA<small>Associazione dedicata all’innovazione nel settore assicurativo</small></span><span class="mark"></span></li>
        <li><span class="date">Giu 2012 — oggi</span><span class="what">Fondatore</span><span class="where">NOCOMMENT EVENTS<small>Allestimenti scenografici, pubbliche relazioni e promozione · Piemonte e Umbria</small></span><span class="mark"></span></li>
        <li><span class="date">Ago 2017 — Set 2025</span><span class="what">Responsabile Rami Danni</span><span class="where">BNI, Capitolo Belvedere<small>Mondovì</small></span><span class="mark"></span></li>
      </ol>
    </div>
    <div class="reg" data-reveal>
      <h3>Formazione</h3>
      <ol>
        <li><span class="date">2016 — 2020</span><span class="what">Economia</span><span class="where">Università degli Studi di Torino</span><span class="mark"></span></li>
        <li><span class="date">2011 — 2012</span><span class="what">Fashion Design</span><span class="where">ENSAD, Parigi</span><span class="mark"></span></li>
        <li><span class="date">2011 — 2012</span><span class="what">Lingua francese, preparazione alla certificazione B1</span><span class="where">Université Sorbonne, Parigi</span><span class="mark"></span></li>
        <li><span class="date">2006 — 2011</span><span class="what">Diploma, Liceo delle scienze sociali</span><span class="where">Liceo economico sociale</span><span class="mark"></span></li>
      </ol>
    </div>
  </div>
</section>

<section class="section night momenti" aria-labelledby="t-momenti">
  <div class="wrap momenti__head">
    <div>
      <span class="tag">Galleria</span>
      <h2 id="t-momenti" class="h2" style="margin-top:1.4rem" data-lines>{L('Foto',0)}{L('<span class="dim">dagli eventi.</span>',1)}</h2>
    </div>
    <div class="cf__nav">
      <span class="cf__count" aria-live="polite"><span data-cf-now>01</span> / 12</span>
      <button type="button" class="cf__btn" data-cf="prev" aria-label="Foto precedente">{ARROW}</button>
      <button type="button" class="cf__btn" data-cf="next" aria-label="Foto successiva">{ARROW}</button>
    </div>
  </div>
  <div class="cf">
    <ul class="cf__track" tabindex="0" aria-label="Foto: usa le frecce per scorrere"><li class="cf__item"><img src="momento-10.jpg" width="1000" height="666" alt="Alessandro Terreno a tavola con Gianluigi Buffon, durante una cena sotto un tendone." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-04.jpg" width="750" height="1000" alt="Alessandro Terreno con due persone dello staff, sotto le luci viola di un palazzetto." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-01.jpg" width="750" height="1000" alt="Alessandro Terreno nel backstage con tre ospiti, in una stanza dalle pareti bianche." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-02.jpg" width="750" height="1000" alt="Alessandro Terreno abbraccia un artista con le catene al collo, dietro le quinte sotto un tendone." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-03.jpg" width="750" height="1000" alt="Di sera, Alessandro Terreno con un artista davanti all’ingresso del polo culturale Liber." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-05.jpg" width="750" height="1000" alt="Alessandro Terreno con un artista con gli occhiali da sole, accanto al palco all’aperto, montagne sullo sfondo." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-06.jpg" width="750" height="1000" alt="Alessandro Terreno nel backstage con una cantante dai capelli azzurri." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-07.jpg" width="750" height="1000" alt="Alessandro Terreno abbracciato a un ospite, nel backstage su una moquette rossa." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-08.jpg" width="1000" height="750" alt="Alessandro Terreno con due ospiti, tutti con il pass al collo, sotto un gazebo bianco." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-09.jpg" width="750" height="1000" alt="Di notte, Alessandro Terreno con un’artista in abito leopardato, dietro le quinte." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-11.jpg" width="750" height="1000" alt="Di sera, Alessandro Terreno con un artista davanti a una siepe." loading="lazy" draggable="false"></li><li class="cf__item"><img src="momento-12.jpg" width="750" height="1000" alt="Alessandro Terreno stringe la mano a un ospite seduto, che tiene in mano un libro." loading="lazy" draggable="false"></li></ul>
    <div class="wrap"><div class="cf__progress" aria-hidden="true"><span></span></div></div>
  </div>
</section>
'''
page('index.html','Alessandro Terreno — Mondovì','Alessandro Terreno: assessore a Mondovì, consulente sul rischio assicurativo, fondatore di NOCOMMENT EVENTS.',home)

# ================= ASSESSORE =================
from progetti import giovani as G_ITEMS, sport as S_ITEMS, manif as M_ITEMS
PLUS='<svg class="acc__icon" width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M1 9h16M9 1v16" stroke="currentColor" stroke-width="1.6" fill="none"/></svg>'
def acc(items):
    return '<div class="acc" data-reveal>'+''.join(
        f'''<details class="acc__item"><summary><span class="date">{d}</span><span class="acc__t">{t}</span>{PLUS}</summary><div class="acc__body">{body}</div></details>'''
        for d,t,body in items)+'</div>'
def chapter(id_,theme,variant,tag,t1,t2,text,img,w,h,alt,items,extra=''):
    fig='' if not img else f'<figure class="chapter__img" data-wipe><img src="{img}" width="{w}" height="{h}" alt="{alt}" loading="lazy"></figure>'
    side=f'''<div class="chapter__head">
      <span class="tag">{tag}</span>
      <h2 id="t-{id_}" class="h2" data-lines>{L(t1,0)}{L('<span class="dim">'+t2+'</span>',1)}</h2>
    </div>
    <div class="chapter__side">
      <div class="chapter__text" data-reveal>{text}</div>
      {'' if variant=='wide' else fig}
    </div>'''
    return f'''
<section id="{id_}" class="section {theme} chapter chapter--{variant}" aria-labelledby="t-{id_}">
  <div class="wrap grid">
    {side}
    <div class="chapter__list">{acc(items)}</div>
    {fig if variant=='wide' else ''}
    {extra}
  </div>
</section>'''
GALLERY='''<div class="gallery" aria-label="Concerti in città">
      <figure class="gallery__a" data-wipe><img src="concerto-1.jpg" width="1018" height="1600" alt="Un rapper con la giacca a fiori indica il pubblico dal palco, tra luci rosse e americane." loading="lazy"></figure>
      <figure class="gallery__b" data-wipe><img src="concerto-2.jpg" width="1100" height="1562" alt="Una cantante con i capelli bagnati e un abito di paillettes canta al microfono sotto luci blu." loading="lazy"></figure>
      <figure class="gallery__c" data-wipe><img src="concerto-3.jpg" width="997" height="1309" alt="Un cantante con la camicia di raso grigia sorride davanti all’asta del microfono, di sera." loading="lazy"></figure>
    </div>'''
ass=f'''
<section class="hero hero--page night" aria-labelledby="titolo">
  <div class="hero__bg" style="background-image:url(bg-mongolfiere.jpg)"></div>
  <div class="wrap">
    <h1 id="titolo" class="mega hero__title" aria-label="Assessore a Mondovì dal 2022.">
      {L('Assessore',0)}{L('a Mondovì',1,'indent')}{L('<span class="dim">dal 2022.</span>',2)}
    </h1>
    <div class="grid hero__foot">
      <div class="hero__intro" data-reveal style="--i:3">
        <span class="tag">Comune di Mondovì, da giugno 2022</span>
        <p class="lead">Nella Giunta guidata dal sindaco Luca Robaldo seguo quattro deleghe: politiche giovanili, sport, manifestazioni e impianti sportivi.</p>
      </div>
    </div>
  </div>
</section>

<nav class="night" aria-label="Le deleghe" style="padding-bottom:var(--section)">
  <div class="wrap">
    <ul class="deleghe">
      <li data-reveal><a class="delega" href="#giovani"><span class="date"><span>Delega 01</span>{ARROW}</span><span class="h3">Politiche giovanili</span></a></li>
      <li data-reveal style="--i:1"><a class="delega" href="#sport"><span class="date"><span>Delega 02</span>{ARROW}</span><span class="h3">Sport</span></a></li>
      <li data-reveal style="--i:2"><a class="delega" href="#manifestazioni"><span class="date"><span>Delega 03</span>{ARROW}</span><span class="h3">Manifestazioni</span></a></li>
      <li data-reveal style="--i:3"><a class="delega" href="#sport"><span class="date"><span>Delega 04</span>{ARROW}</span><span class="h3">Impianti sportivi</span></a></li>
    </ul>
  </div>
</nav>
{chapter('giovani','day','left','Delega 01','Politiche','giovanili.','<p>Uno degli elementi caratterizzanti dell’attività amministrativa è stato il tentativo di coinvolgere direttamente i giovani nella vita della città, passando da iniziative rivolte ai ragazzi a progetti costruiti con i ragazzi.</p>','volontario.jpg',895,666,'Un gruppo di ragazzi e adulti sotto una tettoia in ferro, davanti a uno schermo con la scritta Volontario.',G_ITEMS)}
{chapter('sport','night','right','Deleghe 02 e 04','Sport e impianti','sportivi.','<p>La seconda grande area di intervento riguarda lo sport, con particolare attenzione alle società sportive, alla pratica giovanile, agli eventi e alla riqualificazione degli impianti.</p>','sport-festival.jpg',1200,1800,'Alessandro Terreno parla al microfono sul palco del Mondovì Sport &amp; Culture Festival, accanto a un uomo con la fascia tricolore.',S_ITEMS)}
{chapter('manifestazioni','day','left','Delega 03','Manifestazioni','ed eventi.','<p>La terza grande area di intervento riguarda il sistema delle manifestazioni. A partire dal 2023 è stata progressivamente sviluppata una strategia basata su:</p><ul class="strategy"><li>coordinamento degli eventi</li><li>programmazione annuale</li><li>valorizzazione delle manifestazioni storiche</li><li>nuovi format</li><li>grandi eventi musicali</li><li>più spazi pubblici</li><li>coinvolgimento dei giovani</li><li>promozione turistica della città</li></ul>','',0,0,'',M_ITEMS,GALLERY)}

<section class="section fire call" aria-labelledby="t-call">
  <div class="wrap grid">
    <div class="call__text">
      <span class="tag">Stiamo formando una squadra</span>
      <h2 id="t-call" class="h2" data-lines>{L('Cerchi la tua',0)}{L('prima esperienza',1)}{L('di lavoro?',2)}</h2>
      <p data-reveal>Stiamo mettendo insieme un team operativo. Se sei giovane e hai voglia di imparare sul campo, scrivimi: come ti chiami, quanti anni hai, in cosa te la cavi già.</p>
      <a class="btn btn--dark" href="mailto:{MAIL}?subject=Candidatura%20team%20operativo" data-reveal>Mandami la tua candidatura <span class="dot">{ARROW}</span></a>
    </div>
    <figure class="call__img" data-wipe><img src="notte-giovani.jpg" width="1145" height="850" alt="Due ragazzi di notte, uno con il pass al collo, chini su qualcosa che tengono tra le mani." loading="lazy"></figure>
  </div>
</section>
'''
page('assessore.html','Assessore a Mondovì — Alessandro Terreno','Politiche giovanili, sport, manifestazioni e impianti sportivi: il lavoro di Alessandro Terreno come assessore del Comune di Mondovì.',ass)

# ================= CONSULENZA =================
steps=[('Ascolto','Partiamo dalla tua storia: chi sei, cosa fai, cosa ti sta a cuore.'),
       ('Analisi','Mettiamo in fila i rischi reali, quelli personali e quelli dell’azienda.'),
       ('Su misura','Scegliamo coperture che rispondono a quei rischi, non a un listino.'),
       ('Nel tempo','Resto al tuo fianco. La vita cambia, e le tutele cambiano con lei.')]
S=''.join(f'<li class="step" data-reveal style="--i:{i}"><span class="step__n">{i+1:02d}</span><div><h3 class="h3">{a}</h3><p>{b}</p></div></li>' for i,(a,b) in enumerate(steps))
cons=f'''
<section class="hero hero--page hero--consulenza night" aria-labelledby="titolo">
  <div class="hero__photo"><img src="consulenza-ritratto.jpg" width="1920" height="1080" alt="In bianco e nero, Alessandro Terreno seduto a un tavolo di lavoro, con le mani giunte davanti al viso, ascolta con attenzione."></div>
  <div class="wrap">
    <h1 id="titolo" class="mega hero__title" aria-label="Rischi e polizze su misura.">
      {L('Rischi',0)}{L('e polizze',1,'indent')}{L('<span class="dim">su misura.</span>',2)}
    </h1>
    <div class="grid hero__foot">
      <div class="hero__intro" data-reveal style="--i:4">
        <span class="tag">Consulenza sul rischio, dal 2015</span>
        <p class="lead">Un consulente del rischio non vende una polizza e sparisce. Ascolta, capisce cosa può andare storto davvero e costruisce coperture su misura, per te o per la tua impresa.</p>
        <a class="btn" href="#feedback">Lascia un feedback <span class="dot">{ARROW}</span></a>
      </div>
    </div>
  </div>
</section>

<section class="section day" aria-labelledby="t-metodo">
  <div class="wrap">
    <span class="tag">Il metodo</span>
    <h2 id="t-metodo" class="h2" style="margin-top:1.4rem" data-lines>{L('Come',0)}{L('<span class="dim">funziona.</span>',1)}</h2>
    <ol class="steps">{S}</ol>
  </div>
</section>

<section class="section day" aria-labelledby="t-dove" style="padding-top:0">
  <div class="wrap grid">
    <div class="reg__head">
      <div>
        <span class="tag">Esperienza nel settore</span>
        <h2 id="t-dove" class="h2" style="margin-top:1.4rem" data-lines>{L('Dove',0)}{L('<span class="dim">lavoro.</span>',1)}</h2>
      </div>
      <p class="muted" data-reveal>Lavoro in autonomia, a contatto diretto con persone e imprese del territorio.</p>
    </div>
    <div class="reg" data-reveal>
      <ol>
        <li><span class="date">Dal 2015</span><span class="what">Account Manager Assicuraci</span><span class="where">Gastaldi Assicurazioni, Mondovì<small>Analisi del rischio per privati e imprese del territorio.</small></span><span class="mark"></span></li>
        <li><span class="date">Dal 2020</span><span class="what">Membro associato</span><span class="where">Italian Insurtech Association<small>Per seguire da vicino come la tecnologia cambia il settore: consigliare bene significa anche guardare avanti.</small></span><span class="mark"></span></li>
        <li><span class="date">2017 — 2025</span><span class="what">Responsabile Rami Danni</span><span class="where">BNI, Capitolo Belvedere<small>Otto anni di networking professionale con le imprese del monregalese.</small></span><span class="mark"></span></li>
      </ol>
    </div>
  </div>
</section>

<section class="section night voci" aria-labelledby="t-voci" data-voci-src="{FEEDBACK_URL or 'feedback.json'}" hidden>
  <div class="wrap">
    <div class="voci__head">
      <div>
        <span class="tag">Feedback ricevuti</span>
        <h2 id="t-voci" class="h2" style="margin-top:1.4rem" data-lines>{L('Il parere',0)}{L('<span class="dim">dei clienti.</span>',1)}</h2>
        <p class="muted voci__note" data-reveal>Feedback reali, pubblicati con il consenso di chi li ha lasciati.</p>
      </div>
      <div class="cf__nav voci__nav" hidden>
        <span class="cf__count" aria-live="polite"><span data-voci-now>01</span> / <span data-voci-tot>01</span></span>
        <button type="button" class="cf__btn" data-cf="prev" data-voci="prev" aria-label="Feedback precedente">{ARROW}</button>
        <button type="button" class="cf__btn" data-cf="next" data-voci="next" aria-label="Feedback successivo">{ARROW}</button>
      </div>
    </div>
  </div>
  <ul class="voci__track" tabindex="0" aria-label="Feedback: scorri in orizzontale"></ul>
</section>

<section id="feedback" class="section night feedback" aria-labelledby="t-feedback">
  <div class="wrap grid">
    <div class="feedback__intro">
      <span class="tag">Il tuo parere</span>
      <h2 id="t-feedback" class="h2" data-lines>{L('Lascia',0)}{L('<span class="dim">un feedback.</span>',1)}</h2>
      <div class="muted" data-reveal>
        <p>Se abbiamo lavorato insieme, su una polizza, una consulenza o una decisione importante, il tuo parere mi aiuta a capire cosa funziona e cosa posso fare meglio.</p>
        <p>Il rapporto con chi mi sceglie è la parte di questo lavoro a cui tengo di più.</p>
      </div>
    </div>
    <form class="feedback__form" id="feedback-form" method="post" data-endpoint="{FEEDBACK_URL}" data-mailto="{MAIL}" novalidate data-reveal>
      <fieldset class="rating">
        <legend>Com’è andata, da 1 a 5</legend>
        <div class="rating__opts">
          <label><input type="radio" name="voto" value="1" id="voto-1"><span>1</span></label>
          <label><input type="radio" name="voto" value="2" id="voto-2"><span>2</span></label>
          <label><input type="radio" name="voto" value="3" id="voto-3"><span>3</span></label>
          <label><input type="radio" name="voto" value="4" id="voto-4"><span>4</span></label>
          <label><input type="radio" name="voto" value="5" id="voto-5"><span>5</span></label>
        </div>
        <div class="rating__scale" aria-hidden="true"><span>Male</span><span>Benissimo</span></div>
      </fieldset>
      <label class="field"><span>Nome e cognome</span><input type="text" name="nome" id="nome" autocomplete="name" required></label>
      <label class="field"><span>Il tuo feedback</span><textarea name="messaggio" id="messaggio" rows="4" required placeholder="Cosa ha funzionato, cosa cambieresti"></textarea></label>
      <label class="field"><span>Email (facoltativa)</span><input type="email" name="email" id="email" autocomplete="email" inputmode="email"><small>Lasciala solo se vuoi una risposta.</small></label>
      <label class="consent"><input type="checkbox" name="pubblica" value="si"><span>Puoi pubblicare il mio feedback sul sito, con il nome e l’iniziale del cognome.</span></label>
      <input type="text" name="_gotcha" tabindex="-1" autocomplete="off" class="visually-hidden" aria-hidden="true">
      <button class="btn" type="submit">Invia il feedback <span class="dot">{ARROW}</span></button>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>
'''
page('consulenza.html','Consulenza sul rischio — Alessandro Terreno','Analisi del rischio e coperture assicurative su misura per privati e imprese a Mondovì. Lascia il tuo feedback.',cons)

# ================= EVENTI =================
crafts=[('Regia','La direzione dell’evento, dal primo sopralluogo all’ultimo applauso.'),
        ('Palco','Strutture e allestimenti scenografici.'),
        ('Luci, audio, video','La parte tecnica che il pubblico non deve notare, ma sentire.'),
        ('Relazioni','I rapporti con artisti, partner e istituzioni.'),
        ('Promozione','Far sapere che l’evento esiste, e riempirlo.')]
C=''.join(f'<li class="craft" data-reveal><span class="date">{i+1:02d}</span><h3>{a}</h3><p>{b}</p></li>' for i,(a,b) in enumerate(crafts))
ev=f'''
<section class="hero hero--page night" aria-labelledby="titolo">
  <div class="hero__bg" style="background-image:url(bg-palco.jpg)"></div>
  <div class="wrap">
    <h1 id="titolo" class="mega hero__title" aria-label="NOCOMMENT EVENTS, dal 2012.">
      {L('NOCOMMENT',0)}{L('EVENTS,',1,'indent')}{L('<span class="dim">dal 2012.</span>',2)}
    </h1>
    <div class="grid hero__foot">
      <div class="hero__intro" data-reveal style="--i:3">
        <span class="tag">Organizzazione di eventi, Piemonte e Umbria</span>
        <p class="lead">Ho fondato NOCOMMENT EVENTS nel 2012. Ci occupiamo della direzione completa di un evento: regia, palco, luci, audio e video.</p>
      </div>
    </div>
  </div>
</section>

<section class="section night" aria-labelledby="t-cosa">
  <div class="wrap">
    <div class="reg__head" style="display:flex">
      <div>
        <span class="tag">Servizi</span>
        <h2 id="t-cosa" class="h2" style="margin-top:1.4rem" data-lines>{L('Cosa',0)}{L('<span class="dim">seguiamo.</span>',1)}</h2>
      </div>
      <p class="muted" data-reveal>Dalla regia alla promozione, ci occupiamo dell’evento per intero.</p>
    </div>
    <ol class="crafts">{C}</ol>
    <div class="evfoto">
      <figure class="evfoto__a" data-wipe><img src="silent-disco-cupola.jpg" width="1100" height="1437" alt="Silent disco di notte: centinaia di persone con le cuffie luminose davanti a una chiesa con la cupola illuminata." loading="lazy" decoding="async"></figure>
      <p class="evfoto__claim" data-reveal>Silent disco<br>in piazza.</p>
      <figure class="evfoto__b" data-wipe><img src="silent-disco-folla.jpg" width="1600" height="1067" alt="Ragazzi con le cuffie luminose ballano tra le luci viola di una silent disco all’aperto." loading="lazy" decoding="async"><figcaption>Una delle serate organizzate da NOCOMMENT EVENTS.</figcaption></figure>
    </div>
  </div>
</section>

<section class="section fire call" aria-labelledby="t-contatto">
  <div class="wrap grid">
    <div class="call__text">
      <span class="tag">Parliamone</span>
      <h2 id="t-contatto" class="h2" data-lines>{L('Hai un evento',0)}{L('in mente?',1)}</h2>
      <p data-reveal>Raccontami cosa immagini, dove e per quante persone. Ti rispondo io.</p>
      <a class="btn btn--dark" href="mailto:{MAIL}?subject=Evento%20NOCOMMENT%20EVENTS" data-reveal>Scrivi a {MAIL} <span class="dot">{ARROW}</span></a>
    </div>
  </div>
</section>
'''
page('eventi.html','NOCOMMENT EVENTS — Alessandro Terreno','NOCOMMENT EVENTS, fondata da Alessandro Terreno nel 2012: regia, palco, luci, audio e video per eventi in Piemonte e Umbria.',ev)
print('ok')
