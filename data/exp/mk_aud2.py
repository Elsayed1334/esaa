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
 {"type":"p","t":"لما تختفي الورقة تختفي معها أدلة كان المراجع يعتمد عليها: التوقيع والخط والختم وترتيب المستندات. المراجعة في نظم التشغيل الإلكتروني تعني إعادة بناء الدليل من النظام: صلاحيات وسجلات ورقابة على البيانات نفسها."},
 {"type":"table","title":"ما يتغير","head":["العنصر","الأثر"],"rows":[
  ["الدليل","إلكتروني لا ورقي"],
  ["التوقيع","إلكتروني بضوابط"],
  ["السجلات","قابلة للتغيير بلا أثر"],
  ["الرقابة","على النظام لا على الملف"]]},
 {"type":"note","t":"قاعدة: غياب الورق لا يعني غياب الدليل، لكنه يعني أن الدليل يُختبر من النظام: من يدخل، وماذا يعدّل، ومن يوافق."}],
 "en":[{"type":"p","t":"When paper disappears so does the evidence the auditor relied on: the signature, the handwriting, the stamp, the order of documents. Auditing in electronic systems means rebuilding the evidence from the system: access rights, logs and control over the data itself."},
 {"type":"table","title":"What changes","head":["Element","Effect"],"rows":[
  ["Evidence","Electronic, not paper"],
  ["Signature","Electronic, with controls"],
  ["Records","Changeable without trace"],
  ["Control","Over the system, not the file"]]},
 {"type":"note","t":"The rule: no paper does not mean no evidence, but the evidence is tested from the system: who enters, who edits, who approves."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الاختبار يبدأ بالصلاحيات: هل الفصل بين المهام موجود في النظام؟ ثم بالسجلات: هل تُسجل من عدّل ومتى وقبل وبعد؟ ثم بضوابط الإدخال: هل يرفض النظام بيانات غير منطقية؟"},
 {"type":"table","title":"إجراءات أساسية","head":["الإجراء","الهدف"],"rows":[
  ["فحص الصلاحيات","فصل المهام"],
  ["فحص السجلات","إثبات التعديل"],
  ["فحص ضوابط الإدخال","منع الخطأ"],
  ["فحص النسخ الاحتياطي","استمرارية الدليل"]]},
 {"type":"p","t":"وإذا لم تكن السجلات موجودة أو كانت قابلة للتعديل بلا أثر، يصبح الاعتماد على النظام دليلًا ضعيفًا، ويُستبدل أو يُدعم باختبار البيانات نفسها بأدوات التحليل."},
 {"type":"note","t":"وسؤال متكرر: هل مراجعة النظام تعني مراجعة كل سطر كود؟ لا؛ تُختبر الضوابط العامة وضوابط التطبيق المؤثرة في القوائم."}],
 "en":[{"type":"p","t":"Testing starts with access rights: is segregation of duties built into the system? Then the logs: is it recorded who changed what, when, and before and after? Then input controls: does the system reject illogical data?"},
 {"type":"table","title":"Core procedures","head":["Procedure","Purpose"],"rows":[
  ["Testing access rights","Segregation of duties"],
  ["Testing the logs","Evidence of change"],
  ["Testing input controls","Preventing error"],
  ["Testing backups","Continuity of evidence"]]},
 {"type":"p","t":"If logs are absent or editable without trace, the system is weak evidence and is replaced or supported by testing the data itself with analysis tools."},
 {"type":"note","t":"A recurring question: does auditing the system mean auditing every line of code? No; general controls and the application controls affecting the statements are tested."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: ١٠٬٠٠٠ قيد شراء بنظام إلكتروني، وعينة ٢٠٠ قيد، و١٠ قيود بلا موافقة مسبقة."},
 {"type":"calc","title":"من العينة إلى التقدير","lines":[
  ["عدد القيود","١٠٬٠٠٠"],
  ["العينة","٢٠٠"],
  ["قيود بلا موافقة","١٠"],
  ["نسبة العينة","٥٪"],
  ["التقدير على المجتمع","٥٠٠ قيد"]]},
 {"type":"p","t":"التقدير ٥٠٠ قيد يعني أن ضابط الموافقة غير فعال، وهذا يوجّه المراجع لتوسيع الاختبار أو تعديل تقييمه للخطر، لا لتسجيل ١٠ ملاحظات فقط."},
 {"type":"calc","title":"أثر النتيجة","lines":[
  ["نسبة الخطأ ٥٪","ضابط غير فعال"],
  ["التقدير","٥٠٠ قيد"],
  ["الاستجابة","توسيع الاختبار أو تعديل الخطر"],
  ["الأثر على التقرير","يُقيَّم"],
  ["الخطأ الشائع","تسجيل الملاحظة بلا تعميم"]]},
 {"type":"note","t":"القراءة: ٥٪ في عينة ٢٠٠ من ١٠٬٠٠٠ تعني تقديرًا بـ٥٠٠ قيد. والعينة أداة تعميم لا قائمة ملاحظات."}],
 "en":[{"type":"p","t":"An illustrative example: 10,000 purchase entries in an electronic system, a sample of 200, and ten entries without prior approval."},
 {"type":"calc","title":"From sample to estimate","lines":[
  ["Entries","10,000"],
  ["The sample","200"],
  ["Entries without approval","10"],
  ["The sample rate","5%"],
  ["The estimate for the population","500 entries"]]},
 {"type":"p","t":"An estimate of 500 entries means the approval control is ineffective, which leads to extending testing or revising the risk assessment - not merely recording ten findings."},
 {"type":"calc","title":"The effect of the result","lines":[
  ["A 5% error rate","An ineffective control"],
  ["The estimate","500 entries"],
  ["The response","Extend testing or revise risk"],
  ["Effect on the report","Assessed"],
  ["The common error","Recording without projecting"]]},
 {"type":"note","t":"The reading: 5% in a sample of 200 from 10,000 estimates 500 entries. A sample is a tool for projection, not a list of findings."}]})

pg('es2-81',"المراجعة في ظل التشغيل الإلكتروني","الدليل الرقمي، والصلاحيات، والسجلات، والعينة",
 "Auditing in an electronic environment","Digital evidence, access rights, logs, and sampling",
 [{"t":"الدليل","kids":["إلكتروني","سجلات","نسخ"]},{"t":"الرقابة","kids":["صلاحيات","إدخال","فصل مهام"]},{"t":"الاختبار","kids":["عينة","تعميم"]}],
 [{"t":"Evidence","kids":["Electronic","Logs","Backups"]},{"t":"Control","kids":["Access","Input","Segregation"]},{"t":"Testing","kids":["Sample","Projection"]}],
 S,
 [{"q":"غياب الورق يعني:","opts":["دليلًا يُختبر من النظام","لا دليل","دليلًا أقوى","إلغاء المراجعة"],"a":0,"why":"الدليل يتغير شكله."},
  {"q":"٢٠٠ ÷ ١٠٬٠٠٠ يساوي:","opts":["٢٪","٥٪","١٠٪","٢٠٪"],"a":0,"why":"نسبة العينة."},
  {"q":"١٠ ÷ ٢٠٠ يساوي:","opts":["٥٪","٢٪","١٠٪","٢٠٪"],"a":0,"why":"نسبة الخطأ."},
  {"q":"التقدير على ١٠٬٠٠٠ بنسبة ٥٪:","opts":["٥٠٠","١٠٠","١٬٠٠٠","٥٠"],"a":0,"why":"تعميم."},
  {"q":"ضابط الموافقة غير الفعال:","opts":["يوجب توسيع الاختبار","يُهمل","يُسجل فقط","يُلغى"],"a":0,"why":"استجابة مطلوبة."},
  {"q":"فصل المهام يُختبر من:","opts":["الصلاحيات","الشعار","الفاتورة","التقرير"],"a":0,"why":"صلاحيات الدخول."},
  {"q":"السجلات القابلة للتعديل بلا أثر:","opts":["تُضعف الدليل","تقوّيه","لا أثر","إلزامية"],"a":0,"why":"لا إثبات."},
  {"q":"مراجعة النظام تعني:","opts":["اختبار الضوابط المؤثرة","كل سطر كود","لا شيء","الأجهزة فقط"],"a":0,"why":"ضوابط لا تفاصيل."}],
 [{"q":"No paper means:","opts":["Evidence tested from the system","No evidence","Stronger evidence","No audit"],"a":0,"why":"The form changes."},
  {"q":"200 / 10,000 equals:","opts":["2%","5%","10%","20%"],"a":0,"why":"The sample rate."},
  {"q":"10 / 200 equals:","opts":["5%","2%","10%","20%"],"a":0,"why":"The error rate."},
  {"q":"The estimate for 10,000 at 5% is:","opts":["500","100","1,000","50"],"a":0,"why":"Projection."},
  {"q":"An ineffective approval control:","opts":["Requires extended testing","Is ignored","Is merely recorded","Is cancelled"],"a":0,"why":"A response is required."},
  {"q":"Segregation of duties is tested from:","opts":["Access rights","The logo","The invoice","The report"],"a":0,"why":"Access rights."},
  {"q":"Logs editable without trace:","opts":["Weaken the evidence","Strengthen it","Have no effect","Are mandatory"],"a":0,"why":"No proof."},
  {"q":"Auditing the system means:","opts":["Testing the relevant controls","Every line of code","Nothing","Hardware only"],"a":0,"why":"Controls, not detail."}],
 "منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ١٢: «المراجعة في ظل نظم التشغيل الإلكتروني». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "Official ESAA syllabus, final level, auditing, item 12: auditing in electronic systems. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/")
