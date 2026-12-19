"""Turn banks/*.txt into practice_u2/3/4.json, add the Unit 5 extras, remove duplicates,
and move reading-comprehension items (IX, X) out of Practice into exam_reserve.json.
Unit 5's own bank (practice_u5_base.json, from build_practice.py) keeps its IDs."""
import json, re, difflib, collections, bankdsl

PUBLIC = ['sec', 'kind', 'src', 'unit', 'units', 'stem', 'word', 'keyword', 'prompt', 'open', 'head', 'lines', 'tail',
          'opts', 'ans', 'expl', 'group', 'blank', 'level', 'focus', 'n', 'id']
READING = {'IX', 'X'}                       # tips only in Practice; passages live in Exam mode
POOL = {'II': 'mc', 'III': 'mc', 'IV': 'wr', 'XI': 'xi', 'V': 'or', 'VIII': 'mc'}

def norm(s):
    s = s.lower().replace('’', "'")
    s = re.sub(r'_{2,}', ' _ ', s)
    s = re.sub(r"[^a-z0-9_' ]", ' ', s)
    return ' '.join(s.split())

def right(q):
    if q['kind'] == 'write': return norm(q['ans'][0])
    if q['kind'] == 'order': return ''
    return norm(q['opts'][q['ans']])

def sig(q):
    if q['kind'] == 'order': return norm(' '.join(q['lines']))
    return norm(re.sub(r'\([^)]*(use|word given|correct form)[^)]*\)', '', q.get('stem', '')))

base = json.load(open('practice_u5_base.json'))
# real people's full names in the Unit 5 source → he / she (teacher's request)
NAMELESS = {
    'Q5-II-053': "She should install this ______ on her smartphone. It helps to make her photos more beautiful.",
    'Q5-II-064': "She ______ Chinese, but she quit because it was too difficult.",
    'Q5-II-071': "She ______ volleyball at high school, but she didn't like it.",
    'Q5-II-096': "She hoped ______ to join the club. She could make friends with many people there.",
    'Q5-II-101': "She isn't coming to class today. She ______ back to her hometown.",
    'Q5-II-112': "She has had this smartphone ______ 10 years.",
}
for q in base['questions']:
    if q['id'] in NAMELESS: q['stem'] = NAMELESS[q['id']]
kept = [q for q in base['questions'] if q['sec'] not in READING]
reserve_q = [q for q in base['questions'] if q['sec'] in READING]
reserve_g = [g for g in base['groups'] if g['sec'] in READING]
kept_groups = [g for g in base['groups'] if g['sec'] not in READING]
for q in kept: q['_origin'] = 'Unit 5 bank'

dups, near = [], []
def is_dup(q, pool):
    if q.get('group'): return None
    s, r, p = sig(q), right(q), POOL.get(q['sec'])
    best = (0, None)
    for k in pool:
        if k.get('group') or POOL.get(k['sec']) != p: continue
        ratio = difflib.SequenceMatcher(None, s, sig(k)).ratio()
        if ratio > best[0]: best = (ratio, k)
    ratio, k = best
    if k is None: return None
    if ratio >= 0.9 or (ratio >= 0.6 and r == right(k)): return k
    if ratio >= 0.65: near.append((round(ratio, 2), q['_where'], q.get('stem', '')[:80], k.get('id') or k['_where'], k.get('stem', '')[:80]))
    return None

def group_dup(g, groups):
    for h in groups:
        if difflib.SequenceMatcher(None, norm(g['text'])[:600], norm(h['text'])[:600]).ratio() > 0.8: return h
    return None

out = {}
all_new = []
for name in ('u2', 'u3', 'u4', 'u5_extra'):
    groups, qs = bankdsl.parse(f'banks/{name}.txt')
    probs = bankdsl.check(groups, qs)
    assert not probs, probs
    for g in groups:
        h = group_dup(g, kept_groups)
        if h: raise SystemExit(f'passage {g["key"]} looks like {h["key"]}')
        kept_groups.append(g)
    for q in qs:
        k = is_dup(q, kept)
        if k:
            if q['unit'] not in k['units']: k['units'] = k['units'] + [q['unit']]
            dups.append((q['_where'], q['ref'], q.get('stem', '')[:90], k.get('id') or k['_where'], k.get('stem', '')[:90]))
            continue
        q['_origin'] = name
        kept.append(q); all_new.append(q)
    out[name] = groups

# IDs: new units numbered from 1; Unit 5 extras continue after the existing Unit 5 numbers
nxt = collections.defaultdict(int)
for q in kept:
    if q.get('id'):
        nxt[(q['unit'], q['sec'])] = max(nxt[(q['unit'], q['sec'])], int(q['id'].rsplit('-', 1)[1]))
        q['n'] = q.get('n', 0)
maxn = collections.defaultdict(int)
for q in kept:
    if q.get('n'): maxn[(q['unit'], q['sec'])] = max(maxn[(q['unit'], q['sec'])], q['n'])
for q in all_new:
    key = (q['unit'], q['sec'])
    nxt[key] += 1; maxn[key] += 1
    q['id'] = f"Q{q['unit']}-{q['sec']}-{nxt[key]:03d}"; q['n'] = maxn[key]

SEC_ORDER = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']
def pub(q): return {k: q[k] for k in PUBLIC if k in q}
for unit in (2, 3, 4, 5):
    qs = sorted([q for q in kept if q['unit'] == unit], key=lambda q: (SEC_ORDER.index(q['sec']), q['n']))
    gs = [g for g in kept_groups if g['unit'] == unit] if unit != 5 else kept_groups[:0] + [g for g in kept_groups if g.get('unit', 5) == 5]
    gs = [{k: g[k] for k in ('key', 'sec', 'title', 'text', 'source', 'src', 'unit')} | ({'ref': g['ref']} if 'ref' in g else {}) for g in gs]
    for g in gs: g.pop('ref', None)
    json.dump(dict(groups=gs, questions=[pub(q) for q in qs]), open(f'practice_u{unit}.json', 'w'), ensure_ascii=False)
    print(f'Unit {unit}:', len(qs), 'questions,', len(gs), 'passages', dict(collections.Counter(q['sec'] for q in qs)))

full = dict(questions=[{k: v for k, v in q.items()} for q in kept], groups=kept_groups, duplicates=dups, near=near)
json.dump(full, open('practice_u2-5_full.json', 'w'), ensure_ascii=False)
json.dump(dict(note='Reading comprehension (IX, X) kept for Exam mode', groups=reserve_g, questions=reserve_q),
          open('exam_reserve.json', 'w'), ensure_ascii=False)
print('moved to exam reserve:', len(reserve_q), 'questions,', len(reserve_g), 'passages')
print('duplicates removed:', len(dups))
for d in dups: print('  DUP', d)
print('near matches kept (check):', len(near))
for d in near: print('  NEAR', d)
