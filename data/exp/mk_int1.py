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
 {"type":"p","t":"عمليات التأكد ليست كلها مراجعة: المراجعة أعلى مستوى تأكيد على القوائم، والفحص المحدود تأكيد أقل، والإجراءات المتفق عليها لا تعطي رأيًا أصلًا بل تقرير وقائع. الفرق في مستوى التأكيد ومستوى المسؤولية."},
 {"type":"table","title":"ثلاثة مستويات","head":["العملية","التأكيد"],"rows":[
  ["مراجعة كاملة","تأكيد معقول"],
  ["فحص محدود","تأكيد محدود"],
  ["إجراءات متفق عليها","لا رأي، وقائع فقط"]]},
 {"type":"note","t":"قاعدة: لا تُستخدم كلمة «رأي» إلا في المراجعة والفحص. في الإجراءات المتفق عليها لا يوجد رأي، ومن يكتبه يتحمل مسؤولية لم يقبلها."}],
 "en":[{"type":"p","t":"Assurance engagements are not all audits: an audit gives the highest level of assurance on the statements, a review gives less, and agreed-upon procedures give no opinion at all, only a report of findings. The difference is in the level of assurance and of responsibility."},
 {"type":"table","title":"Three levels","head":["Engagement","Assurance"],"rows":[
  ["A full audit","Reasonable assurance"],
  ["A limited review","Limited assurance"],
  ["Agreed-upon procedures","No opinion, findings only"]]},
 {"type":"note","t":"The rule: the word opinion belongs only to an audit or a review. Agreed-upon procedures carry no opinion, and writing one accepts responsibility never taken on."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الإطار يحدد ثلاثة أطراف: الممارس، والطرف المسؤول (الإدارة)، والمستخدم المستهدف. والتقرير يُكتب للمستخدم المستهدف لا للجميع، وهذا يحدد مستوى التفصيل والقيود."},
 {"type":"table","title":"عناصر الإطار","head":["العنصر","المعنى"],"rows":[
  ["الأطراف الثلاثة","ممارس ومسؤول ومستخدم"],
  ["الموضوع","معلومات قابلة للقياس"],
  ["المعايير","ملائمة للمهمة"],
  ["التقرير","مكتوب بشكل مناسب"]]},
 {"type":"p","t":"والفرق بين التأكيد المعقول والمحدود ليس في الجهد فقط: الأول يقلل خطر المهمة لدرجة منخفضة، والثاني لدرجة متوسطة. ولهذا لا يُصاغ الفحص المحدود كأنه مراجعة."},
 {"type":"note","t":"وسؤال متكرر: هل يمكن قبول مهمة تأكيد بلا معايير ملائمة؟ لا؛ المعايير الملائمة شرط لقبول المهمة."}],
 "en":[{"type":"p","t":"The framework defines three parties: the practitioner, the responsible party (management) and the intended user. The report is written for the intended user, not for everyone, and that fixes the level of detail and the limits."},
 {"type":"table","title":"Elements of the framework","head":["Element","Meaning"],"rows":[
  ["Three parties","Practitioner, responsible party, user"],
  ["The subject matter","Measurable information"],
  ["The criteria","Suitable for the engagement"],
  ["The report","Written in an appropriate form"]]},
 {"type":"p","t":"The difference between reasonable and limited assurance is not only effort: the first reduces engagement risk to a low level, the second to a moderate one. That is why a review is not worded as an audit."},
 {"type":"note","t":"A recurring question: can an assurance engagement be accepted without suitable criteria? No; suitable criteria are a condition of acceptance."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: مهمة على بند واحد بقيمة ١٢٬٠٠٠٬٠٠٠، والأهمية النسبية للمهمة ٢٤٠٬٠٠٠ (٢٪)."},
 {"type":"calc","title":"من الحجم إلى الجهد","lines":[
  ["قيمة البند","١٢٬٠٠٠٬٠٠٠"],
  ["الأهمية النسبية ٢٪","٢٤٠٬٠٠٠"],
  ["في المراجعة","أدلة كافية لخفض الخطر"],
  ["في الفحص المحدود","إجراءات أقل وتأكيد محدود"],
  ["في الإجراءات المتفق عليها","وقائع بلا رأي"]]},
 {"type":"p","t":"ولو طلب العميل رأيًا في مهمة إجراءات متفق عليها، فالجواب المهني: لا رأي في هذا النوع، والتقرير يعرض الوقائع فقط. وقبول الصياغة يوسّع المسؤولية بلا أساس."},
 {"type":"calc","title":"مستوى التأكيد","lines":[
  ["مراجعة","تأكيد معقول"],
  ["فحص محدود","تأكيد محدود"],
  ["إجراءات متفق عليها","لا تأكيد"],
  ["الأثر على المسؤولية","أعلى في المراجعة"],
  ["القاعدة","الصياغة تتبع مستوى التأكيد"]]},
 {"type":"note","t":"القراءة: ٢٤٠٬٠٠٠ حد الجوهري في المثال، والجهد يتغير بنوع المهمة لا برقم واحد. والصياغة تتبع النوع."}],
 "en":[{"type":"p","t":"An illustrative example: an engagement on one item of 12,000,000, with engagement materiality of 240,000 (2%)."},
 {"type":"calc","title":"From size to effort","lines":[
  ["The item's value","12,000,000"],
  ["Materiality at 2%","240,000"],
  ["In an audit","Enough evidence to reduce risk"],
  ["In a limited review","Fewer procedures, limited assurance"],
  ["In agreed-upon procedures","Findings, with no opinion"]]},
 {"type":"p","t":"If a client asks for an opinion in an agreed-upon procedures engagement, the professional answer is that this type carries no opinion and the report states findings only. Accepting the wording widens liability with no basis."},
 {"type":"calc","title":"The level of assurance","lines":[
  ["An audit","Reasonable assurance"],
  ["A limited review","Limited assurance"],
  ["Agreed-upon procedures","No assurance"],
  ["Effect on liability","Highest in an audit"],
  ["The rule","Wording follows the level of assurance"]]},
 {"type":"note","t":"The reading: 240,000 is the materiality in the example, and the effort changes with the type of engagement. The wording follows the type."}]})

pg('es1-60',"الإطار العام لعمليات التأكد","ثلاثة مستويات تأكيد وثلاثة أطراف",
 "The general framework of assurance engagements","Three levels of assurance and three parties",
 [{"t":"المستويات","kids":["مراجعة","فحص محدود","إجراءات"]},{"t":"الأطراف","kids":["ممارس","مسؤول","مستخدم"]}],
 [{"t":"Levels","kids":["Audit","Review","Procedures"]},{"t":"Parties","kids":["Practitioner","Responsible","User"]}],
 S,
 [{"q":"الإجراءات المتفق عليها تعطي:","opts":["لا رأي","تأكيدًا معقولًا","تأكيدًا محدودًا","رأيًا مشروطًا"],"a":0,"why":"وقائع فقط."},
  {"q":"١٢٬٠٠٠٬٠٠٠ × ٢٪ يساوي:","opts":["٢٤٠٬٠٠٠","١٢٠٬٠٠٠","٢٬٤٠٠٬٠٠٠","٢٤٬٠٠٠"],"a":0,"why":"الأهمية النسبية."},
  {"q":"أعلى تأكيد في:","opts":["المراجعة","الفحص المحدود","الإجراءات","لا فرق"],"a":0,"why":"تأكيد معقول."},
  {"q":"الفحص المحدود يعطي:","opts":["تأكيدًا محدودًا","معقولًا","لا شيء","رأيًا قاطعًا"],"a":0,"why":"أقل من المراجعة."},
  {"q":"أطراف الإطار:","opts":["ثلاثة","اثنان","أربعة","خمسة"],"a":0,"why":"ممارس ومسؤول ومستخدم."},
  {"q":"التقرير يُكتب لـ:","opts":["المستخدم المستهدف","الجميع","الإدارة فقط","المصلحة"],"a":0,"why":"جمهور محدد."},
  {"q":"المعايير الملائمة:","opts":["شرط قبول المهمة","اختيارية","غير مطلوبة","للمراجعة فقط"],"a":0,"why":"شرط أساسي."},
  {"q":"صياغة رأي في الإجراءات المتفق عليها:","opts":["خطأ يوسّع المسؤولية","صحيحة","مطلوبة","محايدة"],"a":0,"why":"لا رأي في هذا النوع."}],
 [{"q":"Agreed-upon procedures give:","opts":["No opinion","Reasonable assurance","Limited assurance","A qualified opinion"],"a":0,"why":"Findings only."},
  {"q":"12,000,000 x 2% equals:","opts":["240,000","120,000","2,400,000","24,000"],"a":0,"why":"Materiality."},
  {"q":"The highest assurance is in:","opts":["An audit","A limited review","Procedures","All equal"],"a":0,"why":"Reasonable assurance."},
  {"q":"A limited review gives:","opts":["Limited assurance","Reasonable assurance","None","A definitive opinion"],"a":0,"why":"Less than an audit."},
  {"q":"The framework has:","opts":["Three parties","Two","Four","Five"],"a":0,"why":"Practitioner, responsible party, user."},
  {"q":"The report is written for:","opts":["The intended user","Everyone","Management only","The authority"],"a":0,"why":"A defined audience."},
  {"q":"Suitable criteria are:","opts":["A condition of acceptance","Optional","Not required","For audits only"],"a":0,"why":"A basic condition."},
  {"q":"The word opinion in agreed-upon procedures is:","opts":["An error that widens liability","Correct","Required","Neutral"],"a":0,"why":"No opinion in this type."}],
 "منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ١: «الإطار العام لعمليات التأكد». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "Official ESAA syllabus, intermediate level, auditing, item 1: the general framework of assurance engagements. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/")
