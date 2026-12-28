# -*- coding: utf-8 -*-
import json, os

def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))

# ===== es2-21 — environmental audit (item 13) =====
S = []
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"«مراجعة البيئة» تعني فحص المعلومات البيئية: التزامات المنشأة تجاه البيئة، والأرقام التي تنتج عنها في القوائم المالية، والبيانات التي تنشرها عن أثرها البيئي. وللموضوع ثلاث صور مختلفة يجب ألا تختلط."},
  {"type":"table","title":"ثلاث صور للمراجعة البيئية","head":["الصورة","ما يُفحص","النتيجة"],"rows":[
   ["مراجعة التزام","هل تلتزم المنشأة بالتشريع والتراخيص البيئية؟","تقرير امتثال لجهة أو إدارة"],
   ["أرقام بيئية داخل القوائم","المخصصات والالتزامات المحتملة وإهلاك الأصول","رأي على القوائم ككل"],
   ["تأكيد على تقرير استدامة","بيانات الانبعاثات والمياه والطاقة المنشورة","تأكيد محدود أو معقول على التقرير"]]},
  {"type":"p","t":"الخطر الأساسي في الصورة الثانية أن الالتزام البيئي غالبًا «بعيد»: يُصرف بعد سنوات، وتقديره يعتمد على تقديرات فنية، ويسهل تأجيله أو تصغيره. والمراجع لا يقيس الانبعاثات بنفسه، بل يفحص الطريقة والأساس والاتساق مع الأدلة."},
  {"type":"note","t":"قاعدة: المراجع لا يتحول إلى مهندس بيئة. هو يقرر هل التقدير مبني على أساس مقبول، وهل الإفصاح كافٍ، وهل الأدلة الفنية موثوقة، ويستعين بخبير عند الحاجة مع تحمّله مسؤولية تقييم عمل الخبير."}],
 "en":[
  {"type":"p","t":"Environmental auditing means examining environmental information: the entity's obligations towards the environment, the numbers those obligations produce in the financial statements, and the data the entity publishes about its environmental impact. The subject has three distinct forms that must not be mixed."},
  {"type":"table","title":"Three forms of environmental audit","head":["Form","What is examined","Output"],"rows":[
   ["A compliance review","Does the entity comply with environmental law and its permits?","A compliance report for a regulator or management"],
   ["Environmental numbers inside the statements","Provisions, contingent liabilities, asset impairment","An opinion on the statements as a whole"],
   ["Assurance on a sustainability report","Published emissions, water and energy data","Limited or reasonable assurance on the report"]]},
  {"type":"p","t":"The main risk in the second form is that an environmental obligation is usually distant: paid years later, estimated on technical judgement, and easy to defer or understate. The auditor does not measure emissions personally; the auditor tests the method, the basis and the consistency with evidence."},
  {"type":"note","t":"The rule: the auditor does not become an environmental engineer. The auditor decides whether the estimate rests on an acceptable basis, whether disclosure is adequate and whether the technical evidence is reliable, and uses an expert where needed while remaining responsible for evaluating the expert's work."}]})

S.append({
 "h_ar":"الإجراءات","h_en":"Procedures",
 "ar":[
  {"type":"p","t":"ابدأ من الالتزام نفسه: هل للمنشأة تراخيص بيئية سارية؟ هل هناك مخالفات أو إنذارات أو دعاوى؟ ثم اربط كل التزام برقمه في القوائم: مخصص، أو التزام محتمل، أو إفصاح فقط."},
  {"type":"table","title":"من الالتزام إلى الإجراء","head":["الالتزام","الرقم في القوائم","الإجراء"],"rows":[
   ["إعادة تأهيل موقع","مخصص يُخصم إلى قيمته الحالية","فحص التقدير ومعدل الخصم وتاريخ الصرف"],
   ["تجاوز حد انبعاثات","غرامة أو التزام محتمل","مراسلات الجهة والاستشارات القانونية"],
   ["معدات معالجة ملوثات","أصل يُستهلك","فحص العمر الإنتاجي والاستخدام الفعلي"],
   ["ادعاء في تقرير الاستدامة","بيان منشور","فحص طريقة القياس ومصدر البيانات"]]},
  {"type":"p","t":"وأضف إجراءات لا تظهر في ورقة الأرقام: زيارة الموقع، ومعاينة العدادات والسجلات، ومراجعة مراسلات الجهة البيئية، ومقابلة المسؤول عن الامتثال، وفحص تقارير المعمل إن وُجدت. هذه هي الأدلة التي تكشف التزامًا لم يُسجل."},
  {"type":"note","t":"مؤشر خطر يجب ألا يُتجاهل: مخصص ثابت لا يتغير لسنوات بينما توسّع النشاط، أو التزام بيئي يُفصح عنه في تقرير الإدارة ولا يظهر له أثر في القوائم. التناقض بين المصدرين دليل على نقص، لا على سلامة."}],
 "en":[
  {"type":"p","t":"Start from the obligation itself: are the entity's environmental permits valid? Are there violations, notices or claims? Then tie each obligation to its number in the statements: a provision, a contingent liability, or disclosure only."},
  {"type":"table","title":"From obligation to procedure","head":["Obligation","Number in the statements","Procedure"],"rows":[
   ["Site restoration","A provision discounted to present value","Test the estimate, the discount rate and the timing of spend"],
   ["An emissions exceedance","A fine or a contingent liability","Regulator correspondence and legal advice"],
   ["Pollution control equipment","An asset being depreciated","Test the useful life and the actual use"],
   ["A claim in the sustainability report","A published figure","Test the measurement method and the data source"]]},
  {"type":"p","t":"Add procedures that never appear on the numbers sheet: a site visit, inspection of meters and logs, review of correspondence with the environmental regulator, an interview with the compliance officer, and review of laboratory reports where they exist. These are the evidence that reveals an obligation nobody recorded."},
  {"type":"note","t":"A risk indicator not to ignore: a provision frozen for years while activity expanded, or an environmental obligation disclosed in the management report with no trace in the statements. The contradiction between the two sources is evidence of a gap, not of health."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"مصنع عليه التزام بإعادة تأهيل الموقع بعد انتهاء التشغيل. التقدير الفني لتكلفة التأهيل ٦٬٠٠٠٬٠٠٠ تُصرف بعد خمس سنوات، ومعدل الخصم المقبول ١٠٪."},
  {"type":"calc","title":"القيمة الحالية للمخصص","lines":[
   ["التكلفة المستقبلية","٦٬٠٠٠٬٠٠٠"],
   ["معامل الخصم لخمس سنوات بـ ١٠٪","٠٫٦٢٠٩"],
   ["القيمة الحالية = ٦٬٠٠٠٬٠٠٠ × ٠٫٦٢٠٩","٣٬٧٢٥٬٥٢٧"],
   ["عبء فك الخصم في السنة الأولى = ١٠٪","٣٧٢٬٥٥٣"],
   ["رصيد المخصص آخر السنة الأولى","٤٬٠٩٨٬٠٨٠"]]},
  {"type":"p","t":"في السنة التالية رفع الجهة البيئية نطاق التأهيل، فأصبح التقدير ٨٬٠٠٠٬٠٠٠ تُصرف بعد أربع سنوات، والمعدل لم يتغير."},
  {"type":"calc","title":"أثر التغير في التقدير","lines":[
   ["التقدير الجديد بالقيمة الحالية = ٨٬٠٠٠٬٠٠٠ × ٠٫٦٨٣٠","٥٬٤٦٤٬١٠٧"],
   ["الرصيد قبل التغير","٤٬٠٩٨٬٠٨٠"],
   ["الزيادة المطلوبة في المخصص","١٬٣٦٦٬٠٢٧"],
   ["الأهمية النسبية المخططة","٥٠٠٬٠٠٠"],
   ["الحكم","تغير جوهري يستوجب تعديلًا وإفصاحًا"]]},
  {"type":"p","t":"وللفحص الامتثالي جانب آخر: من ٤٠ قراءة انبعاثات مسجلة في السجل، تجاوزت ٣ قراءات الحد المسموح، أي ٧٫٥٪ من العينة. والعينة وحدها لا تُعمم على ١٬٢٠٠ قراءة سنوية كأنها ٩٠ قراءة مخالفة، لأن التجاوز يعتمد على ظرف التشغيل لا على التوزيع."},
  {"type":"calc","title":"القراءة الصحيحة للعينة","lines":[
   ["قراءات متجاوزة","٣ من ٤٠ = ٧٫٥٪"],
   ["التعميم الحسابي على ١٬٢٠٠ قراءة","٩٠ قراءة"],
   ["الفحص الصحيح","ربط التجاوز بظروف التشغيل والحمل"],
   ["السؤال الذي يحدد الرقم","هل الغرامة على كل تجاوز أم على التجاوز المتكرر؟"]]},
  {"type":"note","t":"الخلاصة: الرقم في القوائم يتحدد من التقدير الفني ومعدل الخصم والتوقيت، لا من عدد القراءات. ومن يعامل القراءات كأنها معاملات مالية يخطئ في التقدير وفي الإفصاح معًا."}],
 "en":[
  {"type":"p","t":"A plant carries an obligation to restore its site after operations end. The technical estimate of restoration cost is 6,000,000 payable in five years, and the acceptable discount rate is 10%."},
  {"type":"calc","title":"The present value of the provision","lines":[
   ["Future cost","6,000,000"],
   ["Five-year discount factor at 10%","0.6209"],
   ["Present value = 6,000,000 x 0.6209","3,725,527"],
   ["Unwinding of the discount, year one, 10%","372,553"],
   ["Provision balance at the end of year one","4,098,080"]]},
  {"type":"p","t":"The next year the environmental regulator widened the restoration scope, so the estimate became 8,000,000 payable in four years, with the same rate."},
  {"type":"calc","title":"The effect of the change in estimate","lines":[
   ["New estimate at present value = 8,000,000 x 0.6830","5,464,107"],
   ["Balance before the change","4,098,080"],
   ["Increase required in the provision","1,366,027"],
   ["Planned materiality","500,000"],
   ["Judgement","A material change requiring adjustment and disclosure"]]},
  {"type":"p","t":"The compliance side is a separate question: of 40 emission readings in the log, 3 exceeded the permitted limit, which is 7.5% of the sample. The sample alone cannot be projected onto 1,200 annual readings as though 90 of them were breaches, because an exceedance depends on operating conditions rather than on a statistical distribution."},
  {"type":"calc","title":"Reading the sample correctly","lines":[
   ["Readings above the limit","3 of 40 = 7.5%"],
   ["Arithmetic projection to 1,200 readings","90 readings"],
   ["The correct test","Link the exceedance to operating conditions and load"],
   ["The question that fixes the number","Is the penalty per breach or per repeated breach?"]]},
  {"type":"note","t":"The point: the number in the statements comes from the technical estimate, the discount rate and the timing, not from the count of readings. Treating readings as if they were financial transactions gets both the estimate and the disclosure wrong."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"table","title":"الأخطاء الشائعة","head":["الخطأ","الصواب"],"rows":[
   ["المراجع يقيس الانبعاثات","يفحص الطريقة والمصدر والاتساق"],
   ["كل التزام بيئي مخصص","بعضه إفصاح فقط حتى يتأكد الالتزام"],
   ["الغرامة المحتملة تُسجل دائمًا","تُسجل إذا كان الالتزام محتملًا ويمكن تقديره"],
   ["الخصم يُهمل","التزام بعيد بلا خصم مبالغ فيه"],
   ["زيارة الموقع رفاهية","قد تكون الدليل الوحيد على التزام غير مسجل"],
   ["الخبير ينقل المسؤولية","المراجع يقيّم عمل الخبير ويبقى مسؤولًا"]]},
  {"type":"p","t":"وتذكّر أن الادعاء البيئي في تقرير منشور مسؤولية مستقلة: إن كان التقرير داخل نطاق عمل المراجع فعليه أن يقرأه ويتحقق من اتساقه مع القوائم، وإن كان خارجه فعليه أن يحدد موقفه بوضوح في التقرير."}],
 "en":[
  {"type":"table","title":"Common errors","head":["Error","Correct position"],"rows":[
   ["The auditor measures emissions","The auditor tests the method, the source and consistency"],
   ["Every environmental obligation is a provision","Some are disclosure only until the obligation is confirmed"],
   ["A possible fine is always provided for","It is provided for when the obligation is probable and can be estimated"],
   ["Discounting is ignored","A distant obligation without discounting is overstated"],
   ["A site visit is optional comfort","It may be the only evidence of an unrecorded obligation"],
   ["The expert carries the responsibility","The auditor evaluates the expert's work and stays responsible"]]},
  {"type":"p","t":"And remember that an environmental claim in a published report is a separate responsibility: if the report is within the scope of the audit the auditor must read it and check its consistency with the statements; if it is outside the scope the auditor must state that position clearly in the report."}]})

TREE_AR = [{"t":"الصور","kids":["امتثال","أرقام في القوائم","تأكيد على تقرير"]},
           {"t":"الأرقام","kids":["مخصص","التزام محتمل","إفصاح","إهلاك"]},
           {"t":"الأدلة","kids":["تراخيص","زيارة موقع","سجلات وعدادات","خبير"]}]
TREE_EN = [{"t":"Forms","kids":["Compliance","Numbers in the statements","Assurance on a report"]},
           {"t":"The numbers","kids":["Provision","Contingent liability","Disclosure","Impairment"]},
           {"t":"Evidence","kids":["Permits","Site visit","Logs and meters","Expert"]}]

AR_MCQ = [
 {"q":"مراجعة البيئة بالمعنى الأوسع تعني:","opts":["فحص المعلومات البيئية والالتزامات الناتجة عنها","قياس الانبعاثات بالجهاز","إعداد تقرير الاستدامة","إصدار تراخيص بيئية"],"a":0,"why":"الفحص والتأكيد، لا القياس الفني."},
 {"q":"المراجع في مواجهة تقدير فني لتكلفة التأهيل:","opts":["يفحص الأساس والطريقة والاتساق","يقبله لأنه فني","يرفضه لأنه ليس محاسبيًا","يعيد حسابه بنفسه دائمًا"],"a":0,"why":"تقدير فني يُفحص لا يُعاد بناؤه."},
 {"q":"التزام بيئي محتمل لا يمكن تقديره بمصداقية:","opts":["يُفصح عنه كالتزام محتمل","يُسجل بمخصص تقديري","يُهمل","يُسجل عند الصرف"],"a":0,"why":"لا مخصص بلا تقدير موثوق."},
 {"q":"عبء فك الخصم في مثالنا (٣٬٧٢٥٬٥٢٧ بـ ١٠٪) يساوي:","opts":["٣٧٢٬٥٥٣","٦٠٠٬٠٠٠","١٨٦٬٢٧٦","١٬٣٦٦٬٠٢٧"],"a":0,"why":"١٠٪ من القيمة الحالية."},
 {"q":"ارتفاع التقدير من ٣٬٧٢٥٬٥٢٧ إلى ٥٬٤٦٤٬١٠٧ بعد سنة يعني زيادة قدرها:","opts":["١٬٣٦٦٬٠٢٧ بعد طرح الرصيد ٤٬٠٩٨٬٠٨٠","١٬٧٣٨٬٥٨٠","٢٬٢٧٤٬٤٧٣","لا زيادة"],"a":0,"why":"المقارنة مع الرصيد بعد فك الخصم."},
 {"q":"تعميم نسبة ٧٫٥٪ من قراءات الانبعاثات على ١٬٢٠٠ قراءة كأنها ٩٠ مخالفة:","opts":["خطأ لأن التجاوز يعتمد على ظرف التشغيل","صحيح دائمًا","صحيح إن كانت العينة عشوائية","لا يهم"],"a":0,"why":"الظرف التشغيلي لا التوزيع الإحصائي."},
 {"q":"زيارة الموقع في مراجعة بيئية:","opts":["إجراء أدلة قد يكشف التزامًا غير مسجل","غير لازمة","بديل عن فحص الأرقام","من عمل الإدارة"],"a":0,"why":"المعاينة دليل."},
 {"q":"الخبير البيئي الذي يستعين به المراجع:","opts":["يبقى المراجع مسؤولًا عن تقييم عمله","يتحمل المسؤولية كاملة","يوقّع الرأي","يُعفى المراجع من الأدلة"],"a":0,"why":"المسؤولية لا تنتقل."},
 {"q":"تقرير استدامة منشور داخل نطاق عمل المراجع:","opts":["يقرأه ويتحقق من اتساقه مع القوائم","يُهمل لأنه غير مالي","يُعتمد كما هو","يُرفض دائمًا"],"a":0,"why":"الاتساق جزء من العمل."},
 {"q":"مخصص ثابت لسنوات بينما توسّع النشاط:","opts":["مؤشر خطر على نقص التقدير","دليل كفاية","أمر طبيعي","لا علاقة له بالمراجعة"],"a":0,"why":"التناقض مع الواقع مؤشر."},
 {"q":"الادعاء البيئي المبالغ فيه في تقرير منشور يُسمى:","opts":["الغسل الأخضر","التحفظ","الإفصاح الكافي","الالتزام"],"a":0,"why":"ادعاء بلا سند."},
 {"q":"المراجع في المراجعة البيئية لا يقدم:","opts":["شهادة امتثال قانوني ملزمة للجهة","تأكيدًا على الأرقام","تقييمًا للإفصاح","فحصًا للأدلة"],"a":0,"why":"الامتثال يحكمه الجهة المختصة."},
]
EN_MCQ = [
 {"q":"Environmental auditing in its widest sense means:","opts":["Examining environmental information and the obligations behind it","Measuring emissions with an instrument","Preparing the sustainability report","Issuing environmental permits"],"a":0,"why":"Examination and assurance, not technical measurement."},
 {"q":"Facing a technical restoration estimate, the auditor:","opts":["Tests the basis, the method and consistency","Accepts it because it is technical","Rejects it as non-accounting","Always rebuilds it personally"],"a":0,"why":"A technical estimate is tested, not rebuilt."},
 {"q":"A probable environmental obligation that cannot be reliably estimated:","opts":["Is disclosed as a contingent liability","Is provided for at an estimated amount","Is ignored","Is recorded when paid"],"a":0,"why":"No provision without a reliable estimate."},
 {"q":"The unwinding charge in our example (3,725,527 at 10%) equals:","opts":["372,553","600,000","186,276","1,366,027"],"a":0,"why":"10% of the present value."},
 {"q":"The estimate rising from 3,725,527 to 5,464,107 after a year means an increase of:","opts":["1,366,027 after deducting the 4,098,080 balance","1,738,580","2,274,473","No increase"],"a":0,"why":"Compare with the balance after unwinding."},
 {"q":"Projecting 7.5% of emission readings onto 1,200 readings as 90 breaches is:","opts":["Wrong, because an exceedance depends on operating conditions","Always right","Right if the sample was random","Immaterial"],"a":0,"why":"Operating conditions, not statistical distribution."},
 {"q":"A site visit in an environmental audit is:","opts":["An evidence procedure that may reveal an unrecorded obligation","Unnecessary","A substitute for testing the numbers","Management's job"],"a":0,"why":"Inspection is evidence."},
 {"q":"Where the auditor uses an environmental expert:","opts":["The auditor remains responsible for evaluating the expert's work","The expert carries full responsibility","The expert signs the opinion","The auditor is excused from evidence"],"a":0,"why":"Responsibility does not transfer."},
 {"q":"A published sustainability report inside the audit scope:","opts":["Is read and checked for consistency with the statements","Is ignored as non-financial","Is accepted as published","Is always rejected"],"a":0,"why":"Consistency is part of the work."},
 {"q":"A provision unchanged for years while activity expanded is:","opts":["A risk indicator of understatement","Evidence of adequacy","Normal","Irrelevant to the audit"],"a":0,"why":"The contradiction with reality is an indicator."},
 {"q":"An exaggerated environmental claim in a published report is called:","opts":["Greenwashing","Conservatism","Adequate disclosure","Compliance"],"a":0,"why":"A claim without support."},
 {"q":"In an environmental audit the auditor does not provide:","opts":["A binding legal compliance certificate for the regulator","Assurance on the numbers","An assessment of disclosure","Testing of evidence"],"a":0,"why":"Compliance is the regulator's determination."},
]

dump('es2-21', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["الفكرة ببساطة","The idea"],["الإجراءات","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"مراجعة البيئة","sub":"الالتزام البيئي وأثره على القوائم، والأدلة التي تكشف ما لم يُسجل","tree":TREE_AR,"mcq":AR_MCQ},
 "en":{"title":"Environmental auditing","sub":"Environmental obligations, their effect on the statements, and the evidence that reveals what was not recorded","tree":TREE_EN,"mcq":EN_MCQ},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ١٣: «مراجعة البيئة». الشرح والأمثلة والأسئلة من تأليفنا. التشريع البيئي المصري والمشروعات التي تتطلب تقييم أثر بيئي تُقرأ من الموقع الرسمي لجهاز شئون البيئة: https://www.eeaa.gov.eg/ — ولا ننقل رقم قانون أو حد قياس من الذاكرة.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 13: environmental auditing. Explanations, examples and questions are ours. Egyptian environmental legislation and the projects requiring an environmental impact assessment are read from the official Egyptian Environmental Affairs Agency site: https://www.eeaa.gov.eg/ - no statute number or measurement limit is taken from memory.",
})
