# Feedback del sito: come attivarli

Questo sistema è gratuito e non ha un server da mantenere. Ci vogliono circa 10 minuti, da fare una volta sola con **l'account Google di Ale**.

## Come funziona

1. Una persona compila il form in Consulenza. Il feedback finisce in un Foglio Google e ad Ale arriva un'email di avviso.
2. Ale apre il foglio e spunta **Approvato** sui feedback che vuole mostrare.
3. Il feedback appare nella striscia "Cosa mi hanno scritto" del sito.

Sul sito compare solo un feedback che ha **sia** il consenso della persona **sia** la spunta di Ale. Il nome compare accorciato (es. "Mario R."). L'email non compare mai.

## Attivazione

1. Vai su sheets.google.com con l'account di Ale e crea un foglio vuoto. Chiamalo "Feedback sito".
2. Nel menu scegli **Estensioni → Apps Script**.
3. Cancella tutto quello che c'è nell'editor e incolla il contenuto di `Codice.gs`. Salva (icona del dischetto).
4. In alto a destra premi **Esegui il deployment → Nuovo deployment**.
   - Clicca sull'ingranaggio e scegli **App web**.
   - Esegui come: **Me**.
   - Chi ha accesso: **Chiunque**.
   - Premi **Esegui il deployment**.
5. Google chiede i permessi: **Autorizza accesso**, scegli l'account di Ale.
   - Se compare "Google non ha verificato l'app", premi **Avanzate → Vai a … (non sicuro)**. Lo script è vostro: l'avviso compare per ogni script personale.
6. Copia l'**URL dell'app web**, quello che finisce con `/exec`, e mandalo a Claude. Lo collega al sito.

Dopo il primo feedback, nel foglio compare la scheda "Feedback" con le colonne:
Data, Nome, Email, Voto, Feedback, Consenso, Approvato.

## Uso quotidiano

- **Per mostrare un feedback** spunta la casella "Approvato". Si può fare solo se in "Consenso" c'è VERO.
- **Per toglierlo** togli la spunta.
- Il sito si aggiorna entro qualche minuto.

## Limiti gratuiti

Google permette 100 email di avviso al giorno e migliaia di invii del form: per un sito personale sono più che sufficienti.

## Se cambi il codice

Se modifichi lo script, va fatto un nuovo deployment: **Esegui il deployment → Gestisci deployment → modifica (matita) → Versione: Nuova versione**. In questo modo l'URL resta lo stesso.
