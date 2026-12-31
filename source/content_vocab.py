# Vocabulary flashcards for Global Success 10, Units 2-6
# One entry = one flashcard. family/notes are multi-line text.
# Family line format: "word (pos) /ipa/ – meaning"

VOCAB = []

def V(unit, word, pos, ipa, meaning, family="", notes="", level="Standard", rn=""):
    units = list(unit) if isinstance(unit, tuple) else [unit]
    VOCAB.append(dict(unit=units[0], units=units, word=word, pos=pos, ipa=ipa, meaning=meaning,
                      family=family.strip(), notes=notes.strip(), level=level, review=rn))

# ---------------- UNIT 2 ----------------
V(2, "adopt", "v", "/əˈdɒpt/", "theo, chọn theo")
V(2, "appliance", "n", "/əˈplaɪəns/", "thiết bị, dụng cụ", notes="household/domestic appliances")
V(2, "attend", "v", "/əˈtend/", "tham gia, tham dự")
V((2, 4), "aware / awareness", "a / n", "/əˈweə/ · /əˈweənəs/", """nhận thức được, biết (a)
sự nhận thức (n)""", family="""
unaware (a) of – không biết""", notes="""
aware of / awareness of
environmental/social/political awareness
raise sb's awareness about/of sth""", rn="Shared card for Units 2 and 4 (Unit 2 'awareness' + Unit 4 'aware'); meaning of 'aware' drafted by Claude")
V(2, "calculate", "v", "/ˈkælkjəleɪt/", "tính toán")
V(2, "carbon footprint", "n", "/ˌkɑːbən ˈfʊtprɪnt/", "dấu chân carbon, vết carbon")
V(2, "ceremony", "n", "/ˈserəməni/", "lễ, nghi lễ")
V(2, "chemical", "n", "/ˈkemɪkəl/", "hoá chất")
V(2, "compulsory", "a", "/kəmˈpʌlsəri/", "bắt buộc")
V(2, "conclusion", "n", "/kənˈkluːʒən/", "sự kết luận, phần kết luận", notes="in conclusion")
V(2, "delivery", "n", "/dɪˈlɪvəri/", "việc vận chuyển, giao hàng")
V(2, "difference", "n", "/ˈdɪfərəns/", "sự khác biệt", family="""
differ (v) from – khác biệt so với
different (a) from/to – khác biệt
indifferent (a) to – [thái độ] thờ ơ, vô tâm
differently (adv)
differentiate (v) between – phân biệt, phân hoá
differentiation (n)""", notes="difference between/in", rn="Merged with WORD FORM #7")
V(2, "eco-friendly", "a", "/ˈiːkəʊ ˌfrendli/", "thân thiện với môi trường", notes="= environmentally-friendly")
V(2, "electrical", "a", "/ɪˈlektrɪkəl/", "thuộc về điện; liên quan đến điện (kỹ thuật, mạch điện)", family="""
electric (a) – tạo ra điện, chạy bằng điện
electronic (a) – điện tử
electricity (n) – điện, điện năng
electrician (n) – thợ điện
electrify (v) – cung cấp điện
electrically (adv)""", notes="""
electrical appliances, electrical engineer
electric vehicle (EV)""", rn="Merged with WORD FORM #8 (electric)")
V(2, "emission", "n", "/ɪˈmɪʃən/", "sự thải ra, khí thải", family="emit (v) – phát ra, toả ra",
  notes="carbon/greenhouse gas emissions", rn="Merged with WORD FORM #9 (emit)")
V((2, 6), "encourage", "v", "/ɪnˈkʌrɪdʒ/", "khuyến khích, động viên", family="""
discourage (v) – làm nản lòng
encouragement (n) /ɪnˈkʌrɪdʒmənt/ – sự khuyến khích
discouragement (n) – sự làm nản lòng""", rn="Shared card for Units 2 and 6; word family from the Unit 6 file")
V(2, "energy", "n", "/ˈenədʒi/", "năng lượng", notes="energy bill")
V(2, "estimate", "v", "/ˈestɪmeɪt/", "ước tính, ước lượng", notes="""
estimate sth at sth – ước tính cái gì ở mức nào
estimate (n) /ˈestəmət/""", rn="Your second IPA is the noun's; shown as 'estimate (n)'")
V(2, "explosion", "n", "/ɪkˈspləʊʒən/", "sự nổ, vụ nổ")
V(2, "global", "a", "/ˈɡləʊbl/", "toàn cầu", family="""
globalize (v) – toàn cầu hóa
globalization (n) – sự toàn cầu hóa
globe (n) – quả địa cầu, thế giới
globally (adv) – trên phạm vi toàn cầu""", rn="Merged with WORD FORM #11")
V(2, "lifestyle", "n", "/ˈlaɪfstaɪl/", "lối sống")
V(2, "material", "n", "/məˈtɪəriəl/", "vật liệu")
V(2, "organic", "a", "/ɔːˈɡænɪk/", "hữu cơ")
V(2, "reduce", "v", "/rɪˈdjuːs/", "làm giảm")
V(2, "refillable", "a", "/ˌriːˈfɪləbl/", "có thể làm đầy lại")
V(2, "reusable", "a", "/ˌriːˈjuːzəbl/", "có thể tái sử dụng")
V(2, "sort", "v", "/sɔːt/", "phân loại")
V((2, 4), "sustain / sustainable", "v / a", "/səˈsteɪn/ · /səˈsteɪnəbəl/", """duy trì, chống đỡ (v)
bền vững, lâu dài; không gây hại cho môi trường (a)""", family="""
sustainability (n) – sự bền vững, tính bền vững
unsustainable (a) – không bền vững
sustainably (adv) ≠ unsustainably (adv)""", rn="Shared card for Units 2 and 4 (Unit 2 'sustainable' + Unit 4 'sustain')")
V(2, "temperature", "n", "/ˈtemprətʃə/", "nhiệt độ")
V(2, "Youth Union", "n", "/juːθ ˈjuːnjən/", "Đoàn Thanh niên", rn="IPA format tidied; (n) added")
# Word-form families not already covered above
V(2, "achieve", "v", "/əˈtʃiːv/", "đạt được", family="""
achievement (n) – thành tựu, thành tích
achievable (a) – có thể đạt được
unachievable (a) – không thể đạt được""", rn="From WORD FORM #1; IPA added")
V(2, "action", "n", "/ˈækʃn/", "hành động", family="""
act (v) – hành động, diễn xuất
activity (n) – hoạt động
active (a) – năng động, tích cực
inactive (a) – thụ động, không hoạt động
actively (adv) ≠ inactively (adv)
react (v) to – phản ứng, phản xạ
reaction (n) to""", notes="take action on/against", rn="From WORD FORM #2; IPA added")
V((2, 5), "affect / effect", "v / n", "/əˈfekt/ · /ɪˈfekt/", """ảnh hưởng đến (v)
tác động, ảnh hưởng, hiệu ứng (n)""", family="""
effective (a) ≠ ineffective (a) /ɪˈfektɪv/ – hiệu quả ≠ không hiệu quả
effectively (adv) ≠ ineffectively (adv) /ɪˈfektɪvli/ – một cách hiệu quả
(in)effectiveness (n) /ɪˈfektɪvnəs/ – tính hiệu quả""", notes="""
effect (n) on/of
have a (positive/negative) effect on
greenhouse effect – hiệu ứng nhà kính
side effect – tác dụng phụ, hậu quả không mong muốn""", rn="Shared card for Units 2 and 5 (Unit 2 'affect' + Unit 5 'effect')")
V(2, "avoid", "v", "/əˈvɔɪd/", "tránh, né tránh", family="""
avoidance (n) – sự né tránh
avoidable (a) – có thể tránh được
unavoidable (a) – không thể tránh khỏi
unavoidably (adv)""", notes="avoid + Ving", rn="From WORD FORM #4; IPA added")
V(2, "danger", "n", "/ˈdeɪndʒə/", "sự nguy hiểm", family="""
endanger (v) – gây nguy hiểm, làm nguy hiểm
dangerous (a) – nguy hiểm
endangered (a) – bị đe dọa, có nguy cơ tuyệt chủng
dangerously (adv)""", notes="""
danger of/from
be in danger of""", rn="From WORD FORM #6; IPA added")
V(2, "environment", "n", "/ɪnˈvaɪrənmənt/", "môi trường", family="""
environmentalist (n) – nhà hoạt động vì môi trường
environmental (a) – thuộc về môi trường
environmentally (adv)""", notes="environmentally-friendly = eco-friendly", rn="From WORD FORM #10; IPA added")
V(2, "nature", "n", "/ˈneɪtʃə/", "thiên nhiên, bản chất", family="""
natural (a) – tự nhiên
unnatural (a) – không tự nhiên, gượng gạo
naturalness (n)
naturally (adv) ≠ unnaturally (adv)""", rn="From WORD FORM #12; IPA added")
V(2, "pollute", "v", "/pəˈluːt/", "làm ô nhiễm", family="""
pollution (n) – sự ô nhiễm
pollutant (n) – chất gây ô nhiễm
polluted (a) – bị ô nhiễm
unpolluted (a) – không bị ô nhiễm, trong lành""", notes="pollute sth with sth", rn="From WORD FORM #13; IPA added")
V(2, "produce", "v", "/prəˈdjuːs/", "sản xuất, tạo ra", family="""
produce (n, uncountable) – nông sản (agricultural/farm produce)
product (n) – sản phẩm
production (n) – sự sản xuất
producer (n) – nhà sản xuất
productive (a) – năng suất, hiệu quả
unproductive (a) – không năng suất, không hiệu quả
counterproductive (a) – phản tác dụng
productively (adv)""", rn="From WORD FORM #14; IPA added")
V(2, "protect", "v", "/prəˈtekt/", "bảo vệ", family="""
protection (n) from/against – sự bảo vệ
protector (n) – người/vật bảo vệ
protective (a) of – mang tính bảo vệ, bảo hộ
protected (a) – được bảo vệ
unprotected (a) – không được bảo vệ
protectively (adv)""", notes="protect sb/sth from/against", rn="From WORD FORM #15; IPA added")

# ---------------- UNIT 3 ----------------
V(3, "argument", "n", "/ˈɑːɡjəmənt/", "cuộc tranh cãi, lập luận", family="""
argue (v) with sb/about sth /ˈɑːɡjuː/ – tranh luận, cãi vả
argumentative (a) /ˌɑːɡjəˈmentətɪv/ – mang tính tranh luận
arguable (a) /ˈɑːɡjuəbəl/ – đáng ngờ, có thể gây tranh cãi
arguably (adv)""", rn="arguably: (a) changed to (adv)")
V(3, "art", "n", "/ɑːt/", "nghệ thuật", family="""
artist (n) /ˈɑːtɪst/ – nghệ sĩ
artistry (n) /ˈɑːtəstri/ – skill in a particular artistic activity
artistic (a) /ɑːˈtɪstɪk/ – có tính nghệ thuật
artistically (adv)""")
V(3, "award", "n", "/əˈwɔːd/", "giải thưởng, lễ trao giải", family="""
reward (n) /rɪˈwɔːd/ for (doing) sth / of $100 – phần thưởng (đền đáp công sức, lòng tốt)
reward (v) sb with sth""", notes="""
award (n) for
award (v) sb sth / sth to sb""")
V(3, "bamboo clapper", "n", "/bæmˈbuː ˈklæpər/", "phách tre")
V(3, "chant", "v", "/tʃɑːnt/ (UK), /tʃænt/ (US)", "tụng kinh, hát theo, hô khẩu hiệu")
V(3, "compete", "v", "/kəmˈpiːt/", "thi đấu, cạnh tranh", family="""
competition (n) /ˌkɒmpəˈtɪʃən/ – cuộc thi, sự cạnh tranh
competitor (n) /kəmˈpetɪtə/ – đối thủ cạnh tranh
competitive (a) /kəmˈpetətɪv/ – mang tính cạnh tranh
competitively (adv)""", notes="compete against/with sb")
V(3, "compose", "v", "/kəmˈpəʊz/", "sáng tác", family="""
composer (n) /kəmˈpəʊzə/ – nhà soạn nhạc
composition (n) /ˌkɒmpəˈzɪʃən/ – bản nhạc, tác phẩm [C], việc sáng tác [U]""")
V(3, "costume", "n", "/ˈkɒstʃuːm/ (UK), /ˈkɑːstuːm/ (US)", "trang phục")
V(3, "culture", "n", "/ˈkʌltʃə/", "văn hoá", family="""
cultural (a) /ˈkʌltʃərəl/ – thuộc về văn hoá
culturally (adv) /ˈkʌltʃərəli/""")
V(3, "eliminate", "v", "/ɪˈlɪməneɪt/", "loại bỏ, loại trừ", family="""
elimination (n) /ɪˌlɪməˈneɪʃən/ – việc loại bỏ""", notes="""
eliminate from
be eliminated from""", rn="elimination IPA: stress mark ˌ added")
V(3, "famous", "a", "/ˈfeɪməs/", "nổi tiếng", family="""
infamous (a) /ˈɪnfəməs/ – mang tiếng xấu
fame (n) /feɪm/ – danh tiếng""", notes="famous for sth / as sb")
V(3, "gong", "n", "/ɡɒŋ/ (UK), /ɡɑːŋ/ (US)", "cồng, chiêng")
V(3, "instrument", "n", "/ˈɪnstrəmənt/", "nhạc cụ, công cụ", family="""
instrumentalist (n) /ˌɪnstrəˈmentəlɪst/ – nhạc công
instrumental (a) /ˌɪnstrəˈmentəl/ – thuộc về nhạc cụ""", rn="IPA format tidied")
V(3, "judge", "n, v", "/dʒʌdʒ/", "giám khảo (n); đánh giá, phán xét (v)", family="""
judgement/judgment (n) /ˈdʒʌdʒmənt/ – sự xem xét, sự đánh giá
judgemental/judgmental (a) about /dʒʌdʒˈmentəl/ – hay phán xét""", rn="IPA format tidied")
V(3, "moon-shaped lute", "n", "/muːn ʃeɪpt luːt/", "đàn nguyệt", rn="IPA format tidied")
V(3, "music", "n", "/ˈmjuːzɪk/", "âm nhạc", family="""
musician (n) /mjuːˈzɪʃən/ – nhạc sĩ
musical (n) /ˈmjuːzɪkəl/ – vở nhạc kịch
musical (a) – thuộc về âm nhạc, có năng khiếu về nhạc
unmusical (a) /ˌʌnˈmjuːzɪkəl/ – không có năng khiếu âm nhạc, chói tai
musically ≠ unmusically (adv) /ˈmjuːzɪkli/""", rn="IPA format tidied")
V(3, "participate", "v", "/pɑːˈtɪsɪpeɪt/", "take part in, join", notes="participate in")
V(3, "perform", "v", "/pəˈfɔːm/", "biểu diễn, thực hiện", family="""
performance (n) of /pəˈfɔːməns/ – màn biểu diễn
performer (n) /pəˈfɔːmə/ – người biểu diễn""")
V(3, "popular", "a", "/ˈpɒpjələ/", "liked by a lot of people", family="""
unpopular (a) with/among – not liked by most people
popularity (n) of – sự phổ biến
popularize (v) – đại chúng hóa, làm cho phổ biến
popularly ≠ unpopularly (adv)""", notes="""
popular with/among sb
gain/grow/increase in popularity""", rn="IPA added")
V(3, "praise", "v", "/preɪz/", "khen ngợi", family="praise (n) – lời khen", notes="praise sb/sth for (doing) sth")
V(3, "psychic/psychical", "a", "/ˈsaɪkɪk/", "thuộc tâm linh, ngoại cảm", family="psychic (n) – nhà ngoại cảm")
V(3, "recording", "n", "/rɪˈkɔːdɪŋ/", "bản thu âm", family="""
record (n) of /ˈrekɔːd/ – tài liệu ghi chép (information)
record (v) /rɪˈkɔːd/ – thu âm, ghi hình
recorder (n) /rɪˈkɔːdə/ – thiết bị thu âm
recorded (a) /rɪˈkɔːdɪd/ – đã được ghi lại
unrecorded (a) /ˌʌnrɪˈkɔːdɪd/ – chưa được ghi lại""", notes="recording of")
V(3, "runner-up", "n", "/ˌrʌnərˈʌp/", "á quân")
V(3, "semi-final", "a, n", "/ˌsemiˈfaɪnəl/", "thuộc bán kết (a); trận bán kết (n)")
V(3, "talented", "a", "/ˈtæləntɪd/", "tài năng", family="talent (n) for /ˈtælənt/ – tài năng, người có tài")
V(3, "view", "n, v", "/vjuː/", "quang cảnh, quan điểm (n); xem, nhìn nhận (v)")
V(3, "worship", "n, v", "/ˈwɜːʃɪp/", "sự thờ cúng (n); tôn thờ, ngưỡng mộ (v)", family="worshipper (n)")

# ---------------- UNIT 4 ----------------
V(4, "ability = capacity", "n", "/əˈbɪləti/", "khả năng", family="""
able (a) /ˈeɪbəl/ ≠ unable (a)
capable (a) /ˈkeɪpəbəl/ ≠ incapable (a)""", notes="""
ability/capacity to V0
be able to V0 = be capable of Ving""",
  rn="Your IPA /ˌkeɪpəˈbɪləti/ is 'capability'; replaced with ability /əˈbɪləti/ (capacity is /kəˈpæsəti/)")
V(4, "access", "v", "/ˈækses/", "tiếp cận, truy cập", family="""
access (n) to – cách tiếp cận, sự tiếp cận
accessible (a) ≠ inaccessible (a) /əkˈsesəbəl/ – có thể tiếp cận được
accessibly (adv) ≠ inaccessibly (adv)
accessibility (n) /əkˌsesəˈbɪləti/""")
V(4, "advertisement = advert", "n", "/ədˈvɜːtɪsmənt/ (UK), /ˌædvərˈtaɪzmənt/ (US)", "bài quảng cáo", family="""
advertise (v) – quảng cáo
advertising (n) – việc quảng cáo, ngành quảng cáo
advertiser (n) – người quảng cáo""", rn="IPA rewritten from dictionary shorthand ($ ˌædvərˈtaɪz-)")
V(4, "announce", "v", "/əˈnaʊns/", "thông báo", family="announcement (n) about /əˈnaʊnsmənt/ – thông báo, bảng tin")
V((4, 5), "apply", "v", "/əˈplaɪ/", "ứng tuyển, áp dụng", family="""
application (n) for /ˌæplɪˈkeɪʃn/ – đơn ứng tuyển, ứng dụng
applicant (n) for /ˈæplɪkənt/ – ứng viên
applicable (a) to ≠ inapplicable (a) /ˈæplɪkəbl/ – có thể áp dụng được""", notes="apply for/to", rn="Shared card for Units 4 and 5")
V(4, "benefit", "n", "/ˈbenəfɪt/", "lợi ích", family="""
benefit (v) (from) – đạt được lợi ích từ
beneficial (a) to/for ≠ unbeneficial (a) /ˌbenɪˈfɪʃəl/ – có lợi ≠ không có lợi
beneficially (adv)
beneficiary (n) of /ˌbenəˈfɪʃəri/ – người thụ hưởng""", notes="benefit of")
V(4, "charity", "n", "/ˈtʃærəti/", "tổ chức từ thiện", family="charitable (a) /ˈtʃærətəbl/ – thuộc tổ chức từ thiện")
V(4, "community", "n", "/kəˈmjuːnəti/", "cộng đồng", family="communal (a) – mang tính chung, thuộc về cộng đồng",
  notes="community service/work/development")
V(4, "develop", "v", "/dɪˈveləp/", "mở rộng, phát triển", family="""
developing (a) /dɪˈveləpɪŋ/ – đang phát triển
developed (a) /dɪˈveləpt/ – phát triển
underdeveloped (a) /ˌʌndədɪˈveləpt/ – kém phát triển, chưa phát triển đầy đủ
developer (n) /dɪˈveləpər/ – nhà phát triển
development (n) /dɪˈveləpmənt/ – sự phát triển
developmental (a) /dɪˌveləpˈmentl/ – liên quan đến sự phát triển""", rn="developer: (a) changed to (n)")
V(4, "distribute", "v", "/dɪˈstrɪbjuːt/", "phân phối, phân phát", family="""
distribution (n) of /ˌdɪstrəˈbjuːʃən/ – sự phân phối
distributor (n) /dɪˈstrɪbjətə/ – nhà phân phối
distributive (a) – liên quan đến việc phân phối""", notes="distribute sth to sb/sth",
  rn="distribution: meaning 'sự phân phối' drafted by Claude")
V(4, "donate", "v", "/dəʊˈneɪt/", "tặng, quyên tặng, quyên góp", family="""
donation (n) /dəʊˈneɪʃn/ – đồ quyên góp, sự quyên góp
donor (n) /ˈdəʊnə/ – nhà hảo tâm, người quyên góp""")
V(4, "endless", "a", "/ˈendləs/", "vô tận, liên tục")
V(4, "generous", "a", "/ˈdʒenərəs/", "tốt bụng", family="""
generously (adv)
generosity (n) to /ˌdʒenəˈrɒsəti/""", notes="generous to")
V((4, 5), "inform", "v", "/ɪnˈfɔːm/", "thông báo", family="""
information (n) /ˌɪnfəˈmeɪʃn/ – thông tin
disinformation (n) >< misinformation (n) – thông tin sai lệch có chủ đích >< vô ý
informed (a) ≠ uninformed (a) /ɪnˈfɔːmd/ – am hiểu; được cung cấp đầy đủ thông tin
informative (a) /ɪnˈfɔːmətɪv/ – chứa nhiều thông tin hữu ích""", notes="""
inform sb of/about sth
informed decision""", rn="Shared card for Units 4 and 5")
V((4, 5), "measure", "v, n", "/ˈmeʒə/", "đo lường", family="""
measurable (a) /ˈmeʒərəbəl/ – có thể đo lường được, đáng kể
immeasurable (a) /ɪˈmeʒərəbəl/ – nhiều đến mức không thể đo đếm được
measured (a) – có tính toán kỹ
measurement (n) /ˈmeʒəmənt/""", rn="Shared card for Units 4 and 5")
V(4, "offer", "v", "/ˈɒfə/", "đem đến cái gì cho ai", notes="offer sth to sb = offer sb sth", rn="IPA added")
V(4, "organise/organize", "v", "/ˈɔːɡənaɪz/", "tổ chức", family="""
organiser (n) /ˈɔːɡənaɪzə/ – ban tổ chức
organised (a) /ˈɔːɡənaɪzd/ – được tổ chức, sắp xếp kỹ
organisational (a) – thuộc về tổ chức
organisation (n) /ˌɔːɡənaɪˈzeɪʃən/ – tổ chức""", notes="""
NPO (non-profit organisation) – tổ chức phi lợi nhuận
NGO (non-governmental organisation) – tổ chức phi chính phủ""")
V(4, "orphanage", "n", "/ˈɔːfənɪdʒ/", "trại trẻ mồ côi", family="orphan (n) /ˈɔːfn/ – trẻ mồ côi")
V((4, 5), "power", "n", "/ˈpaʊə/", "quyền lực, sức mạnh, sự kiểm soát", family="""
powerful (a) ≠ powerless (a) /ˈpaʊəfəl/ – strong, important
empower (v) /ɪmˈpaʊə/ – trao quyền
empowerment (n) – sự trao quyền""", rn="Shared card for Units 4 and 5")
V(4, "practice | practise", "n, v | v", "/ˈpræktɪs/", "thực hành, luyện tập", family="""
practised/practiced (a) /ˈpræktɪst/ – thuần thục, thành thạo
practical (a) ≠ impractical (a) /ˈpræktɪkəl/ – thực tế ≠ phi thực tế
practically (adv) ≠ impractically (adv)
practicality (n) /ˌpræktɪˈkæləti/""",
  rn="impractically: (a) changed to (adv); 'practicality' added for the IPA your file listed without a word")
V(4, "preserve", "v", "/prɪˈzɜːv/", "bảo tồn, gìn giữ", family="""
preserved (a) ≠ unpreserved (a) – được bảo tồn, giữ gìn
preserver (n)
preservation (n) of /ˌprezəˈveɪʃən/ – sự bảo tồn""")
V(4, "privilege", "n", "/ˈprɪvəlɪdʒ/", "đặc quyền, ưu tiên", family="""
privileged (a) ≠ underprivileged (a) /ˈprɪvəlɪdʒd/ – có đặc quyền ≠ thiệt thòi, kém may mắn""",
  notes="privilege of", rn="Headword IPA added (yours was for 'privileged')")
V(4, "rely", "v", "/rɪˈlaɪ/", "tin tưởng, phụ thuộc", family="""
reliant (a) on – lệ thuộc
reliable (a) ≠ unreliable (a) /rɪˈlaɪəbəl/ – đáng tin cậy
reliably (adv)
reliability (n) /rɪˌlaɪəˈbɪləti/""", notes="rely on")
V(4, "remote", "a", "/rɪˈməʊt/", "xa xôi", notes="remote areas")
V(4, "report", "v, n", "/rɪˈpɔːt/", "báo cáo, tường thuật", family="""
reporter (n) /rɪˈpɔːtə/ – phóng viên
reporting (n) /rɪˈpɔːtɪŋ/ – phóng sự, việc đưa tin
unreported (a) /ˌʌnrɪˈpɔːtɪd/ – không được báo cáo, chưa được ghi nhận
reportedly (adv) /rɪˈpɔːtɪdli/ – theo như đưa tin, được cho là""", notes="report on")
V(4, "succeed", "v", "/səkˈsiːd/", "thành công", family="""
successful (a) ≠ unsuccessful (a)
successfully (adv) ≠ unsuccessfully (adv)""", notes="succeed in",
  rn="IPA and meaning were blank: drafted by Claude – please check")
V(4, "understand ≠ misunderstand", "v", "/ˌʌndəˈstænd/", "hiểu ≠ hiểu lầm", family="""
understanding ≠ misunderstanding (n) /ˌʌndəˈstændɪŋ/ – sự hiểu biết, kiến thức
understanding (a) – sympathetic and kind
understandable (a) /ˌʌndəˈstændəbəl/ – normal, reasonable, có thể hiểu được
understandably (adv)""", rn="IPA format tidied")
V(4, "vocation", "n", "/vəʊˈkeɪʃən/", "sứ mệnh, nghề nghiệp gắn với đam mê", family="""
vocational (a) /vəʊˈkeɪʃənəl/ – liên quan đến nghề""", notes="vocational training")
V(4, "volunteer", "v, n", "/ˌvɒlənˈtɪə/", "tình nguyện (v); tình nguyện viên (n)", family="""
volunteering (n)
voluntary (a) ≠ involuntary (a) /ˈvɒləntəri/ – tình nguyện, tự nguyện
voluntarily (adv) ≠ involuntarily (adv) /ˈvɒləntərəli/""")

# ---------------- UNIT 5 ----------------
V(5, "3D printing", "n", "/θriː di ˈprɪntɪŋ/", "công nghệ, kỹ thuật in 3D", family="3D printer (n) – máy in 3D")
V(5, "advance", "v", "/ədˈvɑːns/", "tiến bộ, phát triển", family="""
advance (n) in sth – bước tiến, tiến bộ (thành tựu, cụ thể)
advanced (a) /ədˈvɑːnst/ – tiên tiến, hiện đại, trình độ cao
advancement (n) of /ədˈvɑːnsmənt/ – sự tiến bộ, sự phát triển (quá trình chung)""")
V(5, "Artificial Intelligence (AI)", "n", "/ˌɑːrtəˈfɪʃəl ɪnˈtelədʒəns/", "trí tuệ nhân tạo")
V(5, "automatic", "a", "/ˌɔːtəˈmætɪk/", "tự động (thiết bị)", family="""
automate (v) /ˈɔːtəmeɪt/ – tự động hóa
automated (a) /ˈɔːtəmeɪtɪd/ – được tự động hóa (quy trình, nhiệm vụ)
automation (n) /ˌɔːtəˈmeɪʃən/ – sự tự động hóa
automatically (adv) /ˌɔːtəˈmætɪkli/""")
V(5, "charge", "v, n", "/tʃɑːdʒ/", "ra giá, nạp điện", family="discharge (v, n) /dɪsˈtʃɑːrdʒ/ – phóng điện, thải ra")
V(5, "communicate", "v", "/kəˈmjuːnɪkeɪt/", "giao tiếp, liên lạc, truyền đạt (ý tưởng)", family="""
communication (n) /kəˌmjuːnɪˈkeɪʃən/ – sự giao tiếp, liên lạc, truyền thông
communicator (n) /kəˈmjuːnəkeɪtə/ – người giao tiếp, người/thiết bị truyền tin
communicative (a) /kəˈmjuːnəkətɪv/ – hoạt ngôn, có khả năng giao tiếp tốt""", notes="communicate with")
V(5, "display", "v, n", "/dɪˈspleɪ/", "hiển thị")
V(5, "drive", "v", "/draɪv/", "lái", family="driverless (a) /ˈdraɪvələs/ – không người lái")
V(5, "e-reader", "n", "/ˈiː riːdə(r)/", "thiết bị đọc sách điện tử")
V((5, 6), "education", "n", "/ˌedʒəˈkeɪʃən/", "giáo dục", family="""
educate (v) /ˈedʒukeɪt/ – giáo dục, dạy dỗ
educational (a) /ˌedʒəˈkeɪʃənəl/ – thuộc giáo dục
educative (a) /ˈedʒəkeɪtɪv/ – có tính giáo dục
educated (a) ≠ uneducated (a) /ˈedʒəkeɪtɪd/ – được đào tạo, có học thức ≠ thất học""", notes="""
educational apps/games
educated people""", rn="IPA format tidied. Shared card for Units 5 and 6 (Unit 6 'educate'); 'uneducated' from the Unit 6 file")
V(5, "emotion", "n", "/ɪˈməʊʃən/", "cảm xúc", family="""
emotional (a) /ɪˈməʊʃənəl/ – thuộc về cảm xúc, xúc động
unemotional (a) /ˌʌnɪˈməʊʃənəl/ – not showing your feelings
emotionally (adv)""")
V(5, "equip", "v", "/ɪˈkwɪp/", "trang bị", family="""
equipment (n) /ɪˈkwɪpmənt/ – thiết bị
equipped (a) ≠ unequipped (a) /ɪˈkwɪpt/ – được trang bị""")
V(5, "experiment", "v, n", "/ɪkˈsperɪmənt/", "(cuộc) thí nghiệm", family="""
experimental (a) /ɪkˌsperəˈmentl/
experimentally (adv) /ɪkˌsperəˈmentli/""", notes="do/conduct/carry out an experiment – tiến hành cuộc thí nghiệm")
V(5, "express", "v", "/ɪkˈspres/", "thể hiện, biểu lộ", family="expression (n) /ɪkˈspreʃən/ – nét mặt")
V(5, "flight", "n", "/flaɪt/", "chuyến bay")
V(5, "furniture", "n, uncountable", "/ˈfɜːnɪtʃə(r)/", "đồ nội thất")
V(5, "install ≠ uninstall", "v", "/ɪnˈstɔːl/", "cài đặt, lắp đặt ≠ gỡ cài đặt, tháo dỡ", family="""
installation (n) – việc lắp đặt""", notes="installation fee – chi phí lắp đặt", rn="IPA added")
V(5, "invent", "v", "/ɪnˈvent/", "phát minh, sáng chế", family="""
invention (n) /ɪnˈvenʃn/ – sự phát minh; phát minh
inventor (n) /ɪnˈventər/ – nhà phát minh
inventive (a) /ɪnˈventɪv/ – sáng tạo, có óc phát minh
inventively (adv) /ɪnˈventɪvli/ – một cách sáng tạo
inventiveness (n) /ɪnˈventɪvnəs/ – tính sáng tạo""")
V(5, "laboratory", "n", "/ləˈbɒrətri/", "phòng thí nghiệm", rn="(n) added")
V(5, "memory", "n", "/ˈmeməri/", "bộ nhớ, trí nhớ")
V(5, "process", "v, n", "/ˈprəʊses/", "xử lý (v); quy trình (n)", family="""
processor (n) /ˈprəʊsesə(r)/ – bộ xử lý (máy tính)
processing (a, n) /ˈprəʊsesɪŋ/ – đang xử lý (a); sự xử lý (n)
processed (a) /ˈprəʊsest/ – đã qua xử lý""", notes="""
processor speed
central processing unit (CPU)""")
V(5, "RAM (random-access memory)", "n", "/ræm/", "bộ nhớ truy cập ngẫu nhiên", rn="IPA added")
V(5, "science", "n", "/ˈsaɪəns/", "khoa học", family="""
scientist (n) /ˈsaɪəntɪst/ – nhà khoa học
scientific (a) /ˌsaɪənˈtɪfɪk/ – thuộc về khoa học
scientifically (adv) /ˌsaɪənˈtɪfɪkli/ – một cách khoa học""", notes="scientific research")
V(5, "software", "n", "/ˈsɒftweə/", "phần mềm", family="hardware (n) /ˈhɑːdweə/ – phần cứng")
V(5, "stain", "v, n", "/steɪn/", "làm bẩn (v); vết bẩn (n)", family="stainless (a) /ˈsteɪnləs/ – [vật] không gỉ; [người] morally good")
V(5, "storage space", "n", "/ˈstɔːrɪdʒ speɪs/", "dung lượng lưu trữ")
V(5, "three-dimensional object", "n", "/ˌθriː daɪmenʃənəl ˈɑːbdʒekt/", "vật thể 3 chiều", family="dimension (n) – chiều, kích thước")
V(5, "vacuum cleaner", "n", "/ˈvækjuːm ˈkliːnə(r)/", "máy hút bụi")
V(5, "value", "n", "/ˈvæljuː/", "giá trị", family="""
value (v) sb/sth for sth – trân trọng
valuable (a) /ˈvæljəbəl/ – có giá trị cao, quan trọng
valueless (a) /ˈvæljuːləs/ – không có giá trị
invaluable (a) /ɪnˈvæljuəbl/ – vô giá""", notes="value of/to", rn="IPA format tidied")
V(5, "wipe away", "phr v", "/waɪp əˈweɪ/", "tẩy, lau sạch")

# ---------------- UNIT 6 ----------------
# "encourage" is a shared card in Unit 2; "educate / education" is a shared card in Unit 5.
V(6, "Air Force", "n", "/ˈeə fɔːs/", "lực lượng không quân")
V(6, "airline pilot", "n", "/ˈeəlaɪn ˌpaɪlət/", "phi công", notes="aero- (tiền tố) – thuộc hàng không")
V(6, "child marriage", "n", "/ˈtʃaɪld ˌmærɪdʒ/", "tảo hôn")
V(6, "cosmonaut", "n", "/ˈkɒzmənɔːt/", "phi hành gia (Liên Xô / Nga)", family="""
cosmic (a) /ˈkɒzmɪk/ – (thuộc) vũ trụ
cosmos (n) /ˈkɒzmɒs/ – vũ trụ
= astronaut (n) /ˈæstrənɔːt/ – phi hành gia (nói chung / châu Âu)
= taikonaut (n) /ˈtaɪkənɔːt/ – phi hành gia (Trung Quốc)""", rn="IPA was blank for this row: added by Claude – please check")
V(6, "decide", "v", "/dɪˈsaɪd/", "quyết định", family="""
decision (n) /dɪˈsɪʒn/ – sự quyết định, quyết định
decision-making (n) /dɪˈsɪʒn ˌmeɪkɪŋ/ – việc ra quyết định
decisive (a) ≠ indecisive (a) /dɪˈsaɪsɪv/ ≠ /ˌɪndɪˈsaɪsɪv/ – quyết đoán ≠ thiếu quyết đoán""",
  notes="make / reach a decision – đưa ra quyết định")
V(6, "discriminate", "v", "/dɪˈskrɪmɪneɪt/", "phân biệt đối xử (với ai)", family="""
discrimination (n) /dɪˌskrɪmɪˈneɪʃn/ – sự phân biệt đối xử
discriminatory (a) /dɪˈskrɪmɪnətəri/ – mang tính phân biệt đối xử""", notes="discriminate against sb")
V(6, "dream", "n, v", "/driːm/", "giấc mơ, ước mơ; mơ ước (làm) điều gì", notes="dream of/about (doing) sth")
V(6, "equal ≠ unequal", "a", "/ˈiːkwəl/", "bình đẳng, ngang bằng ≠ không bình đẳng", family="""
equally (adv) ≠ unequally (adv) /ˈiːkwəli/ – một cách bình đẳng, như nhau
equality (n) ≠ inequality (n) /iˈkwɒləti/ – sự bình đẳng ≠ sự bất bình đẳng""")
V(6, "Football Association (FA)", "n", "/ˈfʊtbɔːl əˌsəʊsiˈeɪʃn/", "Liên đoàn Bóng đá (Anh)", rn="(n) added")
V(6, "gender equality", "n", "/ˌdʒendər iˈkwɒləti/", "bình đẳng giới")
V(6, "kindergarten", "n", "/ˈkɪndəɡɑːtn/", "trường mẫu giáo", family="kindergarten teacher (n) /ˈkɪndəɡɑːtn ˌtiːtʃə(r)/ – giáo viên mẫu giáo")
V(6, "lead", "v", "/liːd/", "lãnh đạo, dẫn dắt", family="""
leading (a) /ˈliːdɪŋ/ – hàng đầu, dẫn đầu
leader (n) /ˈliːdə(r)/ – người lãnh đạo
leadership (n) /ˈliːdəʃɪp/ – khả năng / vai trò lãnh đạo""")
V(6, "low-paying", "a", "/ˌləʊ ˈpeɪɪŋ/", "trả lương thấp")
V(6, "medical school", "n", "/ˈmedɪkl skuːl/", "trường y", family="""
medical (a) /ˈmedɪkəl/ – (thuộc) y tế, y khoa
medicine (n) /ˈmedəsən/ or /ˈmedsən/ – thuốc; y học""", rn="Meanings of 'medical' and 'medicine' were blank: drafted by Claude – please check")
V(6, "parachute", "v", "/ˈpærəʃuːt/", "nhảy dù", family="parachutist (n) /ˈpærəʃuːtɪst/ – người nhảy dù")
V(6, "secretary", "n", "/ˈsekrətri/", "thư ký")
V(6, "skill", "n", "/skɪl/", "kỹ năng", family="""
skilful (a) /ˈskɪlfl/ – khéo léo
skilled (a) ≠ unskilled (a) /skɪld/ – lành nghề ≠ không có tay nghề""")
V(6, "surgeon", "n", "/ˈsɜːdʒən/", "bác sĩ phẫu thuật", family="surgery (n) /ˈsɜːdʒəri/ – phẫu thuật",
  notes="do/perform/carry out surgery – tiến hành phẫu thuật")
V(6, "treat", "v", "/triːt/", "đối xử; điều trị", family="treatment (n) /ˈtriːtmənt/ – sự đối xử; sự điều trị")
V(6, "trip", "n", "/trɪp/", "chuyến đi", notes="""
trip to
go on / take a trip""")
V(6, "victim", "n", "/ˈvɪktɪm/", "nạn nhân")
V(6, "violent ≠ non-violent", "a", "/ˈvaɪələnt/", "bạo lực ≠ phi bạo lực", family="""
violently (adv) /ˈvaɪələntli/ – một cách bạo lực
violence (n) ≠ non-violence (n) /ˈvaɪələns/ – bạo lực ≠ phi bạo lực
violate (v) /ˈvaɪəleɪt/ – vi phạm, xâm phạm
violation (n) /ˌvaɪəˈleɪʃən/ – sự vi phạm, sự xâm phạm
violator (n) – người vi phạm""", notes="""
violence against
domestic violence /dəˌmestɪk ˈvaɪələns/ – bạo lực gia đình""", rn="IPA column was one line lower than the words: lined up")
