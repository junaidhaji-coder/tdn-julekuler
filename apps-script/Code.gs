/**
 * TDN Julekuler 2026/27 – offentlig lagring av deltakere og aksjevalg.
 * Lim inn i Google Sheet → Utvidelser → Apps Script. Kjør setup() én gang,
 * og distribuer som nettapp (Kjør som: meg, Tilgang: Alle).
 */
const SHEET = 'Deltakere';
const HEAD = ['id', 'name', 'a', 'b', 'c', 'd', 'o', 'updated'];
const T_START = Date.UTC(2026, 11, 10, 15, 25); // 10.12 16:25 CET – førsterunde låses
const T_SWAP = Date.UTC(2026, 11, 23, 15, 0);   // 23.12 16:00 CET – byttefrist
const SEED = [
  ['Øyvind', '', ''], ['Sjur', '', ''], ['John', '', ''], ['Philip', '', ''], ['Junaid', 'TOM', 'DELIA']
];

function sheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let s = ss.getSheetByName(SHEET);
  if (!s) { s = ss.insertSheet(SHEET); s.appendRow(HEAD); s.setFrozenRows(1); }
  return s;
}

function setup() {
  const s = sheet_();
  if (s.getLastRow() < 2) {
    SEED.forEach((r, i) => s.appendRow([Utilities.getUuid().slice(0, 8), r[0], r[1], r[2], '', '', i + 1, new Date()]));
  }
}

function list_() {
  const v = sheet_().getDataRange().getValues(); v.shift();
  return v.filter(r => r[0]).map(r => ({
    id: String(r[0]), name: String(r[1]), a: String(r[2]), b: String(r[3]),
    c: String(r[4]), d: String(r[5]), o: Number(r[6]) || 0
  })).sort((x, y) => x.o - y.o);
}

function out_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

const norm_ = t => String(t || '').toUpperCase().trim().replace(/\.OL$/, '').replace(/[^A-Z0-9\-]/g, '').slice(0, 12);

function doGet() { return out_({ ok: true, participants: list_(), now: Date.now() }); }

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(15000);
  try {
    const b = JSON.parse(e.postData.contents || '{}');
    const s = sheet_(), now = Date.now();
    const v = s.getDataRange().getValues();
    const row = id => v.findIndex((r, i) => i > 0 && String(r[0]) === String(id));
    let msg = '', newId = null;
    if (b.action === 'add') {
      if (list_().length >= 200) msg = 'For mange deltakere';
      else {
        newId = Utilities.getUuid().slice(0, 8);
        s.appendRow([newId, String(b.name || 'Ny deltaker').replace(/^[=+\-@]+/, '').slice(0, 40), '', '', '', '', now, new Date()]);
      }
    } else if (b.action === 'update') {
      const i = row(b.id), col = HEAD.indexOf(b.field);
      if (i < 1 || !['name', 'a', 'b', 'c', 'd'].includes(b.field)) msg = 'Ugyldig endring';
      else if ((b.field === 'a' || b.field === 'b') && now >= T_START) msg = 'Førsterundevalg er låst';
      else if ((b.field === 'c' || b.field === 'd') && now >= T_SWAP) msg = 'Byttefristen er passert';
      else {
        let val = b.field === 'name' ? String(b.value || '').trim().replace(/^[=+\-@]+/, '').slice(0, 40) : norm_(b.value);
        if (b.field === 'c' && val === String(v[i][2])) val = '';
        if (b.field === 'd' && val === String(v[i][3])) val = '';
        s.getRange(i + 1, col + 1).setValue(val);
        s.getRange(i + 1, 8).setValue(new Date());
      }
    } else if (b.action === 'delete') {
      const i = row(b.id);
      if (i < 1) msg = 'Fant ikke deltaker';
      else if (now >= T_START) msg = 'Kan ikke slette etter start';
      else s.deleteRow(i + 1);
    } else msg = 'Ukjent handling';
    return out_({ ok: !msg, error: msg || undefined, id: newId, participants: list_(), now });
  } finally {
    lock.releaseLock();
  }
}
