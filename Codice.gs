/**
 * Feedback del sito alessandroterreno.it
 * Va incollato nell'editor Apps Script di un Foglio Google (Estensioni > Apps Script).
 *
 * - doPost: riceve il form del sito, aggiunge una riga al foglio e manda un'email di avviso.
 * - doGet:  restituisce al sito, in JSON, solo i feedback con consenso E approvati.
 *           Nome accorciato (Mario R.), email mai esposta.
 */

var EMAIL_AVVISO = 'info@alessandroterreno.it'; // dove arriva l'avviso di ogni nuovo feedback
var FOGLIO = 'Feedback';
var COLONNE = ['Data', 'Nome', 'Email', 'Voto', 'Feedback', 'Consenso', 'Approvato'];

function foglio_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName(FOGLIO);
  if (!sh) {
    sh = ss.insertSheet(FOGLIO);
    sh.appendRow(COLONNE);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, COLONNE.length).setFontWeight('bold');
  }
  return sh;
}

function pulisci_(v, max) {
  return String(v || '').replace(/\s+/g, ' ').trim().slice(0, max);
}

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p._gotcha) return risposta_({ ok: true }); // bot: ignora in silenzio

  var nome = pulisci_(p.nome, 80);
  var testo = pulisci_(p.messaggio, 1500);
  if (!nome || !testo) return risposta_({ ok: false, errore: 'campi mancanti' });

  var email = pulisci_(p.email, 120);
  var voto = parseInt(p.voto, 10);
  voto = voto >= 1 && voto <= 5 ? voto : '';
  var consenso = p.pubblica === 'si';

  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var sh = foglio_();
    sh.appendRow([new Date(), nome, email, voto, testo, consenso, false]);
    sh.getRange(sh.getLastRow(), 7).insertCheckboxes(); // casella "Approvato"
  } finally {
    lock.releaseLock();
  }

  try {
    MailApp.sendEmail({
      to: EMAIL_AVVISO,
      replyTo: email || EMAIL_AVVISO,
      subject: 'Nuovo feedback dal sito — ' + nome,
      body: testo + '\n\n' + (voto ? 'Voto: ' + voto + '/5\n' : '') +
            'Pubblicabile: ' + (consenso ? 'sì (spunta "Approvato" nel foglio per mostrarlo)' : 'no') + '\n' +
            '— ' + nome + (email ? ' (' + email + ')' : '') + '\n\nFoglio: ' + SpreadsheetApp.getActiveSpreadsheet().getUrl()
    });
  } catch (err) { /* l'avviso è facoltativo: il feedback resta comunque salvato */ }

  return risposta_({ ok: true });
}

function doGet() {
  var cache = CacheService.getScriptCache();
  var hit = cache.get('lista');
  if (hit) return ContentService.createTextOutput(hit).setMimeType(ContentService.MimeType.JSON);

  var righe = foglio_().getDataRange().getValues().slice(1);
  var lista = righe
    .filter(function (r) { return r[5] === true && r[6] === true && r[1] && r[4]; })
    .reverse() // i più recenti per primi
    .slice(0, 24)
    .map(function (r) {
      var d = r[0] instanceof Date ? r[0] : new Date(r[0]);
      return {
        nome: abbrevia_(r[1]),
        voto: r[3] || null,
        testo: String(r[4]),
        data: isNaN(d) ? '' : Utilities.formatDate(d, 'Europe/Rome', 'yyyy-MM')
      };
    });
  var json = JSON.stringify(lista);
  cache.put('lista', json, 300); // 5 minuti
  return ContentService.createTextOutput(json).setMimeType(ContentService.MimeType.JSON);
}

function abbrevia_(nome) {
  var p = String(nome).trim().split(/\s+/);
  return p.length > 1 ? p[0] + ' ' + p[p.length - 1].charAt(0).toUpperCase() + '.' : p[0];
}

function risposta_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

/** Quando si spunta "Approvato" la lista sul sito si aggiorna subito. */
function onEdit(e) {
  if (e && e.range && e.range.getSheet().getName() === FOGLIO) CacheService.getScriptCache().remove('lista');
}
