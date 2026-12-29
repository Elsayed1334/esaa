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
 {"type":"p","t":"المراجع لا يعمل وحده: يستخدم عمل مراجع آخر (لمكوّن في مجموعة)، أو خبير، أو مراجع داخلي. والمسألة ليست «هل أثق؟» بل «هل ما زلت مسؤولًا؟» — والجواب: نعم، المسؤولية تبقى على المراجع الرئيسي."},
 {"type":"table","title":"ثلاثة أنواع من العمل","head":["النوع","المسؤولية"],"rows":[
  ["مراجع مكوّن","توجيه وإشراف وتقييم"],
  ["خبير","تقييم الكفاءة والنتائج"],
  ["مراجع داخلي","تقييم للاعتماد المحدود"]]},
 {"type":"note","t":"قاعدة: استخدام عمل الآخرين لا ينقل المسؤولية. من يعتمد على عمل غيره بلا تقييم يتبنى أخطاءه بلا فحص."}],
 "en":[{"type":"p","t":"An auditor does not work alone: they use the work of another auditor (a component in a group), an expert, or internal audit. The question is not \"can I trust it?\" but \"am I still responsible?\" - and the answer is yes, responsibility stays with the group auditor."},
 {"type":"table","title":"Three kinds of work","head":["Kind","Responsibility"],"rows":[
  ["A component auditor","Direction, supervision and evaluation"],
  ["An expert","Assessing competence and findings"],
  ["Internal audit","Assessed for limited reliance"]]},
 {"type":"note","t":"The rule: using others' work does not transfer responsibility. Relying on it without evaluation adopts its errors unchecked."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"في المجموعة، يحدد المراجع الرئيسي المكونات المهمة، ويوجّه مراجع المكوّن بما يحتاجه، ويقيّم عمله ومستنداته، ثم يقرر إن كان يكفي لرأيه على القوائم المجمعة."},
 {"type":"table","title":"ما يُقيَّم","head":["العنصر","الأثر"],"rows":[
  ["الكفاءة والاستقلال","شرط الاعتماد"],
  ["نطاق العمل","هل يكفي؟"],
  ["المستندات","هل تُراجع؟"],
  ["النتائج","هل تُدمج في الحكم؟"]]},
 {"type":"p","t":"وللخبير (تقييم، أو قانون، أو ضرائب)، يُقيَّم العلم والخبرة والموضوعية، وتُفحص افتراضاته ونتائجه. والاعتماد الأعمى على خبير يحوّل رأيه إلى رأي المراجع بلا فحص."},
 {"type":"note","t":"وسؤال متكرر: هل يمكن الاعتماد على المراجع الداخلي كبديل عن إجراءات المراجع الخارجي؟ لا؛ الاعتماد محدود ويُقيَّم، ولا يُغني عن إجراءات جوهرية."}],
 "en":[{"type":"p","t":"In a group, the group auditor identifies significant components, directs the component auditor on what is needed, evaluates their work and documentation, then decides whether it suffices for the opinion on the group statements."},
 {"type":"table","title":"What is evaluated","head":["Element","Effect"],"rows":[
  ["Competence and independence","A condition of reliance"],
  ["The scope of work","Is it enough?"],
  ["Documentation","Is it reviewed?"],
  ["Findings","Are they brought into the judgement?"]]},
 {"type":"p","t":"For an expert (valuation, legal, tax), knowledge, experience and objectivity are assessed, and the assumptions and findings are examined. Blind reliance turns the expert's view into the auditor's opinion unchecked."},
 {"type":"note","t":"A recurring question: may internal audit replace the external auditor's procedures? No; reliance is limited and assessed, and it does not replace substantive procedures."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: مجموعة بأصول ٥٠٠٬٠٠٠٬٠٠٠، ومكوّن يمثل ٣٠٪ = ١٥٠٬٠٠٠٬٠٠٠، والأهمية النسبية للمجموعة ١٪ = ٥٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"تحديد المكوّن المهم","lines":[
  ["أصول المجموعة","٥٠٠٬٠٠٠٬٠٠٠"],
  ["المكوّن ٣٠٪","١٥٠٬٠٠٠٬٠٠٠"],
  ["أهمية المجموعة ١٪","٥٬٠٠٠٬٠٠٠"],
  ["الحكم","مكوّن مهم"],
  ["الإجراء","توجيه وتقييم عمل مراجعه"]]},
 {"type":"p","t":"ولو كان المكوّن ٥٪ فقط = ٢٥٬٠٠٠٬٠٠٠، فقد يُكتفى بإجراءات تحليلية على مستوى المجموعة، مع توثيق سبب عدم اعتباره مهمًا."},
 {"type":"calc","title":"مقارنة","lines":[
  ["مكوّن ٣٠٪","مهم → عمل مراجع مكوّن"],
  ["مكوّن ٥٪","قد يُكتفى بتحليلي"],
  ["الشرط","توثيق الحكم"],
  ["المسؤولية","تبقى على الرئيسي"],
  ["القاعدة","الحجم + الخطر"]]},
 {"type":"note","t":"القراءة: ٣٠٪ من الأصول يجعل المكوّن مهمًا في المثال، و٥٪ قد لا. والحكم يُوثّق، والمسؤولية لا تنتقل."}],
 "en":[{"type":"p","t":"An illustrative example: a group with assets of 500,000,000, a component representing 30% = 150,000,000, and group materiality at 1% = 5,000,000."},
 {"type":"calc","title":"Identifying a significant component","lines":[
  ["Group assets","500,000,000"],
  ["The component at 30%","150,000,000"],
  ["Group materiality at 1%","5,000,000"],
  ["The judgement","A significant component"],
  ["The procedure","Direct and evaluate the component auditor"]]},
 {"type":"p","t":"Had the component been only 5% = 25,000,000, analytical procedures at group level might suffice, with the reason for treating it as not significant documented."},
 {"type":"calc","title":"A comparison","lines":[
  ["A 30% component","Significant, component auditor work"],
  ["A 5% component","Analytical may suffice"],
  ["The condition","Document the judgement"],
  ["Responsibility","Stays with the group auditor"],
  ["The rule","Size plus risk"]]},
 {"type":"note","t":"The reading: 30% of assets makes the component significant here, and 5% may not. The judgement is documented and responsibility does not transfer."}]})

pg('es1-63',"استخدام عمل الآخرين","مراجع المكوّن، والخبير، والمراجع الداخلي",
 "Using the work of others","The component auditor, the expert, and internal audit",
 [{"t":"الأنواع","kids":["مكوّن","خبير","داخلي"]},{"t":"التقييم","kids":["كفاءة","نطاق","نتائج"]}],
 [{"t":"Kinds","kids":["Component","Expert","Internal"]},{"t":"Evaluation","kids":["Competence","Scope","Findings"]}],
 S,
 [{"q":"المسؤولية عند استخدام عمل آخرين:","opts":["تبقى على المراجع","تنتقل","تنتهي","تُقسم"],"a":0,"why":"لا نقل للمسؤولية."},
  {"q":"٥٠٠٬٠٠٠٬٠٠٠ × ١٪ يساوي:","opts":["٥٬٠٠٠٬٠٠٠","٥٠٠٬٠٠٠","٥٠٬٠٠٠٬٠٠٠","٥٠٠٬٠٠٠٬٠٠٠"],"a":0,"why":"أهمية المجموعة."},
  {"q":"٣٠٪ من ٥٠٠٬٠٠٠٬٠٠٠ يساوي:","opts":["١٥٠٬٠٠٠٬٠٠٠","٥٠٬٠٠٠٬٠٠٠","٢٥٬٠٠٠٬٠٠٠","٣٠٠٬٠٠٠٬٠٠٠"],"a":0,"why":"أصول المكوّن."},
  {"q":"٥٪ من ٥٠٠٬٠٠٠٬٠٠٠ يساوي:","opts":["٢٥٬٠٠٠٬٠٠٠","٥٬٠٠٠٬٠٠٠","٥٠٬٠٠٠٬٠٠٠","٢٬٥٠٠٬٠٠٠"],"a":0,"why":"مكوّن أصغر."},
  {"q":"الخبير يُقيَّم:","opts":["كفاءته وموضوعيته","اسمه","أجره","شهرته"],"a":0,"why":"شروط الاعتماد."},
  {"q":"المراجع الداخلي:","opts":["اعتماد محدود","بديل كامل","غير موثوق","لا علاقة"],"a":0,"why":"لا يُغني عن الجوهري."},
  {"q":"توجيه مراجع المكوّن:","opts":["من الرئيسي","من العميل","لا يوجد","من المصلحة"],"a":0,"why":"الرئيسي يوجه."},
  {"q":"الحكم على أهمية المكوّن:","opts":["يُوثّق","لا يُوثّق","شفهي","للمصلحة"],"a":0,"why":"قابلية المراجعة."}],
 [{"q":"Responsibility when using others' work:","opts":["Stays with the auditor","Transfers","Ends","Is split"],"a":0,"why":"No transfer."},
  {"q":"500,000,000 x 1% equals:","opts":["5,000,000","500,000","50,000,000","500,000,000"],"a":0,"why":"Group materiality."},
  {"q":"30% of 500,000,000 equals:","opts":["150,000,000","50,000,000","25,000,000","300,000,000"],"a":0,"why":"The component's assets."},
  {"q":"5% of 500,000,000 equals:","opts":["25,000,000","5,000,000","50,000,000","2,500,000"],"a":0,"why":"A smaller component."},
  {"q":"An expert is assessed for:","opts":["Competence and objectivity","Name","Fee","Reputation"],"a":0,"why":"Conditions of reliance."},
  {"q":"Internal audit reliance is:","opts":["Limited","A full substitute","Not credible","Irrelevant"],"a":0,"why":"It does not replace substantive work."},
  {"q":"Directing the component auditor is:","opts":["The group auditor's role","The client's","Nobody's","The authority's"],"a":0,"why":"The group auditor directs."},
  {"q":"The significance judgement is:","opts":["Documented","Not documented","Oral","For the authority"],"a":0,"why":"Auditability."}],
 "منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ٨: «استخدام عمل الآخرين». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "Official ESAA syllabus, intermediate level, auditing, item 8: using the work of others. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/")
