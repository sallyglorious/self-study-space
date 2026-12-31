# Grammar notes, Units 2-6. One entry = one section of a topic.
# Mini-markup used in "content":
#   - text      bullet            * text   compact list (shown in columns)
#   | a | b |   table row (first row = header)
#   E.g.: ...   example           → ...    follow-on example / result
#   > text      highlighted note  `...`    formula      **...** bold
#   any other line = paragraph

GRAMMAR = []

def G(unit, topic, heading, content, level="Standard", rn=""):
    GRAMMAR.append(dict(unit=unit, units=[unit], topic=topic, heading=heading,
                        content=content.strip("\n"), level=level, review=rn))

# ---------------- UNIT 2 ----------------
T = "Future simple and near future"
G(2, T, "Structure", """
| | Future simple (tương lai đơn) | Near future (tương lai gần) |
| (+) | `S + will + V0…` | `S + am/is/are + going to + V0…` |
| (–) | `S + won't + V0…` | `S + am/is/are + not + going to + V0…` |
| (?) | `(Wh) + will + S + V0…?` | `(Wh) + am/is/are + S + going to + V0…?` |
> I, we có thể đi với **shall**.
""")
G(2, T, "Use: future simple (will)", """
- Plans made **at the moment of speaking** (dự định ngay trong lúc nói)
E.g.: The floor looks dirty. I **will help** you clean it.
- Predictions based on what we **think** or **believe** about the future (dự đoán dựa trên phán đoán, niềm tin)
E.g.: I think our team **will win** this game.
""")
G(2, T, "Use: near future (be going to)", """
- Plans made **before the moment of speaking** (ý định, kế hoạch đã dự tính trước)
E.g.: We're **going to go** on a holiday next month.
- Predictions based on what we **see** or **know** about the future (dự đoán có cơ sở, bằng chứng)
E.g.: Look at these dark clouds! I think it's **going to rain**.
""")
T = "Passive voice"
G(2, T, "From active to passive", """
`(A): S(A) + V + O`
`(P): S(P) + be V3/ed + (by O)`
> The object of the active sentence becomes the subject of the passive sentence; the verb becomes **be + V3/ed**.
- Word order: `S + be + V3/ed + (adv of manner) + (adv of place) + (by O) + (adv of time)`
""", rn="Diagram on page 5 rewritten as two formula lines")
G(2, T, "Rules to remember", """
- Nếu S(A) là people / someone / somebody / no one / nobody hoặc đại từ nhân xưng (I / you / we / they / he / she / it), ta **bỏ "by O"**.
- Nếu S(A) là no one / nobody, ta **thêm "not"** vào động từ bị động.
E.g.: No one cleaned the board after the last lesson finished.
→ The board **was not cleaned** after the last lesson finished.
- Với **động từ có 2 tân ngữ** (e.g., give, send, offer, provide), nếu O(thing) trở thành chủ ngữ, ta cần **thêm giới từ** (thường là to hoặc for) trước O(person).
E.g.: She gave me a lovely present for my birthday.
→ I **was given** a lovely present for my birthday.
→ A lovely present **was given to** me for my birthday.
""", rn="Empty bullet on page 5 removed")
G(2, T, "Passive forms by tense", """
| Tense | Active | Passive |
| Present simple | `S + V0/s/es` | `S + am/is/are + (not) + V3/ed` |
| Present continuous | `S + am/is/are + Ving` | `S + am/is/are + (not) + being + V3/ed` |
| Past simple | `S + V2/ed` | `S + was/were + (not) + V3/ed` |
| Past continuous | `S + was/were + Ving` | `S + was/were + (not) + being + V3/ed` |
| Future simple | `S + will + V0` | `S + will + (not) + be + V3/ed` |
| Near future | `S + am/is/are + going to + V0` | `S + am/is/are + (not) + going to + be + V3/ed` |
| Modal verb | `S + modal verb + V0` | `S + modal verb + (not) + be + V3/ed` |
""", rn="Row 4 said 'present continuous' twice: changed to 'past continuous'; Vbare written as V0 to match your other notes; '(not)' added to modal row")

# ---------------- UNIT 3 ----------------
T = "Compound sentences"
G(3, T, "Coordinating conjunctions: FANBOYS", """
A compound sentence consists of two or more **independent clauses** joined by a **coordinating conjunction** (liên từ) – **FANBOYS**.
- **For**: to introduce a reason or cause
E.g.: She brought an umbrella, **for** the sky was darkening.
- **And**: to add one item to another, showing addition
E.g.: I like pop **and** jazz.
- **Nor**: to present an alternative negative idea
E.g.: I don't like jump-scare horror movies, **nor** do I enjoy predictable rom-coms.
- **But**: to introduce contrast or opposition
E.g.: The special effects were absolutely stunning, **but** the plot was poorly written.
- **Or**: to present a choice or alternative
E.g.: What would you like to watch tonight, sci-fi series **or** a live comedy?
- **Yet**: to introduce a contrasting idea, similar to "but", often implying surprise
E.g.: The solution was simple **yet** effective.
- **So**: to indicate a result or consequence
E.g.: It suddenly started raining, **so** the show had to be called off.
> A comma usually comes **before** the conjunction when it joins two clauses.
""", rn=("Typos fixed ('a coordinating conjunctions', 'to presents'). PLEASE CHECK: the And, Or and Yet examples join words, "
         "not two clauses, so they are not compound sentences. Suggested: 'I like pop, and my brother loves jazz.' / "
         "'We can watch a sci-fi series, or we can go to a live comedy show.' / 'The solution was simple, yet it worked perfectly.' "
         "The last note line was added by Claude."))
T = "To-infinitives and bare infinitives"
G(3, T, "Verbs + to V0", """
* afford (đủ khả năng)
* agree (đồng ý)
* appear (xuất hiện)
* arrange (sắp xếp)
* decide (quyết định)
* demand (yêu cầu)
* deserve (xứng đáng)
* expect (mong đợi)
* fail (thất bại)
* hesitate (do dự)
* hope (hi vọng)
* learn (học)
* manage (xoay sở)
* mean (ý định)
* need (cần)
* offer (đề nghị)
* plan (lên kế hoạch)
* prepare (chuẩn bị)
* pretend (giả vờ)
* promise (hứa)
* refuse (từ chối)
* seem (dường như)
* threaten (đe doạ)
* volunteer (tình nguyện)
* wait (đợi)
* want (muốn)
* wish (mong)
* would like (muốn)
* would love (yêu thích)
E.g.: Maria **decided to continue** her education after a gap year.
E.g.: He **manages to fix** his daughter's bicycle.
E.g.: That film **deserves to win** an award.
E.g.: She **learned to play** the acoustic guitar.
""", rn="Title typo fixed (INFITIVES)")
G(3, T, "Verbs + O + to V0", """
* advise (khuyên)
* allow (cho phép)
* ask (yêu cầu)
* challenge (thách thức)
* convince (thuyết phục)
* dare (dám)
* encourage (khuyến khích)
* expect (mong đợi)
* force (buộc)
* hire (thuê)
* invite (mời)
* permit (cho phép)
* persuade (thuyết phục)
* remind (nhắc nhở)
* require (đòi hỏi)
* teach (dạy)
* tell (bảo)
* urge (thúc giục)
* want (muốn)
* warn (cảnh cáo, báo trước)
E.g.: I **asked him to turn** up the music volume.
E.g.: I've **warned you** many times **not to leave** the front door unlocked.
E.g.: How many times have I **told you not to play** football in the street?
E.g.: His parents **encourage him to take** part in the competition.
""", rn="Verbs put in A–Z order")
G(3, T, "Verbs + O + V0", """
- `make + O + V0`: khiến/bắt ai đó làm gì
E.g.: The sad ending **made the audience cry**.
- `help + O + to V0 / V0`: giúp đỡ ai đó làm gì
E.g.: The subtitles **helped me understand** the fast dialogue.
- `let + O + V0`: để cho ai đó làm gì
E.g.: Her parents **let her borrow** the family car for the weekend.
- `see / hear / smell / feel / notice / watch + O + V0`: nhìn thấy/nghe thấy/… ai đó làm gì (chứng kiến toàn bộ quá trình)
E.g.: I **heard the massive crowd cheer** for the band.
""")
G(3, T, "More structures with to V0 and V0", """
- `to / in order to / so as to + V0` (mục đích)
- `it takes sb + time + to V0`
- `be about to V0 = be going to V0`
- `how / when / where / what / who / whether + to V0`
- `find it + adj + to V0`
- `the first / second / third … / last / only + to V0`
- `modal verb (can / may / should / had better …) + V0`
""", rn="From the list under the phrase table on page 3")

# ---------------- UNIT 4 ----------------
T = "Past simple and past continuous"
G(4, T, "Signs", """
**Past simple**
* yesterday
* last week/month/year…
* … ago
* in + (khoảng thời gian trong quá khứ)
* in the past
* once upon a time
* when/while
**Past continuous**
* at + giờ / at this time yesterday…
* all yesterday morning/afternoon
* when/while
""", rn="Title typo fixed (CONTINOUS)")
G(4, T, "Structure", """
| | Past simple | Past continuous |
| (+) | `S + V2/ed…` | `S + was/were + Ving + (O)…` |
| (–) | `S + didn't + V0…` | `S + wasn't/weren't + Ving + (O)…` |
| (?) | `(Wh) + did + S + V0…?` | `(Wh) + was/were + S + Ving + (O)…?` |
> **To be** in the past simple: `S + was/were…` · `S + wasn't/weren't…` · `(Wh) + was/were + S…?`
""")
G(4, T, "Use", """
**Past simple**
- actions completed in the past
- past routines, past factual states
- interrupting action, shorter action
- consecutive actions (one after another)
- [storytelling] main sequential events
**Past continuous**
- actions in progress or unfinished at a specific time in the past
- repeated annoying past actions
- longer action
- parallel actions (at the same time)
- [storytelling] background atmosphere
""")
G(4, T, "With when and while", """
`When + S1 + V2/ed…, S2 + was/were + Ving…`
E.g.: When I **arrived**, my family **was having** dinner.
`While + S1 + was/were + Ving…, S2 + V2/ed…`
E.g.: While we **were cleaning** the beach, it **started** to rain.
""", rn="Second formula had S1 twice: changed to S2. Examples added by Claude")
T = "Inversion with past tenses"
G(4, T, "So, such, little, not until, at no point, not only", """
- **So**: `So + adv + did + S + V0 + that…`
E.g.: So quickly **did he run** that nobody caught him.
- `So + adj + was + S + that…`
E.g.: So quick **was he** that nobody caught him.
- **Such**: `Such + was + noun phrase + that…`
E.g.: Such **was his anger** that he left immediately.
- **Little / Hardly / Rarely**: `Little / Hardly / Rarely + did + S + V0…`
E.g.: Little **did she know** the answer.
- **Not until**: `Not until + time + did + S + V0…`
E.g.: Not until yesterday **did I see** him.
- `Not until + S1 + V2/ed + did + S2 + V0…`
E.g.: Not until he arrived **did we start** the meeting.
- **At no point / At no time**: `At no point/time + did + S + V0…`
E.g.: At no point **did she complain**.
- **Not only … but also**: `Not only + did + S1 + V0, but + S2 + also + V2/ed…`
E.g.: Not only **did he lose** his keys, but he also missed the bus.
""", level="Advanced", rn="Labelled 'advanced' in your file")
G(4, T, "Inversion in conditional type 2", """
- `Were + S + noun/adj…, S + would + V0…`
E.g.: **Were I** a billionaire, I would open a bakery.
- `Were + S + to V0…, S + would + V0…`
E.g.: **Were they to leave** now, they would arrive on time.
- `Were it not for + noun phrase/V-ing…, S + would + V0…`
E.g.: **Were it not for** the rain, we would go for a walk.
> Were it not for… = If it weren't for… = Without…
""", level="Advanced", rn="Labelled 'advanced' in your file")

# ---------------- UNIT 5 ----------------
T = "Present perfect"
G(5, T, "Signs", """
* just (vừa mới)
* already (rồi)
* yet (chưa)
* recently (mới đây)
* lately (gần đây)
* never … before
* the first/second/… time
* several times
* since + mốc thời gian
* for + khoảng thời gian
""")
G(5, T, "Structure", """
`(+) S + has/have + V3/ed…`
`(–) S + hasn't/haven't + V3/ed…`
`(?) (Wh) + has/have + S + V3/ed…?`
""")
G(5, T, "Use", """
- happened in the past but is still true/important now, or its impact lasts until now
- started in the past and is still happening now
- was completed in the very recent past
""")
G(5, T, "Past simple ↔ present perfect", """
**Pattern 1: stopped / last**
`S + stopped + Ving… + in/on/at/ago/when…`
`= S + last + V2/ed… + in/on/at/ago/when…`
`= The last time + S + V2/ed… + was + in/on/at/ago/when…`
`= It is / It has been + (time) + since + S + last + V2/ed…`
`⇒ S + haven't/hasn't + V3/ed… + since/for + (time)`
E.g.: I last saw him two years ago. → I **haven't seen** him **for** two years.
**Pattern 2: began / started**
`S + began/started + to V0/Ving… + in/on/at/ago/when…`
`⇒ S + have/has + V3/ed… + since/for + (time)`
`⇒ S + first + V2/ed…`
E.g.: She started learning English five years ago. → She **has learned** English **for** five years.
**Pattern 3: the first time**
`It's / This is + the first time + S + have/has + V3/ed…`
`⇒ S + have/has + never/not + V3/ed… + before.`
E.g.: This is the first time I have used a 3D printer. → I **have never used** a 3D printer **before**.
""", rn="Split into 3 patterns with headings; the three examples were added by Claude")
T = "Gerunds and to-infinitives"
G(5, T, "Gerunds (Ving)", """
- Act as the **subject/object** of a sentence ⇒ chung chung, thực tế, đã trải nghiệm
E.g.: **Staying** updated on current trends is a must in this tech-driven world.
E.g.: I find **volunteering** very rewarding as it helps me make more friends.
- Follow **prepositions**: in/on/at…, look forward to, be/get used to, …
- Follow these **structures**:
* It's (not) worth… – (không) đáng
* It's no use/good… – vô ích, không có ích
* In addition to / Besides…
* can't help… – không thể nhịn được, không thể ngừng làm gì
* can't bear / can't stand… – không thể chịu đựng
- Follow these **verbs**:
* admit (thừa nhận)
* allow (cho phép)
* avoid (tránh)
* consider (xem xét)
* deny (phủ nhận)
* detest (ghét)
* dislike (không thích)
* don't mind (không phiền)
* enjoy (thích)
* finish (hoàn thành)
* mind (phiền)
* miss (bỏ lỡ)
* permit (cho phép)
* postpone (trì hoãn)
* practise (thực hành)
* quit (từ bỏ)
* recommend (đề nghị)
* risk (mạo hiểm)
* suggest (gợi ý)
""", rn="Verbs put in A–Z order")
G(5, T, "To-infinitives (to V0)", """
- Act as the **subject** of a sentence
E.g.: **To pass** the upcoming exam requires at least 3 hours of study every day. → mục tiêu
E.g.: "**To be** or not **to be**, that is the question." (Shakespeare, Hamlet 3.1.56) → văn chương, châm ngôn
E.g.: **To hesitate** now is **to lose** the opportunity. → cấu trúc song hành
- **Give opinion**: `It's (not) + adj + to V0…` / `I + think/thought/believe/find + it + adj + to V0…`
E.g.: It's fascinating **to learn** a new language.
- Show **purpose**
E.g.: The main aim of this machine is **to help** people save time doing housework.
- Follow **the first/second/last…**, **the only**, superlatives
E.g.: Neil Armstrong was the first man **to walk** on the moon.
E.g.: Marie Curie is the only female scientist **to win** two Nobel Prizes.
- Follow **wh-words**: who, what, when, how…
E.g.: I don't know how **to operate** this machine.
- In these structures:
* `S + be/V + too + adj/adv + to V0…`
* `S + be/V + (not) + adj/adv + enough + to V0…`
* `S + (not) + V + enough + N + to V0…`
- Follow these **verbs**:
* afford (đủ khả năng)
* agree (đồng ý)
* appear (xuất hiện)
* arrange (sắp xếp)
* decide (quyết định)
* demand (yêu cầu)
* deserve (xứng đáng)
* expect (mong đợi)
* fail (thất bại)
* hesitate (do dự)
* hope (hi vọng)
* learn (học)
* manage (xoay sở)
* mean (ý định)
* need (cần)
* offer (đề nghị)
* plan (lên kế hoạch)
* prepare (chuẩn bị)
* pretend (giả vờ)
* promise (hứa)
* refuse (từ chối)
* seem (dường như)
* threaten (đe doạ)
* volunteer (tình nguyện)
* wait (đợi)
* want (muốn)
* wish (mong)
* would like (muốn)
* would love (yêu thích)
* would prefer (thích hơn)
""", rn="'(thích hơn)' added to 'would prefer'")
G(5, T, "Notes", """
- `help + (to) V0`
- `like / love / hate + Ving / to V0`
- `see / hear / watch / notice / feel… + O + Ving`: chứng kiến một phần (khi hành động đang diễn ra)
- `see / hear / watch / notice / feel… + O + V0`: chứng kiến toàn bộ từ đầu đến cuối
E.g.: As I walked past the music room, I heard her **singing** a beautiful song.
E.g.: I went to the concert last night and heard her **sing** my favourite song from start to finish.
""")
G(5, T, "Verbs that change meaning", """
| Verb | + Ving | + to V0 |
| stop | dừng hẳn, chấm dứt hành động hoặc thói quen | dừng để chuyển sang việc khác |
| remember / forget | nhớ/quên đã làm gì | nhớ/quên phải làm gì |
| regret | hối hận vì đã làm | lấy làm tiếc khi phải thông báo một tin xấu |
| try | thử, trải nghiệm | cố gắng, nỗ lực |
| mean | đồng nghĩa là | có ý định làm gì |
| continue / go on | tiếp tục việc đang làm | tiếp tục bằng cách chuyển sang việc mới (sau khi đã xong việc trước đó) |
""", rn="Your list rewritten as a table")
G(5, T, "Different sentence structures", """
- `allow / permit / advise / recommend / encourage… + Ving`
- `allow / permit / advise / recommend / encourage… + O + to V0`
E.g.: The company **encourages recycling**.
E.g.: My parents **encourage me to study** abroad.
- `need / want / require + to V0`: nghĩa chủ động
- `need / want / require + Ving`: nghĩa bị động (= need / want / require + to be V3/ed)
E.g.: I **need to wash** my car.
E.g.: My car **needs washing**. (= needs to be washed)
""")

# ---------------- UNIT 6 ----------------
T = "Passive voice with modals"
G(6, T, "Modals and their uses", """
| Modal | Use | Example |
| **can / could** | ability, possibility | Women **can be trained** as pilots. |
| **may / might** | possibility | More women **may be elected** this year. |
| **must / have to** | obligation, responsibility | Helmets **must be worn** on motorbikes. |
| **need to** | necessity | Everyone's voice **needs to be heard**. |
| **should / ought to / shall** | advice | Housework **should be shared** equally. |
| **will / would** | future | More schools **will be built** for girls. |
""", rn="Hexagon diagram on page 1 rewritten as a table")
G(6, T, "From active to passive", """
`(A): S(A) + modal + V0 + O`
`(P): S(P) + modal + be + V3/ed + (by O)`
E.g.: The students **must water** the plants.
→ The plants **must be watered** by the students.
- Order of adverbs: `S + modal + be + V3/ed + (adv of manner) + (adv of place) + (by O) + (adv of time)`
E.g.: The plants must be watered **carefully in the garden by the students every day**.
""", rn="Diagram on page 2 rewritten as formula lines; V1 written as V0 to match your other notes")
G(6, T, "Negative forms", """
`S + negative modal + be + V3/ed`
| Modal | Negative form | Meaning |
| **can, could** | cannot / can't, couldn't | not able, not possible |
| **may, might** | may not, might not | possibly not |
| **will, would** | will not / won't, wouldn't | not going to happen |
| **should, ought to** | shouldn't, ought not to | giving advice: not a good idea |
| **shall** | shall not | asking for advice or suggestions (use with I, we) |
| **must** | mustn't | not allowed (internal: the speaker decides) |
| **have to** | don't / doesn't / didn't have to (present: don't / doesn't, past: didn't) | no obligation, optional (external: laws, schedules, bosses, situations) |
| **need to** | needn't, don't / doesn't / didn't need to (present: don't / doesn't, past: didn't) | not necessary |
""")
G(6, T, "Rules to remember", """
- Nếu S(A) là people / someone / somebody / no one / nobody hoặc đại từ nhân xưng (I / you / we / they / he / she / it), ta **bỏ "by O"**.
- Nếu S(A) là no one / nobody, ta **thêm "not"** vào động từ bị động.
E.g.: No one should treat girls unfairly.
→ Girls **should not be treated** unfairly.
- Với **động từ có 2 tân ngữ** (e.g., give, send, offer, provide…), nếu O(thing) trở thành chủ ngữ, ta cần **thêm giới từ** (thường là to hoặc for) trước O(person).
E.g.: Companies must offer women equal pay.
→ Equal pay **must be offered to** women by companies.
→ Women **must be offered** equal pay by companies.
""")
G(6, T, "Common phrases and their modals", """
| Common phrases | Corresponding modals |
| `It is possible to + V0` `be able to + V0` `be capable of + Ving` | can / could |
| `Perhaps…,` `Maybe…,` `It is possible that…` | may / might / could |
| `It is necessary to + V0` `be required/obliged to + V0` `It is mandatory/compulsory + to V0` | must / have to |
| `It is necessary to + V0` | need to |
| `It is not necessary to + V0` `There is no need to + V0` | don't have to / needn't |
| `It is a good idea to + V0` `It is advisable to + V0` `be supposed to + V0` `had better + V0` | should / ought to |
""", rn="'needn't to' corrected to 'needn't' (needn't + V0, no 'to')")
