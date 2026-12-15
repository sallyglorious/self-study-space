/**
 * Self-Study Space – class list check and progress saving
 *
 * Where this goes: the "Self-Study Space - Teacher" Google Sheet → Extensions → Apps Script.
 * Replace everything in Code.gs with this file, save, then
 * Deploy → New deployment → Web app → Execute as: Me → Who has access: Anyone.
 *
 * What it does:
 *  - "check": is this email on the Students tab with Active not set to "No"?
 *    If yes, returns the student's name, class and saved progress, and logs a "Sign in" row.
 *  - "sync": saves the student's flashcard progress (Saved tab) and adds a row to the Progress tab.
 * The Students tab is never sent to the website. Only yes/no and that one student's own data are.
 */

var STUDENTS = 'Students';
var PROGRESS = 'Progress';
var SAVED = 'Saved';
var PROGRESS_HEADERS = ['Time', 'Email', 'Name', 'Class', 'Mode', 'Units', 'Activity', 'Result', 'Details'];
var SAVED_HEADERS = ['Email', 'Progress', 'Updated'];

function doGet() {
  return json_({ ok: true, service: 'Self-Study Space', time: new Date().toISOString() });
}

function doPost(e) {
  var req;
  try {
    req = JSON.parse(e.postData.contents);
  } catch (err) {
    return json_({ ok: false, error: 'bad request' });
  }
  var email = String(req.email || '').trim().toLowerCase();
  var student = findStudent_(email);
  if (!student) return json_({ ok: false });

  if (req.action === 'check') {
    log_(student, req.name, { activity: 'Sign in' });
    return json_({ ok: true, name: student.name, cls: student.cls, progress: loadSaved_(email) });
  }
  if (req.action === 'sync') {
    if (req.progress) saveSaved_(email, req.progress);
    if (req.log) log_(student, req.name, req.log);
    return json_({ ok: true });
  }
  return json_({ ok: false, error: 'unknown action' });
}

/** Looks the email up on the Students tab. The list is cached for 2 minutes. */
function findStudent_(email) {
  if (!email) return null;
  var cache = CacheService.getScriptCache();
  var list = cache.get('students');
  if (!list) {
    var sh = SpreadsheetApp.getActive().getSheetByName(STUDENTS);
    if (!sh) return null;
    var rows = sh.getDataRange().getValues();
    var head = rows.shift().map(function (x) { return String(x).trim().toLowerCase(); });
    var iName = head.indexOf('name'), iEmail = head.indexOf('email');
    var iClass = head.indexOf('class'), iActive = head.indexOf('active');
    var found = {};
    rows.forEach(function (r) {
      var em = String(r[iEmail] || '').trim().toLowerCase();
      if (!em) return;
      var active = iActive < 0 || String(r[iActive]).trim().toLowerCase() !== 'no';
      if (active) found[em] = { name: String(r[iName] || '').trim(), cls: iClass < 0 ? '' : String(r[iClass] || '').trim() };
    });
    list = JSON.stringify(found);
    cache.put('students', list, 120);
  }
  var s = JSON.parse(list)[email];
  return s ? { email: email, name: s.name, cls: s.cls } : null;
}

/** Adds one row to the Progress tab. */
function log_(student, typedName, l) {
  l = l || {};
  var sh = sheet_(PROGRESS, PROGRESS_HEADERS);
  var typed = String(typedName || '').trim();
  var note = typed && typed.toLowerCase() !== student.name.toLowerCase() ? 'Typed name: ' + typed : '';
  var details = [l.details, note].filter(function (x) { return x; }).join(' · ');
  sh.appendRow([new Date(), student.email, safe_(student.name), safe_(student.cls), safe_(l.mode),
                safe_(l.units), safe_(l.activity), safe_(l.result), safe_(details)]);
}

/** Saved progress: one row per student on the Saved tab (known / still learning card IDs). */
function loadSaved_(email) {
  var sh = sheet_(SAVED, SAVED_HEADERS);
  var row = findRow_(sh, email);
  if (!row) return null;
  try { return JSON.parse(sh.getRange(row, 2).getValue()); } catch (err) { return null; }
}

function saveSaved_(email, p) {
  var clean = { known: ids_(p.known), learning: ids_(p.learning) };
  var sh = sheet_(SAVED, SAVED_HEADERS);
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var row = findRow_(sh, email) || sh.getLastRow() + 1;
    sh.getRange(row, 1, 1, 3).setValues([[email, JSON.stringify(clean), new Date()]]);
  } finally {
    lock.releaseLock();
  }
}

function findRow_(sh, email) {
  var last = sh.getLastRow();
  if (last < 2) return 0;
  var cell = sh.getRange(2, 1, last - 1, 1).createTextFinder(email).matchEntireCell(true).findNext();
  return cell ? cell.getRow() : 0;
}

/** Card IDs look like V2-04 or P5-12. Anything else is dropped. */
function ids_(a) {
  return (Array.isArray(a) ? a : []).map(String).filter(function (x) { return /^[A-Z]\d+-\d+$/.test(x); }).slice(0, 5000);
}

/** Gets a tab, creating it with a header row if it doesn't exist yet. */
function sheet_(name, headers) {
  var ss = SpreadsheetApp.getActive();
  var sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(headers);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, headers.length).setFontWeight('bold');
  }
  return sh;
}

/** Text from the website is stored as plain text, never as a formula. */
function safe_(x) {
  var t = String(x == null ? '' : x).slice(0, 300);
  return /^[=+\-@]/.test(t) ? "'" + t : t;
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
