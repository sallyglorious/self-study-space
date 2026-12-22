"""Tiny text format for writing practice questions quickly.

@unit 2                      unit for the following items
@src U2 practice             source label shown in the review sheet
@ca on|off                   on = answers below were supplied by Claude (no answer in the teacher's file)
@group KEY sec=VI title="…" [source="…"]  passage text follows (blanks written "(n) ______"), ends with @end
#SEC focus k=v …             new question. SEC = II III IV V VI VII VIII XI (site numbering)
   keys: ref=… star  fix="what was changed"  rec (recycled from another exercise type)
         word=cue (IV)  key=KEYWORD (XI)  open (XI: student may self-mark)  blank=n group=KEY (cloze)  unit=n
stem lines …
- wrong option / + right option (MCQ, V)  ·  + accepted answer (IV, XI)  ·  > lead (XI)
head: / a. … / tail: (V)
= explanation
"""
import re, shlex

FOCUS_DEFAULT = {'III': 'wf', 'IV': 'wf', 'VIII': 'closest'}

def parse(path):
    unit, src, ca = None, '', False
    groups, qs, cur, grp = [], [], None, None
    def close():
        nonlocal cur
        if cur: qs.append(finish(cur))
        cur = None
    for lineno, raw in enumerate(open(path, encoding='utf-8'), 1):
        line = raw.rstrip('\n')
        if grp is not None:
            if line.strip() == '@end': grp['text'] = grp['text'].strip(); groups.append(grp); grp = None
            else: grp['text'] += line + '\n'
            continue
        s = line.strip()
        if not s or s.startswith('//'):
            continue
        if s.startswith('@unit'): close(); unit = int(s.split()[1]); continue
        if s.startswith('@src'): close(); src = s[4:].strip(); continue
        if s.startswith('@ca'): close(); ca = s.split()[1] == 'on'; continue
        if s.startswith('@group'):
            close(); parts = shlex.split(s[6:])
            kv = dict(p.split('=', 1) for p in parts[1:])
            grp = dict(key=parts[0], sec=kv['sec'], title=kv.get('title', ''), text='', source=kv.get('source', ''), src=src, unit=unit, ref=kv.get('ref', ''))
            continue
        if s.startswith('#'):
            close(); parts = shlex.split(s[1:])
            sec = parts[0]; focus = None; kv = {}
            for p in parts[1:]:
                if '=' in p: k, v = p.split('=', 1); kv[k] = v
                elif p in ('star', 'rec', 'open', 'ca', 'teacher'): kv[p] = True
                else: focus = p
            cur = dict(sec=sec, focus=focus or FOCUS_DEFAULT.get(sec), kv=kv, unit=int(kv.get('unit', unit)), src=src,
                       ca=(ca or kv.get('ca', False)) and not kv.get('teacher'), stem=[], opts=[], ans=[], lead=None,
                       head='', lines=[], tail=[], expl='', line=lineno, path=path)
            continue
        if cur is None:
            raise SystemExit(f'{path}:{lineno}: text outside a question: {s[:60]}')
        if s.startswith('= '): cur['expl'] = (cur['expl'] + ' ' + s[2:]).strip(); continue
        if s.startswith('> ') or s == '>': cur['lead'] = s[2:].strip(); continue
        if s.startswith('head:'): cur['head'] = s[5:].strip(); continue
        if s.startswith('tail:'): cur['tail'].append(s[5:].strip()); continue
        m = re.match(r'^([a-h])\.\s+(.*)$', s)
        if cur['sec'] == 'V' and m and not cur['opts']: cur['lines'].append(m.group(2)); continue
        if s.startswith('- ') or s.startswith('+ '):
            cur['opts'].append(s[2:].strip())
            if s[0] == '+': cur['ans'].append(len(cur['opts']) - 1)
            continue
        cur['stem'].append(s)
    close()
    if grp is not None: raise SystemExit(f'{path}: group {grp["key"]} not closed with @end')
    return groups, qs

def finish(c):
    kv, sec = c['kv'], c['sec']
    stem = ' '.join(c['stem']).strip()
    q = dict(sec=sec, src=c['src'], unit=c['unit'], units=[c['unit']], focus=c['focus'], expl=c['expl'],
             ref=kv.get('ref', ''), star=bool(kv.get('star')), fix=kv.get('fix', ''), rec=bool(kv.get('rec')), ca=c['ca'],
             level='Advanced' if kv.get('star') else 'Standard', _where=f"{c['path'].split('/')[-1]}:{c['line']}")
    if sec in ('IV', 'XI'):
        q['kind'] = 'write'; q['stem'] = stem; q['ans'] = [c['opts'][i] for i in c['ans']]
        if sec == 'IV': q['word'] = kv.get('word', '')
        else: q['keyword'] = kv.get('key', ''); q['prompt'] = c['lead'] or ''; q['open'] = bool(kv.get('open'))
        q['group'] = None
    elif sec == 'V':
        q['kind'] = 'order'; q['head'] = c['head']; q['lines'] = c['lines']; q['tail'] = c['tail']
        q['opts'] = c['opts']; q['ans'] = c['ans'][0] if c['ans'] else None; q['group'] = None
    else:
        q['kind'] = 'mcq'; q['stem'] = stem; q['opts'] = c['opts']; q['ans'] = c['ans'][0] if c['ans'] else None
        q['group'] = kv.get('group');
        if q['group']: q['blank'] = int(kv['blank'])
    q['_nans'] = len(c['ans'])
    return q

VALID_FOCUS = {
    'II': {'vocab', 'grammar'}, 'III': {'wf'}, 'IV': {'wf'}, 'V': {'letter', 'conv', 'para'},
    'VI': {'grammar', 'vocab', 'wordform', 'nounphrase', 'prep', 'colloc', 'phrasal', 'lookverb', 'sva'},
    'VII': {'grammar', 'cohesion'}, 'VIII': {'closest'}, 'XI': {'grammar', 'idiom'},
}

def check(groups, qs):
    probs = []
    gk = {g['key']: g for g in groups}
    for q in qs:
        w = q['_where']
        if q['sec'] not in VALID_FOCUS: probs.append((w, 'section', q['sec'])); continue
        if q['focus'] not in VALID_FOCUS[q['sec']]: probs.append((w, 'focus', q['focus']))
        if not q['expl']: probs.append((w, 'no explanation'))
        if q['kind'] == 'mcq':
            if len(q['opts']) != 4: probs.append((w, f"{len(q['opts'])} options"))
            if q['_nans'] != 1: probs.append((w, f"{q['_nans']} answers marked"))
            if len(set(o.lower() for o in q['opts'])) != len(q['opts']): probs.append((w, 'duplicate options'))
            if q['group']:
                g = gk.get(q['group'])
                if not g: probs.append((w, 'unknown group', q['group']))
                elif f"({q['blank']}) ______" not in g['text']: probs.append((w, 'blank not in passage', q['blank']))
            elif '______' not in q['stem'] and q['sec'] != 'VIII': probs.append((w, 'no blank in stem'))
        if q['kind'] == 'order':
            if len(q['opts']) != 4 or q['ans'] is None: probs.append((w, 'order options/answer'))
            letters = 'abcdefgh'[:len(q['lines'])]
            for o in q['opts']:
                seq = re.findall(r'[a-h]', o)
                if sorted(seq) != list(letters): probs.append((w, 'order option letters', o))
        if q['kind'] == 'write':
            if not q['ans']: probs.append((w, 'no accepted answer'))
            if q['sec'] == 'IV' and ('______' not in q['stem'] or not q['word']): probs.append((w, 'IV needs blank and word'))
            if q['sec'] == 'XI' and q['prompt'] and not all(a.lower().startswith(q['prompt'].lower()) for a in q['ans']):
                probs.append((w, 'answer does not start with the lead', q['prompt']))
    for g in groups:
        blanks = sorted(int(n) for n in re.findall(r'\((\d+)\) ______', g['text']))
        have = sorted(q['blank'] for q in qs if q.get('group') == g['key'])
        if blanks != have: probs.append((g['key'], 'blanks vs items', blanks, have))
    return probs
