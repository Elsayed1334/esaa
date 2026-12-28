# -*- coding: utf-8 -*-
import json, os

def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))

S = []
S.append({
 "h_ar":"خريطة المشكلات","h_en":"The map",
 "ar":[
  {"type":"p","t":"«المشكلات المعاصرة» ليست قائمة موضة، بل مجموعة ضغوط غيّرت ما يُطلب من المراجع: بيانات تُنتج آليًا، وهجوم إلكتروني قد يعطّل الدفاتر نفسها، وادعاءات استدامة تُنشر بلا معيار محاسبي، وسوق مراجعة يتركز في عدد قليل من المكاتب."},
  {"type":"table","title":"خمسة ضغوط ومصدرها","head":["الضغط","ما تغيّر","أثره على المراجعة"],"rows":[
   ["التحول الرقمي","الدفاتر والسجلات إلكترونية بالكامل","الأدلة تُفحص في النظام لا على ورق"],
   ["المخاطر السيبرانية","انقطاع أو تسريب أو تلاعب في البيانات","خطر أن الأدلة نفسها غير موثوقة"],
   ["الاستدامة والمناخ","تقارير بيئية واجتماعية منشورة","تأكيد على بيانات خارج القوائم"],
   ["التركيز في السوق","عدد مكاتب أقل للشركات الكبيرة","استقلال واستمرارية واختيار مجلس"],
   ["الذكاء الاصطناعي","تحليل شامل للبيانات آليًا","كفاءة أعلى وخطر ثقة بلا فهم"]]},
  {"type":"note","t":"القاعدة الحاكمة: كل ضغط معاصر يعود في النهاية إلى سؤالين قديمين — هل الدليل موثوق؟ وهل المراجع محتفظ بحكمه المستقل؟ ما تغيّر هو شكل السؤال، لا جوهره."}],
 "en":[
  {"type":"p","t":"Contemporary issues are not a fashion list; they are pressures that changed what is asked of the auditor: data produced automatically, a cyber attack that can disable the books themselves, sustainability claims published without an accounting standard, and an audit market concentrated in a few firms."},
  {"type":"table","title":"Five pressures and where they come from","head":["Pressure","What changed","Effect on the audit"],"rows":[
   ["Digitalisation","Records are entirely electronic","Evidence is tested inside the system, not on paper"],
   ["Cyber risk","Outage, leak or manipulation of data","The risk that the evidence itself is unreliable"],
   ["Sustainability and climate","Published environmental and social reports","Assurance over data outside the statements"],
   ["Market concentration","Fewer firms for large companies","Independence, continuity and audit committee choice"],
   ["Artificial intelligence","Automated analysis across full populations","More efficiency, and the risk of trusting without understanding"]]},
  {"type":"note","t":"The governing rule: every contemporary pressure reduces to two old questions - is the evidence reliable, and has the auditor kept an independent judgement? What changed is the shape of the question, not its substance."}]})

S.append({
 "h_ar":"الأثر على المراجعة","h_en":"The effect on the audit",
 "ar":[
  {"type":"p","t":"خذ كل ضغط إلى الإجراء. المخاطر السيبرانية لا تُعالج بسؤال الإدارة «هل أنتم آمنون؟»، بل بفحص إعدادات الوصول، وسجل التغييرات، وخطة الاستجابة، واختبار وجود نسخ احتياطية تعمل فعلًا."},
  {"type":"table","title":"من الضغط إلى الإجراء","head":["الضغط","الإجراء المحدد","الدليل"],"rows":[
   ["بيانات آلية","فحص منطق الحساب والرقابة على التغيير","اختبار إعداد ومقارنة الناتج بمصدر مستقل"],
   ["هجوم سيبراني","تحديد الفترة المتأثرة والمعاملات المفقودة","سجلات النظام وتقرير الاستجابة"],
   ["ادعاء استدامة","فحص طريقة القياس ومصدر البيانات","حساب مستقل من بيانات أولية"],
   ["تحليل آلي شامل","فحص المدخلات والافتراضات والاستثناءات","توثيق الأداة ومراجعة العينة يدويًا"],
   ["تركيز السوق","تقييم الاستقلال والاستمرارية","إفصاح لجنة المراجعة عن أسباب الاختيار"]]},
  {"type":"p","t":"والجانب الأخلاقي حاضر في كل بند: قبول عمل بلا كفاية تقنية لفحصه، أو الاعتماد على مخرج أداة لا يفهم المراجع منطقها، يخالف العناية المهنية حتى لو كان المخرج صحيحًا في تلك المرة."},
  {"type":"note","t":"مبدأ عملي: الأتمتة تزيد كمية ما يُفحص وتقلل احتمال أن يقرأه إنسان. لهذا يزيد التوثيق، لا يقل: كل نتيجة آلية تحتاج سطرًا يقول كيف تحققت من صحتها."}],
 "en":[
  {"type":"p","t":"Take each pressure down to a procedure. Cyber risk is not addressed by asking management whether they are secure, but by inspecting access settings, the change log, the response plan, and by testing that backups actually restore."},
  {"type":"table","title":"From pressure to procedure","head":["Pressure","The specific procedure","Evidence"],"rows":[
   ["Automated data","Test the calculation logic and change controls","Test a setting and reconcile the output to an independent source"],
   ["A cyber attack","Establish the affected period and the missing transactions","System logs and the incident response report"],
   ["A sustainability claim","Test the measurement method and the data source","An independent recalculation from primary data"],
   ["Full-population analytics","Test the inputs, assumptions and exceptions","Document the tool and hand-review a sample"],
   ["Market concentration","Assess independence and continuity","Audit committee disclosure of the reasons for the choice"]]},
  {"type":"p","t":"The ethical side is present in every line: accepting work without the technical competence to test it, or relying on a tool's output whose logic the auditor does not understand, breaches professional care even when that output happens to be right."},
  {"type":"note","t":"A practical principle: automation increases the volume examined and reduces the chance a human reads it. Documentation therefore grows rather than shrinks: every automated result needs a line saying how its accuracy was checked."}]})

S.append({
 "h_ar":"حالة عملية","h_en":"A case",
 "ar":[
  {"type":"p","t":"شركة تعرضت لهجوم فدية عطّل نظام الفواتير أحد عشر يومًا. أعلنت إيرادات ٩٦٬٠٠٠٬٠٠٠. وبفحص سجل النظام وجد المراجع أن ٤٨٠ فاتورة بقيمة ٦٬٢٤٠٬٠٠٠ لم تُسجل خلال فترة الانقطاع، وسُجلت في السنة التالية."},
  {"type":"calc","title":"قياس التحريف","lines":[
   ["متوسط الفاتورة = ٦٬٢٤٠٬٠٠٠ ÷ ٤٨٠","١٣٬٠٠٠"],
   ["الإيراد المعلن","٩٦٬٠٠٠٬٠٠٠"],
   ["نسبة التحريف = ٦٬٢٤٠٬٠٠٠ ÷ ٩٦٬٠٠٠٬٠٠٠","٦٫٥٪"],
   ["الأهمية النسبية","٣٬٠٠٠٬٠٠٠"],
   ["الحكم","تحريف جوهري في الإيراد"]]},
  {"type":"p","t":"وفي الجانب البيئي أعلنت الشركة انبعاثات ١٢٬٠٠٠ طن، وأعاد المراجع الحساب من فواتير الوقود والعدادات فوجد ١٥٬٦٠٠ طن."},
  {"type":"calc","title":"فرق الادعاء البيئي","lines":[
   ["المعلن","١٢٬٠٠٠ طن"],
   ["المحسوب من بيانات أولية","١٥٬٦٠٠ طن"],
   ["الفرق","٣٬٦٠٠ طن"],
   ["نسبة الفرق إلى المعلن = ٣٬٦٠٠ ÷ ١٢٬٠٠٠","٣٠٪"],
   ["الأثر","ادعاء غير مسند يستوجب تصحيحًا وإفصاحًا"]]},
  {"type":"p","t":"ثم ظهرت خسارة ١٨٬٠٠٠٬٠٠٠ ورأس مال عامل سالب ٧٬٥٠٠٬٠٠٠، وخطاب دعم من المساهمين غير ملزم. هنا ينتقل السؤال من رقم إلى قدرة على الاستمرار."},
  {"type":"calc","title":"مؤشرات الاستمرار","lines":[
   ["الخسارة","١٨٬٠٠٠٬٠٠٠"],
   ["رأس المال العامل","سالب ٧٬٥٠٠٬٠٠٠"],
   ["خطاب الدعم","غير ملزم ولا يغطي ١٢ شهرًا"],
   ["النتيجة","شك جوهري يستوجب إفصاحًا وتقريرًا مناسبًا"]]},
  {"type":"note","t":"القراءة: ثلاث مشكلات معاصرة في شركة واحدة، وكل منها له أثر مختلف في التقرير. الأولى تحريف جوهري، والثانية ادعاء غير مسند خارج القوائم، والثالثة شك في الاستمرار. من يخلط بينها يخطئ في نوع الرأي."}],
 "en":[
  {"type":"p","t":"A company suffered a ransomware attack that disabled its billing system for eleven days. It reported revenue of 96,000,000. Testing the system log, the auditor found that 480 invoices worth 6,240,000 were not recorded during the outage and were recorded in the following year."},
  {"type":"calc","title":"Measuring the misstatement","lines":[
   ["Average invoice = 6,240,000 / 480","13,000"],
   ["Reported revenue","96,000,000"],
   ["Misstatement ratio = 6,240,000 / 96,000,000","6.5%"],
   ["Materiality","3,000,000"],
   ["Judgement","A material misstatement of revenue"]]},
  {"type":"p","t":"On the environmental side the company reported emissions of 12,000 tonnes; the auditor recalculated from fuel invoices and meters and found 15,600 tonnes."},
  {"type":"calc","title":"The gap in the claim","lines":[
   ["Reported","12,000 tonnes"],
   ["Recalculated from primary data","15,600 tonnes"],
   ["Difference","3,600 tonnes"],
   ["Ratio to the reported figure = 3,600 / 12,000","30%"],
   ["Effect","An unsupported claim requiring correction and disclosure"]]},
  {"type":"p","t":"A loss of 18,000,000 then appeared, with negative working capital of 7,500,000 and a non-binding shareholder support letter. Here the question moves from a number to the ability to continue."},
  {"type":"calc","title":"Going concern indicators","lines":[
   ["The loss","18,000,000"],
   ["Working capital","negative 7,500,000"],
   ["The support letter","Non-binding and does not cover 12 months"],
   ["Result","Material uncertainty requiring disclosure and a suitable report"]]},
  {"type":"note","t":"The reading: three contemporary problems in one company, each with a different effect on the report. The first is a material misstatement, the second an unsupported claim outside the statements, the third a going concern uncertainty. Mixing them up produces the wrong type of opinion."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"table","title":"ما يتغير وما لا يتغير","head":["البند","الحكم"],"rows":[
   ["هدف المراجعة","لا يتغير"],
   ["شكل الدليل","يتغير من ورقي إلى إلكتروني"],
   ["الحكم المهني","لا يُفوَّض لأداة"],
   ["التوثيق","يزيد مع الأتمتة"],
   ["الكفاية التقنية","شرط قبول العمل"],
   ["الاستقلال","لا يتأثر بالتقنية لكنه يُختبر فيها"]]},
  {"type":"p","t":"وسؤال جاهز لأي مشكلة معاصرة تُعرض عليك: ما الدليل الذي تغيّر شكله؟ وما الخطر الجديد على موثوقيته؟ وما الإجراء الذي يبقى صالحًا رغم التغيير؟ الإجابة على الثلاثة تكفي للتصنيف قبل الحفظ."}],
 "en":[
  {"type":"table","title":"What changes and what does not","head":["Item","Position"],"rows":[
   ["The audit objective","Does not change"],
   ["The form of evidence","Moves from paper to electronic"],
   ["Professional judgement","Is not delegated to a tool"],
   ["Documentation","Grows with automation"],
   ["Technical competence","A condition of accepting the work"],
   ["Independence","Unaffected by technology but tested through it"]]},
  {"type":"p","t":"Keep one question ready for any contemporary issue put to you: what evidence changed its form? What new risk to its reliability followed? And which procedure still works despite the change? Answering those three classifies the issue before any memorising."}]})

TREE_AR = [{"t":"الضغوط","kids":["رقمي","سيبراني","استدامة","تركيز سوق","ذكاء اصطناعي"]},
           {"t":"الأثر","kids":["موثوقية الدليل","الحكم المهني","التوثيق","الكفاية"]},
           {"t":"التقرير","kids":["تحريف جوهري","ادعاء غير مسند","شك في الاستمرار"]}]
TREE_EN = [{"t":"Pressures","kids":["Digital","Cyber","Sustainability","Concentration","AI"]},
           {"t":"Effects","kids":["Evidence reliability","Judgement","Documentation","Competence"]},
           {"t":"Reporting","kids":["Material misstatement","Unsupported claim","Going concern doubt"]}]

AR_MCQ = [
 {"q":"هدف المراجعة في ظل المشكلات المعاصرة:","opts":["لم يتغير","تغيّر كليًا","أصبح ضمانًا مطلقًا","سقط"],"a":0,"why":"الوسائل تتغير والهدف يبقى."},
 {"q":"أخطر ما في المخاطر السيبرانية على المراجعة:","opts":["أن الأدلة نفسها قد تكون غير موثوقة","أنها تُطيل الوقت","أنها تُغيّر الأتعاب","أنها تُلغي العينة"],"a":0,"why":"سلامة الدليل قبل كل شيء."},
 {"q":"فحص الاستجابة لهجوم فدية يبدأ بـ:","opts":["تحديد الفترة المتأثرة والمعاملات المفقودة","سؤال الإدارة عن الأمان","قراءة بيان صحفي","إعادة بناء النظام"],"a":0,"why":"النطاق أولًا."},
 {"q":"في المثال: ٤٨٠ فاتورة بقيمة ٦٬٢٤٠٬٠٠٠ تعني متوسطًا قدره:","opts":["١٣٬٠٠٠","١٢٬٠٠٠","١٤٬٥٠٠","٦٬٥٠٠"],"a":0,"why":"٦٬٢٤٠٬٠٠٠ ÷ ٤٨٠."},
 {"q":"نسبة تحريف الإيراد ٦٬٢٤٠٬٠٠٠ إلى ٩٦٬٠٠٠٬٠٠٠ تساوي:","opts":["٦٫٥٪","٦٪","٥٫٥٪","١٥٪"],"a":0,"why":"٦٫٢٤ ÷ ٩٦."},
 {"q":"فرق الانبعاثات ٣٬٦٠٠ طن على معلن ١٢٬٠٠٠ طن يعني:","opts":["٣٠٪ زيادة غير معلنة","١٢٪","٢٥٪","لا فرق جوهري"],"a":0,"why":"٣٬٦٠٠ ÷ ١٢٬٠٠٠."},
 {"q":"خطاب دعم من المساهمين غير ملزم:","opts":["لا يزيل الشك في الاستمرار","يزيل الشك","يُعد ضمانًا","يُلغي الإفصاح"],"a":0,"why":"الدعم يجب أن يكون ملزمًا وكافيًا."},
 {"q":"الاعتماد على مخرج أداة تحليل لا يفهم المراجع منطقها:","opts":["مخالف للعناية المهنية","مقبول إن كان المخرج صحيحًا","مطلوب لتوفير الوقت","لا شأن له بالأخلاق"],"a":0,"why":"الفهم شرط الاعتماد."},
 {"q":"الأتمتة في المراجعة تؤدي إلى:","opts":["زيادة التوثيق","تقليل التوثيق","إلغاء الحكم المهني","إلغاء الأهمية النسبية"],"a":0,"why":"كل نتيجة آلية تحتاج إثبات صحتها."},
 {"q":"التركيز في سوق المراجعة يثير أساسًا:","opts":["الاستقلال والاستمرارية والاختيار","الأتعاب وحدها","عدد الموظفين","لغة التقرير"],"a":0,"why":"قلة البدائل تضعف الاختيار."},
 {"q":"الادعاء البيئي غير المسند في تقرير منشور:","opts":["يستوجب تصحيحًا وإفصاحًا","يُقبل لأنه غير مالي","يُهمل","يُعد رأيًا"],"a":0,"why":"المسؤولية عن الادعاء قائمة."},
 {"q":"ثلاث مشكلات في شركة واحدة (تحريف، ادعاء، استمرار):","opts":["لكل منها أثر مختلف في التقرير","أثر واحد","لا أثر","تُعالج برأي واحد"],"a":0,"why":"التصنيف يحدد نوع الرأي."},
]
EN_MCQ = [
 {"q":"The audit objective under contemporary issues:","opts":["Has not changed","Changed entirely","Became absolute assurance","Disappeared"],"a":0,"why":"Means change; the objective stays."},
 {"q":"The most serious effect of cyber risk on the audit is:","opts":["That the evidence itself may be unreliable","That it takes longer","That fees change","That sampling is abolished"],"a":0,"why":"Evidence integrity comes first."},
 {"q":"Testing the response to a ransomware attack starts with:","opts":["Establishing the affected period and the missing transactions","Asking management about security","Reading a press release","Rebuilding the system"],"a":0,"why":"Scope first."},
 {"q":"In the example, 480 invoices worth 6,240,000 give an average of:","opts":["13,000","12,000","14,500","6,500"],"a":0,"why":"6,240,000 / 480."},
 {"q":"The revenue misstatement of 6,240,000 against 96,000,000 equals:","opts":["6.5%","6%","5.5%","15%"],"a":0,"why":"6.24 / 96."},
 {"q":"An emissions difference of 3,600 tonnes on a reported 12,000 tonnes means:","opts":["A 30% undisclosed increase","12%","25%","No material difference"],"a":0,"why":"3,600 / 12,000."},
 {"q":"A non-binding shareholder support letter:","opts":["Does not remove the going concern doubt","Removes the doubt","Is a guarantee","Cancels disclosure"],"a":0,"why":"Support must be binding and sufficient."},
 {"q":"Relying on the output of an analytics tool whose logic the auditor does not understand:","opts":["Breaches professional care","Is acceptable if the output is right","Is required to save time","Has no ethical dimension"],"a":0,"why":"Understanding is a condition of reliance."},
 {"q":"Automation in the audit leads to:","opts":["More documentation","Less documentation","No professional judgement","No materiality"],"a":0,"why":"Every automated result needs proof of accuracy."},
 {"q":"Concentration in the audit market mainly raises:","opts":["Independence, continuity and choice","Fees alone","Headcount","Report language"],"a":0,"why":"Fewer alternatives weaken choice."},
 {"q":"An unsupported environmental claim in a published report:","opts":["Requires correction and disclosure","Is accepted as non-financial","Is ignored","Is an opinion"],"a":0,"why":"Responsibility for the claim stands."},
 {"q":"Three problems in one company (misstatement, claim, going concern):","opts":["Each has a different effect on the report","One effect","No effect","One opinion covers all"],"a":0,"why":"Classification drives the opinion type."},
]

dump('es2-22', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["خريطة المشكلات","The map"],["الأثر على المراجعة","Effect on the audit"],["حالة عملية","A case"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"المشكلات المعاصرة في المراجعة","sub":"الرقمنة والمخاطر السيبرانية والاستدامة والتركيز في السوق، وأثرها على الدليل والتقرير","tree":TREE_AR,"mcq":AR_MCQ},
 "en":{"title":"Contemporary issues in auditing","sub":"Digitalisation, cyber risk, sustainability and market concentration, and their effect on evidence and reporting","tree":TREE_EN,"mcq":EN_MCQ},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ١٤: «مشكلات معاصرة». الشرح والأمثلة والأسئلة من تأليفنا. معايير المراجعة الدولية المتعلقة بهذه الموضوعات تُقرأ من نصها الرسمي على موقع مجلس معايير المراجعة والتأكيد الدولي: https://www.iaasb.org/ — ولا ننقل رقم فقرة من الذاكرة.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 14: contemporary issues. Explanations, examples and questions are ours. The international auditing standards relevant to these topics are read from their official texts on the International Auditing and Assurance Standards Board site: https://www.iaasb.org/ - no paragraph number is taken from memory.",
})
