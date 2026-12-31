/**
 * Self-Study Space – class list check and progress saving
 *
 * Where this goes: the "Self-Study Space - Teacher" Google Sheet → Extensions → Apps Script.
 * Replace everything in Code.gs with this file, save, then
 * Deploy → New deployment → Web app → Execute as: Me → Who has access: Anyone.
 * To update it later: Deploy → Manage deployments → pencil → Version: New version → Deploy
 * (this keeps the same web-app address, so the website keeps working).
 *
 * What it does:
 *  - "check": is this email on the Students tab with Active not set to "No"?
 *    If yes, returns the student's name, class and saved progress, and logs a "Sign in" row.
 *  - "sync": saves the student's flashcard progress (Saved tab) and adds a row to the Progress tab.
 *  - "exams", "exam", "submit": Exam mode. The papers and answer keys are in a second script file,
 *    Exams.gs, which only the teacher has (it is not on GitHub). "exam" sends a paper without its key and
 *    starts the clock; "submit" marks it here and adds a row to the Exam results tab.
 * The Students tab is never sent to the website. Only yes/no and that one student's own data are.
 */

var STUDENTS = 'Students';
var PROGRESS = 'Progress';
var SAVED = 'Saved';
var PROGRESS_HEADERS = ['Time', 'Email', 'Name', 'Class', 'Mode', 'Units', 'Activity', 'Result', 'Details'];
var SAVED_HEADERS = ['Email', 'Progress', 'Updated'];
var RESULTS = 'Exam results';
var RESULTS_HEADERS = ['Time', 'Email', 'Name', 'Class', 'Paper', 'Mark (out of 10)', 'Correct', 'Questions', 'Minutes used',
                       'By part', 'Wrong or blank', 'Written answers (✗ = marked wrong, please check)'];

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
  if (req.action === 'exams') return json_({ ok: true, papers: examList_() });
  if (req.action === 'exam') return json_(openExam_(student, req));
  if (req.action === 'submit') return json_(submitExam_(student, req));
  return json_({ ok: false, error: 'unknown action' });
}

/* ---------- Exam mode ---------- */

/** The paper students see: no key, and no listening part until its recording is added in Exams.gs. */
function paper_(code) {
  if (typeof EXAMS === 'undefined' || !Object.prototype.hasOwnProperty.call(EXAMS, code)) return null;
  var p = JSON.parse(JSON.stringify(EXAMS[code]));
  var audio = (typeof EXAM_AUDIO !== 'undefined' && EXAM_AUDIO[code]) || '';
  p.parts = p.parts.filter(function (x) { return !x.listening || audio; });
  p.parts.forEach(function (x) { if (x.listening) x.audio = audio; });
  p.count = p.parts.reduce(function (n, x) { return n + x.qs.length; }, 0);
  return p;
}

function examList_() {
  if (typeof EXAMS === 'undefined') return [];
  return Object.keys(EXAMS).map(function (code) {
    var p = paper_(code);
    return { code: p.code, title: p.title, name: p.name, minutes: p.minutes, count: p.count };
  });
}

/** Opens a paper. The start time is kept here, so refreshing the page or changing device doesn't give extra time. */
function openExam_(student, req) {
  var code = String(req.code || ''), p = paper_(code);
  if (!p) return { ok: false, error: 'no paper' };
  var cache = CacheService.getScriptCache(), key = 'start_' + code + '_' + student.email;
  var now = Date.now(), st = JSON.parse(cache.get(key) || 'null');
  if (!st || now - st.at >= p.minutes * 60000) {
    st = { at: now, id: Utilities.getUuid() };
    cache.put(key, JSON.stringify(st), 21600);
    log_(student, req.name, { mode: 'Exam', units: 'Unit ' + p.units.join(', '), activity: 'Started paper ' + code });
  }
  return { ok: true, paper: p, attempt: st.id, left: Math.round((st.at + p.minutes * 60000 - now) / 1000) };
}

/** Marks a paper, records it and returns the mark with the correct answers. Sending the same attempt twice records it once. */
function submitExam_(student, req) {
  var code = String(req.code || ''), p = paper_(code);
  if (!p) return { ok: false, error: 'no paper' };
  var cache = CacheService.getScriptCache(), startKey = 'start_' + code + '_' + student.email;
  var id = String(req.attempt || '').replace(/[^\w-]/g, '').slice(0, 60), doneKey = 'done_' + id + '_' + student.email;
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var before = id && cache.get(doneKey);
    if (before) return JSON.parse(before);
    var st = JSON.parse(cache.get(startKey) || 'null');
    var used = st && st.id === id ? Math.min(p.minutes, Math.max(1, Math.round((Date.now() - st.at) / 60000))) : null;
    var m = markExam_(p, EXAM_KEYS[code], req.answers || {});
    var out = { ok: true, mark: m.mark, right: m.right, total: m.total, used: used, parts: m.parts, items: m.items };
    var byPart = m.parts.map(function (x) { return x.title + ' ' + x.right + '/' + x.total; }).join(' · ');
    sheet_(RESULTS, RESULTS_HEADERS).appendRow([new Date(), student.email, safe_(student.name), safe_(student.cls), "'" + code, m.mark, m.right, m.total,
      used === null ? '' : used, safe_(byPart, 2000), safe_(m.wrong.join(', '), 2000), safe_(m.written.join('\n'), 9000)]);
    log_(student, req.name, { mode: 'Exam', units: 'Unit ' + p.units.join(', '), activity: 'Finished paper ' + code, result: m.right + '/' + m.total + ' (' + m.mark + '/10)', details: used === null ? '' : used + ' min' });
    if (id) cache.put(doneKey, JSON.stringify(out), 21600);
    if (st && st.id === id) cache.remove(startKey);
    return out;
  } finally {
    lock.releaseLock();
  }
}

function markExam_(p, key, answers) {
  var letters = key.mcq.letters.replace(/\s/g, ''), r = { right: 0, total: 0, parts: [], items: {}, wrong: [], written: [] };
  p.parts.forEach(function (part) {
    var pr = { title: part.title, right: 0, total: part.qs.length };
    part.qs.forEach(function (q) {
      var given = String(answers[q.n] == null ? '' : answers[q.n]).slice(0, 400), ok, ans;
      if (q.kind) {
        var list = key[q.n].reduce(function (a, x) { return a.concat(variants_(x)); }, []);
        ok = !!given.trim() && list.some(function (x) { return same_(q, given, x); });
        ans = list[0];
        r.written.push(q.n + ' ' + (ok ? '✓ ' : '✗ ') + (given.trim() || '(blank)'));
      } else {
        ans = letters.charAt(q.n - key.mcq.from);
        ok = given === ans;
      }
      r.items[q.n] = { ok: ok, ans: ans };
      if (ok) pr.right++; else r.wrong.push(q.n);
    });
    r.right += pr.right; r.total += pr.total; r.parts.push(pr);
  });
  r.mark = Math.round(r.right / r.total * 1000) / 100;
  return r;
}

/** "{a|b} c" → ["a c", "b c"] */
function variants_(t) {
  var m = t.match(/\{([^{}]*)\}/);
  if (!m) return [t.replace(/\s+/g, ' ').trim()];
  return m[1].split('|').reduce(function (a, x) { return a.concat(variants_(t.replace(m[0], x))); }, []);
}

function same_(q, given, want) {
  if (q.kind === 'word') return flat_(given).replace(/ /g, '') === flat_(want).replace(/ /g, '');
  var g = flat_(given), start = flat_(q.prompt) + ' ';
  if (g.indexOf(start) === 0) g = g.slice(start.length);   // the student typed the given words again
  return g === flat_(want);
}

/** Ignores capitals, punctuation and short forms. */
function flat_(t) {
  return String(t).toLowerCase().normalize('NFC').replace(/[’‘`´]/g, "'")
    .replace(/\bcan't\b/g, 'cannot').replace(/\bcan not\b/g, 'cannot').replace(/\bwon't\b/g, 'will not').replace(/n't\b/g, ' not')
    .replace(/'/g, '').replace(/[^0-9a-zà-ỹ]+/g, ' ').trim();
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
function safe_(x, max) {
  var t = String(x == null ? '' : x).slice(0, max || 300);
  return /^[=+\-@]/.test(t) ? "'" + t : t;
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
