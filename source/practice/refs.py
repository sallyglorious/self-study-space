# Reference pages opened from the tips: How to form a word (teacher's file) and phrasal verbs & idioms
# (teacher's Unit 3–5 files + additions).
# Markup inside strings: _x_ = underline (the affix), *x* = italic, **x** = bold.
import re, html

def md(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', s)
    s = re.sub(r'_([^_]+?)_', r'<u>\1</u>', s)
    return s

# ---------------------------------------------------------------- 1. How to form a word (teacher's file)
# FIXES = changes made to her file (shown in the review sheet).
FORMWORD_FIXES = [
    ("Bảng – dòng im-", "im- + words starting with r", "im- + words starting with b, m, p (impractical, immature, impossible)"),
    ("Bảng – dòng en-", "danger (v) → endanger (v)", "danger (n) → endanger (v)"),
    ("Bảng – dòng mis-", "misunderstand (V)", "understand (v) → misunderstand (v)"),
    ("Bảng – dòng re-", "Ví dụ: “re” (chưa có)", "use (v) → reuse (v) · build (v) → rebuild (v)  [Claude thêm]"),
    ("Bảng – nghĩa en-, mal-/mis-", "(trống)", "en-: to make, cause to be · mal-/mis-: bad(ly), wrong(ly)  [Claude thêm]"),
    ("NOUN – another/other", "E.g.: (trống)", "3 ví dụ  [Claude thêm]"),
    ("ADJECTIVE – Opinion", "useful,,…", "useful…"),
    ("ADJECTIVE – Age", "new-established", "newly established"),
    ("ADJECTIVE – Color", "velvet (là chất liệu)", "violet"),
    ("Dấu /", "khi có khi không có dấu cách", "a/b khi mỗi bên là một từ; a / b khi một bên có từ hai chữ trở lên"),
]

def _afx(rows):
    out = ''
    for affix, meaning, ex in rows:
        out += (f'<div class="afx"><div class="afx-a">' + ''.join(f'<div>{md(x)}</div>' for x in affix.split(' · ')) + '</div>'
                + (f'<div class="afx-m">{md(meaning)}</div>' if meaning else '')
                + '<ul class="afx-e">' + ''.join(f'<li>{md(e)}</li>' for e in ex) + '</ul></div>')
    return out

FW_VERB = [
    ("-ize/-ise · -ify · -en · -ate", "to make, cause to become, or put into practice",
     ["modern (a) → modern_ise_ (v)", "general (a) → general_ise_ (v)", "specific (a) → spec_ify_ (v)", "diverse (a) → divers_ify_ (v)",
      "broad (a) → broad_en_ (v)", "strength (n) → strength_en_ (v)", "active (a) → activ_ate_ (v)", "motive (a) → motiv_ate_ (v)"]),
    ("en-", "to make, cause to be", ["danger (n) → _en_danger (v)", "able (a) → _en_able (v)"]),
    ("re-", "again", ["use (v) → _re_use (v)", "build (v) → _re_build (v)"]),
    ("de- · dis-", "downgrade", ["motivate (v) ≠ _de_motivate (v)", "encourage (v) ≠ _dis_courage (v)"]),
    ("mal- · mis-", "bad(ly), wrong(ly)", ["function (n, v) → _mal_function (v)", "understand (v) → _mis_understand (v)"]),
]
FW_NOUN = [
    ("-tion/-ation/-ition · -ment · -al · -ure", "the action, process, or result of doing something",
     ["inform (v) → inform_ation_ (n)", "develop (v) → develop_ment_ (n)", "propose (v) → propos_al_ (n)", "press (v) → press_ure_ (n)"]),
    ("-sion · -ance/-ence *(from -ant/-ent)* · -ness · -cy", "the state, action, condition or quality of an action",
     ["permit (v) → permis_sion_ (n)", "perform (v) → perform_ance_ (n)", "aware (a) → aware_ness_ (n)", "efficient (a) → efficien_cy_ (n)"]),
    ("-ity/-ty", "the state, degree, or quality of being (common with adjectives ending in *-able, -ible, -al, -ive*)",
     ["possible (a) → possibil_ity_ (n)", "equal (a) → equal_ity_ (n)"]),
    ("-th", "the measurement, dimension, or state",
     ["warm (a) → warm_th_ (n)", "long (a) → leng_th_ (n)", "deep (a) → dep_th_ (n)", "strong (a) → streng_th_ (n)"]),
    ("-er/-or · -ant/-ent · -ist", "the person or tool that performs the action",
     ["invent (v) → invent_or_ (n)", "reside (v) → resid_ent_ (n)", "science (n) → scient_ist_ (n)"]),
    ("-ee", "the person who receives or experiences the action", ["employ (v) → employ_ee_ (n)", "attend (v) → attend_ee_ (n)"]),
    ("-ship/-hood", "a status, role, relationship, or time period in life",
     ["entrepreneur (n) → entrepreneur_ship_ (n)", "neighbor (n) → neighbor_hood_ (n)"]),
]
FW_ADJ = [
    ("-ful · -less", "having the quality of, or causing; without, lacking, or free from", ["care (n) → care_ful_ (a)", "care (n) → care_less_ (a)"]),
    ("-ous/-ious · -ic/-ical · -ive/-ative · -y", "full of, characterized by, having the nature of",
     ["ambition (n) → ambiti_ous_ (a)", "economy (n) → econom_ic_/econom_ical_ (a)", "collaborate (v) → collaborat_ive_ (a)", "wealth (n) → wealth_y_ (a)"]),
    ("-al/-ial", "relating to or connected with", ["nature (n) → natur_al_ (a)", "industry (n) → industr_ial_ (a)"]),
    ("-able/-ible", "capable of being, or worthy of being done", ["rely (v) → reli_able_ (a)", "access (v) → access_ible_ (a)"]),
    ("-ish", "resembling, somewhat like, or belonging to", ["child (n) → child_ish_ (a)", "yellow (a, n) → yellow_ish_ (a)"]),
    ("il- + words starting with l · ir- + words starting with r · im- + words starting with b, m, p · in- · un-", "not",
     ["legal (a) → _il_legal (a)", "replaceable (a) → _ir_replaceable (a)", "practical (a) → _im_practical (a)", "mature (a) → _im_mature (a)",
      "accessible (a) → _in_accessible (a)", "important (a) → _un_important (a)"]),
    ("anti- · counter-", "against", ["_anti_virus (a)", "_counter_productive (a)"]),
]
FW_ADV = [
    ("-ly/-ally", "in a particular manner, degree, or way (*-ally* is often used after *-ic* adjectives)", ["dramatic (a) → dramatic_ally_ (adv)"]),
    ("-ward/-wards", "moving or facing in a particular direction", ["back (n) → back_wards_ (adv)"]),
    ("-wise", "in the manner of, or speaking of with respect to", ["like (a) → like_wise_ (adv)", "career (n) → career-_wise_ (adv)"]),
]

def formword_html():
    eg = lambda s: f'<p class="rf-eg">{md(s)}</p>'
    return f'''<h3 class="rf-t">Word formation</h3>
<h4 class="rf-h2">Word order in the sentence (Thứ tự từ trong câu)</h4>
<div class="rf-box"><ul><li>SVO</li><li>(a/an/the) + adj + n</li><li>be + adv + adj</li><li>be + adv + V3/ed</li></ul></div>
<h4 class="rf-h">Verb</h4>
<ul><li>Go with adverbs</li><li>After the subject</li></ul>
<h4 class="rf-h">Noun</h4>
<ul><li>After articles: a/an/the{eg("E.g.: What a nice _day_!")}</li>
<li>After possessive adjectives: my/your/his/her/their/our/its/’s</li>
<li>After adjectives</li>
<li>After prepositions: in/on/at/with…</li>
<li>The subject is usually a N/Ving (phrase)</li>
<li>this/that/each/every… + singular noun<br>these / those / one of / a few / many / <b>some / a lot of</b>… + plural noun<br>a little / much / <b>some / a lot of</b>… + uncountable noun
<p class="rf-warn">!!! a number of <span>+ plural noun + plural verb</span><br>the number of <span>+ plural noun + singular verb</span></p>
{eg("E.g.: A number of students _are_ late for class.")}{eg("The number of crimes in New York _has increased_ this year.")}
<p class="rf-warn">!!! another / other / others / the other…</p>
<p>another + singular noun: một cái khác, một người khác, hoặc thêm một cái/người<br>
other + plural/uncountable noun: những cái khác, những người khác = others + ∅<br>
the other + plural/singular noun: cái còn lại, người còn lại trong nhóm (đã xác định) = the others + ∅</p>
{eg("E.g.: This phone is too expensive. Can I see _another_ one?")}{eg("Some students like rock music; _others_ prefer pop.")}{eg("I have two brothers. One is a singer, and _the other_ is a teacher.")}</li></ul>
<h4 class="rf-h">Adjective</h4>
<ul><li>Before nouns</li>
<li>After linking verbs like be/seem/feel/look/appear/become/get/remain/sound/taste…</li>
<li>make/keep/find + O + adj</li>
<li>-ing/-ed adj:<br>-ing: mang bản chất; gây ra / tác động cảm xúc lên cái khác<br>-ed: tác động, ảnh hưởng; có cảm xúc
{eg("E.g.: Volunteering is _tiring_ but worth experiencing.")}{eg("I’m _tired_ of my busy schedules.")}</li>
<li>Adjective order: <b>OSAShCOMP</b>
<ul class="rf-osa">
<li><b>O</b>pinion: <i>high-quality, generous, useful…</i> <span>→ What is your personal thought or feeling about it?</span></li>
<li><b>S</b>ize: <i>large-scale, tiny, bulky, compact…</i> <span>→ How big, tall, or heavy is it physically? (dimensions)</span></li>
<li><b>A</b>ge: <i>newly established, modern, state-of-the-art, ancient…</i></li>
<li><b>Sh</b>ape: <i>round, flat, moon-shaped…</i></li>
<li><b>C</b>olor: <i>green, silver, white, violet…</i></li>
<li><b>O</b>rigin: <i>local, international, Japanese…</i> <span>→ Where does it come from? (country, source, location)</span></li>
<li><b>M</b>aterial: <i>plastic, electronic, wooden, ceramic…</i></li>
<li><b>P</b>urpose: <i>volunteer, educational, solar, recyclable, shopping…</i> <span>→ What or who is it designed for?</span></li></ul>
<p class="rf-warn">!!! Pay attention to compound nouns:</p>
<p class="rf-cn"><span><u>single-use</u><small>purpose</small></span> <span><u>plastic bag</u><small>compound noun</small></span></p>
<p class="rf-cn"><span><u>family</u><small>purpose</small></span> <span><u>electric car</u><small>compound noun</small></span></p></li></ul>
<h4 class="rf-h">Adverb</h4>
<ul><li>Go with verbs, either before or after</li><li>Before adjectives</li>
<li>Can be at the front, in the middle or at the end of a sentence
{eg("E.g.: _Suddenly_ I felt afraid.")}{eg("You can _definitely never_ predict what will happen.")}{eg("She ate _quickly_.")}</li>
<li><b>Degree adverbs</b> always stand right before the verb or adjective they modify.</li>
<li>Adverb order: manner (how) – place (where) – frequency (how often) – time (when)
{eg("E.g.: She _completely_ (degree) ruined the song _on stage_ (place) _last week_ (time).")}</li></ul>
<h4 class="rf-warn rf-h3">!!! Be careful</h4>
<ul><li><b>Verb:</b> tense? singular or plural? active or passive? negative or positive meaning?</li>
<li><b>Noun:</b> person or thing? singular or plural? negative or positive meaning?</li>
<li><b>Adjective/Adverb:</b> negative or positive meaning?</li></ul>
<h4 class="rf-h2">Suffixes and prefixes</h4>
<h5 class="rf-wc">To form a verb (v)</h5>{_afx(FW_VERB)}
<h5 class="rf-wc">To form a noun (n)</h5>{_afx(FW_NOUN)}
<h5 class="rf-wc">To form an adjective (a)</h5>{_afx(FW_ADJ)}
<h5 class="rf-wc">To form an adverb (adv)</h5>{_afx(FW_ADV)}'''

# ---------------------------------------------------------------- 3. Phrasal verbs & idioms (Unit 3–5)
# (phrase, meaning, source) – source: "U3"/"U4"/"U5" = teacher's unit file, "P5" = her Unit 5 practice, "C" = added by Claude.
IDIOMS = [
 ("music", "Âm nhạc (Unit 3)", [
    ("identify with sb", "thấu hiểu, đồng cảm, cảm thấy gắn kết", "U3"),
    ("in search of", "= look for (đi tìm)", "U3"),
    ("vote for", "bình chọn", "U3"),
    ("play an important role/part in sth", "đóng vai trò quan trọng", "U3"),
    ("dress up", "ăn mặc đẹp, lên đồ", "U3"),
    ("come up with", "= think of (nghĩ ra)", "U3"),
    ("take up (sth)", "bắt đầu một sở thích (*take up the guitar*)", "C"),
    ("turn up / turn down", "vặn to / vặn nhỏ (âm lượng)", "C"),
    ("music to sb's ears", "tin vui, điều ai đó rất muốn nghe", "C"),
    ("steal the show", "nổi bật nhất, chiếm hết sự chú ý", "C"),
    ("play it by ear", "tùy cơ ứng biến", "C"),
    ("ring a bell", "nghe quen quen", "C"),
    ("blow your own trumpet", "tự khen mình", "C"),
    ("face the music", "chấp nhận hậu quả", "C"),
 ]),
 ("community", "Phát triển cộng đồng (Unit 4)", [
    ("be dedicated to + Ving/N", "tận tâm, cống hiến cho", "U4"),
    ("be/get involved in", "tham gia vào", "U4"),
    ("boost sb's confidence", "nâng cao sự tự tin của ai", "U4"),
    ("bridge the gap between…", "thu hẹp khoảng cách giữa…", "U4"),
    ("by chance / by accident / on purpose", "= unexpectedly (ngẫu nhiên) / = unintentionally (tình cờ) / = intentionally (cố ý)", "U4"),
    ("clean up", "dọn dẹp sạch sẽ", "U4"),
    ("come into contact (with)", "liên hệ, tiếp xúc (với)", "U4"),
    ("fill (sth) in / fill (sth) out", "điền vào chỗ trống / điền tất cả", "U4"),
    ("get access to sth", "có thể tiếp cận, sử dụng cái gì; truy cập", "U4"),
    ("launch a campaign", "phát động một chiến dịch", "U4"),
    ("make a difference to sb's life", "tạo ra thay đổi tích cực cho cuộc sống của ai", "U4"),
    ("raise money/funds for sb/sth", "quyên góp tiền, gây quỹ cho ai / cái gì", "U4"),
    ("send (sth) in", "gửi đến nơi có thẩm quyền tiếp nhận", "U4"),
    ("set up", "= organise; establish (thành lập, tổ chức)", "U4"),
    ("suffer from…", "chịu đựng", "U4"),
    ("help out", "giúp đỡ (khi ai cần)", "C"),
    ("lend (sb) a hand", "giúp ai một tay", "C"),
    ("give back (to the community)", "đóng góp lại (cho cộng đồng)", "C"),
    ("go the extra mile", "nỗ lực hơn mức được yêu cầu", "C"),
    ("a drop in the ocean", "muối bỏ biển (quá nhỏ so với nhu cầu)", "C"),
    ("many hands make light work", "nhiều người cùng làm thì việc nhẹ hơn", "C"),
 ]),
 ("inventions", "Phát minh (Unit 5)", [
    ("become obsolete / out of date", "= be no longer in use (lỗi thời)", "U5"),
    ("break down", "= stop working (hỏng, ngừng hoạt động)", "U5"),
    ("catch on", "= become popular, widely used", "U5"),
    ("run out of power / battery / storage space", "hết pin / bộ nhớ", "U5"),
    ("thanks to sth/sb", "nhờ có", "U5"),
    ("wipe away", "lau sạch", "U5"),
    ("take sth into account/consideration", "= consider (cân nhắc, xem xét)", "U5"),
    ("carry out an experiment", "= do/conduct an experiment (làm thí nghiệm)", "U5"),
    ("hit on (an idea)", "= suddenly have an idea (chợt nghĩ ra)", "P5"),
    ("cross sb's mind", "(ý nghĩ) thoáng qua đầu ai", "P5"),
    ("be at the cutting edge (of)", "= lead the way (đi đầu, tiên tiến nhất)", "P5"),
    ("jump on the bandwagon", "chạy theo trào lưu", "P5"),
    ("figure out", "tìm ra, hiểu ra", "C"),
    ("try out", "dùng thử", "C"),
    ("necessity is the mother of invention", "cái khó ló cái khôn", "C"),
    ("reinvent the wheel", "làm lại cái đã có (tốn công vô ích)", "C"),
    ("back to the drawing board", "làm lại từ đầu (khi ý tưởng thất bại)", "C"),
    ("ahead of its time", "đi trước thời đại", "C"),
    ("trial and error", "thử và sai", "C"),
    ("think outside the box", "suy nghĩ sáng tạo, khác lối mòn", "C"),
 ]),
]
SRC_NAME = {"U3": "File Unit 3 của cô", "U4": "File Unit 4 của cô", "U5": "File Unit 5 của cô", "P5": "Đề luyện Unit 5 của cô", "C": "Claude thêm – cần cô duyệt"}

def idioms_html():
    out = '<h3 class="rf-t">Một số phrasal verbs và idioms theo chủ đề (Unit 3–5)</h3>'
    for key, title, rows in IDIOMS:
        out += f'<h5 class="rf-wc">{md(title)}</h5><dl class="idl">'
        for p, m, src in rows:
            out += f'<div><dt>{md(p)}</dt><dd>{md(m)}</dd></div>'
        out += '</dl>'
    return out

REFS = {
    "formword": dict(title="How to form a word", html=formword_html()),
    "idioms": dict(title="Phrasal verbs & idioms", html=idioms_html()),
}

if __name__ == '__main__':
    for k, v in REFS.items(): print(k, len(v['html']))
