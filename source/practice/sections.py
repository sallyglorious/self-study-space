# Practice sections and tips (Vietnamese), following the teacher's Question Design Guide and her review notes (18 Dec).
# Numbering on the site: I–XI. Her guide's VII + VIII are combined (VI); closest/opposite moved under Reading (VIII).
# Old guide number -> site number (used by build_practice.py):
GUIDE_TO_SITE = {'I': 'I', 'II': 'II', 'III': 'VIII', 'IV': 'III', 'V': 'IV', 'VI': 'V', 'VII': 'VI', 'VIII': 'VI',
                 'IX': 'VII', 'X': 'IX', 'XI': 'X', 'XII': 'XI'}

SECTIONS = [
    dict(id="I", group="Listening comprehension", title="Listening comprehension",
         instr="Listen to the recording and answer the questions.", level=""),
    dict(id="II", group="Use of English", title="Vocabulary, collocations and grammar",
         instr="Mark the letter A, B, C, or D to indicate the correct answer to each of the following sentences.", level=""),
    dict(id="III", group="Word form", title="Word form: multiple choice",
         instr="Mark the letter A, B, C, or D to indicate the correct answer to each of the following sentences.", level=""),
    dict(id="IV", group="Word form", title="Word form: write the word",
         instr="Complete the sentences using the correct form of the words in brackets.", level=""),
    dict(id="V", group="Sentence arrangement", title="Sentence arrangement",
         instr="Mark the letter A, B, C or D to indicate the best arrangement of utterances or sentences to make a meaningful exchange or text.", level="B1–B2"),
    dict(id="VI", group="Reading", title="Grammar & vocabulary cloze",
         instr="Read the text and mark the letter A, B, C, or D to indicate the correct answer to each of the numbered blanks.", level="B1–B1+"),
    dict(id="VII", group="Reading", title="Cloze reading",
         instr="Read the passage and mark the letter A, B, C, or D to indicate the option that best fits each of the numbered blanks.", level="B2"),
    dict(id="VIII", group="Reading", title="Closest/opposite meaning",
         instr="Mark the letter A, B, C, or D to indicate the word(s) CLOSEST/OPPOSITE in meaning to the underlined word(s).", level=""),
    dict(id="IX", group="Reading", tipsOnly=True, title="Informational reading comprehension",
         instr="Read the passage and mark the letter A, B, C, or D to indicate the best answer to each of the following questions.", level="B1+"),
    dict(id="X", group="Reading", tipsOnly=True, title="Academic reading comprehension",
         instr="Read the passage and mark the letter A, B, C, or D to indicate the best answer to each of the following questions.", level="B2"),
    dict(id="XI", group="Writing", title="Sentence transformation",
         instr="Complete the second sentence so that it means the same as the first.", level=""),
]

# A tip line is a string, or [line, [sub-lines]].
# by = "teacher" (her tip file or her review notes), "claude" (drafted by Claude), "teacher+claude".
# refs = reference pages opened from a button (see refs.py): formword, idioms.
def P(key, name, how, watch=(), by="teacher", refs=(), note=""):
    return dict(key=key, name=name, how=list(how), watch=list(watch), by=by, refs=list(refs), note=note)

CLOSEST = P("closest", "Closest/OPPOSITE in meaning",
    ["Khoanh ngay chữ CLOSEST hoặc OPPOSITE trong câu hỏi để lát nữa làm bài không bị quên.",
     "Đoán sắc thái (tích cực / tiêu cực) của từ được gạch dưới trong câu chứa nó. Có thể đọc 1–2 câu trước và sau nó để có cơ sở xác định.",
     ["Đoán nghĩa của từ dựa trên một số phụ tố thường gặp như sau:", [
       "Nghĩa tích cực: *pro-* (ủng hộ, tiến về phía trước), *super-* (vượt trội, xuất sắc), *-ful* (dồi dào, có đầy đủ tính chất)…",
       "Nghĩa tiêu cực: *un-/in-/im-/il-/ir-/dis-/non-* (không, trái ngược), *mis-* (sai lầm), *mal-* (xấu, tệ hại), *de-* (giảm xuống), *anti-/contra-/counter-* (chống lại)…"]],
     "Check bằng cách ghép phương án vừa chọn vào chỗ trống xem có hợp lý với ngữ cảnh không."],
    ["Một số từ có hậu tố *-less* hoặc tiền tố *in-* nhưng lại mang nghĩa cực kỳ tích cực, ví dụ: *flawless* (không tì vết = hoàn hảo), *fearless* (không sợ hãi = dũng cảm), *priceless/invaluable* (vô giá = cực kỳ quý giá)."],
    note="Dùng chung cho VIII, IX và X")

TIPS = {
 "I": dict(tests="Multiple choice · True/False · Fill in the blank", refs=[], general=[
    "Đọc lướt câu hỏi, gạch dưới keywords (tính từ / trạng từ, danh từ riêng…).",
    "Chú ý thì, thời gian của câu hỏi.",
    "Nghe – hiểu ý của cả câu, thay vì chăm chăm bắt keywords.",
    "Khi miss một câu rồi thì tập trung nghe từ nhận diện của câu tiếp theo, tránh hoang mang mà bỏ lỡ nguyên bài.",
    "Nếu đang nghe mà cảm thấy bản thân chọn sai, đừng bôi xoá (mất thời gian), lấy bút chì gạch ngang để kịp nghe ý kế tiếp, lát có thời gian check lại."],
  parts=[
  P("mcq", "Multiple choice",
    ["Đọc trước 4 phương án và xem chúng **khác nhau ở điểm nào** (thời gian, địa điểm, con số…).",
     "Nghe ý của cả câu, không chọn chỉ vì nghe thấy một từ giống trong phương án."],
    ["Cả 4 phương án có thể đều được nhắc đến. Đáp án là thông tin **cuối cùng / được xác nhận**."], by="claude"),
  P("tf", "True/False",
    ["Đối chiếu **ý nghĩa** (paraphrase), không bắt từ giống hệt."],
    ["Cẩn thận với các từ phủ định hoặc tuyệt đối: *never, only, all, not*."]),
  P("gap", "Fill in the blank",
    ["Đoán trước loại từ cần điền (danh, động, tính từ hay con số…).",
     "Nghe kỹ xem có *-s/-es* không, có nhầm lẫn giữa 8 (/eɪt/), H (/eɪtʃ/), A (/eɪ/) không…"],
    ["Kiểm tra chính tả ngay sau khi băng đọc xong."]),
 ]),
 "II": dict(tests="Vocabulary & collocations · Grammar", refs=[], general=[], parts=[
  P("vocab", "Vocabulary & collocations",
    ["Ưu tiên học theo cụm thay vì các từ đơn lẻ.",
     "Luôn gắn động từ / tính từ với danh từ hoặc giới từ đi kèm (ví dụ: *battery life, storage space, suitable for, apply to*).",
     "Luôn đọc kỹ ngữ cảnh để xem đáp án cần mang nghĩa tích cực / tiêu cực, chủ động / bị động, danh từ chỉ vật / người / khái niệm trừu tượng…"]),
  P("grammar", "Grammar",
    ["Câu hỏi về thì: xác định dấu hiệu nhận biết và chức năng của câu. *Tránh chủ quan chỉ dựa vào mỗi dấu hiệu mà dễ bị mắc bẫy, nhưng cũng đừng suy nghĩ quá sâu xa.*",
     "Câu hỏi về bare infinitives (V0), full infinitives (to V0), gerunds (Ving): cần thuộc kỹ các từ. Đối với những từ vừa đi được với to V0 và Ving, cần xem xét kỹ nghĩa của câu."],
    ["Chú ý hòa hợp chủ – vị: Các đại từ bất định (*everyone, someone, each, neither*) và cụm *the number of* + N số nhiều luôn chia động từ **số ít**."]),
 ]),
 "III": dict(tests="Word form – multiple choice", refs=["formword"], general=[], parts=[
  P("wf", "Word form – multiple choice",
    ["**Bước 1 – Chốt từ loại theo vị trí:** Dựa vào từ đứng ngay trước và sau chỗ trống (ví dụ: *mạo từ + Adv + Adj + N*; *S + V + Adv*; *giới từ + N/V-ing*).",
     "**Bước 2 – Loại trừ theo hậu tố:** Nhận diện nhanh hậu tố quen thuộc (*-tion/-ment/-ness* → N; *-ive/-ous/-able/-ful* → Adj; *-ly* → Adv; *-ize/-ate/-en* → V)."],
    ["Danh từ chỉ người ≠ chỉ vật: *inventor* (nhà phát minh) ≠ *invention* (phát minh)."], by="teacher+claude"),
 ]),
 "IV": dict(tests="Word form – write the word", refs=["formword"], general=[], parts=[
  P("wf", "Word form – write the word",
    ["**Kiểm tra 3 lớp trước khi viết:** (1) Đúng từ loại chưa? (2) Nghĩa khẳng định hay **phủ định** (cần thêm *un-, in-, im-, dis-* không)? (3) Nếu là danh từ có cần **số nhiều -s/-es** không, hoặc tính từ có cần **so sánh** không?"],
    ["Chú ý chính tả khi đổi dạng: *decide → decision*, *pronounce → pronunciation*, *happy → happily*, *able → ability*."], by="teacher+claude"),
 ]),
 "V": dict(tests="Formal letter/email · Short/long conversation · Short expository paragraph", refs=[], general=[], parts=[
  P("letter", "Formal letter/email",
    ["Bám đúng khung chuẩn: *Lời chào → Lý do viết thư / Thông báo tin chính → Chi tiết (lợi ích, điều kiện, hạn chót) → Hướng dẫn liên hệ / Lời kêu gọi hành động → Lời kết*."]),
  P("conv", "Short/long conversation",
    ["Tìm câu mở đầu (chào hỏi, nêu vấn đề hoặc đặt câu hỏi).",
     "Ghép chặt theo cặp **Hỏi – Đáp** hoặc **Đề nghị – Phản hồi**, chú ý các từ nối đáp lời (*Why do you say so?, The thing is…*)."]),
  P("para", "Short expository paragraph",
    ["Tìm câu chủ đề (khái quát nhất, không bắt đầu bằng *This, These, However, Therefore*).",
     "Nối các câu sau theo mạch **Nguyên nhân → Giải pháp → Kết quả** hoặc **Khái quát → Chi tiết**…"],
    ["Nếu đang nói về chi tiết sự kiện thì phải mô tả cho hết rồi mới được chuyển sang ý khác (VD: về lợi ích). Không phải cứ thấy *Moreover, Furthermore*… là mặc định chuyển ý mà không cần xem xét nội dung.",
     "Không phải lúc nào đoạn cũng đủ các bước nêu trên, nhưng về cơ bản cần hiểu flow của bài.",
     "Không phải cứ *All in all* là câu cuối, đúng trong đa số trường hợp, tuy nhiên vẫn cần xem nội dung câu đó là gì, có phù hợp để kết bài không."]),
 ]),
 "VI": dict(tests="Core grammar · Vocabulary · Word forms · Phrase structure · Collocation / look-alike noun · Phrasal verb · Look-alike verb · Quantifiers & subject–verb agreement",
  refs=[], general=[], parts=[
  P("grammar", "Core grammar",
    [["Nắm vững các cấu trúc ngữ pháp sau (bao gồm nhưng không giới hạn):", [
       "Mệnh đề quan hệ: *who/whom/which/that/where/when*… thay thế từ gì.",
       "Rút gọn mệnh đề quan hệ: chủ động dùng *Ving*, bị động dùng *V3/Ved*.",
       "Chức năng của các từ FANBOYS: bổ sung ý, tương phản, nguyên nhân, kết quả…"]]]),
  P("vocab", "Vocabulary",
    ["Học theo phrases/collocations.",
     "Trật tự tính từ OSAShCOMP, compound noun, collective nouns…",
     "Sự khác nhau giữa các từ dễ gây nhầm lẫn, ví dụ *audience – spectator*…",
     "Danh từ đứng sau những chữ này là số ít hay số nhiều: *either / every / all / other / the other / others*…",
     "Đọc kỹ ngữ cảnh."]),
  P("wordform", "Word forms",
    ["Xác định vị trí (làm động từ chính sau chủ ngữ hay làm tính từ bổ nghĩa cho danh từ) rồi chọn đúng dạng từ."], refs=["formword"]),
  P("nounphrase", "Phrase structure: noun phrase / word order",
    ["Xếp ngược từ phải sang trái: **danh từ chính đứng cuối**, các từ chỉ chức năng / tính chất đứng trước (ví dụ: *a portable charging device*)."]),
  P("prep", "Phrase structure: prepositional phrase & to + V-ing",
    ["Phân biệt *Because/Although + S + V* với *Due to / Despite + N/V-ing*."],
    ["Cẩn thận cụm có *to* là giới từ (*be dedicated to, look forward to*) thì theo sau là **V-ing**."]),
  P("colloc", "Collocation & look-alike noun",
    ["Đọc cả cụm cố định xung quanh chỗ trống (ví dụ: *put emphasis on, in good condition, give a hand*). Không dịch rời từng từ."]),
  P("phrasal", "Phrasal verb",
    ["Bám vào **tân ngữ đứng ngay sau** để đoán hành động (ví dụ: *quần áo cũ* → *sort out*, *màn hình* → *wipe away*)."]),
  P("lookverb", "Look-alike verb in context",
    ["So sánh đối tượng tác động phía sau động từ (ví dụ: *protect* + *da nhạy cảm*, khác với *provide/promote/produce*)."]),
  P("sva", "Quantifiers & subject–verb agreement",
    ["Kiểm tra danh từ sau chỗ trống (số ít, số nhiều hay không đếm được) để chọn *either/neither/both/other*.",
     "Chia động từ số ít với *everyone, each*."]),
 ]),
 "VII": dict(tests="Grammar · Full-sentence cohesion / semantic contrast", refs=[], general=[], parts=[
  P("grammar", "Grammar",
    [["Nắm vững các cấu trúc ngữ pháp sau (bao gồm nhưng không giới hạn):", [
       "Mệnh đề quan hệ: *who/whom/which/that/where/when*… thay thế từ gì.",
       "Rút gọn mệnh đề quan hệ: chủ động dùng *Ving*, bị động dùng *V3/Ved*."]]]),
  P("cohesion", "Full-sentence cohesion & semantic contrast",
    ["Đọc kỹ **câu ngay trước và ngay sau** chỗ trống.",
     "Câu cần điền phải nối khớp đại từ quy chiếu (*This, Such, That*) với danh từ phía trước, và phản ánh đúng hướng ý (thuận chiều dùng bổ sung / kết quả; ngược chiều dùng *However, By contrast*)."]),
 ]),
 "VIII": dict(tests="Closest meaning · Opposite meaning", refs=[], general=[], parts=[CLOSEST]),
 "IX": dict(tests="Writer's purpose · Closest/opposite · Reference · Paraphrase · TRUE/NOT · Which paragraph", refs=[], general=[
    "Mới vào không đọc bài ngay. Đọc câu hỏi trước, gạch chân keywords (số đoạn, từ in đậm / gạch chân).",
    "Đọc câu nào làm câu đó, không gạch keywords một lần như Listening sẽ bị rối.",
    "Có thể làm trước những câu mình tự tin hoặc biết chỗ xác định đáp án (như câu CLOSEST/OPPOSITE, reference…). Những câu phức tạp hơn (như câu main idea, true/false…) thì cần đọc kỹ."],
  parts=[
  P("main", "Writer's purpose (In paragraph…, the writer is…)",
    ["Đọc câu đầu và câu cuối đoạn đó để chốt thái độ / hành động (*warning, explaining, comparing, illustrating*)."]),
  CLOSEST,
  P("ref", "Reference (refers to)",
    ["Đọc ngược câu liền trước, chọn danh từ **cùng số ít / số nhiều** với đại từ rồi thay thử vào câu kiểm tra độ mượt."]),
  P("para", "Paraphrasing the underlined sentence",
    ["Tách câu gốc thành 3 phần S – V – O. Xem nghĩa từng thành phần, rồi nghĩa cả câu.",
     "Đọc kỹ các phương án và gạch dưới keywords.",
     "Gạch dưới keywords để tìm từ đồng nghĩa, cách paraphrase.",
     "Sau khi chọn xong, check xem nghĩa của phương án với câu hỏi có giống nhau không."],
    ["Cẩn thận, đôi khi câu có các từ được paraphrase tưởng giống nhưng lại mang sắc thái đối lập.",
     "Loại ngay đáp án thiếu ý, bịa thêm ý, hoặc đảo ngược nguyên nhân – kết quả."]),
  P("detail", "Details: TRUE / NOT agree",
    ["Đọc kỹ các phương án và gạch dưới keywords.",
     "Gạch dưới keywords để tìm từ đồng nghĩa, cách paraphrase."],
    ["Cảnh giác với từ mang tính tuyệt đối (*always, never, only, all*)."]),
  P("which", "Which paragraph (In which paragraph does the writer mention… / provide examples…)",
    ["Gạch dưới keywords để tìm từ đồng nghĩa, cách paraphrase.",
     "Câu hỏi tìm ví dụ thường đi kèm tín hiệu *such as, for example, including* hoặc một chuỗi danh từ cụ thể liệt kê sau khái niệm chung."]),
 ]),
 "X": dict(tests="Inference · Sentence insertion · Paragraph summary · Best title (+ the 8-question types)", refs=[], general=[
    "Dùng toàn bộ kỹ năng của bài 8 câu cho các câu chi tiết, từ vựng, quy chiếu, paraphrase, và tập trung xử lý 4 dạng nâng cao bên dưới."],
  parts=[
  P("infer", "Inference (inferred / conclusion / NOT implied)",
    ["Đáp án đúng là ý rút ra hợp lý từ thông tin bài đọc, không copy nguyên văn và không suy diễn quá xa.",
     "Với câu *NOT implied*, loại trừ 3 ý có căn cứ rõ trong bài."]),
  P("insert", "Sentence insertion (Where does the following sentence best fit?)",
    ["Tìm **từ nối** (*However, Therefore*…) và **danh từ quy chiếu** (*Such hidden costs, This shift*) trong câu đề bài cho.",
     "Đặt thử vào [I]–[IV] sao cho mạch ý trước – giữa – sau liền lạc."]),
  P("summary", "Paragraph summary (best summarises paragraph…)",
    ["Chọn câu bao quát được ý chính cả đoạn (thường gộp từ câu chủ đề + kết luận nhỏ)."],
    ["Bỏ qua đáp án chỉ nói về một ví dụ phụ."]),
  P("title", "Best title",
    ["Làm **cuối cùng** sau khi hiểu hết bài."],
    ["Tiêu đề chuẩn phải bao trùm toàn bài – không quá hẹp (chỉ nói 1 đoạn) và không quá rộng (vượt phạm vi bài viết)."]),
 ]),
 "XI": dict(tests="Grammar structures · Collocations, idioms & phrasal verbs (with a key word)", refs=[], general=[], parts=[
  P("grammar", "Grammar structures",
    [["Các dạng cần ôn:", [
       "past simple ↔ present perfect",
       "bare infinitives / full infinitives / gerunds",
       "compound sentences",
       "past simple – past continuous (with *when/while*)"]],
     "Phải giữ nguyên thì (trừ dạng past simple ↔ present perfect), giữ nguyên nghĩa câu gốc.",
     "Xem kỹ thành phần nào trong câu cần bỏ để tránh dư thừa, lặp ý."]),
  P("idiom", "Collocations, idioms & phrasal verbs (key word)",
    ["Từ IN HOA cho biết cụm cần dùng: CAUGHT → *catch on*.",
     "Dùng đúng từ gợi ý, **không đổi dạng**; phần còn lại của câu giữ gần như nguyên."],
    ["Nghĩ theo nghĩa: *become popular* → *catch on* · *think of* → *come up with* · *consider* → *take sth into account* · *suddenly have an idea* → *hit on*."],
    by="claude", refs=["idioms"]),
 ]),
}

# The 10-question passage uses every skill of the 8-question passage too (teacher's note).
for _p in TIPS["IX"]["parts"]:
    if _p["key"] in ("closest", "ref", "para", "detail"):
        TIPS["X"]["parts"].append(dict(_p, shared=True))
