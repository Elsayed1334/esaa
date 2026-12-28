# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"واجبات مراقب الحسابات هي ما يفرضه عليه القانون والميثاق: تعيين وقبول المهمة، والاستقلال، والسرية، والعناية المهنية، والإبلاغ عن المخالفات، والاحتفاظ بالأوراق، وتحديد المسؤولية عند التقصير."},
 {"type":"table","title":"الواجب ومصدره","head":["الواجب","المصدر"],"rows":[
  ["قبول المهمة بكفاية واستقلال","الميثاق ومعايير المراجعة"],
  ["السرية وعدم إفشاء معلومات العميل","الميثاق"],
  ["الإبلاغ عن مخالفات جسيمة","القانون والميثاق"],
  ["الاحتفاظ بأوراق العمل","القانون والميثاق"],
  ["المسؤولية عند التقصير","القانون المدني والتجاري"]]},
 {"type":"p","t":"والواجبات ليست قائمة شرفية: الإخلال بها يُنتج مسؤولية مهنية وتأديبية، وقد يُنتج مسؤولية مدنية تجاه العميل أو الغير في حدود ما يقرره القانون."},
 {"type":"note","t":"قاعدة: الاستقلال ليس حالة نفسية بل حالة موثقة. كل علاقة أو خدمة أخرى تقدمها للعميل تُقيَّم قبل القبول وبعده، ولا يُفترض أنها مقبولة لأنها «مساعدة صغيرة»."}],
 "en":[{"type":"p","t":"The auditor's duties are what law and the code impose: accepting an engagement with competence and independence, independence itself, confidentiality, professional care, reporting irregularities, retaining working papers, and liability where the work falls short."},
 {"type":"table","title":"The duty and its source","head":["Duty","Source"],"rows":[
  ["Accepting with competence and independence","The code and auditing standards"],
  ["Confidentiality of client information","The code"],
  ["Reporting serious irregularities","Law and the code"],
  ["Retaining working papers","Law and the code"],
  ["Liability for negligence","Civil and commercial law"]]},
 {"type":"p","t":"These duties are not an honour list: a breach produces professional and disciplinary consequences, and may produce civil liability towards the client or third parties within what the law provides."},
 {"type":"note","t":"The rule: independence is not a state of mind but a documented state. Every relationship or additional service for the client is assessed before acceptance and afterwards, and is not assumed acceptable because it is a small favour."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الاستقلال يختبر في موضعين: الاستقلال الفعلي (لا مصلحة ولا علاقة تُضعف الحكم)، والاستقلال الظاهري (لا يبدو للغير أنه ضعيف). والثاني لا يقل أهمية لأنه يحمي ثقة السوق."},
 {"type":"table","title":"مؤشرات خطر الاستقلال","head":["المؤشر","الإجراء"],"rows":[
  ["أتعاب غير مراجعة كبيرة نسبيًا","تقييم الضمانات أو رفض الخدمة"],
  ["أتعاب متأخرة عن سنة سابقة","تقييم أثرها على الحكم"],
  ["علاقة قرابة أو وظيفة سابقة لدى العميل","استبعاد الفريق المعني"],
  ["قرض أو مصلحة مالية","إزالة المصلحة فورًا"],
  ["خدمة إعداد القوائم للعميل","ضمانات ومراجعة مستقلة"]]},
 {"type":"p","t":"أما المسؤولية عند التقصير فتُقاس بمعيار العناية المهنية لا بالنتيجة: هل التزم المراجع بالمعايير؟ هل وثق حكمه؟ هل نبه إلى ما كان يجب أن ينبه إليه؟ والخطأ في الحكم المقبول ليس إهمالًا."},
 {"type":"note","t":"والسرية ليست مطلقة: تُرفع عند وجود التزام قانوني أو مهني بالإفصاح، أو عند الدفاع عن النفس في دعوى. والخطأ أن تُرفع لأسباب تجارية."}],
 "en":[{"type":"p","t":"Independence is tested in two places: independence in fact (no interest or relationship that weakens judgement) and independence in appearance (no perception that it is weakened). The second matters as much because it protects market confidence."},
 {"type":"table","title":"Independence risk indicators","head":["Indicator","Response"],"rows":[
  ["Non-audit fees that are large relative to audit fees","Assess safeguards or decline the service"],
  ["Fees unpaid from a prior year","Assess the effect on judgement"],
  ["A family relationship or prior employment with the client","Remove the individual from the team"],
  ["A loan or a financial interest","Eliminate the interest immediately"],
  ["Preparing the client's statements","Safeguards and independent review"]]},
 {"type":"p","t":"Liability for negligence is measured against the standard of professional care rather than the outcome: did the auditor follow the standards, document the judgement, and flag what should have been flagged? An error inside an acceptable judgement is not negligence."},
 {"type":"note","t":"Confidentiality is not absolute: it yields to a legal or professional duty to disclose, or to defending oneself in a claim. The error is lifting it for commercial reasons."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"أتعاب المراجعة ٥٠٠٬٠٠٠، وأتعاب خدمات أخرى للعميل نفسه ٣٥٠٬٠٠٠، وإجمالي دخل المكتب من العميل ٨٥٠٬٠٠٠."},
 {"type":"calc","title":"قياس الاعتماد الاقتصادي","lines":[
  ["أتعاب المراجعة","٥٠٠٬٠٠٠"],
  ["خدمات أخرى","٣٥٠٬٠٠٠"],
  ["الإجمالي","٨٥٠٬٠٠٠"],
  ["نسبة الخدمات الأخرى = ٣٥٠ ÷ ٥٠٠","٧٠٪ من أتعاب المراجعة"],
  ["الحكم","مؤشر خطر استقلال يستوجب ضمانات موثقة"]]},
 {"type":"p","t":"ولو رفض المكتب الخدمة الأخرى لبقي ٥٠٠٬٠٠٠ من المراجعة، وهذا مقبول إن كان العميل ليس عميلًا رئيسيًا للمكتب بحسب سياسته المكتوبة."},
 {"type":"calc","title":"القرار","lines":[
  ["البديل الأول","الاحتفاظ بالخدمة مع مراجعة مستقلة وضمانات"],
  ["البديل الثاني","رفض الخدمة الأخرى"],
  ["المعيار","سياسته المكتوبة وحدود الاستقلال"],
  ["المطلوب توثيقه","التقييم والقرار والضمانات"],
  ["الخطأ","القبول بلا تقييم مكتوب"]]},
 {"type":"note","t":"القراءة: النسبة ٧٠٪ ليست مخالفة في ذاتها، لكنها تستوجب تقييمًا موثقًا. المخالفة أن تُقبل بلا تقييم، أو أن يُدعى أن الرقم صغير."}],
 "en":[{"type":"p","t":"Audit fees are 500,000, fees for other services to the same client are 350,000, and total income from the client is 850,000."},
 {"type":"calc","title":"Measuring economic dependence","lines":[
  ["Audit fees","500,000"],
  ["Other services","350,000"],
  ["Total","850,000"],
  ["Other services as a share of audit fees = 350 / 500","70%"],
  ["Judgement","An independence risk indicator requiring documented safeguards"]]},
 {"type":"p","t":"Had the firm declined the other service, 500,000 of audit fees would remain, which is acceptable where the client is not a major client under the firm's written policy."},
 {"type":"calc","title":"The decision","lines":[
  ["Option one","Keep the service with independent review and safeguards"],
  ["Option two","Decline the other service"],
  ["The criterion","The firm's written policy and independence limits"],
  ["What must be documented","The assessment, the decision and the safeguards"],
  ["The error","Accepting with no written assessment"]]},
 {"type":"note","t":"The reading: 70% is not a breach in itself, but it demands a documented assessment. The breach is accepting without one, or claiming the number is small."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["الاستقلال شعور داخلي","حالة موضوعية موثقة"],
  ["السرية مطلقة","تُرفع لواجب قانوني أو دفاع"],
  ["الإهمال = نتيجة خاطئة","الإهمال = إخلال بالعناية"],
  ["الخدمات الأخرى ممنوعة دائمًا","تُقيَّم بضمانات أو تُرفض"],
  ["الأوراق تُحفظ حتى انتهاء المهمة","تُحفظ للمدة التي يحددها القانون"]]},
 {"type":"p","t":"واحفظ الثلاثية: كفاية، استقلال، توثيق. أي مهمة تُختبر بها قبل القبول وبعده، وعند الشك في أي واحدة منها يُسأل قبل أن يُعمل."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["Independence is a feeling","It is an objective, documented state"],
  ["Confidentiality is absolute","It yields to a legal duty or to a defence"],
  ["Negligence means a wrong outcome","Negligence means a failure of care"],
  ["Other services are always prohibited","They are assessed with safeguards or declined"],
  ["Papers are kept only until the engagement ends","They are kept for the period the law sets"]]},
 {"type":"p","t":"Remember the triad: competence, independence, documentation. Every engagement is tested against it before acceptance and after, and doubt about any one is resolved before work begins."}]})

page('es1-51', "واجبات مراقب الحسابات ومسؤولياته", "الاستقلال، والسرية، والمسؤولية عند التقصير",
 "The auditor's duties and responsibilities", "Independence, confidentiality, and liability for negligence",
 [{"t":"الواجبات","kids":["قبول","استقلال","سرية","إبلاغ"]},{"t":"الاستقلال","kids":["فعلي","ظاهري","ضمانات"]},{"t":"المسؤولية","kids":["عناية","توثيق","مسؤولية مدنية"]}],
 [{"t":"Duties","kids":["Acceptance","Independence","Confidentiality","Reporting"]},{"t":"Independence","kids":["In fact","In appearance","Safeguards"]},{"t":"Liability","kids":["Care","Documentation","Civil liability"]}],
 [{"q":"الاستقلال يُختبر في:","opts":["الواقع والمظهر","الواقع فقط","المظهر فقط","الأتعاب"],"a":0,"why":"موضعان."},
  {"q":"أتعاب مراجعة ٥٠٠٬٠٠٠ وخدمات أخرى ٣٥٠٬٠٠٠ تعني نسبة:","opts":["٧٠٪ من أتعاب المراجعة","٣٥٪","٥٠٪","٨٥٪"],"a":0,"why":"٣٥٠ ÷ ٥٠٠."},
  {"q":"نسبة ٧٠٪ في ذاتها:","opts":["مؤشر يستوجب تقييمًا موثقًا","مخالفة مؤكدة","مقبولة بلا تقييم","ممنوعة قانونًا"],"a":0,"why":"مؤشر لا حكم."},
  {"q":"الخطأ في القبول:","opts":["بلا تقييم مكتوب","مع ضمانات","مع مراجعة مستقلة","مع رفض الخدمة"],"a":0,"why":"التوثيق شرط."},
  {"q":"المسؤولية عند التقصير تُقاس بـ:","opts":["العناية المهنية","النتيجة","الأتعاب","حجم العميل"],"a":0,"why":"معيار العناية."},
  {"q":"السرية تُرفع عند:","opts":["واجب قانوني أو دفاع عن النفس","طلب تجاري","رغبة الشريك","ضغط العميل"],"a":0,"why":"استثناءات محددة."},
  {"q":"قرض للمراجع من العميل:","opts":["مصلحة تُزال فورًا","مقبول","مسألة شكلية","يُفصح عنه فقط"],"a":0,"why":"خطر استقلال جوهري."},
  {"q":"أوراق العمل تُحفظ:","opts":["للمدة التي يحددها القانون والميثاق","حتى نهاية المهمة","سنة واحدة","لا تُحفظ"],"a":0,"why":"مدة مقررة."},
  {"q":"خدمة إعداد القوائم للعميل:","opts":["تحتاج ضمانات ومراجعة مستقلة","ممنوعة دائمًا","بلا قيود","بديل عن المراجعة"],"a":0,"why":"ضمانات."},
  {"q":"الخطأ في حكم مهني مقبول:","opts":["ليس إهمالًا","إهمال دائمًا","غش","مخالفة أخلاقية"],"a":0,"why":"الحكم لا النتيجة."},
  {"q":"الإبلاغ عن مخالفات جسيمة:","opts":["واجب قانوني ومهني","اختياري","ممنوع","سرّي"],"a":0,"why":"واجب."},
  {"q":"الاستقلال الظاهري مهم لأنه:","opts":["يحمي ثقة السوق","شكلي","يرفع الأتعاب","يُرضي العميل"],"a":0,"why":"ثقة لا شكل."}],
 [{"q":"Independence is tested in:","opts":["Fact and appearance","Fact only","Appearance only","The fee"],"a":0,"why":"Two places."},
  {"q":"Audit fees of 500,000 with other services of 350,000 is a ratio of:","opts":["70% of audit fees","35%","50%","85%"],"a":0,"why":"350 / 500."},
  {"q":"A 70% ratio in itself is:","opts":["An indicator requiring a documented assessment","A certain breach","Acceptable with no assessment","Legally prohibited"],"a":0,"why":"An indicator, not a verdict."},
  {"q":"The error in acceptance is:","opts":["Accepting with no written assessment","Accepting with safeguards","Accepting with independent review","Declining the service"],"a":0,"why":"Documentation is the condition."},
  {"q":"Liability for negligence is measured by:","opts":["Professional care","The outcome","The fee","Client size"],"a":0,"why":"The standard of care."},
  {"q":"Confidentiality yields to:","opts":["A legal duty or self defence","A commercial request","A partner's wish","Client pressure"],"a":0,"why":"Narrow exceptions."},
  {"q":"A loan from the client to the auditor is:","opts":["An interest removed immediately","Acceptable","A formality","Disclosure only"],"a":0,"why":"A fundamental independence risk."},
  {"q":"Working papers are retained:","opts":["For the period set by law and the code","Until the engagement ends","One year","Not at all"],"a":0,"why":"A set period."},
  {"q":"Preparing the client's statements:","opts":["Requires safeguards and independent review","Is always prohibited","Has no conditions","Replaces the audit"],"a":0,"why":"Safeguards."},
  {"q":"An error within an acceptable professional judgement is:","opts":["Not negligence","Always negligence","Fraud","An ethical breach"],"a":0,"why":"Judgement, not outcome."},
  {"q":"Reporting serious irregularities is:","opts":["A legal and professional duty","Optional","Prohibited","Confidential"],"a":0,"why":"A duty."},
  {"q":"Independence in appearance matters because:","opts":["It protects market confidence","It is formal","It raises fees","It pleases the client"],"a":0,"why":"Confidence, not form."}],
 S, ("١٦","واجبات مراقب الحسابات"), ("16","the auditor's duties"))
