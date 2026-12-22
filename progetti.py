# Progetti dell'assessorato, in ordine di data. Testi forniti da Saretta il 21 dic 2026.
def p(*xs): return ''.join(f'<p>{x}</p>' for x in xs)
def ul(*xs): return '<ul>'+''.join(f'<li>{x}</li>' for x in xs)+'</ul>'

giovani = [
 ('','MonregalYou e OMG', p(
  'Tra le prime esperienze sviluppate nel periodo dell’Amministrazione rientra MonregalYou – Osservatorio Monregalese Giovani (OMG).',
  'Il progetto ha avuto l’obiettivo di creare un punto di ascolto e aggregazione dedicato alle nuove generazioni, offrendo informazioni, occasioni di incontro e strumenti per raccogliere idee e bisogni dei giovani monregalesi.',
  'L’edicola OMG di piazza della Repubblica è diventata uno dei punti di riferimento del progetto, ospitando attività e iniziative rivolte alla popolazione giovanile.')),
 ('','ParkOut', p(
  'Un’altra esperienza significativa è ParkOut, progetto nato dall’iniziativa di giovani praticanti di calisthenics.',
  'L’obiettivo è stato quello di trasformare uno spazio pubblico in un luogo dedicato all’attività fisica e all’aggregazione, attraverso la realizzazione di una palestra all’aperto presso Villa Nasi.',
  'Il progetto rappresenta un esempio di collaborazione tra giovani, associazioni e istituzioni nella progettazione degli spazi della città.')),
 ('2023','Visionary – Mondovì + Giovani', p(
  'Nel 2023 Mondovì ha ospitato Visionary, una grande iniziativa di consultazione e coinvolgimento giovanile.',
  'Oltre 200 giovani sono stati coinvolti in un percorso dedicato alla raccolta di idee, proposte e aspettative sul futuro della città.',
  'L’iniziativa ha utilizzato strumenti digitali, incontri e momenti di confronto con l’obiettivo di costruire una visione condivisa della Mondovì del futuro.',
  'Nel 2023, durante la Fiera di Primavera, è stato realizzato uno spazio dedicato alle nuove generazioni attraverso il progetto Mondovì + Giovani.',
  'Circa 150 ragazze e ragazzi hanno partecipato a tavoli di confronto dedicati alla città, ai suoi spazi e alle opportunità per le nuove generazioni.',
  'L’iniziativa ha rappresentato un ulteriore passo verso un modello di partecipazione nel quale i giovani vengono coinvolti direttamente nella costruzione delle politiche pubbliche.')),
 ('Lug 2023','DIALOG CITY', p(
  'Mondovì ha inoltre partecipato al progetto europeo DIALOG CITY, dedicato alla partecipazione civica, alla trasformazione digitale e al coinvolgimento dei cittadini.',
  'Nel luglio 2023 si è svolto l’Hybrid Festival – Our Common Future, accompagnato da laboratori, workshop, Game Jam e attività artistiche.',
  'Il progetto ha coinvolto giovani, associazioni, scuole, artisti e realtà del territorio, portando a Mondovì una dimensione internazionale.')),
 ('2024','CU.BE – Cultura e Benessere', p(
  'Nel 2024 è stato sviluppato CU.BE – Cultura e Benessere, progetto rivolto soprattutto alla fascia adolescenziale.',
  'Arte, cultura, sport e creatività sono stati utilizzati come strumenti per favorire partecipazione, socializzazione e protagonismo giovanile.',
  'Il progetto ha coinvolto diversi ospiti e professionisti e ha portato i ragazzi a sviluppare direttamente attività e laboratori.',
  'Nel dicembre 2024 il percorso si è concluso con il riconoscimento di “Cittadini Attivi” ai giovani partecipanti.')),
 ('2024 — 2026','Spazio Giovani e GIFT', p(
  'Nel periodo 2024-2026 è stata inoltre sviluppata la progettualità legata allo Spazio Giovani – GIFT, con l’obiettivo di offrire un luogo stabile di incontro e aggregazione.',
  'Il progetto coinvolge il Comune, il Consorzio per i Servizi Socio Assistenziali del Monregalese e altri soggetti del territorio.')),
 ('2025 — 2026','Tavolo Giovani', p(
  'Nel 2025 è stato ulteriormente rafforzato il confronto con le nuove generazioni attraverso il Tavolo Giovani, pensato come spazio permanente di ascolto, confronto e coprogettazione.',
  'L’obiettivo è creare un collegamento stabile tra giovani, istituzioni, scuole, associazioni e territorio.',
  'Nel 2026 il Tavolo Giovani e il Circolo delle Idee sono stati inoltre coinvolti nella progettazione di nuove iniziative dedicate alla partecipazione e alla cittadinanza attiva.')),
]

sport = [
 ('Lug 2022','Il rapporto con le associazioni sportive', p(
  'Già nel luglio 2022 l’assessore Terreno ha avviato un confronto diretto con le associazioni sportive dilettantistiche della città.',
  'L’obiettivo dichiarato era costruire un rapporto continuativo tra Comune e società sportive, favorendo collaborazione, coordinamento e nuove iniziative.')),
 ('2023 — 2025','Sostegno alle società sportive',
  p('Nel corso del mandato sono stati introdotti diversi strumenti economici a sostegno delle realtà sportive. Tra gli interventi più significativi:')
  + ul('sostegno al settore giovanile;','contributi per le manifestazioni sportive;','sostegno alle attività nelle frazioni;','interventi per fronteggiare il caro energia;','contributi specifici per le diverse discipline sportive.')
  + p('Nel 2023 il Comune ha stanziato 60.000 euro per eventi, settore giovanile e attività sportive nelle frazioni.',
      'Nel 2025 il sostegno complessivo è arrivato a 80.000 euro, suddivisi tra calcio, volley e altre discipline.')),
 ('2023','Mondovì Music Run', p(
  'Nel 2023 è stata introdotta la Mondovì Music Run, corsa non competitiva di 5 chilometri che combina sport, musica, intrattenimento e aggregazione.',
  'L’iniziativa è stata pensata anche come evento rivolto alle famiglie e alle giovani generazioni e si è inserita nel più ampio calendario sportivo cittadino.')),
 ('2024','Sport in Piazza',
  p('Sport in Piazza è diventato uno degli appuntamenti sportivi più importanti del calendario cittadino.',
    'L’iniziativa permette a bambini e famiglie di conoscere direttamente le discipline praticate dalle associazioni sportive monregalesi.',
    'L’edizione 2024 ha coinvolto:')
  + ul('28 società sportive','600 bambini iscritti','circa 6.000 passaggi')
  + p('La manifestazione rappresenta uno degli strumenti principali utilizzati per avvicinare bambini e ragazzi alla pratica sportiva.')),
 ('2025','FeelGood – Sport per tutti',
  p('Nel 2025 è stato sviluppato FeelGood – Sport per tutti, progetto dedicato soprattutto ai giovani tra i 14 e i 29 anni.',
    'Le attività hanno portato lo sport anche fuori dalle palestre tradizionali, utilizzando parchi e spazi pubblici. Tra le discipline proposte:')
  + ul('yoga;','basket;','calisthenics;','arti circensi;','altre attività sportive.')
  + p('L’obiettivo è stato quello di rendere l’attività fisica più accessibile e di utilizzare lo sport anche come strumento di socializzazione.')),
 ('2025','Beach volley a Sant’Anna', p(
  'Parallelamente al sostegno alle associazioni è proseguita l’attività sugli impianti sportivi comunali.',
  'Nel 2025 è stato inaugurato un nuovo campo da beach volley presso il complesso sportivo di Sant’Anna, all’interno di un più ampio intervento di riqualificazione dell’area.')),
 ('2025','Nuovo polo dell’atletica al Beila',
  p('Nel 2025 è stato approvato il progetto esecutivo per un nuovo edificio a servizio della pista Fantoni-Bonino. Il progetto prevede:')
  + ul('palestra;','spogliatoi;','locali per i giudici;','infermeria;','bar;','servizi a supporto dell’attività sportiva.')
  + p('L’investimento complessivo è di circa 1,3 milioni di euro, con un importante contributo regionale.')),
 ('Set 2025','Granfondo Alpi del Mare 2025', p(
  'Nel 2025 Mondovì è tornata protagonista del ciclismo con la Granfondo Alpi del Mare, manifestazione svoltasi domenica 21 settembre e inserita in un fine settimana di eventi dedicati allo sport e all’intrattenimento.',
  'Il percorso ha attraversato il Monregalese e l’Alta Langa, valorizzando i paesaggi e le eccellenze del territorio. Accanto alla gara agonistica da 2100 iscritti, è stata proposta una cicloturistica non competitiva, aperta anche alle famiglie e agli appassionati di e-bike.',
  'L’iniziativa ha rappresentato un’importante occasione di promozione turistica, partecipazione e valorizzazione di Mondovì e dei comuni coinvolti.')),
 ('Set 2026','L’Étape Mondovì 2026', p(
  'Nel 2026 Mondovì ha accolto L’Étape Mondovì by Tour de France, appuntamento internazionale dedicato al ciclismo amatoriale e legato al prestigioso circuito del Tour de France.',
  'La manifestazione, con momento centrale domenica 20 settembre, ha proposto una granfondo competitiva di circa 110 chilometri e una pedalata cicloturistica di circa 60 chilometri, coinvolgendo il territorio monregalese e le colline dell’Alta Langa.',
  'Il programma è stato arricchito da un villaggio evento, un’area espositiva e iniziative collaterali rivolte anche a famiglie e accompagnatori. L’evento ha consolidato il percorso di crescita avviato con la Granfondo Alpi del Mare 2025, rafforzando la visibilità turistica e sportiva della città.')),
 ('Ott 2026','Mondovì Sport &amp; Culture Festival 2026', p(
  'Dal 9 all’11 ottobre 2026 Mondovì ha ospitato il Mondovì Sport &amp; Culture Festival, manifestazione diffusa dedicata all’incontro tra sport, cultura, giovani e territorio.',
  'Gli spazi cittadini del rione Breo sono diventati luoghi di aggregazione e partecipazione, con attività ed esperienze rivolte a cittadini, famiglie e giovani.',
  'Il festival ha promosso i valori dello sport come strumenti di benessere, inclusione e crescita personale, favorendo il coinvolgimento delle associazioni sportive e della comunità locale. L’iniziativa ha inoltre contribuito a valorizzare gli spazi urbani e a rafforzare il legame tra attività sportiva, cultura e vita cittadina.')),
]

manif = [
 ('Dal 2024','MOVÌ – Mondovì Music Festival', p(
  'Tra le principali novità del mandato c’è MOVÌ, contenitore dedicato alla musica, all’intrattenimento e agli eventi rivolti anche alle nuove generazioni.',
  'Il progetto ha progressivamente ampliato la propria dimensione, portando a Mondovì artisti di rilievo nazionale e internazionale.')),
 ('2024','MOVÌ 2024',
  p('La prima grande stagione ha visto la presenza, tra gli altri, di:')
  + ul('Ernia','Sarah','Tony Effe','Mida','Bob Sinclar')
  + p('Il festival ha affiancato ai grandi concerti eventi dedicati alle scuole, alla musica emergente e alle giovani generazioni.')),
 ('2025','MOVÌ 2025',
  p('Nel 2025 il progetto è ulteriormente cresciuto, con una programmazione comprendente artisti come:')
  + ul('Rose Villain','Tedua','Naska','Artie5ive','PFM','Marky Ramone','Elio','Ivana Spagna','Fargetta','Sarah Toscano','Claudio Cecchetto')
  + p('La programmazione ha contribuito a trasformare Mondovì in una destinazione capace di attrarre pubblico anche da fuori città.')),
 ('2026','MOVÌ 2026',
  p('Nel 2026 il progetto MOVÌ è proseguito con una nuova programmazione di concerti e spettacoli, confermando la crescita della manifestazione e il suo ruolo nella promozione culturale e turistica di Mondovì. Tra gli artisti e gli appuntamenti in programma figurano:')
  + ul('Giovanni Allevi','Ermal Meta','ASCO – Voices of CAOS')
  + p('La manifestazione ha contribuito ad animare la città attraverso eventi musicali rivolti a un pubblico ampio e diversificato, valorizzando gli spazi cittadini e rafforzando l’offerta di intrattenimento e cultura del territorio monregalese.')),
]
