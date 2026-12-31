# Phrases, phrasal verbs, collocations and paraphrase structures, Units 2-6
# One entry = one flashcard. phrase/meaning can be multi-line.

PHRASES = []
DRAFT = "Meaning drafted by Claude – please check"

def P(unit, phrase, meaning, example="", level="Standard", rn="", units=None, hidden=False):
    # units: a phrase shared by several units is one card shown in all of them.
    # hidden: a card merged into another one – kept here only so the card ids after it don't change.
    PHRASES.append(dict(unit=unit, units=units or [unit], phrase=phrase.strip(), meaning=meaning.strip(),
                        example=example.strip(), level=level, review=rn, hidden=hidden))

# ---------------- UNIT 2 (your file had no meanings: all drafted) ----------------
P(2, """aim to do sth = aim at doing sth
aim for sth""", """nhằm mục đích làm gì
hướng tới, nhắm tới cái gì""", rn=DRAFT)
P(2, "attract sb's attention", "thu hút sự chú ý của ai", rn=DRAFT)
P(2, """be able to do sth
be capable of doing sth""", "có khả năng làm gì", rn=DRAFT)
P(2, "be based on sth", "dựa trên cái gì", rn=DRAFT)
P(2, """be keen on (doing) sth
be keen to do sth""", """thích, say mê (làm) cái gì
háo hức, mong muốn làm gì""", rn=DRAFT)
P(2, """be used to do sth = be used for doing sth
be used to doing sth
used to do sth""", """được dùng để làm gì
quen với việc làm gì
đã từng làm gì (thói quen trong quá khứ)""", rn=DRAFT)
P(2, "break down (phr v)", "phân huỷ; hỏng, ngừng hoạt động (máy móc)", rn=DRAFT)
P(2, "bring about (phr v)", "mang lại, gây ra", rn=DRAFT)
P(2, "cause damage to sth", "gây thiệt hại cho cái gì", rn=DRAFT)
P(2, "clean up (phr v)", "dọn dẹp sạch sẽ", rn=DRAFT)
P(2, "cut down on (phr v)", "cắt giảm (lượng dùng)", rn=DRAFT)
P(2, """decide to do sth
= make a decision to do sth
= make a decision about/on sth""", """quyết định làm gì
quyết định về việc gì (about/on)""", rn=DRAFT)
P(2, """encourage sb to do sth
encourage sb in sth""", """khuyến khích ai làm gì
động viên, ủng hộ ai trong việc gì""", rn=DRAFT)
P(2, "give a presentation on sth", "thuyết trình về chủ đề gì", rn=DRAFT)
P(2, """go/live green
= adopt a green lifestyle""", "sống xanh, theo lối sống thân thiện với môi trường", rn=DRAFT)
P(2, "have an impact/effect on", "có tác động/ảnh hưởng đến", rn=DRAFT)
P(2, "lead to", "dẫn đến", rn=DRAFT)
P(2, "in use", "đang được sử dụng", rn=DRAFT)
P(2, "make a choice to do sth", "lựa chọn làm gì", rn=DRAFT)
P(2, "make a difference", "tạo ra sự khác biệt (tích cực)", rn=DRAFT)
P(2, "pick up (phr v)", "nhặt lên (rác, đồ vật…)", rn=DRAFT)
P(2, "raise sb's awareness of sth", "nâng cao nhận thức của ai về điều gì", rn=DRAFT)
P(2, """remember to do sth
remember doing sth""", """nhớ phải làm gì
nhớ là đã làm gì""", rn=DRAFT)
P(2, """remind sb to do sth
remind sb of sb/sth""", """nhắc ai làm gì
làm ai nhớ đến ai/cái gì""", rn=DRAFT)
P(2, """result in
result from""", """dẫn đến, gây ra (kết quả)
là kết quả của, bắt nguồn từ""", rn=DRAFT)
P(2, "search for (phr v)", "tìm kiếm", rn=DRAFT)
P(2, "set up (phr v)", "thành lập, thiết lập", rn=DRAFT)
P(2, "throw away (phr v)", "vứt bỏ", rn=DRAFT)
P(2, """turn off
turn on
turn up
turn down""", """tắt
bật
vặn to (âm lượng); xuất hiện
vặn nhỏ (âm lượng); từ chối""", rn=DRAFT)

# ---------------- UNIT 3 ----------------
P(3, "have natural ability to do sth", "có tài năng thiên bẩm, năng khiếu")
P(3, """in order to do sth = so as to do sth
= in order that/so that + clause""", "để mà (mục đích)")
P(3, "let sb do sth = allow/permit sb to do sth", "cho phép (ai làm gì)")
P(3, "identify with sb", """thấu hiểu, đồng cảm
cảm thấy gắn kết""")
P(3, "in search of", "= look for (đi tìm)", rn="'(đi tìm)' added")
P(3, "vote for", "bình chọn")
P(3, """play an important role/part in sth
important = crucial = integral = vital""", "đóng vai trò quan trọng")
P(3, "dress up", "ăn mặc đẹp, lên đồ")
P(3, "give sb scores", "cho điểm")
P(3, "come up with", "= think of (nghĩ ra)", rn="'(nghĩ ra)' added")
P(3, "have a chance to do sth", "có cơ hội làm gì")

# ---------------- UNIT 4 ----------------
P(4, """a sense of purpose
a sense of belonging
a sense of community""", """ý thức về mục đích (sống)
cảm giác được thuộc về (một tập thể)
tinh thần cộng đồng""", rn="Only 'muc dich' was given: lines 2–3 drafted by Claude, diacritics added")
P(4, "be dedicated to + Ving/N", "tận tâm, cống hiến cho", rn="Diacritics added (tan tam); 'cống hiến cho' added")
P(4, "be interested in = be keen on = be fond of = be into", "quan tâm, thích, say mê", rn=DRAFT)
P(4, "have/take an interest in", "quan tâm đến, có hứng thú với", rn=DRAFT)
P(4, "be/get involved in", "tham gia vào", rn=DRAFT)
P(4, "boost sb's confidence", "nâng cao sự tự tin của ai", rn=DRAFT)
P(4, "bridge the gap between…", "thu hẹp khoảng cách giữa…", rn=DRAFT)
P(4, "by chance", "unexpectedly (ngẫu nhiên)", rn="Diacritics added")
P(4, """by accident
by coincidence
by error/mistake""", """unintentionally (tình cờ)
trùng hợp
xảy ra do lỗi""")
P(4, "on purpose", "intentionally (cố ý)", rn="'(cố ý)' added")
P(4, "clean up (phr v)", "dọn dẹp sạch sẽ", rn=DRAFT)
P(4, "come into contact (with)", "liên hệ, tiếp xúc (với)", rn="'tiếp xúc' and '(with)' added")
P(4, "create opportunities for sb", "tạo cơ hội cho ai", rn=DRAFT)
P(4, """fill (sth) in
fill (sth) out""", """điền vào chỗ trống
điền tất cả""")
P(4, "gain … experiences", "tích luỹ kinh nghiệm, trải nghiệm", rn=DRAFT)
P(4, "get access to sth", "có thể tiếp cận, sử dụng cái gì; truy cập", units=[4, 5],
  rn=DRAFT + "; was 'have access to sth' – changed to the textbook phrase (teacher, 18 Dec); one card with Unit 5 'get access to…'")
P(4, "lack of access to sth", "thiếu khả năng tiếp cận cái gì", rn=DRAFT)
P(4, "keep a record of sth", "ghi chép, lưu lại thông tin về cái gì", rn=DRAFT)
P(4, "launch a campaign", "phát động một chiến dịch", rn=DRAFT)
P(4, "make a difference to sb's life", "tạo ra thay đổi tích cực cho cuộc sống của ai", rn=DRAFT)
P(4, "raise money/funds for sb/sth", "quyên góp tiền, gây quỹ cho ai/cái gì", rn=DRAFT + "; 'fund' changed to 'funds'")
P(4, "send (sth) in (phr v)", "gửi đến nơi có thẩm quyền tiếp nhận")
P(4, "set up (phr v)", "= organise; establish (thành lập, tổ chức)", rn="'(thành lập, tổ chức)' added")
P(4, "suffer from…", "chịu đựng")

# ---------------- UNIT 5 ----------------
P(5, "become obsolete/out of date", "be no longer in use (lỗi thời)")
P(5, "break down (phr v)", "stop working, collapse, crash, malfunction")
P(5, "catch on", "become popular, widely used")
P(5, "get access to…", "truy cập", hidden=True)   # merged into the Unit 4 card "get access to sth"
P(5, "run out of power/battery/storage space", "have no power/battery/storage space left")
P(5, "thanks to sth/sb", "nhờ có")
P(5, """let sb do sth
allow/permit sb to do sth
allow/permit doing sth
enable sb to do sth
make it possible (for sb) to do sth""", "Cho phép / giúp có thể làm gì (+)")
P(5, """forbid sb to do sth
prevent/ban/prohibit sb from doing sth
disable sth
make it impossible (for sb) to do sth""", "Cấm / ngăn cản / làm cho không thể (–)",
  example="""The internal Internet doesn't allow people from the outside building to access its database. (ACCESSING)
→ The internal Internet bans/prohibits/prevents people from the outside building from accessing its database.""")
P(5, """experiment (on/with sth)
= do/conduct/carry out an experiment (on/with sth)""", "thí nghiệm, làm thí nghiệm (về/với cái gì)", rn=DRAFT)
P(5, """decide to do sth
= make a decision to do sth""", "quyết định làm gì", rn="Diacritics added")
P(5, """discuss sth
= have a discussion about (doing) sth""", "thảo luận (về việc gì)", rn="Diacritics added")
P(5, """consider (doing) sth
= take (doing) sth into account
= take (doing) sth into consideration""", "cân nhắc, xem xét", rn="Diacritics added")
P(5, """intend to do sth
= have the intention of doing sth""", "dự định, có ý định làm gì", rn="Diacritics added; 'the' added (have the intention of)")
P(5, """manage to do sth
= succeed in doing sth
= be successful in doing sth""", "xoay sở, làm được việc gì", rn="Diacritics added")
P(5, """be able to do sth
= be capable of doing sth
= have the ability to do sth""", "có khả năng làm gì", rn="Diacritics added")
P(5, """aim to do sth
= with the aim of doing sth
= with a view to doing sth""", "hướng đến, nhằm mục tiêu làm gì", rn="Diacritics added")
P(5, """prefer Ving to Ving
= prefer to V0 rather than V0
= would rather V0 than V0""", "thích (làm) cái này hơn cái kia", rn="Diacritics added")
P(5, """S + suggest + Ving…
S1 + suggest + (that) + S2 + (should) V0…""", "gợi ý, đề nghị (làm gì)", rn=DRAFT)
P(5, """It is difficult/hard (for sb) to V0…
= S + have/has difficulty/trouble (in) Ving…""", "gặp khó khăn khi làm gì", rn=DRAFT)
P(5, """It is useless/pointless to V0…
= It's no use/no good Ving…
= There's no point in Ving…""", "vô ích (khi làm gì)", rn="Diacritics added")
P(5, """It takes/took + O + [time] + to V0…
= S + spend(s)/spent + [time] + Ving…""", "ai đó mất bao lâu để làm gì", rn=DRAFT)

# ---------------- UNIT 6 ----------------
P(6, "be/work under pressure", "chịu áp lực/làm việc dưới áp lực")
P(6, "carry (serious health) risks", "mang đến rủi ro (sức khỏe nghiêm trọng)")
P(6, "draw…interests", "thu hút sự quan tâm")
P(6, "dream comes true", "ước mơ trở thành hiện thực")
P(6, "focus on", "tập trung vào")
P(6, "give back to the community", "đóng góp lại cho cộng đồng")
P(6, "give birth (to sb)", "have a baby")
P(6, """give sb equal rights
promote/achieve gender equality""", """trao cho ai quyền bình đẳng
thúc đẩy/đạt được bình đẳng giới""")
P(6, "improve sb's fitness", "cải thiện thể lực của ai")
P(6, """offer sb sth
offer sth to sb
provide sb with sth
provide sth to sb""", "cung cấp, đem lại cho ai cái gì")
P(6, "perform an operation on sb", "thực hiện ca phẫu thuật cho ai")
P(6, "protect sb from/against sth", "bảo vệ ai khỏi điều gì")
# Row 13 of the file (job / career / labour / work) is one card per word
P(6, """job opportunities
job/labor market
job vacancy
job security""", """cơ hội việc làm
thị trường lao động
vị trí tuyển dụng
sự ổn định việc làm""")
P(6, """career choices
career advancement
career ladder""", """lựa chọn nghề nghiệp
sự thăng tiến trong sự nghiệp
nấc thang sự nghiệp""")
P(6, """child labour
manual labour
labour force""", """lao động trẻ em
lao động chân tay
lực lượng lao động""")
P(6, """flexible working hours
working conditions
work-life balance""", """giờ làm việc linh hoạt
điều kiện làm việc
cân bằng giữa công việc cuộc sống""")
