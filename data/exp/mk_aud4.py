# -*- coding: utf-8 -*-
import json, os

def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))

# ===== es2-19 — expectation gap (item 11) =====
S = []
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"فجوة التوقعات هي المسافة بين ما يعتقد الجمهور أن المراجع يفعله وما يفعله فعلًا. والجمهور يظن أن المراجع يضمن عدم الغش وعدم الفشل، والمراجع يعطي تأكيدًا معقولًا لا ضمانًا مطلقًا، ويبحث عن تحريف جوهري لا عن كل خطأ."},
  {"type":"p","t":"والفجوة ليست خطأً في المعيار ولا في الجمهور وحده: جزء منها «فجوة معقولة» لأن التوقعات غير واقعية، وجزء منها «فجوة أداء» لأن الممارسة أحيانًا تقصّر عن المعيار. والفرق بين الجزأين هو ما يحدد العلاج."},
  {"type":"table","title":"مكونات الفجوة","head":["المكوّن","المعنى","العلاج"],"rows":[
   ["فجوة التوقعات المعقولة","الجمهور يطلب ما لا يستطيع التدقيق تقديمه","تعليم وإفصاح عن حدود التأكيد"],
   ["فجوة الأداء","الممارسة أقل من المعيار","رقابة جودة وتدريب"],
   ["فجوة المعلومات","التقرير غير مفهوم","تقارير أوضح بلغة مفهومة"]]},
  {"type":"note","t":"قاعدة: الفشل في اكتشاف غش ليس بالضرورة إهمالًا. المعيار يطلب العناية المهنية في التخطيط والتنفيذ، لا ضمان الاكتشاف. ومن يساوي بينهما يخلط بين نتيجة العمل وجودته."}],
 "en":[
  {"type":"p","t":"The expectation gap is the distance between what the public believes an auditor does and what the auditor actually does. The public assumes the auditor guarantees against fraud and failure, while the auditor gives reasonable assurance rather than absolute assurance and looks for material misstatement rather than every error."},
  {"type":"p","t":"The gap is neither a fault in the standard nor the public's alone: part is a reasonable gap because expectations are unrealistic, and part is a performance gap because practice sometimes falls short of the standard. Separating the two decides the remedy."},
  {"type":"table","title":"The components","head":["Component","Meaning","Remedy"],"rows":[
   ["A reasonable expectation gap","The public asks what an audit cannot deliver","Education and disclosure of the limits of assurance"],
   ["A performance gap","Practice below the standard","Quality control and training"],
   ["An information gap","The report is not understood","Clearer reports in plain language"]]},
  {"note":"","type":"note","t":"The rule: a failure to detect fraud is not automatically negligence. The standard requires professional care in planning and performance, not a guarantee of detection. Equating the two confuses the outcome with the quality of the work."}]})

S.append({
 "h_ar":"الفرق بين الإهمال والفشل","h_en":"Negligence and failure",
 "ar":[
  {"type":"table","title":"ما يُعدّ إهمالًا","head":["الموقف","الحكم"],"rows":[
   ["تجاهل مؤشرات خطر واضحة","إهمال"],
   ["عدم تنفيذ إجراء مطلوب بالمعيار","إهمال"],
   ["إغفال إجراء لضيق الوقت","إهمال"],
   ["اكتشاف تحريف مستتر بعناية معقولة","ليس إهمالًا"],
   ["غش مُحكم بلا مؤشرات","ليس إهمالًا بالضرورة"],
   ["إخفاء المراجع لضعف في عمله","مخالفة أخلاقية أيضًا"]]},
  {"type":"p","t":"والمعيار يطلب «العناية المهنية» وهي مفهوم مرن يُقاس بما يفعله مراجع كفء في الظروف نفسها. ولهذا يكون الدفاع الحقيقي هو التوثيق: من يستطيع أن يُظهر ما فعله ولماذا يكون في موقف أقوى ممن يعتمد على حسن النية."},
  {"type":"calc","title":"اختبار الجودة","lines":[
   ["هل خطط العمل بحسب المخاطر؟","—"],
   ["هل نفّذ إجراءات كافية على البنود الجوهرية؟","—"],
   ["هل قيّم الأدلة بموضوعية؟","—"],
   ["هل وثّق القرارات؟","—"]]},
  {"type":"note","t":"قاعدة: القاضي لا يسأل «هل اكتُشف الغش؟» بل «هل فعل المراجع ما يفعله مراجع كفء؟». والتوثيق هو ما يجيب على السؤال الثاني."}],
 "en":[
  {"type":"table","title":"What counts as negligence","head":["Situation","The finding"],"rows":[
   ["Ignoring clear risk indicators","Negligence"],
   ["Not performing a procedure the standard requires","Negligence"],
   ["Skipping work for time pressure","Negligence"],
   ["Missing a concealed misstatement with reasonable care","Not negligence"],
   ["A sophisticated fraud with no indicators","Not necessarily negligence"],
   ["Concealing a weakness in the work","Also an ethical violation"]]},
  {"type":"p","t":"The standard requires professional care, a flexible concept measured by what a competent auditor does in the same circumstances. The real defence is therefore documentation: whoever can show what they did and why stands stronger than one relying on good faith."},
  {"type":"calc","title":"A quality test","lines":[
   ["Was the work planned by risk?","-"],
   ["Were sufficient procedures performed on material items?","-"],
   ["Was the evidence evaluated objectively?","-"],
   ["Were the decisions documented?","-"]]},
  {"type":"note","t":"The rule: the court does not ask whether the fraud was found but whether the auditor did what a competent auditor does. Documentation answers the second question."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"شركة بها تحريف ٤ ملايين في المخزون من إجمالي ٢٠٠ مليون أصول، والأهمية النسبية المخططة ٣ ملايين. التحريف جوهري، لكنه مستتر بمستندات مزوّرة."},
  {"type":"calc","title":"الحساب","lines":[
   ["نسبة التحريف إلى الأصول = ٤ ÷ ٢٠٠","٢٪"],
   ["الأهمية النسبية ٣ ملايين","التحريف يتجاوزها"],
   ["العينة المطلوبة على المخزون","بحسب المخاطرة المقيَّمة"],
   ["تزوير المستندات","يقلل احتمال الاكتشاف حتى مع عناية سليمة"]]},
  {"type":"calc","title":"تقييم المسؤولية","lines":[
   ["هل وُجدت مؤشرات خطر قبل الاكتشاف؟","إن نعم فالإهمال محتمل"],
   ["هل نُفِّذت الإجراءات المطلوبة؟","إن نعم فالفشل ليس إهمالًا"],
   ["هل وُثِّق العمل؟","دليل الدفاع"],
   ["النتيجة","الحكم على الجودة لا على النتيجة"]]},
  {"type":"note","t":"القراءة: رقم ٤ ملايين يتجاوز الأهمية النسبية، لكنه لا يثبت إهمالًا. المسألة كلها في المؤشرات والإجراءات والتوثيق — وهذه هي فجوة التوقعات في صورتها العملية."}],
 "en":[
  {"type":"p","t":"A company with a 4 million misstatement in inventory out of 200 million of assets, and planned materiality of 3 million. The misstatement is material, but concealed by forged documents."},
  {"type":"calc","title":"The arithmetic","lines":[
   ["The misstatement as a share of assets, 4 / 200","2%"],
   ["Materiality of 3 million","the misstatement exceeds it"],
   ["The sample required on inventory","by the assessed risk"],
   ["Forged documents","reduce the chance of detection even with sound care"]]},
  {"type":"calc","title":"Assessing responsibility","lines":[
   ["Were there risk indicators before detection?","if so, negligence is possible"],
   ["Were the required procedures performed?","if so, the failure is not negligence"],
   ["Was the work documented?","the evidence of defence"],
   ["The result","judging quality, not outcome"]]},
  {"type":"note","t":"The reading: 4 million exceeds materiality but does not prove negligence. Everything turns on indicators, procedures and documentation, which is the expectation gap in its practical form."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["الفجوة بين توقع الجمهور وعمل المراجع.","ثلاثة مكونات: توقعات معقولة، أداء، معلومات.","التأكيد معقول لا مطلق.","المراجع يبحث عن تحريف جوهري لا عن كل خطأ.","فشل الاكتشاف ليس إهمالًا بالضرورة.","العناية المهنية تُقاس بمعيار المراجع الكفء.","التوثيق هو دليل الجودة.","تجاهل مؤشر خطر إهمال.","إغفال إجراء لضيق الوقت إهمال.","تقارير أوضح تعالج فجوة المعلومات."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["التحريف","٤ ملايين"],
   ["الأصول","٢٠٠ مليون"],
   ["النسبة","٢٪"],
   ["الأهمية النسبية","٣ ملايين"]]}],
 "en":[
  {"type":"ul","items":["The gap between public expectation and the auditor's work.","Three components: reasonable expectations, performance, information.","Assurance is reasonable, not absolute.","The auditor looks for material misstatement, not every error.","A failure to detect is not automatically negligence.","Professional care is measured against a competent auditor.","Documentation is the evidence of quality.","Ignoring a risk indicator is negligence.","Skipping a procedure for time pressure is negligence.","Clearer reports close the information gap."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["The misstatement","4 million"],
   ["Assets","200 million"],
   ["The share","2%"],
   ["Materiality","3 million"]]}]})

dump('es2-19', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["الفكرة ببساطة","The idea"],["الإهمال والفشل","Negligence"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"فجوة التوقعات ومسؤولية المراجع",
  "sub":"المستوى النهائي · المراجعة — البند ١١ من منهج الجمعية: مكونات الفجوة، والفرق بين الإهمال وفشل الاكتشاف، والتوثيق كدليل جودة، بمثال رقمي.",
  "tree":[{"t":"الفجوة","kids":["توقعات معقولة","أداء","معلومات","العلاج"]},
          {"t":"المسؤولية","kids":["العناية المهنية","الإهمال","الغش","التوثيق"]},
          {"t":"التقييم","kids":["المؤشرات","الإجراءات","الأدلة","الحكم"]}],
  "mcq":[
   {"q":"فجوة التوقعات:","opts":["بين توقع الجمهور وعمل المراجع","بين الأرباح والقوائم","بين المدير والمراجع","بين قانونين"],"a":0,"why":"تعريفها."},
   {"q":"التأكيد الذي يعطيه المراجع:","opts":["معقول لا مطلق","مطلق","صفر","محدود دائمًا"],"a":0,"why":"طبيعة المراجعة."},
   {"q":"المراجع يبحث عن:","opts":["تحريف جوهري","كل خطأ","كل غش","كل مخالفة"],"a":0,"why":"حدود العمل."},
   {"q":"فشل الاكتشاف:","opts":["ليس إهمالًا بالضرورة","إهمال دائمًا","مخالفة أخلاقية","جريمة"],"a":0,"why":"الجودة لا النتيجة."},
   {"q":"تجاهل مؤشر خطر:","opts":["إهمال","لا أثر","مقبول","مطلوب"],"a":0,"why":"إخلال بالعناية."},
   {"q":"فجوة الأداء تعني:","opts":["الممارسة أقل من المعيار","الجمهور مخطئ","المعيار ناقص","لا وجود لها"],"a":0,"why":"مكون من مكوناتها."},
   {"q":"فجوة المعلومات تعالج بـ:","opts":["تقارير أوضح","زيادة الرسوم","تقليل العمل","تغيير المعيار"],"a":0,"why":"الوضوح."},
   {"q":"٤ ملايين من ٢٠٠ مليون:","opts":["٢٪","٤٪","٠٫٤٪","٢٠٪"],"a":0,"why":"النسبة."},
   {"q":"تحريف يتجاوز الأهمية النسبية:","opts":["جوهري","غير جوهري","لا معنى له","يُهمل"],"a":0,"why":"تعريف الجوهرية."},
   {"q":"دليل جودة العمل:","opts":["التوثيق","السمعة","عدد العملاء","الربح"],"a":0,"why":"ما يمكن إثباته."},
   {"q":"إغفال إجراء لضيق الوقت:","opts":["إهمال","مبرر","لا أثر","مطلوب"],"a":0,"why":"لا يبرر الإخلال."},
   {"q":"تزوير المستندات:","opts":["يقلل احتمال الاكتشاف حتى مع عناية سليمة","يزيد الاكتشاف","لا أثر","يلغي المراجعة"],"a":0,"why":"طبيعة الغش."}]},
 "en":{"title":"The expectation gap and the auditor's responsibility",
  "sub":"Final level · Auditing — syllabus item 11: the components of the gap, the difference between negligence and a failure to detect, and documentation as evidence of quality, with a worked example.",
  "tree":[{"t":"The gap","kids":["Reasonable expectations","Performance","Information","Remedies"]},
          {"t":"Responsibility","kids":["Professional care","Negligence","Fraud","Documentation"]},
          {"t":"Assessment","kids":["Indicators","Procedures","Evidence","Judgment"]}],
  "mcq":[
   {"q":"The expectation gap is between:","opts":["Public expectation and the auditor's work","Profit and the statements","The director and the auditor","Two laws"],"a":0,"why":"Its definition."},
   {"q":"The assurance an auditor gives is:","opts":["Reasonable, not absolute","Absolute","None","Always limited"],"a":0,"why":"The nature of an audit."},
   {"q":"The auditor looks for:","opts":["Material misstatement","Every error","Every fraud","Every breach"],"a":0,"why":"The limits of the work."},
   {"q":"A failure to detect is:","opts":["Not necessarily negligence","Always negligence","An ethical breach","A crime"],"a":0,"why":"Quality, not outcome."},
   {"q":"Ignoring a risk indicator is:","opts":["Negligence","Harmless","Acceptable","Required"],"a":0,"why":"A breach of care."},
   {"q":"A performance gap means:","opts":["Practice below the standard","The public is wrong","The standard is weak","It does not exist"],"a":0,"why":"One component."},
   {"q":"The information gap is closed by:","opts":["Clearer reports","Higher fees","Less work","A new standard"],"a":0,"why":"Clarity."},
   {"q":"4 million out of 200 million is:","opts":["2%","4%","0.4%","20%"],"a":0,"why":"The share."},
   {"q":"A misstatement above materiality is:","opts":["Material","Immaterial","Meaningless","Ignored"],"a":0,"why":"The definition."},
   {"q":"The evidence of quality is:","opts":["Documentation","Reputation","Client count","Profit"],"a":0,"why":"What can be shown."},
   {"q":"Skipping a procedure for time pressure is:","opts":["Negligence","Justified","Harmless","Required"],"a":0,"why":"Pressure does not justify it."},
   {"q":"Forged documents:","opts":["Reduce the chance of detection even with sound care","Increase detection","Have no effect","Cancel the audit"],"a":0,"why":"The nature of fraud."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ١١: «فجوة التوقعات». الشرح والأمثلة والأسئلة من تأليفنا، ومعايير المراجعة المتعلقة بمسؤولية المراجع تُقرأ من نصها الرسمي.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 11: the expectation gap. Explanations, examples and questions are ours; the auditing standards on the auditor's responsibility are read from their official texts."})

# ===== es2-20 — IT environment (item 12) =====
S = []
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"المراجعة في بيئة التشغيل الإلكتروني لا تغيّر هدف المراجعة، بل تغيّر وسائلها: البيانات في نظام، والرقابة على النظام جزء من المخاطرة، والأدلة قد تكون ملفات لا أوراقًا. والسؤال نفسه يبقى: هل القوائم صحيحة؟"},
  {"type":"p","t":"والخطر الجديد أن الخطأ قد يكون منهجيًا لا فرديًا: إعداد خاطئ في النظام يكرر الخطأ في كل معاملة، فتصبح العينة أقل فائدة ويصبح فحص الإعدادات والرقابة العامة أهم من فحص البنود."},
  {"type":"table","title":"ما يتغير","head":["الوجه","الأثر"],"rows":[
   ["الأدلة","ملفات وسجلات إلكترونية تحتاج ضبطًا"],
   ["العينة","أقل فائدة مع خطأ منهجي"],
   ["الرقابة","رقابة عامة على النظام ورقابة تطبيقية"],
   ["الاختبار","اختبار الإعدادات والتقارير الآلية"]]},
  {"type":"note","t":"قاعدة: في النظام الإلكتروني، الرقابة العامة تسبق اختبار التفاصيل. من يفحص ألف معاملة بنظام إعداده خاطئ يفحص ألف خطأ متكرر لا ألف حالة مستقلة."}],
 "en":[
  {"type":"p","t":"Auditing in an IT environment does not change the objective but the means: data sits in a system, controls over the system are part of the risk, and evidence may be files rather than paper. The question stays the same: are the statements right?"},
  {"type":"p","t":"The new risk is that an error may be systematic rather than individual: a wrong configuration repeats the error in every transaction, which makes sampling less useful and the testing of settings and general controls more important than testing items."},
  {"type":"table","title":"What changes","head":["Face","Effect"],"rows":[
   ["Evidence","electronic files and logs needing integrity"],
   ["Sampling","less useful where an error is systematic"],
   ["Controls","general controls over the system and application controls"],
   ["Testing","testing settings and automated reports"]]},
  {"type":"note","t":"The rule: in an IT system, general controls come before detail testing. Someone who tests a thousand transactions on a wrongly configured system tests a thousand repeats of one error, not a thousand independent cases."}]})

S.append({
 "h_ar":"الإجراءات","h_en":"The procedures",
 "ar":[
  {"type":"calc","title":"التسلسل","lines":[
   ["١. فهم النظام وتدفق المعاملات","من الإدخال إلى التقرير"],
   ["٢. فحص الرقابة العامة","الوصول والتغيير والنسخ الاحتياطي"],
   ["٣. فحص الرقابة التطبيقية","التحقق من المدخلات والمطابقة"],
   ["٤. اختبار الإعدادات","قواعد الحساب والترحيل"],
   ["٥. اختبار التقارير الآلية","مطابقة التقرير مع البيانات"],
   ["٦. إجراءات بديلة عند ضعف الرقابة","فحص أوسع أو بيانات مستقلة"]]},
  {"type":"table","title":"مخاطر البيئة","head":["الخطر","المثال"],"rows":[
   ["وصول غير مصرح","تعديل بيانات بلا سجل"],
   ["تغيير غير مراقب","تعديل إعداد بلا اختبار"],
   ["فقدان بيانات","نسخ احتياطي غير مُختبر"],
   ["تداخل واجبات","من يُدخل هو من يوافق"],
   ["اعتماد على تقرير آلي","تقرير غير مطابق للبيانات"]]},
  {"type":"p","t":"والتدقيق بمساعدة الحاسب ليس رفاهية: استخراج كل المعاملات وفحصها بالكامل قد يكون أسهل من سحب عينة، ويحوّل السؤال من «هل العينة تمثل؟» إلى «هل القاعدة مطبقة على الكل؟»."},
  {"type":"note","t":"قاعدة: إذا لم تكن الرقابة العامة موثوقة، فلا يمكن الاعتماد على التقارير الآلية كدليل. والاعتماد على تقرير بلا فحص مصدره أشهر خطأ في هذه البيئة."}],
 "en":[
  {"type":"calc","title":"The sequence","lines":[
   ["1. Understand the system and the transaction flow","from input to report"],
   ["2. Test general controls","access, change management, backups"],
   ["3. Test application controls","input validation and reconciliation"],
   ["4. Test settings","calculation and posting rules"],
   ["5. Test automated reports","agreeing the report to the data"],
   ["6. Alternative procedures where controls are weak","wider testing or independent data"]]},
  {"type":"table","title":"The environment's risks","head":["Risk","Example"],"rows":[
   ["Unauthorized access","data changed with no log"],
   ["Unmonitored change","a setting altered with no testing"],
   ["Data loss","an untested backup"],
   ["Segregation failure","the same person enters and approves"],
   ["Reliance on an automated report","a report that does not match the data"]]},
  {"type":"p","t":"Computer-assisted auditing is not a luxury: extracting and testing every transaction can be easier than drawing a sample, and it moves the question from whether the sample represents to whether the rule was applied to everything."},
  {"type":"note","t":"The rule: where general controls are unreliable, automated reports cannot be used as evidence. Relying on a report without testing its source is the commonest error in this environment."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"شركة تسجل ٤٠٠٬٠٠٠ معاملة بيع سنويًا. المراجع سحب عينة ٦٠ معاملة فوجد ٥ أخطاء سعر (٨٫٣٪). وبفحص إعداد جدول الأسعار وجد قاعدة قديمة مطبقة على مجموعة منتجات."},
  {"type":"calc","title":"من العينة إلى السبب","lines":[
   ["أخطاء العينة = ٥ من ٦٠","٨٫٣٪"],
   ["التقدير على المجتمع بلا فحص السبب","مضلل"],
   ["فحص الإعداد كشف قاعدة سعرية قديمة","خطأ منهجي"],
   ["عدد المعاملات المتأثرة بالقاعدة","٢٨٬٠٠٠"]]},
  {"type":"calc","title":"الأثر","lines":[
   ["فرق السعر ٢٪ على ٢٨٬٠٠٠ معاملة بقيمة متوسطة ٥٠٠","٢٨٠٬٠٠٠ تحريف محتمل"],
   ["مقارنة بالأهمية النسبية","بحسب ما يحدده المراجع"],
   ["الإجراء الصحيح","توسيع الفحص على كل المعاملات المتأثرة"],
   ["الاعتماد على العينة وحدها","يقلل التقدير ولا يكشف السبب"]]},
  {"type":"note","t":"القراءة: العينة قالت ٨٫٣٪، والإعداد قال السبب والحجم. الفرق بين ٥ أخطاء و٢٨٬٠٠٠ معاملة هو الفرق بين مراجعة تفحص البنود ومراجعة تفهم النظام."}],
 "en":[
  {"type":"p","t":"A company records 400,000 sales transactions a year. The auditor drew a sample of 60 and found 5 pricing errors, 8.3%. Testing the price table settings revealed an old rule still applied to a product group."},
  {"type":"calc","title":"From the sample to the cause","lines":[
   ["Sample errors, 5 of 60","8.3%"],
   ["Extrapolating with no look at the cause","misleading"],
   ["The settings test found an outdated pricing rule","a systematic error"],
   ["Transactions affected by the rule","28,000"]]},
  {"type":"calc","title":"The effect","lines":[
   ["A 2% price gap on 28,000 transactions averaging 500","a likely misstatement of 280,000"],
   ["Against materiality","as the auditor sets it"],
   ["The right step","extend testing to every affected transaction"],
   ["Relying on the sample alone","understates it and misses the cause"]]},
  {"type":"note","t":"The reading: the sample said 8.3%, and the settings said the cause and the size. The distance between 5 errors and 28,000 transactions is the distance between auditing items and understanding the system."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["الهدف لا يتغير، الوسائل تتغير.","الخطأ المنهجي يكرر نفسه في كل معاملة.","الرقابة العامة تسبق اختبار التفاصيل.","الرقابة العامة: وصول، تغيير، نسخ احتياطي.","الرقابة التطبيقية: تحقق ومطابقة.","الاعتماد على تقرير آلي يحتاج فحص مصدره.","التدقيق بمساعدة الحاسب يفحص الكل لا العينة.","تداخل الواجبات خطر في كل نظام.","ضعف الرقابة العامة يعني إجراءات بديلة أوسع.","العينة بلا فحص السبب تعطي تقديرًا مضللًا."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["المعاملات","٤٠٠٬٠٠٠"],
   ["العينة","٦٠"],
   ["أخطاء العينة","٥"],
   ["المعاملات المتأثرة","٢٨٬٠٠٠"],
   ["التحريف المحتمل","٢٨٠٬٠٠٠"]]}],
 "en":[
  {"type":"ul","items":["The objective does not change, the means do.","A systematic error repeats in every transaction.","General controls come before detail testing.","General controls: access, change, backup.","Application controls: validation and reconciliation.","Reliance on an automated report requires testing its source.","Computer-assisted auditing tests everything rather than a sample.","Segregation failure is a risk in every system.","Weak general controls mean wider alternative procedures.","A sample with no look at the cause gives a misleading estimate."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Transactions","400,000"],
   ["The sample","60"],
   ["Sample errors","5"],
   ["Affected transactions","28,000"],
   ["Likely misstatement","280,000"]]}]})

dump('es2-20', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["الفكرة ببساطة","The idea"],["الإجراءات","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"المراجعة في ظل نظم التشغيل الإلكتروني",
  "sub":"المستوى النهائي · المراجعة — البند ١٢ من منهج الجمعية: تغيّر الأدلة والعينة والرقابة، والرقابة العامة والتطبيقية، ومخاطر البيئة، بمثال رقمي.",
  "tree":[{"t":"المتغيرات","kids":["الأدلة","العينة","الرقابة","التقارير"]},
          {"t":"الإجراءات","kids":["فهم التدفق","رقابة عامة","رقابة تطبيقية","إعدادات"]},
          {"t":"المخاطر","kids":["وصول","تغيير","فقدان","تداخل واجبات"]}],
  "mcq":[
   {"q":"هدف المراجعة في بيئة إلكترونية:","opts":["لا يتغير","يتغير كليًا","يُلغى","يصبح تأكيدًا مطلقًا"],"a":0,"why":"الوسائل تتغير."},
   {"q":"الخطأ المنهجي:","opts":["يتكرر في كل معاملة","يحدث مرة","لا يُكتشف","لا يهم"],"a":0,"why":"أثر الإعداد."},
   {"q":"الرقابة العامة تسبق:","opts":["اختبار التفاصيل","التخطيط","التقرير","الاستقالة"],"a":0,"why":"الأساس."},
   {"q":"من أمثلة الرقابة العامة:","opts":["إدارة التغيير والنسخ الاحتياطي","مطابقة الفواتير","تحقق المدخلات","تسعير البيع"],"a":0,"why":"على النظام كله."},
   {"q":"الاعتماد على تقرير آلي:","opts":["يحتاج فحص مصدره","بلا شرط","ممنوع","يساوي الفحص"],"a":0,"why":"سلامة التقرير."},
   {"q":"العينة ٦٠ و٥ أخطاء:","opts":["٨٫٣٪ من العينة","٨٫٣٪ من المجتمع","صفر","٥٪"],"a":0,"why":"لا تعميم بلا سبب."},
   {"q":"٢٨٬٠٠٠ معاملة بفرق ٢٪ ومتوسط ٥٠٠:","opts":["٢٨٠٬٠٠٠","٢٨٬٠٠٠","٥٦٠٬٠٠٠","١٤٠٬٠٠٠"],"a":0,"why":"الحساب."},
   {"q":"تداخل الواجبات:","opts":["خطر في كل نظام","لا خطر","مطلوب","يُهمل"],"a":0,"why":"فصل المهام."},
   {"q":"التدقيق بمساعدة الحاسب:","opts":["يفحص الكل بدل العينة","ممنوع","يساوي العينة","أبطأ دائمًا"],"a":0,"why":"ميزته."},
   {"q":"ضعف الرقابة العامة:","opts":["إجراءات بديلة أوسع","لا أثر","اعتماد أكبر","تقرير فوري"],"a":0,"why":"لا اعتماد."},
   {"q":"العينة بلا فحص السبب:","opts":["تقدير مضلل","دقيق","مطلوب","كافٍ"],"a":0,"why":"السبب يحدد الحجم."},
   {"q":"الأدلة في هذه البيئة:","opts":["ملفات تحتاج ضبطًا","أوراق فقط","شفهية","غير موجودة"],"a":0,"why":"طبيعة البيانات."}]},
 "en":{"title":"Auditing in an IT environment",
  "sub":"Final level · Auditing — syllabus item 12: how evidence, sampling and controls change, general and application controls, and the environment's risks, with a worked example.",
  "tree":[{"t":"What changes","kids":["Evidence","Sampling","Controls","Reports"]},
          {"t":"Procedures","kids":["Understand the flow","General controls","Application controls","Settings"]},
          {"t":"Risks","kids":["Access","Change","Loss","Segregation"]}],
  "mcq":[
   {"q":"The audit objective in an IT environment:","opts":["Does not change","Changes entirely","Disappears","Becomes absolute"],"a":0,"why":"The means change."},
   {"q":"A systematic error:","opts":["Repeats in every transaction","Happens once","Is never found","Does not matter"],"a":0,"why":"The effect of a setting."},
   {"q":"General controls come before:","opts":["Detail testing","Planning","Reporting","Resignation"],"a":0,"why":"The foundation."},
   {"q":"General controls include:","opts":["Change management and backups","Invoice matching","Input validation","Sales pricing"],"a":0,"why":"Over the whole system."},
   {"q":"Reliance on an automated report:","opts":["Needs its source tested","Needs no condition","Is banned","Equals testing"],"a":0,"why":"Report integrity."},
   {"q":"A sample of 60 with 5 errors is:","opts":["8.3% of the sample","8.3% of the population","Zero","5%"],"a":0,"why":"No extrapolation without cause."},
   {"q":"28,000 transactions at a 2% gap averaging 500:","opts":["280,000","28,000","560,000","140,000"],"a":0,"why":"The arithmetic."},
   {"q":"Segregation failure is:","opts":["A risk in every system","No risk","Required","Ignored"],"a":0,"why":"Separation of duties."},
   {"q":"Computer-assisted auditing:","opts":["Tests everything rather than a sample","Is banned","Equals sampling","Is always slower"],"a":0,"why":"Its advantage."},
   {"q":"Weak general controls mean:","opts":["Wider alternative procedures","No effect","More reliance","An immediate report"],"a":0,"why":"No reliance."},
   {"q":"A sample with no look at the cause:","opts":["Gives a misleading estimate","Is precise","Is required","Suffices"],"a":0,"why":"The cause sets the size."},
   {"q":"Evidence in this environment is:","opts":["Files needing integrity","Paper only","Verbal","Absent"],"a":0,"why":"The nature of the data."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ١٢: «المراجعة في ظل نظم التشغيل الإلكتروني». الشرح والأمثلة والأسئلة من تأليفنا، ومعايير المراجعة المتعلقة بالبيئة الإلكترونية تُقرأ من نصها الرسمي.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 12: auditing in an IT environment. Explanations, examples and questions are ours; the related auditing standards are read from their official texts."})
