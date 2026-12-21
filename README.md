# Sito di Alessandro Terreno

Sito statico (HTML, CSS, un piccolo JS). Nessuna dipendenza, nessun build.

## Pagine
- `index.html` — chi sono, tre ruoli, storia, percorso
- `assessore.html` — deleghe e progetti al Comune di Mondovì
- `consulenza.html` — consulenza sul rischio + box feedback
- `eventi.html` — NOCOMMENT EVENTS

## Come si modifica
Le pagine HTML sono generate da `_sorgenti/make.py` (testi e struttura) e `_sorgenti/progetti.py` (progetti della pagina Assessore).
Si modifica lì e poi si lancia `python3 _sorgenti/make.py`, che riscrive i quattro HTML nella radice.
Stili in `assets/css/site.css`, comportamento in `assets/js/site.js`.
La cartella `_sorgenti` non viene pubblicata da GitHub Pages.

## Ancora da fare
1. **Foto**: alcune in `assets/img/` sono ritagli da screenshot. Vanno sostituite con gli originali, con lo stesso nome (circa 1600 px di lato lungo, JPG qualità 80).
2. **Feedback**: segui `feedback-backend/ISTRUZIONI.md` (Foglio Google + Apps Script, gratuito).
   Poi incolla l'URL `/exec` in `FEEDBACK_URL` dentro `_sorgenti/make.py` e rigenera.
   Finché è vuoto, il form apre il programma di posta e la striscia dei feedback resta nascosta (`data/feedback.json` è vuoto).
3. **Dominio**: collega alessandroterreno.it da Settings → Pages → Custom domain.

## Pubblicazione
GitHub Pages, ramo `main`, cartella principale. Ogni modifica caricata va online in circa un minuto.

## Sistema visivo (in `assets/css/site.css`)
- Notte `#0d0d0c`, giorno `#f3f2ee`, un solo blu istituzionale `#1f4fd6` (schiarito `#7d9cff` per i testi su nero)
- Archivo variabile, largo e maiuscolo, solo per i titoli. Tutti i testi piccoli (paragrafi, menu, etichette, date, bottoni) in Helvetica: "Helvetica Neue", Helvetica, Arial. Su Mac e iPhone è Helvetica; su Windows e Android il sistema usa Arial, che ha le stesse proporzioni. Archivo è OFL, ospitato in locale.
- Foto di sfondo mosse (`assets/img/bg-*.jpg`) ricavate dalle foto del sito: con gli originali si rifanno meglio.

## Movimento (in `assets/js/site.js`)
- Transizioni tra pagine con View Transitions (Chrome, Edge, Safari recenti; altrove la pagina cambia normalmente)
- Titoli che salgono riga per riga, foto che si scoprono, testo della storia che si accende scorrendo
- Sfondo dell'apertura più lento della pagina, anteprima foto che segue il cursore sulla lista dei ruoli, nastro con i progetti
- Con "Riduci movimento" attivo nel sistema, tutto resta fermo e leggibile
