# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CR_AR="المستوى المتوسط · المراجعة"; CR_EN="Intermediate level · Auditing"
CH=[["الفكرة ببساطة","The idea"],["التفصيل","The detail"],["مثال رقمي","Worked example"]]
def pg(slug,t_ar,sub_ar,t_en,sub_en,tree_ar,tree_en,secs,mcq_ar,mcq_en,src_ar,src_en):
    data={"crumb_ar":CR_AR,"crumb_en":CR_EN,"chips":CH,"sections":secs,
      "ar":{"title":t_ar,"sub":sub_ar,"tree":tree_ar,"mcq":mcq_ar},
      "en":{"title":t_en,"sub":sub_en,"tree":tree_en,"mcq":mcq_en},
      "source_ar":src_ar,"source_en":src_en,"slug":slug}
    p=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug+'.json')
    json.dump(data,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p,os.path.getsize(p))
BASE_AR="منهج ESAA الرسمي — المستوى النهائي، مادة الضرائب، %s، البند %s: «%s». الشرح والأمثلة والأسئلة من تأليفنا. النصوص القانونية والسعر المقرر يُقرآن من مصدرهما الرسمي: https://eta.gov.eg/ar/home — ولا ننقل نصوص القانون هنا."
BASE_EN="Official ESAA syllabus, final level, taxation, %s, item %s: %s. Explanations, examples and questions are ours. The legal text and the applicable rate are read from the official source: https://eta.gov.eg/ar/home - we do not reproduce the law's text here."




S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"مراجعة بنود القوائم تعني اختبار كل رقم من الأسفل للأعلى: هل البند موجود؟ هل هو ملك المنشأة؟ هل قيمته صحيحة؟ هل مسجل في الفترة الصح؟ وكل سؤال يقابله إجراء."},
 {"type":"table","title":"أسئلة البند","head":["السؤال","الإجراء"],"rows":[
  ["الوجود","مصادقات وتفتيش"],
  ["الملكية","مستندات وسندات"],
  ["القيمة","تقييم ومقارنة"],
  ["الفترة","قطع الاستحقاق"]]},
 {"type":"note","t":"قاعدة: المصادقة الخارجية دليل أقوى من مستند داخلي، لكنها لا تكفي وحدها: تُستخدم مع إجراءات أخرى لا بدلًا منها."}],
 "en":[{"type":"p","t":"Auditing statement captions means testing each figure bottom-up: does the item exist, does it belong to the entity, is it valued correctly, is it recorded in the right period? Every question has a procedure."},
 {"type":"table","title":"Questions about an item","head":["Question","Procedure"],"rows":[
  ["Existence","Confirmations and inspection"],
  ["Ownership","Documents and titles"],
  ["Valuation","Assessment and comparison"],
  ["Period","Cut-off testing"]]},
 {"type":"note","t":"The rule: external confirmation is stronger evidence than an internal document, but it is not enough alone; it is used with other procedures, not instead of them."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"لكل بند إجراءاته: المصادقات للمدينين، والجرد للمخزون، والبحث عن الالتزامات غير المسجلة للدائنين، واختبار القطع للمبيعات والمشتريات، والتقييم للمخزون والأصول."},
 {"type":"table","title":"بنود وإجراءاتها","head":["البند","الإجراء الأساسي"],"rows":[
  ["المدينون","مصادقة خارجية"],
  ["المخزون","حضور الجرد"],
  ["الدائنون","بحث عن التزامات"],
  ["الإيراد","اختبار القطع"],
  ["الأصول","تقييم واضمحلال"]]},
 {"type":"p","t":"والتحريفات المكتشفة تُجمع في جدول واحد يُقارن بالأهمية النسبية، وتُبلَّغ للإدارة. والجدول هو ما يدعم الرأي، لا الانطباع بعد انتهاء الاختبارات."},
 {"type":"note","t":"وسؤال متكرر: ماذا لو رفض العميل المصادقة؟ تُستخدم إجراءات بديلة، ويُوثّق الرفض وأثره على تقييم الخطر."}],
 "en":[{"type":"p","t":"Each caption has its procedures: confirmations for receivables, a count for inventory, a search for unrecorded liabilities for payables, cut-off testing for sales and purchases, and valuation work for inventory and assets."},
 {"type":"table","title":"Captions and their procedures","head":["Caption","Core procedure"],"rows":[
  ["Receivables","External confirmation"],
  ["Inventory","Attendance at the count"],
  ["Payables","A search for liabilities"],
  ["Revenue","Cut-off testing"],
  ["Assets","Valuation and impairment"]]},
 {"type":"p","t":"Misstatements found are accumulated in one schedule compared with materiality and reported to management. That schedule supports the opinion, not an impression formed after testing."},
 {"type":"note","t":"A recurring question: what if the client refuses confirmation? Alternative procedures are used, and the refusal and its effect on risk are documented."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: مدينون ٥٬٠٠٠٬٠٠٠، عينة ١٠٠ من ١٬٠٠٠ حساب، وتحريف مكتشف ٥٠٬٠٠٠."},
 {"type":"calc","title":"التعميم","lines":[
  ["رصيد المدينين","٥٬٠٠٠٬٠٠٠"],
  ["عدد الحسابات","١٬٠٠٠"],
  ["العينة","١٠٠"],
  ["التحريف في العينة","٥٠٬٠٠٠"],
  ["التقدير على المجتمع","٥٠٠٬٠٠٠"]]},
 {"type":"p","t":"التقدير ٥٠٠٬٠٠٠ يُقارن بالأهمية النسبية. فلو كانت ٣٠٠٬٠٠٠ فالتحريف جوهري ويجب تعديل أو إفصاح، ولو كانت ٨٠٠٬٠٠٠ فيبقى ملاحظة تُبلَّغ."},
 {"type":"calc","title":"المقارنة","lines":[
  ["التقدير","٥٠٠٬٠٠٠"],
  ["لو الجوهري ٣٠٠٬٠٠٠","جوهري"],
  ["لو الجوهري ٨٠٠٬٠٠٠","غير جوهري"],
  ["القاعدة","المقارنة بالحد لا بالعينة"],
  ["التوثيق","جدول التحريفات"]]},
 {"type":"note","t":"القراءة: ٥٠٠٬٠٠٠ تقدير التحريف من عينة ١٠٠، والحكم يتغير بتغير حد الجوهري. والجدول هو الأساس لا الانطباع."}],
 "en":[{"type":"p","t":"An illustrative example: receivables of 5,000,000, a sample of 100 out of 1,000 accounts, and a misstatement found of 50,000."},
 {"type":"calc","title":"Projection","lines":[
  ["The receivables balance","5,000,000"],
  ["Number of accounts","1,000"],
  ["The sample","100"],
  ["Misstatement in the sample","50,000"],
  ["The estimate for the population","500,000"]]},
 {"type":"p","t":"The 500,000 estimate is compared with materiality. At 300,000 the misstatement is material and needs adjustment or disclosure; at 800,000 it remains a reported point."},
 {"type":"calc","title":"The comparison","lines":[
  ["The estimate","500,000"],
  ["If materiality is 300,000","Material"],
  ["If materiality is 800,000","Immaterial"],
  ["The rule","Compare with the threshold, not the sample"],
  ["Documentation","The misstatement schedule"]]},
 {"type":"note","t":"The reading: 500,000 is the projected misstatement from a sample of 100, and the judgement moves with materiality. The schedule is the basis, not an impression."}]})

pg('es1-62',"مراجعة بنود القوائم المالية","الوجود والملكية والقيمة والفترة",
 "Auditing statement captions","Existence, ownership, valuation and period",
 [{"t":"الأسئلة","kids":["وجود","ملكية","قيمة","فترة"]},{"t":"الأدلة","kids":["مصادقة","جرد","قطع"]}],
 [{"t":"Questions","kids":["Existence","Ownership","Valuation","Period"]},{"t":"Evidence","kids":["Confirmation","Count","Cut-off"]}],
 S,
 [{"q":"المدينون يُختبرون أساسًا بـ:","opts":["مصادقة خارجية","جرد","قطع","تقييم"],"a":0,"why":"دليل خارجي."},
  {"q":"١٠٠ ÷ ١٬٠٠٠ يساوي:","opts":["١٠٪","١٪","٢٠٪","٥٪"],"a":0,"why":"نسبة العينة."},
  {"q":"تعميم ٥٠٬٠٠٠ من ١٠٪:","opts":["٥٠٠٬٠٠٠","٥٠٬٠٠٠","٥٬٠٠٠٬٠٠٠","١٠٠٬٠٠٠"],"a":0,"why":"تقدير المجتمع."},
  {"q":"٥٠٠٬٠٠٠ مقابل حد ٣٠٠٬٠٠٠:","opts":["جوهري","غير جوهري","لا يهم","يُلغي الرأي"],"a":0,"why":"أعلى من الحد."},
  {"q":"المخزون يُختبر بـ:","opts":["حضور الجرد","المصادقة","القطع","التقييم فقط"],"a":0,"why":"إجراء أساسي."},
  {"q":"رفض المصادقة:","opts":["إجراءات بديلة وتوثيق","إهمال","رأي معارض فورًا","لا أثر"],"a":0,"why":"بديل موثق."},
  {"q":"اختبار القطع يخص:","opts":["الفترة","القيمة","الملكية","الوجود"],"a":0,"why":"توقيت التسجيل."},
  {"q":"جدول التحريفات:","opts":["أساس الرأي","اختياري","للمصلحة","لا يُوثّق"],"a":0,"why":"يدعم الحكم."}],
 [{"q":"Receivables are tested mainly by:","opts":["External confirmation","A count","Cut-off","Valuation"],"a":0,"why":"External evidence."},
  {"q":"100 / 1,000 equals:","opts":["10%","1%","20%","5%"],"a":0,"why":"The sample rate."},
  {"q":"Projecting 50,000 from 10% gives:","opts":["500,000","50,000","5,000,000","100,000"],"a":0,"why":"The population estimate."},
  {"q":"500,000 against a 300,000 threshold is:","opts":["Material","Immaterial","Irrelevant","Fatal to the opinion"],"a":0,"why":"Above the threshold."},
  {"q":"Inventory is tested by:","opts":["Attending the count","Confirmation","Cut-off","Valuation only"],"a":0,"why":"The core procedure."},
  {"q":"A refused confirmation:","opts":["Alternative procedures, documented","Ignored","An immediate adverse opinion","No effect"],"a":0,"why":"A documented alternative."},
  {"q":"Cut-off testing concerns:","opts":["The period","Value","Ownership","Existence"],"a":0,"why":"Timing of recording."},
  {"q":"The misstatement schedule is:","opts":["The basis of the opinion","Optional","For the authority","Undocumented"],"a":0,"why":"It supports the judgement."}],
 "منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ٧: «مراجعة بنود القوائم المالية». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "Official ESAA syllabus, intermediate level, auditing, item 7: auditing statement captions. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/")
