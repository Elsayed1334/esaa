# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CR_AR="المستوى النهائي · المراجعة"; CR_EN="Final level · Auditing"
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
 {"type":"p","t":"مراجعة البيئة تعني أن المراجع لا ينظر للقوائم وحدها: ينظر إلى القوانين واللوائح التي تحكم النشاط وإلى التزام المنشأة بها، لأن المخالفة قد تُنتج التزامات وغرامات لا تظهر في الأرقام."},
 {"type":"table","title":"ما يُفحص","head":["المجال","الأثر"],"rows":[
  ["التراخيص","شرط مزاولة"],
  ["اللوائح البيئية","التزامات وغرامات"],
  ["الاشتراطات","قيود على النشاط"],
  ["الإفصاح","ما يجب بيانه"]]},
 {"type":"note","t":"قاعدة: الالتزام ليس رأيًا قانونيًا من المراجع، لكنه فحص لما يترتب على المخالفة من أثر جوهري على القوائم."}],
 "en":[{"type":"p","t":"Auditing the environment means the auditor does not look at the statements alone: they look at the laws and regulations governing the activity and the entity's compliance, because a breach can create liabilities and fines that never appear in the numbers."},
 {"type":"table","title":"What is examined","head":["Area","Effect"],"rows":[
  ["Licences","A condition of operating"],
  ["Environmental rules","Liabilities and fines"],
  ["Permits","Restrictions on the activity"],
  ["Disclosure","What must be stated"]]},
 {"type":"note","t":"The rule: compliance is not a legal opinion from the auditor, but a test of whether a breach has a material effect on the statements."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الفحص يبدأ بفهم الإطار: ما القوانين التي تحكم النشاط؟ ثم هل توجد مخالفات معلنة أو قضايا؟ ثم ما الأثر المالي المحتمل، وهل يبلغ حد الأهمية النسبية؟"},
 {"type":"table","title":"خطوات","head":["الخطوة","ما يُفعل"],"rows":[
  ["١","حصر القوانين الحاكمة"],
  ["٢","استفسار عن المخالفات"],
  ["٣","تقدير الأثر المالي"],
  ["٤","تقييم الإفصاح"]]},
 {"type":"p","t":"والفرق بين مخالفة بلا أثر جوهري ومخالفة تنتج غرامة كبيرة أو إيقاف نشاط هو الفرق بين ملاحظة تُبلَّغ للإدارة وموضوع يؤثر في الرأي."},
 {"type":"note","t":"وسؤال متكرر: هل المراجع مسؤول عن كشف كل مخالفة قانونية؟ لا؛ مسؤوليته عن الأثر الجوهري، وقد يحتاج رأي خبير قانوني."}],
 "en":[{"type":"p","t":"Testing starts with understanding the framework: which laws govern the activity? Then are there declared breaches or cases? Then what is the likely financial effect, and does it reach materiality?"},
 {"type":"table","title":"Steps","head":["Step","What is done"],"rows":[
  ["1","List the governing laws"],
  ["2","Enquire about breaches"],
  ["3","Estimate the financial effect"],
  ["4","Assess the disclosure"]]},
 {"type":"p","t":"The difference between a breach with no material effect and one producing a large fine or a suspension is the difference between a point reported to management and a matter affecting the opinion."},
 {"type":"note","t":"A recurring question: is the auditor responsible for finding every legal breach? No; the responsibility is for the material effect, and a legal expert's view may be needed."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: غرامة بيئية محتملة ٤٠٠٬٠٠٠، والأهمية النسبية ٣٠٠٬٠٠٠، ولا يوجد مخصص."},
 {"type":"calc","title":"الأثر","lines":[
  ["الغرامة المحتملة","٤٠٠٬٠٠٠"],
  ["الأهمية النسبية","٣٠٠٬٠٠٠"],
  ["الحكم","جوهري"],
  ["الأثر","التزام غير معترف به"],
  ["المطلوب","تعديل أو إفصاح"]]},
 {"type":"p","t":"ولو كانت الغرامة ١٠٠٬٠٠٠ فقط، لكانت أقل من الأهمية النسبية، ولبقيت ملاحظة تُبلَّغ للإدارة بلا أثر على الرأي — نفس المخالفة بنتيجتين بحسب المبلغ."},
 {"type":"calc","title":"مقارنة","lines":[
  ["غرامة ٤٠٠٬٠٠٠","جوهري → أثر على الرأي"],
  ["غرامة ١٠٠٬٠٠٠","غير جوهري → ملاحظة"],
  ["الفرق","٣٠٠٬٠٠٠"],
  ["المعيار","الأهمية النسبية"],
  ["القاعدة","الحكم بالمبلغ لا بالمخالفة"]]},
 {"type":"note","t":"القراءة: ٤٠٠٬٠٠٠ جوهري مقابل حد ٣٠٠٬٠٠٠، و١٠٠٬٠٠٠ ليس كذلك. والحكم يتغير بالمبلغ لا بنوع المخالفة."}],
 "en":[{"type":"p","t":"An illustrative example: a possible environmental fine of 400,000, materiality of 300,000, and no provision recognised."},
 {"type":"calc","title":"The effect","lines":[
  ["The possible fine","400,000"],
  ["Materiality","300,000"],
  ["The judgement","Material"],
  ["The effect","An unrecognised liability"],
  ["What is required","Adjustment or disclosure"]]},
 {"type":"p","t":"Had the fine been 100,000 it would be below materiality and would remain a management point with no effect on the opinion - the same breach with two outcomes depending on the amount."},
 {"type":"calc","title":"A comparison","lines":[
  ["A 400,000 fine","Material, affecting the opinion"],
  ["A 100,000 fine","Immaterial, a management point"],
  ["The difference","300,000"],
  ["The test","Materiality"],
  ["The rule","Judge by amount, not by the breach"]]},
 {"type":"note","t":"The reading: 400,000 is material against a 300,000 threshold and 100,000 is not. The judgement moves with the amount."}]})

pg('es2-82',"مراجعة البيئة والالتزام بالقوانين","التراخيص، والمخالفات، وأثرها الجوهري",
 "Auditing the environment and compliance","Licences, breaches, and their material effect",
 [{"t":"الإطار","kids":["قوانين","تراخيص"]},{"t":"المخالفة","kids":["غرامة","إيقاف"]},{"t":"الحكم","kids":["جوهري","إفصاح"]}],
 [{"t":"Framework","kids":["Laws","Licences"]},{"t":"Breach","kids":["Fine","Suspension"]},{"t":"Judgement","kids":["Material","Disclosure"]}],
 S,
 [{"q":"مراجعة البيئة تعني:","opts":["فحص الالتزام وأثره","رأيًا قانونيًا","تدقيقًا بيئيًا شاملًا","لا شيء"],"a":0,"why":"أثر جوهري."},
  {"q":"غرامة ٤٠٠٬٠٠٠ مقابل حد ٣٠٠٬٠٠٠:","opts":["جوهري","غير جوهري","لا يهم","يُلغي الرأي"],"a":0,"why":"أعلى من الحد."},
  {"q":"غرامة ١٠٠٬٠٠٠:","opts":["ملاحظة للإدارة","جوهري","إلغاء رأي","إفصاح إجباري"],"a":0,"why":"أقل من الحد."},
  {"q":"الحكم يتغير بـ:","opts":["المبلغ","نوع المخالفة","اسم الشركة","التاريخ"],"a":0,"why":"الأهمية النسبية."},
  {"q":"التراخيص:","opts":["شرط مزاولة","اختيار","تفصيل إداري","لا علاقة"],"a":0,"why":"شرط قانوني."},
  {"q":"مسؤولية المراجع:","opts":["الأثر الجوهري","كل مخالفة","لا مسؤولية","الرأي القانوني"],"a":0,"why":"حدود المسؤولية."},
  {"q":"قد يحتاج المراجع:","opts":["رأي خبير قانوني","رأي المساهمين","موافقة المصلحة","لا شيء"],"a":0,"why":"تقدير قانوني."},
  {"q":"المخالفة بلا مخصص:","opts":["التزام غير معترف به","لا أثر","إيراد","مصروف مدفوع"],"a":0,"why":"يجب الاعتراف أو الإفصاح."}],
 [{"q":"Auditing the environment means:","opts":["Testing compliance and its effect","A legal opinion","A full environmental audit","Nothing"],"a":0,"why":"The material effect."},
  {"q":"A 400,000 fine against a 300,000 threshold is:","opts":["Material","Immaterial","Irrelevant","Fatal to the opinion"],"a":0,"why":"Above the threshold."},
  {"q":"A 100,000 fine is:","opts":["A management point","Material","A withdrawn opinion","Mandatory disclosure"],"a":0,"why":"Below the threshold."},
  {"q":"The judgement moves with:","opts":["The amount","The type of breach","The name","The date"],"a":0,"why":"Materiality."},
  {"q":"Licences are:","opts":["A condition of operating","Optional","Administrative detail","Unrelated"],"a":0,"why":"A legal condition."},
  {"q":"The auditor's responsibility is:","opts":["The material effect","Every breach","None","A legal opinion"],"a":0,"why":"The limits of the duty."},
  {"q":"The auditor may need:","opts":["A legal expert's view","Shareholders' view","The authority's approval","Nothing"],"a":0,"why":"A legal assessment."},
  {"q":"A breach with no provision is:","opts":["An unrecognised liability","No effect","Income","A paid expense"],"a":0,"why":"Recognise or disclose."}],
 "منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ١٣: «مراجعة البيئة». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "Official ESAA syllabus, final level, auditing, item 13: auditing the environment. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/")
