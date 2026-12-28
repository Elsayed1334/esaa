# -*- coding: utf-8 -*-
import json, os

def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))

# ===== es2-17 — agreed-upon procedures (item 9) =====
S = []
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"في مهمة الإجراءات المتفق عليها لا يعطي المهني رأيًا ولا استنتاجًا: ينفّذ إجراءات اتفق عليها مع الأطراف، ويبلغ بالنتائج الواقعية فقط. والمسؤولية عن الاستنتاجات تقع على القارئ الذي يعرف الإجراءات ويعرف ما يستنتجه منها."},
  {"type":"p","t":"ولهذا تكون المهمة مقيدة: لا تُنفَّذ إجراءات لم تُتفق، ولا تُعمَّم النتائج على ما لم يُفحص، ولا تُصاغ بصيغة رأي. وأي كلمة توحي بالضمان تُخرج التقرير من طبيعته."},
  {"type":"table","title":"ما هي وما ليست","head":["هي","ليست"],"rows":[
   ["تقرير بالنتائج الواقعية","رأيًا أو استنتاجًا"],
   ["إجراءات محددة متفق عليها","فحصًا كاملًا"],
   ["مقيدة الاستخدام على الأطراف","صالحًا لكل قارئ"],
   ["توزيعها مقيد عادةً","نشرًا عامًا"]]},
  {"type":"note","t":"قاعدة: التقرير يذكر أن المهمة لم تُعطِ رأيًا، وأن القارئ يستنتج بنفسه. وإسقاط هذه العبارة يحوّل المهمة إلى ضمان مضلل."}],
 "en":[
  {"type":"p","t":"In an agreed-upon procedures engagement the practitioner gives no opinion and no conclusion: they perform procedures agreed with the parties and report factual findings only. Responsibility for drawing conclusions rests with the reader who knows the procedures and what follows from them."},
  {"type":"p","t":"The engagement is therefore constrained: no procedure outside the agreement, no generalizing findings beyond what was tested, and no wording that reads as a view. Any phrase implying assurance takes the report outside its nature."},
  {"type":"table","title":"What it is and is not","head":["It is","It is not"],"rows":[
   ["A report of factual findings","An opinion or a conclusion"],
   ["Specific agreed procedures","A full examination"],
   ["Restricted to the agreeing parties","Available to any reader"],
   ["Usually restricted in distribution","A public publication"]]},
  {"type":"note","t":"The rule: the report states that no opinion is given and that the reader draws their own conclusions. Dropping that sentence turns the engagement into misleading assurance."}]})

S.append({
 "h_ar":"الإجراءات والتقرير","h_en":"Procedures and the report",
 "ar":[
  {"type":"calc","title":"التسلسل","lines":[
   ["١. اتفاق مكتوب على الإجراءات","لا إضافة ولا حذف بعد البدء"],
   ["٢. تنفيذ الإجراءات","بمهارة مهنية"],
   ["٣. وصف النتائج","واقعية بلا تفسير"],
   ["٤. تقرير مقيد","يذكر أنه لا رأي ولا استنتاج"],
   ["٥. توزيع محدد","على الأطراف المعنية"]]},
  {"type":"table","title":"صياغة النتائج","head":["الصياغة الخاطئة","الصياغة الصحيحة"],"rows":[
   ["«الحسابات سليمة»","«تطابق ٤٥ من ٥٠ فاتورة مع سجل الشراء»"],
   ["«لا توجد مخالفات»","«لم نجد مخالفة في العينة المتفق عليها»"],
   ["«الرقابة فعالة»","«نُفِّذت الإجراءات المتفق عليها ولم تظهر استثناءات في العينة»"],
   ["«نوصي بالاعتماد»","لا توصية في هذا النوع من المهام"]]},
  {"type":"p","t":"والمعيار يطلب أن يكون وصف النتائج دقيقًا بما يكفي ليتمكن القارئ من إعادة الحساب: العينة وحجمها والاستثناءات وطبيعة الاختبار. الوصف العام يترك القارئ يبني استنتاجًا لا يدعمه الدليل."},
  {"type":"note","t":"قاعدة: إن طلب العميل رأيًا، فالمهمة ليست إجراءات متفق عليها بل فحص أو مراجعة، وتُغيَّر الشروط قبل البدء لا بعد إصدار التقرير."}],
 "en":[
  {"type":"calc","title":"The sequence","lines":[
   ["1. Written agreement on the procedures","no addition or removal once started"],
   ["2. Perform the procedures","with professional skill"],
   ["3. Describe the findings","factually, without interpretation"],
   ["4. A restricted report","stating that no opinion or conclusion is given"],
   ["5. Specified distribution","to the parties concerned"]]},
  {"type":"table","title":"Wording the findings","head":["The wrong wording","The right wording"],"rows":[
   ["The accounts are sound","45 of 50 invoices agree to the purchase ledger"],
   ["There are no violations","No exception was found in the agreed sample"],
   ["Controls are effective","The agreed procedures found no exceptions in the sample"],
   ["We recommend approval","No recommendation is made in this engagement"]]},
  {"type":"p","t":"The standard requires findings described precisely enough for the reader to recompute: the sample, its size, the exceptions and the nature of the test. A general description leaves the reader drawing a conclusion the evidence does not support."},
  {"type":"note","t":"The rule: where the client asks for an opinion, the engagement is not agreed-upon procedures but an examination or a review, and the terms change before work begins rather than after the report is issued."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"مهمة على حسابات الموردين: الإجراء المتفق عليه فحص ٥٠ فاتورة من أصل ٤٬٠٠٠ فاتورة، ومطابقتها مع أمر الشراء وسجل الاستلام."},
  {"type":"calc","title":"النتائج","lines":[
   ["عدد الفواتير المفحوصة","٥٠"],
   ["مطابقة كاملة","٤٥"],
   ["بلا أمر شراء","٣"],
   ["بلا سجل استلام","٢"],
   ["نسبة الاستثناء = ٥ ÷ ٥٠","١٠٪ من العينة"]]},
  {"type":"calc","title":"ما يجوز وما لا يجوز قوله","lines":[
   ["يجوز: «في ٥ من ٥٠ لم يوجد أمر شراء أو سجل استلام»","—"],
   ["يجوز: «قيمة الفواتير الخمس ١٢٠٬٠٠٠»","—"],
   ["لا يجوز: «الرقابة الداخلية ضعيفة»","استنتاج لا إجراء"],
   ["لا يجوز: «النسبة على كل الموردين ١٠٪»","تعميم خارج العينة"]]},
  {"type":"note","t":"الدرس: الرقم نفسه (١٠٪ من العينة) لا يقول شيئًا عن المجتمع كله. ومن يقرأ التقرير ليستنتج نسبة الخطأ في كل الفواتير يبني على ما لم يُفحص، والتقرير لا يمنحه ذلك."}],
 "en":[
  {"type":"p","t":"An engagement on supplier accounts: the agreed procedure is to examine 50 invoices out of 4,000 and match each to the purchase order and the goods received note."},
  {"type":"calc","title":"The findings","lines":[
   ["Invoices examined","50"],
   ["Fully matched","45"],
   ["With no purchase order","3"],
   ["With no goods received note","2"],
   ["Exception rate, 5 / 50","10% of the sample"]]},
  {"type":"calc","title":"What may and may not be said","lines":[
   ["Permitted: in 5 of 50 there was no purchase order or goods received note","-"],
   ["Permitted: the five invoices total 120,000","-"],
   ["Not permitted: internal control is weak","a conclusion, not a procedure"],
   ["Not permitted: the rate across all suppliers is 10%","generalising beyond the sample"]]},
  {"type":"note","t":"The lesson: the number itself, 10% of the sample, says nothing about the population. A reader who infers the error rate across all invoices builds on what was not tested, and the report does not grant that."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["الإجراءات المتفق عليها: نتائج واقعية بلا رأي.","لا إجراء خارج الاتفاق.","لا تعميم خارج العينة.","التقرير يذكر صراحةً أنه لا رأي ولا استنتاج.","التوزيع مقيد على الأطراف.","الصياغة تسمح للقارئ بإعادة الحساب.","طلب رأي يعني تغيير نوع المهمة قبل البدء.","وصف العينة وحجمها والاستثناءات إلزامي.","لا توصيات في هذا النوع.","الاستنتاج مسؤولية القارئ لا المهني."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["العينة","٥٠"],
   ["مطابقة","٤٥"],
   ["استثناءات","٥"],
   ["نسبة العينة","١٠٪"],
   ["قيمة الاستثناءات","١٢٠٬٠٠٠"]]}],
 "en":[
  {"type":"ul","items":["Agreed-upon procedures report factual findings with no opinion.","No procedure outside the agreement.","No generalizing beyond the sample.","The report states plainly that no opinion or conclusion is given.","Distribution is restricted to the parties.","Wording lets the reader recompute.","A request for an opinion changes the engagement type before work begins.","Describing the sample, its size and the exceptions is required.","No recommendations in this engagement.","Drawing the conclusion is the reader's responsibility."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["The sample","50"],
   ["Matched","45"],
   ["Exceptions","5"],
   ["Sample rate","10%"],
   ["Value of the exceptions","120,000"]]}]})

dump('es2-17', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["الفكرة ببساطة","The idea"],["الإجراءات والتقرير","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"مهام الإجراءات المتفق عليها",
  "sub":"المستوى النهائي · المراجعة — البند ٩ من منهج الجمعية: طبيعة المهمة، وحدود الصياغة، ووصف النتائج الواقعية، بمثال رقمي كامل.",
  "tree":[{"t":"الطبيعة","kids":["بلا رأي","اتفاق مسبق","توزيع مقيد","مسؤولية القارئ"]},
          {"t":"التنفيذ","kids":["الإجراءات","العينة","الاستثناءات","التوثيق"]},
          {"t":"الصياغة","kids":["واقعية","قابلة لإعادة الحساب","بلا توصية"]}],
  "mcq":[
   {"q":"الإجراءات المتفق عليها تعطي:","opts":["نتائج واقعية بلا رأي","رأيًا","ضمانًا مطلقًا","استنتاجًا إيجابيًا"],"a":0,"why":"طبيعتها."},
   {"q":"إجراء خارج الاتفاق:","opts":["لا يُنفَّذ","يُنفَّذ بحرية","مطلوب","اختياري"],"a":0,"why":"حد المهمة."},
   {"q":"التقرير يجب أن يذكر:","opts":["أنه لا رأي ولا استنتاج","الرأي الإيجابي","التوصيات","الضمان"],"a":0,"why":"حماية القارئ."},
   {"q":"٥ استثناءات من ٥٠:","opts":["١٠٪ من العينة","١٠٪ من المجتمع","صفر","٥٠٪"],"a":0,"why":"العينة لا المجتمع."},
   {"q":"التعميم على كل الفواتير:","opts":["غير جائز","جائز","مطلوب","لا يخص"],"a":0,"why":"خارج العينة."},
   {"q":"طلب العميل رأيًا:","opts":["تغيير نوع المهمة قبل البدء","إعطاء رأي بلا عمل","رفض نهائي","لا أثر"],"a":0,"why":"الشروط تتغير مسبقًا."},
   {"q":"التوزيع:","opts":["مقيد على الأطراف","عام","للمنظم فقط","بلا قيود"],"a":0,"why":"طبيعة المهمة."},
   {"q":"وصف النتائج يجب أن يكون:","opts":["قابلًا لإعادة الحساب","عامًا","مختصرًا جدًا","شفهيًا"],"a":0,"why":"دقة الوصف."},
   {"q":"«الرقابة فعالة» في هذا التقرير:","opts":["استنتاج غير جائز","نتيجة واقعية","توصية","إفصاح"],"a":0,"why":"ليس إجراءً."},
   {"q":"لا توجد توصيات لأن:","opts":["المهمة لا تعطي رأيًا","التوصيات ممنوعة قانونًا","العميل رفض","الوقت ضيق"],"a":0,"why":"طبيعة التقرير."},
   {"q":"مسؤولية الاستنتاج:","opts":["القارئ","المهني","المُصدر","المنظم"],"a":0,"why":"حد المهمة."},
   {"q":"قيمة الاستثناءات تُذكر:","opts":["كرقم واقعي","كتقدير","لا تُذكر","كاستنتاج"],"a":0,"why":"واقعية."}]},
 "en":{"title":"Agreed-upon procedures engagements",
  "sub":"Final level · Auditing — syllabus item 9: the nature of the engagement, the limits of wording, and describing factual findings, with a full worked example.",
  "tree":[{"t":"Nature","kids":["No opinion","Prior agreement","Restricted distribution","Reader's responsibility"]},
          {"t":"Execution","kids":["Procedures","The sample","Exceptions","Documentation"]},
          {"t":"Wording","kids":["Factual","Recomputable","No recommendation"]}],
  "mcq":[
   {"q":"Agreed-upon procedures give:","opts":["Factual findings with no opinion","An opinion","Absolute assurance","A positive conclusion"],"a":0,"why":"Its nature."},
   {"q":"A procedure outside the agreement:","opts":["Is not performed","Is performed freely","Is required","Is optional"],"a":0,"why":"The engagement's limit."},
   {"q":"The report must state:","opts":["That no opinion or conclusion is given","A positive opinion","Recommendations","Assurance"],"a":0,"why":"Protecting the reader."},
   {"q":"5 exceptions in 50:","opts":["10% of the sample","10% of the population","Zero","50%"],"a":0,"why":"The sample, not the population."},
   {"q":"Generalising to all invoices is:","opts":["Not permitted","Permitted","Required","Irrelevant"],"a":0,"why":"Beyond the sample."},
   {"q":"A client request for an opinion:","opts":["Changes the engagement type before work starts","Gives an opinion without work","Is refused outright","Has no effect"],"a":0,"why":"Terms change in advance."},
   {"q":"Distribution is:","opts":["Restricted to the parties","Public","To the regulator only","Unrestricted"],"a":0,"why":"The engagement's nature."},
   {"q":"Findings must be:","opts":["Recomputable","General","Very brief","Verbal"],"a":0,"why":"Precision."},
   {"q":"Controls are effective, in this report, is:","opts":["An impermissible conclusion","A factual finding","A recommendation","A disclosure"],"a":0,"why":"It is not a procedure."},
   {"q":"No recommendations are made because:","opts":["The engagement gives no opinion","They are banned by law","The client refused","Time is short"],"a":0,"why":"The report's nature."},
   {"q":"Responsibility for the conclusion rests with:","opts":["The reader","The practitioner","The preparer","The regulator"],"a":0,"why":"The engagement's limit."},
   {"q":"The value of exceptions is stated:","opts":["As a factual figure","As an estimate","Not at all","As a conclusion"],"a":0,"why":"Factual reporting."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ٩: «مهام إجراءات متفق عليها». الشرح والأمثلة والأسئلة من تأليفنا، والمعيار المتعلق بهذه المهام يُقرأ من نصه الرسمي.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 9: agreed-upon procedures engagements. Explanations, examples and questions are ours; the related standard is read from its official text."})

# ===== es2-18 — compilation engagements (item 10) =====
S = []
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"مهمة إعداد القوائم المالية خدمة محاسبية لا تأكيدية: المهني يجمع المعلومات التي قدمتها الإدارة ويعرضها في صورة قوائم، بلا فحص ولا مراجعة ولا ضمان. وهو لا يتحقق من صحة الأرقام بل من اكتمال العرض واتساقه مع المعلومات المقدمة."},
  {"type":"p","t":"والخطر أن يفهم القارئ أن القوائم «مُدقَّقة». ولهذا يكون التقرير صريحًا في نفي أي تأكيد، ويكون على كل صفحة من القوائم إشارة إلى أن المهني لم يفحصها."},
  {"type":"table","title":"الفرق عن المراجعة","head":["الوجه","إعداد القوائم","مراجعة"],"rows":[
   ["طبيعة العمل","تجميع وعرض","فحص أدلة"],
   ["التأكيد","لا شيء","معقول"],
   ["المسؤولية عن الأرقام","الإدارة","الإدارة مع رأي المراجع"],
   ["التقرير","نفي التأكيد","رأي"]]},
  {"type":"note","t":"قاعدة: إن طلب العميل أي درجة من التأكيد، فالمهمة ليست إعدادًا بل مراجعة أو فحص. وقبولها كإعداد مع كلمة «معتمد» في التقرير مخالفة."}],
 "en":[
  {"type":"p","t":"A compilation engagement is an accounting service rather than an assurance one: the practitioner assembles information provided by management and presents it as statements, with no examination, no review and no assurance. They verify the completeness and consistency of the presentation, not the truth of the numbers."},
  {"type":"p","t":"The risk is that a reader takes the statements as audited. The report therefore denies any assurance explicitly, and each page of the statements carries a reference to the fact that the practitioner did not examine them."},
  {"type":"table","title":"Against an audit","head":["Face","A compilation","An audit"],"rows":[
   ["The work","Assembly and presentation","Examination of evidence"],
   ["Assurance","None","Reasonable"],
   ["Responsibility for the numbers","Management","Management, with the auditor's opinion"],
   ["The report","A denial of assurance","An opinion"]]},
  {"type":"note","t":"The rule: where the client wants any degree of assurance, the engagement is a review or an examination rather than a compilation. Accepting it as a compilation while using the word certified in the report is a violation."}]})

S.append({
 "h_ar":"الإجراءات والتقرير","h_en":"Procedures and the report",
 "ar":[
  {"type":"calc","title":"التسلسل","lines":[
   ["١. اتفاق الشروط","خدمة إعداد لا تأكيد"],
   ["٢. الحصول على المعلومات","من الإدارة مع إقرار بها"],
   ["٣. تجميع القوائم","بحسب إطار التقارير المتفق"],
   ["٤. فحص العرض","اكتمال واتساق داخلي"],
   ["٥. إشارة على كل صفحة","«لم تُفحص ولم تُراجَع»"],
   ["٦. تقرير الإعداد","يذكر حدود الخدمة"]]},
  {"type":"table","title":"ما يفعله وما لا يفعله","head":["يفعل","لا يفعل"],"rows":[
   ["يجمع الأرقام كما قدمتها الإدارة","يتحقق من صحتها بأدلة"],
   ["يتأكد من اتساق العرض","يعطي رأيًا"],
   ["يشير إلى الإطار المستخدم","يضمن الاكتمال المطلق"],
   ["يوقع تقرير الإعداد","يشهد على العدالة"]]},
  {"type":"p","t":"والمسؤولية عن الأرقام تبقى على الإدارة: هي التي أعدّت المعلومات وهي التي تعرف النشاط. ودور المهني محاسبي وتقني، وخلط الدورين يجعل التقرير يوحي بمسؤولية ليست له."},
  {"type":"note","t":"قاعدة: أي معلومة تبدو غير متسقة يجب أن تُستفسر ويُوثَّق الجواب. الإعداد لا يعني قبول كل ما يُقدَّم بلا سؤال."}],
 "en":[
  {"type":"calc","title":"The sequence","lines":[
   ["1. Agree the terms","a compilation service, not assurance"],
   ["2. Obtain the information","from management, with their acknowledgement"],
   ["3. Assemble the statements","under the agreed reporting framework"],
   ["4. Review the presentation","completeness and internal consistency"],
   ["5. A reference on every page","not examined and not reviewed"],
   ["6. A compilation report","stating the limits of the service"]]},
  {"type":"table","title":"What is done and not done","head":["Done","Not done"],"rows":[
   ["Assemble the numbers as management provided them","Verify them against evidence"],
   ["Confirm the consistency of presentation","Give an opinion"],
   ["State the framework used","Guarantee absolute completeness"],
   ["Sign the compilation report","Attest to fairness"]]},
  {"type":"p","t":"Responsibility for the numbers stays with management: they prepared the information and they know the business. The practitioner's role is accounting and technical, and blending the two roles makes the report imply a responsibility it does not carry."},
  {"type":"note","t":"The rule: information that looks inconsistent must be queried and the answer documented. Compilation does not mean accepting everything presented without question."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"عميل يقدم ميزان مراجعة بمجاميع متساوية، لكن بند «أرصدة مدينة أخرى» ١٨٠٬٠٠٠ يشمل ٦٥٬٠٠٠ مسحوبة على حساب المالك الشخصي."},
  {"type":"calc","title":"ما يفعله المهني","lines":[
   ["تجميع القوائم من الميزان","بلا تعديل من عنده"],
   ["استفسار عن طبيعة الرصيد","مكتوب وموثق"],
   ["إعادة تصنيفه إن كان سحبًا على المالك","بقرار الإدارة لا بقراره"],
   ["الإشارة في الإفصاح","طبيعة المعاملة والطرف"]]},
  {"type":"calc","title":"ما لا يفعله","lines":[
   ["لا يقول «القوائم عادلة»","لا تأكيد"],
   ["لا يفحص مستندات السحب","لا فحص"],
   ["لا يوقّع كمراجع","دور مختلف"],
   ["لا يحذف البند بلا موافقة","مسؤولية الإدارة"]]},
  {"type":"note","t":"القراءة: الإعداد خدمة نزيهة حين تُفهم حدودها. الاستفسار والتوثيق يمنعان الخطأ، والتقرير يمنع سوء الفهم. أما من يستخدم تقرير إعداد كأنه مراجعة فيبني على ما لم يُقدَّم."}],
 "en":[
  {"type":"p","t":"A client provides a trial balance that balances, but other receivables of 180,000 include 65,000 drawn on the owner's personal account."},
  {"type":"calc","title":"What the practitioner does","lines":[
   ["Assemble the statements from the trial balance","with no adjustment of their own"],
   ["Query the nature of the balance","in writing and documented"],
   ["Reclassify it as a drawing if that is what it is","by management's decision, not theirs"],
   ["Refer to the nature of the transaction in disclosure","the party and the nature"]]},
  {"type":"calc","title":"What the practitioner does not do","lines":[
   ["State that the statements are fairly presented","no assurance"],
   ["Examine the withdrawal documents","no examination"],
   ["Sign as auditor","a different role"],
   ["Remove the item without consent","management's responsibility"]]},
  {"type":"note","t":"The reading: compilation is an honest service once its limits are understood. Querying and documenting prevent error, and the report prevents misunderstanding. Using a compilation report as if it were an audit builds on what was never given."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["الإعداد خدمة محاسبية لا تأكيدية.","لا فحص ولا مراجعة ولا ضمان.","المسؤولية عن الأرقام على الإدارة.","إشارة على كل صفحة بأن القوائم لم تُفحص.","التقرير ينفي التأكيد صراحةً.","العرض يُفحص للاكتمال والاتساق لا للصحة.","الاستفسار عن المعلومات غير المتسقة واجب.","لا تعديل بلا قرار الإدارة.","طلب أي تأكيد يغيّر نوع المهمة.","الإطار المستخدم يُذكر في التقرير."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["أرصدة مدينة أخرى","١٨٠٬٠٠٠"],
   ["منها على حساب المالك","٦٥٬٠٠٠"],
   ["الإجراء","استفسار وتوثيق"],
   ["التأكيد الممنوح","صفر"]]}],
 "en":[
  {"type":"ul","items":["Compilation is an accounting service, not assurance.","No examination, no review, no assurance.","Responsibility for the numbers rests with management.","Every page carries a reference that the statements were not examined.","The report denies assurance explicitly.","Presentation is reviewed for completeness and consistency, not truth.","Inconsistent information must be queried.","No adjustment without management's decision.","A request for assurance changes the engagement type.","The framework used is stated in the report."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Other receivables","180,000"],
   ["Of which on the owner's account","65,000"],
   ["The step taken","query and document"],
   ["Assurance given","none"]]}]})

dump('es2-18', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["الفكرة ببساطة","The idea"],["الإجراءات والتقرير","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"مهام إعداد القوائم المالية",
  "sub":"المستوى النهائي · المراجعة — البند ١٠ من منهج الجمعية: خدمة الإعداد وحدودها، والتقرير النافي للتأكيد، والفرق عن المراجعة، بمثال رقمي.",
  "tree":[{"t":"الطبيعة","kids":["خدمة محاسبية","بلا تأكيد","مسؤولية الإدارة","الحدود"]},
          {"t":"العمل","kids":["التجميع","العرض","الاستفسار","التوثيق"]},
          {"t":"التقرير","kids":["نفي التأكيد","إشارة كل صفحة","الإطار"]}],
  "mcq":[
   {"q":"مهمة الإعداد:","opts":["خدمة محاسبية بلا تأكيد","مراجعة مختصرة","فحص كامل","تأكيد محدود"],"a":0,"why":"طبيعتها."},
   {"q":"المسؤولية عن الأرقام:","opts":["الإدارة","المهني","المنظم","القارئ"],"a":0,"why":"الإدارة أعدّت المعلومات."},
   {"q":"إشارة على كل صفحة:","opts":["لم تُفحص ولم تُراجَع","معتمدة","مدققة","مراجعة"],"a":0,"why":"منع سوء الفهم."},
   {"q":"طلب تأكيد من العميل:","opts":["يغيّر نوع المهمة","يُعطى بلا عمل","يُرفض دائمًا","لا أثر"],"a":0,"why":"الإعداد لا يعطي تأكيدًا."},
   {"q":"العرض يُفحص لـ:","opts":["الاكتمال والاتساق","الصحة القطعية","الربحية","السيولة"],"a":0,"why":"حدود الخدمة."},
   {"q":"معلومة غير متسقة:","opts":["تُستفسر وتُوثَّق","تُقبل","تُحذف","تُهمل"],"a":0,"why":"مسؤولية مهنية."},
   {"q":"تعديل بند:","opts":["بقرار الإدارة","بقرار المهني","لا يُعدَّل","بقرار المنظم"],"a":0,"why":"مسؤولية الإدارة."},
   {"q":"١٨٠٬٠٠٠ منها ٦٥٬٠٠٠ على المالك:","opts":["تُستفسر ويُوثَّق الجواب","تُحذف","تُهمل","تُخفى"],"a":0,"why":"المعاملة مع طرف ذي علاقة."},
   {"q":"الإطار المستخدم:","opts":["يُذكر في التقرير","لا يُذكر","سري","اختياري"],"a":0,"why":"شفافية."},
   {"q":"«القوائم عادلة» في تقرير الإعداد:","opts":["غير جائزة","جائزة","مطلوبة","مستحسنة"],"a":0,"why":"نفي التأكيد."},
   {"q":"الاستفسار والتوثيق:","opts":["يمنعان الخطأ","يُلغيان الخدمة","يمنحان تأكيدًا","غير لازمين"],"a":0,"why":"ممارسة سليمة."},
   {"q":"الإعداد يشمل فحص المستندات:","opts":["لا","نعم","عند الطلب","دائمًا"],"a":0,"why":"لا فحص."}]},
 "en":{"title":"Compilation engagements",
  "sub":"Final level · Auditing — syllabus item 10: the compilation service and its limits, the report denying assurance, and the difference from an audit, with a worked example.",
  "tree":[{"t":"Nature","kids":["An accounting service","No assurance","Management's responsibility","The limits"]},
          {"t":"The work","kids":["Assembly","Presentation","Querying","Documentation"]},
          {"t":"The report","kids":["Denial of assurance","A reference on each page","The framework"]}],
  "mcq":[
   {"q":"A compilation engagement is:","opts":["An accounting service with no assurance","A short audit","A full examination","Limited assurance"],"a":0,"why":"Its nature."},
   {"q":"Responsibility for the numbers rests with:","opts":["Management","The practitioner","The regulator","The reader"],"a":0,"why":"Management prepared the information."},
   {"q":"Every page carries a reference that:","opts":["They were not examined or reviewed","They are certified","They are audited","They are reviewed"],"a":0,"why":"Preventing misunderstanding."},
   {"q":"A client request for assurance:","opts":["Changes the engagement type","Is met without work","Is always refused","Has no effect"],"a":0,"why":"Compilation gives none."},
   {"q":"Presentation is reviewed for:","opts":["Completeness and consistency","Absolute truth","Profitability","Liquidity"],"a":0,"why":"The service's limits."},
   {"q":"Inconsistent information is:","opts":["Queried and documented","Accepted","Deleted","Ignored"],"a":0,"why":"A professional duty."},
   {"q":"An item is adjusted:","opts":["By management's decision","By the practitioner's decision","Never","By the regulator"],"a":0,"why":"Management's responsibility."},
   {"q":"180,000 including 65,000 on the owner's account:","opts":["Is queried and the answer documented","Is deleted","Is ignored","Is hidden"],"a":0,"why":"A related-party transaction."},
   {"q":"The framework used is:","opts":["Stated in the report","Not stated","Confidential","Optional"],"a":0,"why":"Transparency."},
   {"q":"The statements are fairly presented, in a compilation report, is:","opts":["Not permissible","Permissible","Required","Advisable"],"a":0,"why":"Assurance is denied."},
   {"q":"Querying and documenting:","opts":["Prevent error","Cancel the service","Give assurance","Are unnecessary"],"a":0,"why":"Sound practice."},
   {"q":"Compilation includes examining documents:","opts":["No","Yes","On request","Always"],"a":0,"why":"No examination."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ١٠: «مهام إعداد قوائم مالية». الشرح والأمثلة والأسئلة من تأليفنا، والمعيار المتعلق بمهام الإعداد يُقرأ من نصه الرسمي.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 10: compilation engagements. Explanations, examples and questions are ours; the related standard is read from its official text."})
