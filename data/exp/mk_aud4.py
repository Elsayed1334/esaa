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
 {"type":"p","t":"المشكلات المعاصرة هي ما دخل على المهنة بعد المعايير الكلاسيكية: البيانات الضخمة، والتحليل الآلي، والاستدامة، والأمن السيبراني، والذكاء الاصطناعي في إعداد القوائم. والسؤال: كيف تتغير أدلة المراجعة وحكمه؟"},
 {"type":"table","title":"أربع مشكلات","head":["المشكلة","الأثر على المراجعة"],"rows":[
  ["البيانات الضخمة","أدلة أكثر وحكم أصعب"],
  ["التحليل الآلي","اختبار المجتمع كله لا عينة"],
  ["الاستدامة","معلومات غير مالية"],
  ["الأمن السيبراني","خطر على الدليل نفسه"]]},
 {"type":"note","t":"قاعدة: الأداة الجديدة توسّع القدرة ولا تلغي الحكم المهني. من يعتمد على مخرجات التحليل بلا فحص منطقها يبدّل دليلًا بدليل أضعف."}],
 "en":[{"type":"p","t":"Current problems are what entered the profession after the classic standards: big data, analytics, sustainability, cybersecurity, and AI in preparing statements. The question is how audit evidence and judgement change."},
 {"type":"table","title":"Four problems","head":["Problem","Effect on the audit"],"rows":[
  ["Big data","More evidence, harder judgement"],
  ["Analytics","Testing the population, not a sample"],
  ["Sustainability","Non-financial information"],
  ["Cybersecurity","A risk to the evidence itself"]]},
 {"type":"note","t":"The rule: a new tool widens capability without replacing professional judgement. Relying on analytics output without testing its logic swaps evidence for weaker evidence."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"في التحليل الآلي يُختبر المجتمع كله بدل العينة، فتظهر استثناءات كثيرة لا تُفحص كلها. والفن هو التصنيف: أي استثناء جوهري وأي استثناء متوقع ومبرر."},
 {"type":"table","title":"ما يجب أن يبقى","head":["المبدأ","لماذا"],"rows":[
  ["الحكم المهني","الأداة لا تحكم"],
  ["التوثيق","قابلية المراجعة"],
  ["الاستقلال","لا اعتماد على مخرجات غير مفهومة"],
  ["التشكك","الأداة قد تخطئ"]]},
 {"type":"p","t":"وفي الاستدامة دخلت معلومات غير مالية إلى نطاق التأكيد وتحتاج معايير قياس ومصادر بيانات لا تشبه القوائم. وفي الأمن السيبراني قد يكون الدليل نفسه معرضًا للاختراق، فيُختبر حفظه وسلامته."},
 {"type":"note","t":"وسؤال متكرر: هل تحل الأدوات محل المراجع؟ لا؛ تغيّر توزيع وقته: أقل جمعًا وأكثر تقييمًا. والمسؤولية تبقى على الحكم."}],
 "en":[{"type":"p","t":"With analytics the whole population is tested instead of a sample, producing many exceptions that cannot all be examined. The skill is classification: which exception is material and which is expected and explained."},
 {"type":"table","title":"What must remain","head":["Principle","Why"],"rows":[
  ["Professional judgement","A tool does not judge"],
  ["Documentation","Auditability"],
  ["Independence","No reliance on unexplained output"],
  ["Scepticism","A tool can be wrong"]]},
 {"type":"p","t":"In sustainability, non-financial information has entered the assurance scope and needs measurement standards and data sources unlike the statements. In cybersecurity the evidence itself may be exposed, so its integrity and retention are tested."},
 {"type":"note","t":"A recurring question: do tools replace the auditor? No; they change how time is split: less gathering, more evaluating. The responsibility stays with judgement."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: تحليل آلي على ١٠٠٬٠٠٠ قيد أنتج ٢٬٠٠٠ استثناء، منها ٤٠ جوهريًا بعد الفحص."},
 {"type":"calc","title":"من الاستثناءات إلى الحكم","lines":[
  ["القيود","١٠٠٬٠٠٠"],
  ["الاستثناءات","٢٬٠٠٠ (٢٪)"],
  ["الجوهري منها","٤٠"],
  ["نسبتها","٢٪ من الاستثناءات"],
  ["القرار","توسيع الفحص على الجوهري"]]},
 {"type":"p","t":"الـ٢٪ ليست مقياسًا للخطر؛ الخطر في الـ٤٠ الجوهرية. ومن يعالج ٢٬٠٠٠ استثناء بلا تصنيف يُغرق الفريق ويُهمل ما يهم."},
 {"type":"calc","title":"أثر التصنيف","lines":[
  ["بلا تصنيف","٢٬٠٠٠ فحص — وقت مهدر"],
  ["بعد التصنيف","٤٠ موضوعًا"],
  ["الوفر في الوقت","٩٨٪"],
  ["الخطر","لا يتغير"],
  ["القاعدة","صنّف ثم افحص"]]},
 {"type":"note","t":"القراءة: ٤٠ من ٢٬٠٠٠ هي ما يستحق العمل. والأداة أنتجت القائمة والحكم أنتج التصنيف، ولا واحد يغني عن الآخر."}],
 "en":[{"type":"p","t":"An illustrative example: analytics over 100,000 entries produced 2,000 exceptions, of which 40 were material after review."},
 {"type":"calc","title":"From exceptions to judgement","lines":[
  ["Entries","100,000"],
  ["Exceptions","2,000 (2%)"],
  ["Of which material","40"],
  ["As a share of exceptions","2%"],
  ["The decision","Extend testing over the material ones"]]},
 {"type":"p","t":"The 2% is not a measure of risk; the risk is in the 40 material items. Working through 2,000 exceptions without classification drowns the team and neglects what matters."},
 {"type":"calc","title":"The effect of classification","lines":[
  ["Without classification","2,000 reviews - wasted time"],
  ["After classification","40 matters"],
  ["Time saved","98%"],
  ["The risk","Unchanged"],
  ["The rule","Classify, then test"]]},
 {"type":"note","t":"The reading: 40 of 2,000 deserve the work. The tool produced the list and judgement produced the classification."}]})

pg('es2-83',"المشكلات المعاصرة في المراجعة","البيانات الضخمة، والتحليل الآلي، والاستدامة، والأمن السيبراني",
 "Current problems in auditing","Big data, analytics, sustainability and cybersecurity",
 [{"t":"الأدوات","kids":["تحليل آلي","بيانات"]},{"t":"النطاق","kids":["استدامة","سيبراني"]},{"t":"الثوابت","kids":["حكم","توثيق","تشكك"]}],
 [{"t":"Tools","kids":["Analytics","Data"]},{"t":"Scope","kids":["Sustainability","Cyber"]},{"t":"Constants","kids":["Judgement","Documentation","Scepticism"]}],
 S,
 [{"q":"التحليل الآلي يختبر:","opts":["المجتمع كله","عينة صغيرة","لا شيء","الأجهزة"],"a":0,"why":"بدل العينة."},
  {"q":"٢٬٠٠٠ ÷ ١٠٠٬٠٠٠ يساوي:","opts":["٢٪","٢٠٪","٠٫٢٪","٥٪"],"a":0,"why":"نسبة الاستثناءات."},
  {"q":"الجوهري من الاستثناءات:","opts":["٤٠","٢٬٠٠٠","١٠٠٬٠٠٠","٢٠٠"],"a":0,"why":"بعد الفحص."},
  {"q":"معالجة كل الاستثناءات بلا تصنيف:","opts":["تهدر الوقت","تقلل الخطر","مطلوبة","تسرّع العمل"],"a":0,"why":"صنّف أولًا."},
  {"q":"الأداة تُلغي الحكم المهني:","opts":["لا","نعم","أحيانًا","دائمًا"],"a":0,"why":"الحكم يبقى."},
  {"q":"الاستدامة تدخل نطاق:","opts":["التأكيد","لا تدخل","الإعفاء","الإلغاء"],"a":0,"why":"معلومات غير مالية."},
  {"q":"الأمن السيبراني يؤثر في:","opts":["سلامة الدليل","اسم الشركة","الأجر","لا شيء"],"a":0,"why":"حفظ الدليل."},
  {"q":"التشكك المهني مع الأدوات:","opts":["يبقى","ينتهي","يقل","يُلغى"],"a":0,"why":"الأداة قد تخطئ."}],
 [{"q":"Analytics tests:","opts":["The whole population","A small sample","Nothing","Hardware"],"a":0,"why":"Instead of a sample."},
  {"q":"2,000 / 100,000 equals:","opts":["2%","20%","0.2%","5%"],"a":0,"why":"The exception rate."},
  {"q":"The material exceptions number:","opts":["40","2,000","100,000","200"],"a":0,"why":"After review."},
  {"q":"Working every exception without classification:","opts":["Wastes time","Reduces risk","Is required","Speeds the work"],"a":0,"why":"Classify first."},
  {"q":"A tool replaces professional judgement:","opts":["No","Yes","Sometimes","Always"],"a":0,"why":"Judgement remains."},
  {"q":"Sustainability enters the scope of:","opts":["Assurance","Nothing","Exemption","Cancellation"],"a":0,"why":"Non-financial information."},
  {"q":"Cybersecurity affects:","opts":["The integrity of evidence","The company name","The fee","Nothing"],"a":0,"why":"Evidence retention."},
  {"q":"Professional scepticism with tools:","opts":["Remains","Ends","Falls","Is cancelled"],"a":0,"why":"A tool can be wrong."}],
 "منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ١٤: «مشكلات معاصرة». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "Official ESAA syllabus, final level, auditing, item 14: current problems. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/")
