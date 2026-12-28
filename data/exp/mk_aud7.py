# -*- coding: utf-8 -*-
import json, os
def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))

CH = [["الفكرة ببساطة","The idea"],["التفصيل","The detail"],["حالة عملية","A case"],["نقاط للحفظ","Memory points"]]
CR = "المستوى المتوسط · المراجعة"
CE = "Intermediate level · Auditing"

# ---------- es1-41 : objectives and responsibilities ----------
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"هدف مراجعة القوائم المالية أن يعبّر المراجع عن رأي في صدق وعدالة القوائم من كل جوانبها الجوهرية وفقًا للإطار المحاسبي المطبق. الرأي هو الناتج، لا كشف كل خطأ ولا ضمان عدم الفشل."},
 {"type":"table","title":"من المسؤول عن ماذا","head":["الطرف","المسؤولية"],"rows":[
  ["الإدارة","إعداد القوائم، وتصميم الرقابة الداخلية، ومنع الغش واكتشافه"],
  ["المراجع","تأكيد معقول بمهنية وشك مهني وأدلة كافية"],
  ["لجنة المراجعة","الرقابة على عملية إعداد التقارير والعلاقة بالمراجع"],
  ["المستخدم","قراءة التقرير وفهم حدود التأكيد"]]},
 {"type":"p","t":"والتأكيد «معقول» لا مطلق، لأن المراجعة تعمل بالعينة والحكم المهني، وتكاليفها محدودة بالوقت، وبعض الأدلة إقناعية لا قاطعة. من يقرأ «رأي» على أنه «شهادة قطعية» يقع في فجوة التوقعات."},
 {"type":"note","t":"قاعدة الامتحان: المسؤولية عن منع الغش واكتشافه على الإدارة، والمراجع مسؤول عن الحصول على تأكيد معقول بأن القوائم خالية من تحريف جوهري، سواء كان بسبب غش أو خطأ."}],
 "en":[{"type":"p","t":"The objective of an audit of financial statements is for the auditor to express an opinion on whether the statements are presented fairly, in all material respects, in accordance with the applicable financial reporting framework. The opinion is the output; it is neither a discovery of every error nor a guarantee against failure."},
 {"type":"table","title":"Who is responsible for what","head":["Party","Responsibility"],"rows":[
  ["Management","Preparing the statements, designing internal control, preventing and detecting fraud"],
  ["The auditor","Reasonable assurance with professional care, professional scepticism and sufficient evidence"],
  ["The audit committee","Oversight of reporting and of the relationship with the auditor"],
  ["The user","Reading the report and understanding the limits of assurance"]]},
 {"type":"p","t":"The assurance is reasonable rather than absolute because an audit works through sampling and judgement, its cost is bounded by time, and some evidence is persuasive rather than conclusive. Reading an opinion as a certificate of certainty is the expectation gap."},
 {"type":"note","t":"The exam rule: preventing and detecting fraud is management's responsibility; the auditor is responsible for obtaining reasonable assurance that the statements are free from material misstatement, whether caused by fraud or error."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"المسؤوليات المهنية تُختبر في أربعة مواضع: الالتزام بالمعايير، والشك المهني، والحكم المهني، وكفاية الأدلة. والإخلال بأي واحد منها لا يُغطيه نجاح الرأي في النهاية."},
 {"type":"table","title":"أربعة اختبارات للمسؤولية","head":["المبدأ","ما يعنيه عمليًا","الإخلال به"],"rows":[
  ["الالتزام بالمعايير","تنفيذ ما تطلبه المعايير أو تبرير الخروج عنه","تنفيذ جزئي بلا توثيق"],
  ["الشك المهني","عدم قبول دليل بلا فحص وتتبع المؤشرات","قبول إقرار الإدارة كما هو"],
  ["الحكم المهني","قرار موثق مبني على فهم المنشأة","تطبيق قالب جاهز على كل عميل"],
  ["كفاية الأدلة","دليل كافٍ وملائم لكل تأكيد جوهري","الاعتماد على مصدر واحد"]]},
 {"type":"p","t":"وحدود المراجعة يجب أن تُقال بصراحة في التقرير: المراجعة لا تُغني عن حكم المستخدم، ولا تُعد تقييمًا لجدارة الإدارة، ولا تُعد ضمانًا لاستمرار المنشأة. وهذه الحدود ليست أعذارًا، بل وصف لما يقدمه التأكيد."},
 {"type":"note","t":"سؤال يتكرر: هل يتحمل المراجع مسؤولية عدم اكتشاف غش محكم بلا مؤشرات؟ لا، ما دام قد خطط ونفذ بمهنية. المسؤولية تقع على الإهمال في التخطيط أو التنفيذ، لا على النتيجة وحدها."}],
 "en":[{"type":"p","t":"Professional responsibility is tested in four places: compliance with the standards, professional scepticism, professional judgement, and the sufficiency of evidence. Failure in any one of them is not cured by an opinion that turned out right."},
 {"type":"table","title":"Four tests of responsibility","head":["Principle","What it means in practice","How it is breached"],"rows":[
  ["Compliance with standards","Doing what the standards require or justifying a departure","Partial performance without documentation"],
  ["Professional scepticism","Not accepting evidence untested and following up indicators","Accepting management's representation as it stands"],
  ["Professional judgement","A documented decision built on understanding the entity","Applying a ready template to every client"],
  ["Sufficient evidence","Enough appropriate evidence for each material assertion","Relying on a single source"]]},
 {"type":"p","t":"The limits of an audit must be stated plainly in the report: an audit does not replace the user's judgement, is not an assessment of management's competence, and is not a guarantee of the entity's survival. These limits are a description of the assurance, not an excuse."},
 {"type":"note","t":"A recurring question: is the auditor responsible for missing a well-concealed fraud with no indicators? No, provided the work was planned and performed with professional care. Responsibility attaches to negligence in planning or performance, not to the outcome alone."}]})

S.append({"h_ar":"حالة عملية","h_en":"A case","ar":[
 {"type":"p","t":"شركة تطلب من المراجع استبعاد فرع خارجي من نطاق المراجعة لأنه «صغير»، والفرع يمثل ٢٢٪ من الأصول و١٨٪ من الإيراد، والأهمية النسبية المخططة ٥٪ من الأصول."},
 {"type":"calc","title":"هل الاستبعاد مقبول؟","lines":[
  ["الفرع من الأصول","٢٢٪"],
  ["الفرع من الإيراد","١٨٪"],
  ["الأهمية النسبية","٥٪ من الأصول"],
  ["الحكم","الاستبعاد غير مقبول — أثر أكبر من الأهمية"],
  ["الأثر على الرأي","تحديد نطاق يستوجب رأيًا معدلًا"]]},
 {"type":"p","t":"ولو كان الفرع ٣٪ من الأصول و٢٪ من الإيراد، وكانت إجراءات بديلة تعطي تأكيدًا معقولًا، لكان الاستبعاد مقبولًا مع توثيق الإجراءات البديلة وأساس القبول. الفرق بين الحالتين هو الأثر على القوائم لا رغبة الإدارة."},
 {"type":"note","t":"القراءة: تحديد النطاق قرار مهني موثق، لا اتفاق تجاري. ومن يقبل استبعادًا جوهريًا مقابل الأتعاب يخالف المسؤولية قبل أن يخالف الشكل."}],
 "en":[{"type":"p","t":"A company asks the auditor to exclude an overseas branch from the audit scope because it is small, while the branch represents 22% of assets and 18% of revenue, and planned materiality is 5% of assets."},
 {"type":"calc","title":"Is the exclusion acceptable?","lines":[
  ["Branch share of assets","22%"],
  ["Branch share of revenue","18%"],
  ["Materiality","5% of assets"],
  ["Judgement","The exclusion is unacceptable - the effect exceeds materiality"],
  ["Effect on the opinion","A scope limitation requiring a modified opinion"]]},
 {"type":"p","t":"Had the branch been 3% of assets and 2% of revenue, with alternative procedures giving reasonable assurance, the exclusion would be acceptable with the alternative procedures and the basis documented. What separates the two cases is the effect on the statements, not management's preference."},
 {"type":"note","t":"The reading: a scope decision is a documented professional judgement, not a commercial agreement. Accepting a material exclusion in exchange for the fee breaches responsibility before it breaches appearance."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات شائعة","head":["الخلط","التصحيح"],"rows":[
  ["المراجع يضمن عدم الغش","يقدم تأكيدًا معقولًا عن تحريف جوهري"],
  ["الرأي شهادة قطعية","رأي مبني على أدلة إقناعية"],
  ["الإدارة والمراجع مسؤولان معًا عن القوائم","الإدارة تُعد والمراجع يؤكد"],
  ["تحديد النطاق مسألة أتعاب","قرار مهني بالأثر على القوائم"],
  ["عدم اكتشاف غش = إهمال","الإهمال في التخطيط أو التنفيذ هو المعيار"]]},
 {"type":"p","t":"احفظ الصيغة كما هي: رأي في صدق وعدالة القوائم من كل جوانبها الجوهرية وفق الإطار المحاسبي المطبق. كل كلمة فيها تحمل معنى يُسأل عنه."}],
 "en":[{"type":"table","title":"Common confusions","head":["Confusion","Correction"],"rows":[
  ["The auditor guarantees against fraud","The auditor gives reasonable assurance about material misstatement"],
  ["The opinion is a certificate","An opinion built on persuasive evidence"],
  ["Management and the auditor share responsibility for the statements","Management prepares; the auditor assures"],
  ["Scope is a fee matter","A professional judgement measured by the effect on the statements"],
  ["Missing a fraud equals negligence","Negligence in planning or performance is the test"]]},
 {"type":"p","t":"Learn the sentence as it stands: an opinion on whether the statements are presented fairly, in all material respects, in accordance with the applicable framework. Every word in it carries meaning that can be examined."}]})

dump('es1-41',{"crumb_ar":CR,"crumb_en":CE,"chips":CH,"sections":S,
 "ar":{"title":"أهداف ومسؤوليات مراجعة القوائم المالية","sub":"من المسؤول عن ماذا، ومعنى التأكيد المعقول، وحدود المراجعة","tree":[{"t":"الهدف","kids":["رأي","تأكيد معقول","إطار محاسبي"]},{"t":"المسؤوليات","kids":["الإدارة","المراجع","لجنة المراجعة"]},{"t":"الاختبارات","kids":["المعايير","الشك","الحكم","الأدلة"]}],"mcq":[
 {"q":"هدف المراجعة هو:","opts":["إبداء رأي في صدق وعدالة القوائم من كل جوانبها الجوهرية","كشف كل خطأ","ضمان عدم الفشل","إعداد القوائم"],"a":0,"why":"الرأي لا الكشف الشامل."},
 {"q":"المسؤول عن منع الغش واكتشافه:","opts":["الإدارة","المراجع","لجنة المراجعة","المستخدم"],"a":0,"why":"مسؤولية إدارية."},
 {"q":"التأكيد الذي يقدمه المراجع:","opts":["معقول","مطلق","محدود دائمًا","لا شيء"],"a":0,"why":"حدود العينة والحكم."},
 {"q":"قبول إقرار الإدارة بلا فحص يخالف:","opts":["الشك المهني","الأهمية النسبية","الاستقلال","التوثيق فقط"],"a":0,"why":"الدليل يُفحص."},
 {"q":"فرع يمثل ٢٢٪ من الأصول مع أهمية ٥٪:","opts":["استبعاده غير مقبول","مقبول لأنه صغير","مقبول إن وافقت الإدارة","مقبول دائمًا"],"a":0,"why":"أثره أكبر من الأهمية."},
 {"q":"استبعاد فرع غير جوهري مع إجراءات بديلة:","opts":["مقبول مع التوثيق","غير مقبول مطلقًا","يستوجب رأيًا معدلًا","يستوجب سحب المهمة"],"a":0,"why":"الأثر على القوائم هو المعيار."},
 {"q":"حدود المراجعة تُذكر في التقرير لأنها:","opts":["وصف لما يقدمه التأكيد","أعذار للمراجع","شرط تعاقدي","إجراء شكلي"],"a":0,"why":"وصف لا عذر."},
 {"q":"عدم اكتشاف غش محكم بلا مؤشرات مع عمل سليم:","opts":["ليس إهمالًا","إهمالًا دائمًا","غشًا","مخالفة أخلاقية"],"a":0,"why":"المعيار هو العناية."},
 {"q":"المراجع مسؤول عن تحريف جوهري سواء كان:","opts":["بسبب غش أو خطأ","بسبب غش فقط","بسبب خطأ فقط","لا مسؤولية"],"a":0,"why":"الاثنان داخل الهدف."},
 {"q":"تطبيق قالب جاهز على كل عميل يخالف:","opts":["الحكم المهني","الاستقلال","السرية","الكفاية"],"a":0,"why":"كل عميل بظروفه."},
 {"q":"إعداد القوائم المالية مسؤولية:","opts":["الإدارة","المراجع","لجنة المراجعة","المستخدم"],"a":0,"why":"المراجع يؤكد فقط."},
 {"q":"«من كل جوانبها الجوهرية» تعني:","opts":["التركيز على ما يؤثر في قرار المستخدم","فحص ١٠٠٪ من المعاملات","إغفال الصغائر بلا معيار","تغطية كل رقم"],"a":0,"why":"الأهمية النسبية تحدد."}],
 "tree_en_placeholder":0},
 "en":{"title":"Objectives and responsibilities of the audit of financial statements","sub":"Who is responsible for what, what reasonable assurance means, and the limits of an audit","tree":[{"t":"Objective","kids":["Opinion","Reasonable assurance","Framework"]},{"t":"Responsibilities","kids":["Management","Auditor","Audit committee"]},{"t":"Tests","kids":["Standards","Scepticism","Judgement","Evidence"]}],"mcq":[
 {"q":"The objective of an audit is:","opts":["To express an opinion on whether the statements are fairly presented in all material respects","To detect every error","To guarantee against failure","To prepare the statements"],"a":0,"why":"An opinion, not total detection."},
 {"q":"Preventing and detecting fraud is the responsibility of:","opts":["Management","The auditor","The audit committee","The user"],"a":0,"why":"A management responsibility."},
 {"q":"The assurance an auditor provides is:","opts":["Reasonable","Absolute","Always limited","None"],"a":0,"why":"Sampling and judgement."},
 {"q":"Accepting management's representation untested breaches:","opts":["Professional scepticism","Materiality","Independence","Documentation only"],"a":0,"why":"Evidence is tested."},
 {"q":"A branch representing 22% of assets with 5% materiality:","opts":["Cannot be excluded","May be excluded as small","May be excluded with management's agreement","May always be excluded"],"a":0,"why":"Its effect exceeds materiality."},
 {"q":"Excluding an immaterial branch with alternative procedures:","opts":["Is acceptable with documentation","Is never acceptable","Requires a modified opinion","Requires withdrawing"],"a":0,"why":"Effect on the statements is the test."},
 {"q":"The limits of an audit appear in the report because they:","opts":["Describe the assurance given","Are excuses for the auditor","Are a contractual term","Are a formality"],"a":0,"why":"A description, not an excuse."},
 {"q":"Missing a well-concealed fraud with no indicators, where the work was sound, is:","opts":["Not negligence","Always negligence","Fraud","An ethical breach"],"a":0,"why":"The test is professional care."},
 {"q":"The auditor is responsible for material misstatement whether caused by:","opts":["Fraud or error","Fraud only","Error only","Neither"],"a":0,"why":"Both are within the objective."},
 {"q":"Applying a ready template to every client breaches:","opts":["Professional judgement","Independence","Confidentiality","Sufficiency"],"a":0,"why":"Each client has its own circumstances."},
 {"q":"Preparing the financial statements is the responsibility of:","opts":["Management","The auditor","The audit committee","The user"],"a":0,"why":"The auditor only assures."},
 {"q":"\"In all material respects\" means:","opts":["Focusing on what affects a user's decision","Testing 100% of transactions","Ignoring small items without a criterion","Covering every figure"],"a":0,"why":"Materiality defines it."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ٢: «أهداف ومسؤوليات مراجعة القوائم المالية». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "source_en":"Official ESAA syllabus, intermediate level, auditing, item 2: objectives and responsibilities of the audit of financial statements. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/"})
