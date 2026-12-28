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
 {"type":"p","t":"فجوة التوقعات ليست خطأً مهنيًا بالضرورة: هي الفرق بين ما يفهمه الجمهور من كلمة «مراجعة» وما يقدمه المراجع فعلًا وفق المعايير. الجمهور يظن أن المراجعة كشف احتيال شامل وضمانة استمرارية، والمعايير تقول: رأي معقول لا تأكيد مطلق."},
 {"type":"table","title":"ثلاثة أسباب للفجوة","head":["السبب","المعنى"],"rows":[
  ["فهم خاطئ للدور","توقع كشف كل غش"],
  ["توقعات غير واقعية","ضمان مطلق"],
  ["فروق في المعايير","مسؤوليات محددة بدقة"]]},
 {"type":"note","t":"قاعدة: الجواب المهني على الفجوة تعليم وتواصل، لا وعد بضمان أوسع. ومن يوعد بضمان مطلق يوسّع مسؤوليته بلا مقابل مهني."}],
 "en":[{"type":"p","t":"The expectation gap is not necessarily a professional failure: it is the distance between what the public understands by an audit and what the auditor actually delivers under the standards. The public expects a full fraud investigation and a going-concern guarantee; the standards give reasonable assurance, not absolute."},
 {"type":"table","title":"Three causes of the gap","head":["Cause","Meaning"],"rows":[
  ["A misunderstanding of the role","Expecting every fraud to be found"],
  ["Unrealistic expectations","Absolute assurance"],
  ["Differences in the standards","Precisely defined responsibilities"]]},
 {"type":"note","t":"The rule: the professional answer to the gap is education and communication, not a promise of wider assurance. Promising absolute assurance widens liability with no professional return."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الفجوة تظهر في ثلاثة مواضع: تقرير المراجع، ومتطلبات الإفصاح، والتواصل مع لجنة المراجعة. وكل موضع له وسيلة: تقرير واضح بمسؤوليات كل طرف، وإفصاح عن حدود المراجعة، وتواصل مكتوب عن نتائج العمل."},
 {"type":"table","title":"ما يقلل الفجوة","head":["الوسيلة","الأثر"],"rows":[
  ["تقرير بمسؤوليات صريحة","فهم أدق"],
  ["تواصل مع اللجنة","توقعات متوافقة"],
  ["إفصاح عن الحدود","لا وعود مطلقة"],
  ["تعليم السوق","تقليل التوقع الزائد"]]},
 {"type":"p","t":"والفجوة لا تُغلق تمامًا: هناك دائمًا فارق بين المعيار والتوقع. والهدف هو تقليصها إلى حد لا يُحمّل المراجع مسؤولية لم يقبلها ولم يُدفع مقابلها."},
 {"type":"note","t":"وسؤال متكرر: هل المراجع مسؤول عن كشف الغش؟ مسؤوليته محددة في المعيار: إجراءات للكشف عن تحريف جوهري، لا تحقيق شامل. والخلط بين الاثنين هو جوهر الفجوة."}],
 "en":[{"type":"p","t":"The gap shows in three places: the auditor's report, disclosure requirements, and communication with the audit committee. Each has its tool: a report that states each party's responsibilities, disclosure of the audit's limits, and written communication of findings."},
 {"type":"table","title":"What narrows the gap","head":["Tool","Effect"],"rows":[
  ["A report stating responsibilities","Clearer understanding"],
  ["Communication with the committee","Aligned expectations"],
  ["Disclosure of the limits","No absolute promises"],
  ["Educating the market","Less inflated expectation"]]},
 {"type":"p","t":"The gap never closes completely: some distance between standard and expectation always remains. The aim is to narrow it to a point where the auditor does not carry responsibility never accepted nor paid for."},
 {"type":"note","t":"A recurring question: is the auditor responsible for detecting fraud? The responsibility is defined in the standard: procedures to detect material misstatement, not a full investigation. Confusing the two is the heart of the gap."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: شركة إيرادها ٥٠٬٠٠٠٬٠٠٠، والأهمية النسبية ١٪ = ٥٠٠٬٠٠٠، وتحريف مكتشف ٣٠٠٬٠٠٠."},
 {"type":"calc","title":"التحريف في ضوء الأهمية","lines":[
  ["الإيراد","٥٠٬٠٠٠٬٠٠٠"],
  ["الأهمية النسبية ١٪","٥٠٠٬٠٠٠"],
  ["التحريف المكتشف","٣٠٠٬٠٠٠"],
  ["الحكم","أقل من الأهمية النسبية"],
  ["الأثر على الرأي","لا يغيّر الرأي في هذا المثال"]]},
 {"type":"p","t":"وهنا بالضبط تظهر الفجوة: الجمهور قد يقرأ «لا يغيّر الرأي» على أنه «لا مشكلة»، بينما المعيار يقول إن التحريف أقل من الحد الذي يغيّر الحكم. والتقرير يجب أن يوضح ذلك بلغة مفهومة."},
 {"type":"calc","title":"حد التقرير","lines":[
  ["التحريف ٣٠٠٬٠٠٠","يُبلَّغ عنه للجنة المراجعة"],
  ["أقل من ٥٠٠٬٠٠٠","لا يغيّر الرأي"],
  ["التواصل","مكتوب مع الإدارة واللجنة"],
  ["الفجوة","بين «لا مشكلة» و«أقل من الجوهري»"],
  ["الحل","لغة تقرير واضحة"]]},
 {"type":"note","t":"القراءة: ٣٠٠٬٠٠٠ تحريف حقيقي لكنه أقل من ٥٠٠٬٠٠٠، فلا يغيّر الرأي — ويجب أن يُبلَّغ عنه. الفجوة تنشأ حين يُترجم هذا إلى «لا شيء»."}],
 "en":[{"type":"p","t":"An illustrative example: a company with revenue of 50,000,000, materiality at 1% = 500,000, and a misstatement found of 300,000."},
 {"type":"calc","title":"The misstatement against materiality","lines":[
  ["Revenue","50,000,000"],
  ["Materiality at 1%","500,000"],
  ["The misstatement found","300,000"],
  ["The judgement","Below materiality"],
  ["Effect on the opinion","Does not change it in this example"]]},
 {"type":"p","t":"This is exactly where the gap appears: the public may read \"no change to the opinion\" as \"no problem\", while the standard says the misstatement is below the level that changes the judgement. The report must say so in plain language."},
 {"type":"calc","title":"The reporting boundary","lines":[
  ["The 300,000 misstatement","Reported to the audit committee"],
  ["Below 500,000","Does not change the opinion"],
  ["Communication","Written, to management and the committee"],
  ["The gap","Between \"no problem\" and \"below material\""],
  ["The remedy","Clear report language"]]},
 {"type":"note","t":"The reading: 300,000 is a real misstatement but below 500,000, so the opinion stands - and it must still be communicated. The gap opens when that is translated into \"nothing\"."}]})

pg('es2-80',"فجوة التوقعات في المراجعة","ما يتوقعه الجمهور وما يقدمه المعيار",
 "The audit expectation gap","What the public expects and what the standard delivers",
 [{"t":"الأسباب","kids":["فهم الدور","توقع مطلق","فروق معايير"]},{"t":"العلاج","kids":["تقرير","تواصل","إفصاح"]}],
 [{"t":"Causes","kids":["Role","Absolute expectation","Standards"]},{"t":"Remedy","kids":["Report","Communication","Disclosure"]}],
 S,
 [{"q":"فجوة التوقعات هي:","opts":["فرق بين الفهم والمعيار","خطأ مهني","احتيال","خطأ حسابي"],"a":0,"why":"ليست خطأً بالضرورة."},
  {"q":"٥٠٬٠٠٠٬٠٠٠ × ١٪ يساوي:","opts":["٥٠٠٬٠٠٠","٥٬٠٠٠٬٠٠٠","٥٠٬٠٠٠","٣٠٠٬٠٠٠"],"a":0,"why":"الأهمية النسبية."},
  {"q":"تحريف ٣٠٠٬٠٠٠ مقارنة بـ٥٠٠٬٠٠٠:","opts":["أقل من الجوهري","جوهري","لا يهم","يُلغي الرأي"],"a":0,"why":"أقل من الحد."},
  {"q":"التحريف الأقل من الجوهري:","opts":["يُبلَّغ عنه","يُهمل","يُنشر","يُلغى"],"a":0,"why":"تواصل مطلوب."},
  {"q":"مسؤولية المراجع عن الغش:","opts":["إجراءات للكشف عن تحريف جوهري","تحقيق شامل","ضمان مطلق","لا مسؤولية"],"a":0,"why":"محددة بالمعيار."},
  {"q":"ضمان المراجعة:","opts":["معقول لا مطلق","مطلق","صفر","حسب الأجر"],"a":0,"why":"معقول."},
  {"q":"تقليل الفجوة يتم بـ:","opts":["التواصل والإفصاح","الوعود الأوسع","الصمت","زيادة الأجر"],"a":0,"why":"تعليم وتواصل."},
  {"q":"الفجوة تُغلق تمامًا:","opts":["لا","نعم","أحيانًا","دائمًا"],"a":0,"why":"فارق دائم."}],
 [{"q":"The expectation gap is:","opts":["A distance between understanding and the standard","A professional error","Fraud","An arithmetic error"],"a":0,"why":"Not necessarily an error."},
  {"q":"50,000,000 x 1% equals:","opts":["500,000","5,000,000","50,000","300,000"],"a":0,"why":"Materiality."},
  {"q":"A 300,000 misstatement against 500,000 is:","opts":["Below material","Material","Irrelevant","Fatal to the opinion"],"a":0,"why":"Below the threshold."},
  {"q":"A misstatement below materiality is:","opts":["Communicated","Ignored","Published","Cancelled"],"a":0,"why":"Communication is required."},
  {"q":"The auditor's duty on fraud is:","opts":["Procedures to detect material misstatement","A full investigation","Absolute assurance","No duty"],"a":0,"why":"Defined by the standard."},
  {"q":"Audit assurance is:","opts":["Reasonable, not absolute","Absolute","None","Fee-dependent"],"a":0,"why":"Reasonable."},
  {"q":"Narrowing the gap comes from:","opts":["Communication and disclosure","Wider promises","Silence","A higher fee"],"a":0,"why":"Education and communication."},
  {"q":"The gap closes completely:","opts":["No","Yes","Sometimes","Always"],"a":0,"why":"A permanent distance."}],
 "منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ١١: «فجوة التوقعات». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "Official ESAA syllabus, final level, auditing, item 11: the expectation gap. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/")
