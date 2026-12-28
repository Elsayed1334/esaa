# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CR_AR="المستوى النهائي · الضرائب"; CR_EN="Final level · Taxation"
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
 {"type":"p","t":"قياس الوعاء ليس «الربح المحاسبي» فقط: يبدأ منه ثم يُعدّل. بنود تُضاف (مصروف غير مقبول)، وبنود تُخصم (إيراد معفى)، وبنود تُعالج بقواعد خاصة (عوائد مدينة ودائنة، تأجير تمويلي، مرابحة، مخصصات)."},
 {"type":"table","title":"ثلاث خطوات","head":["الخطوة","المعنى"],"rows":[
  ["ابدأ بالربح المحاسبي","نقطة الانطلاق"],
  ["أضف غير المقبول","مصروفات لا تُخصم"],
  ["اخصم غير الخاضع","إيرادات معفاة"],
  ["عدّل البنود الخاصة","بحسب نص القانون"]]},
 {"type":"note","t":"قاعدة: التعديل يحتاج سندًا. كل بند مضاف أو مخصوم يجب أن يُشير إلى نص أو معيار، وإلا صار الوعاء رأيًا."}],
 "en":[{"type":"p","t":"Measuring the base is not simply accounting profit: it starts there and is then adjusted. Items are added (disallowed expense), deducted (exempt income), and treated under special rules (debit and credit returns, finance leases, murabaha, provisions)."},
 {"type":"table","title":"Three steps","head":["Step","Meaning"],"rows":[
  ["Start from accounting profit","The starting point"],
  ["Add what is not allowed","Expenses not deductible"],
  ["Deduct what is not taxable","Exempt income"],
  ["Adjust special items","Per the legal text"]]},
 {"type":"note","t":"The rule: an adjustment needs support. Every item added or deducted must point to a text or a standard, otherwise the base becomes an opinion."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"المشكلات الخاصة هي موضع الاختبار: العوائد المدينة والدائنة (فوائد وأعباء تمويلية)، شركات التمويل، التأجير التمويلي والعقاري، أحكام المادة ٥٢/١، وقانون ٩٥ بشأن التخصيم. كل بند له قاعدته، وتطبيق قاعدة بند على بند آخر هو الخطأ الشائع."},
 {"type":"table","title":"نماذج من المعالجة","head":["البند","السؤال"],"rows":[
  ["عبء تمويلي","هل يُخصم كاملًا أم بحد؟"],
  ["تأجير تمويلي","من المالك للأغراض الضريبية؟"],
  ["مرابحة","تُكيَّف كبيع أم تمويل؟"],
  ["مخصص","هل يُخصم أم يُؤجل؟"]]},
 {"type":"p","t":"والمنهج الصحيح: اقرأ النص الخاص بالبند قبل تطبيق القاعدة العامة. والقاعدة العامة لا تُلغي نصًا خاصًا، والقانون يقدّم الخاص على العام في هذا الباب."},
 {"type":"note","t":"وسؤال متكرر: هل يُخصم المخصص لمجرد تكوينه؟ لا؛ يُخصم ما تحقق من خسارة، ويُقرأ النص في المخصصات التي لها معالجة خاصة."}],
 "en":[{"type":"p","t":"The special problems are where the exam lives: debit and credit returns (interest and finance charges), finance companies, finance and property leasing, the rule in article 52/1, and Law 95 on factoring. Each has its own rule, and applying one item's rule to another is the usual error."},
 {"type":"table","title":"Examples of treatment","head":["Item","The question"],"rows":[
  ["A finance charge","Deductible in full or capped?"],
  ["A finance lease","Who is the owner for tax?"],
  ["Murabaha","A sale or financing?"],
  ["A provision","Deducted or deferred?"]]},
 {"type":"p","t":"The right method is to read the item's own text before applying the general rule. A general rule does not displace a specific one, and the law prefers the specific over the general here."},
 {"type":"note","t":"A recurring question: is a provision deducted merely because it was raised? No; a realised loss is deducted, and the text is read for provisions with their own treatment."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: ربح محاسبي ٥٬٠٠٠٬٠٠٠، مصروف غير مقبول ٣٠٠٬٠٠٠، إيراد معفى ٢٠٠٬٠٠٠، وعبء تمويلي ٤٠٠٬٠٠٠ يُخصم كاملًا في المثال."},
 {"type":"calc","title":"من المحاسبي إلى الوعاء","lines":[
  ["الربح المحاسبي","٥٬٠٠٠٬٠٠٠"],
  ["+ مصروف غير مقبول","٣٠٠٬٠٠٠"],
  ["− إيراد معفى","(٢٠٠٬٠٠٠)"],
  ["= الوعاء","٥٬١٠٠٬٠٠٠"],
  ["الضريبة ٢٢٫٥٪","١٬١٤٧٬٥٠٠"]]},
 {"type":"p","t":"ولو كان النص يحدد نسبة للعبء التمويلي (حد للخصم)، لاختلف الوعاء. وبفرض أن المسموح ٣٠٠٬٠٠٠ من ٤٠٠٬٠٠٠، فيُضاف ١٠٠٬٠٠٠ إلى الوعاء."},
 {"type":"calc","title":"أثر حد الخصم","lines":[
  ["الوعاء قبل حد التمويل","٥٬١٠٠٬٠٠٠"],
  ["+ الجزء غير المسموح","١٠٠٬٠٠٠"],
  ["الوعاء بعد التعديل","٥٬٢٠٠٬٠٠٠"],
  ["الضريبة ٢٢٫٥٪","١٬١٧٠٬٠٠٠"],
  ["الفرق","٢٢٬٥٠٠"]]},
 {"type":"note","t":"القراءة: ١٬١٤٧٬٥٠٠ على الوعاء الأول و١٬١٧٠٬٠٠٠ بعد حد الخصم. والسعر والنسب تُقرأ من القانون؛ المثال يوضح الميكانيكا فقط."}],
 "en":[{"type":"p","t":"An illustrative example: accounting profit of 5,000,000, a disallowed expense of 300,000, exempt income of 200,000, and a finance charge of 400,000 that is fully deductible in the example."},
 {"type":"calc","title":"From accounting profit to the base","lines":[
  ["Accounting profit","5,000,000"],
  ["+ A disallowed expense","300,000"],
  ["- Exempt income","(200,000)"],
  ["= The base","5,100,000"],
  ["Tax at 22.5%","1,147,500"]]},
 {"type":"p","t":"If the text caps the finance charge, the base differs. Assuming 300,000 of the 400,000 is allowed, 100,000 is added back."},
 {"type":"calc","title":"The effect of a cap","lines":[
  ["The base before the cap","5,100,000"],
  ["+ The disallowed part","100,000"],
  ["The base after adjustment","5,200,000"],
  ["Tax at 22.5%","1,170,000"],
  ["The difference","22,500"]]},
 {"type":"note","t":"The reading: 1,147,500 on the first base and 1,170,000 after the cap. The rate and the limits are read from the law; the example shows the mechanics only."}]})

pg('es2-64',"قواعد تحديد وقياس الوعاء والمشكلات الخاصة","التعديلات، والعوائد، والتأجير، والمرابحة، والمخصصات",
 "Determining and measuring the tax base, and the special problems","Adjustments, returns, leasing, murabaha and provisions",
 [{"t":"البداية","kids":["ربح محاسبي","تعديل"]},{"t":"البنود","kids":["غير مقبول","معفى"]},{"t":"الخاص","kids":["تمويل","تأجير","مخصص"]}],
 [{"t":"The start","kids":["Accounting profit","Adjustment"]},{"t":"Items","kids":["Disallowed","Exempt"]},{"t":"Specific","kids":["Finance","Leasing","Provisions"]}],
 S,
 [{"q":"الوعاء يبدأ من:","opts":["الربح المحاسبي","الإيراد","رأس المال","النقد"],"a":0,"why":"نقطة الانطلاق."},
  {"q":"٥٬٠٠٠٬٠٠٠ + ٣٠٠٬٠٠٠ − ٢٠٠٬٠٠٠ يساوي:","opts":["٥٬١٠٠٬٠٠٠","٤٬٥٠٠٬٠٠٠","٥٬٥٠٠٬٠٠٠","٤٬٩٠٠٬٠٠٠"],"a":0,"why":"الوعاء."},
  {"q":"٥٬١٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["١٬١٤٧٬٥٠٠","١٬١٢٥٬٠٠٠","١٬١٧٠٬٠٠٠","١٬٢٧٥٬٠٠٠"],"a":0,"why":"الضريبة."},
  {"q":"٥٬٢٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["١٬١٧٠٬٠٠٠","١٬١٤٧٬٥٠٠","١٬٢٢٥٬٠٠٠","١٬١٠٥٬٠٠٠"],"a":0,"why":"بعد حد الخصم."},
  {"q":"الفرق بين الوعاءين:","opts":["١٠٠٬٠٠٠","٢٢٬٥٠٠","٤٠٠٬٠٠٠","٢٠٠٬٠٠٠"],"a":0,"why":"الجزء غير المسموح."},
  {"q":"المخصص يُخصم:","opts":["عند تحقق الخسارة","بمجرد تكوينه","لا يُخصم أبدًا","بضعفه"],"a":0,"why":"النص الخاص."},
  {"q":"النص الخاص:","opts":["يُقدّم على العام","يُلغى","يُؤجل","اختياري"],"a":0,"why":"قاعدة التفسير."},
  {"q":"كل تعديل يحتاج:","opts":["سندًا نصيًا","رأيًا","تقديرًا","اتفاقًا"],"a":0,"why":"قابلية الدفاع."}],
 [{"q":"The base starts from:","opts":["Accounting profit","Revenue","Capital","Cash"],"a":0,"why":"The starting point."},
  {"q":"5,000,000 + 300,000 - 200,000 equals:","opts":["5,100,000","4,500,000","5,500,000","4,900,000"],"a":0,"why":"The base."},
  {"q":"5,100,000 x 22.5% equals:","opts":["1,147,500","1,125,000","1,170,000","1,275,000"],"a":0,"why":"The tax."},
  {"q":"5,200,000 x 22.5% equals:","opts":["1,170,000","1,147,500","1,225,000","1,105,000"],"a":0,"why":"After the cap."},
  {"q":"The difference between the bases is:","opts":["100,000","22,500","400,000","200,000"],"a":0,"why":"The disallowed part."},
  {"q":"A provision is deducted:","opts":["When the loss is realised","As soon as it is raised","Never","At half"],"a":0,"why":"Its own text."},
  {"q":"A specific rule:","opts":["Prevails over the general","Is void","Is deferred","Is optional"],"a":0,"why":"An interpretive rule."},
  {"q":"Every adjustment needs:","opts":["A textual basis","An opinion","An estimate","An agreement"],"a":0,"why":"Defensibility."}],
 BASE_AR%("الجزء الأول","٢","القواعد العامة لتحديد وقياس الوعاء الضريبي والمشكلات الخاصة"),
 BASE_EN%("part one","2","the general rules for determining and measuring the tax base, and the special problems"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"لما شركتان مرتبطتان تتعاملان، السعر بينهما ليس سعر سوق. القانون يعطي خمس طرق لتحديد سعر يمكن الدفاع عنه، ويطلب ملفًا يوثق الاختيار. الهدف: منع نقل الربح من بلد لبلد عبر سعر داخلي."},
 {"type":"table","title":"الطرق الخمس","head":["الطريقة","الأساس"],"rows":[
  ["سعر المقارنة الخارجي","سعر معاملة مماثلة"],
  ["سعر إعادة البيع","البيع لمنفصل ناقص هامش"],
  ["التكلفة زائد","التكلفة زائد ربح"],
  ["هامش الربح الصافي","مقارنة صافي الهامش"],
  ["تقسيم الربح","توزيع الربح المشترك"]]},
 {"type":"note","t":"قاعدة: الطريقة ليست اختيارًا حرًا؛ تُختار الأنسب للصفقة، ويُوثّق سبب الاختيار. وأي طريقة تُطبّق بلا ملف تُضعف الموقف."}],
 "en":[{"type":"p","t":"When two related companies transact, the price between them is not a market price. The law provides five methods for a defensible price and requires a file documenting the choice. The aim: stopping profit from moving between countries through an internal price."},
 {"type":"table","title":"The five methods","head":["Method","Basis"],"rows":[
  ["Comparable uncontrolled price","The price of a comparable transaction"],
  ["Resale price","The sale to an unrelated party less a margin"],
  ["Cost plus","Cost plus a profit"],
  ["Net margin","Comparing the net margin"],
  ["Profit split","Splitting the combined profit"]]},
 {"type":"note","t":"The rule: the method is not a free choice; the most appropriate one is selected and the reason documented. A method applied without a file weakens the position."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الملف المحلي والملف الرئيسي هما التوثيق: من نحن، وما العلاقة، وما المعاملات، وما الطريقة ولماذا، وما الأرقام. والتوثيق يُطلب عادة قبل الفحص، وتأخره قد يُعتبر مخالفة."},
 {"type":"table","title":"محتوى الملف","head":["العنصر","الغرض"],"rows":[
  ["هيكل المجموعة","فهم العلاقة"],
  ["وصف المعاملات","تحديد ما يُسعّر"],
  ["اختيار الطريقة","تبرير المنهج"],
  ["المقارنات","دعم السعر"],
  ["الالتزام","عقوبات عند الإخلال"]]},
 {"type":"p","t":"وإذا نتج عن الفحص تعديل في السعر، فإن أثره يمتد للوعاء والفروق والفوائد. ولهذا فإن الملف ليس إجراءً شكليًا: هو ما يحدد إن كان التعديل سيحدث أصلًا."},
 {"type":"note","t":"وسؤال متكرر: هل تكفي طريقة واحدة لكل المعاملات؟ لا؛ كل معاملة تُقيَّم بطبيعتها، وقد تختلف الطريقة بين بيع سلعة وتقديم خدمة."}],
 "en":[{"type":"p","t":"The local file and the master file are the documentation: who we are, what the relationship is, what the transactions are, which method and why, and what the numbers are. Documentation is usually requested before an examination, and delay may itself be a breach."},
 {"type":"table","title":"What the file contains","head":["Element","Purpose"],"rows":[
  ["Group structure","Understanding the relationship"],
  ["A description of the transactions","What is being priced"],
  ["The choice of method","Justifying the approach"],
  ["Comparables","Supporting the price"],
  ["Compliance","Penalties where breached"]]},
 {"type":"p","t":"If an examination adjusts the price, the effect runs through the base, the differences and interest. The file is therefore not a formality: it decides whether an adjustment happens at all."},
 {"type":"note","t":"A recurring question: is one method enough for every transaction? No; each is assessed on its nature, and the method may differ between a sale of goods and a service."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: خمس طرق أعطت أسعارًا مختلفة لمعاملة واحدة: ١٬٠٠٠٬٠٠٠ / ٩٥٠٬٠٠٠ / ١٬٠٥٠٬٠٠٠ / ٩٨٠٬٠٠٠ / ١٬٠٢٠٬٠٠٠."},
 {"type":"calc","title":"المدى والوسيط","lines":[
  ["الطريقة ١","١٬٠٠٠٬٠٠٠"],
  ["الطريقة ٢","٩٥٠٬٠٠٠"],
  ["الطريقة ٣","١٬٠٥٠٬٠٠٠"],
  ["الطريقة ٤","٩٨٠٬٠٠٠"],
  ["الطريقة ٥","١٬٠٢٠٬٠٠٠"]]},
 {"type":"calc","title":"النتيجة","lines":[
  ["المدى","٩٥٠٬٠٠٠ – ١٬٠٥٠٬٠٠٠"],
  ["الوسيط (الطريقة ١ بعد الترتيب)","١٬٠٠٠٬٠٠٠"],
  ["لو كان السعر المعلن ١٬٢٠٠٬٠٠٠","خارج المدى"],
  ["التعديل المحتمل","٢٠٠٬٠٠٠"],
  ["أثره في الوعاء","٢٠٠٬٠٠٠ زيادة"]]},
 {"type":"note","t":"القراءة: المدى ٩٥٠ ألفًا إلى ١٫٠٥ مليون، والوسيط مليون. السعر ١٫٢ مليون خارج المدى، فيُتوقع تعديل ٢٠٠٬٠٠٠ — ولهذا يُوثّق الاختيار قبل الفحص لا بعده."}],
 "en":[{"type":"p","t":"An illustrative example: five methods gave different prices for one transaction: 1,000,000 / 950,000 / 1,050,000 / 980,000 / 1,020,000."},
 {"type":"calc","title":"The range and the median","lines":[
  ["Method 1","1,000,000"],
  ["Method 2","950,000"],
  ["Method 3","1,050,000"],
  ["Method 4","980,000"],
  ["Method 5","1,020,000"]]},
 {"type":"calc","title":"The result","lines":[
  ["The range","950,000 to 1,050,000"],
  ["The median (method 1 after sorting)","1,000,000"],
  ["If the stated price is 1,200,000","Outside the range"],
  ["The likely adjustment","200,000"],
  ["Its effect on the base","200,000 higher"]]},
 {"type":"note","t":"The reading: the range is 950,000 to 1,050,000 and the median is 1,000,000. A price of 1,200,000 sits outside the range, so a 200,000 adjustment is expected - which is why the choice is documented before an examination, not after."}]})

pg('es2-65',"تسعير المعاملات بين الأطراف المرتبطة","الطرق الخمس، والملف المحلي والرئيسي، وأثر التعديل",
 "Pricing transactions between related parties","The five methods, the local and master file, and the effect of an adjustment",
 [{"t":"الطرق","kids":["مقارنة","إعادة بيع","تكلفة","هامش","تقسيم"]},{"t":"الملف","kids":["محلي","رئيسي"]},{"t":"الأثر","kids":["تعديل","وعاء"]}],
 [{"t":"Methods","kids":["Comparable","Resale","Cost","Margin","Split"]},{"t":"The file","kids":["Local","Master"]},{"t":"Effect","kids":["Adjustment","Base"]}],
 S,
 [{"q":"عدد الطرق في القانون:","opts":["خمس","ثلاث","سبع","اثنتان"],"a":0,"why":"خمس طرق."},
  {"q":"الوسيط بين ٩٥٠ و١٠٠٠ و١٠٢٠ و١٠٥٠ و٩٨٠:","opts":["١٬٠٠٠٬٠٠٠","٩٨٠٬٠٠٠","١٬٠٢٠٬٠٠٠","١٬٠٥٠٬٠٠٠"],"a":0,"why":"الخامس بعد الترتيب."},
  {"q":"المدى الأعلى − الأدنى:","opts":["١٠٠٬٠٠٠","٢٠٠٬٠٠٠","٥٠٬٠٠٠","١٥٠٬٠٠٠"],"a":0,"why":"١٫٠٥ − ٠٫٩٥."},
  {"q":"سعر ١٬٢٠٠٬٠٠٠ مقارنة بالمدى:","opts":["خارج المدى","داخله","عند الوسيط","عند الأدنى"],"a":0,"why":"أعلى من الحد."},
  {"q":"التعديل المحتمل:","opts":["٢٠٠٬٠٠٠","١٠٠٬٠٠٠","٥٠٬٠٠٠","صفر"],"a":0,"why":"١٫٢ − ١٫٠."},
  {"q":"اختيار الطريقة:","opts":["الأنسب ويُوثّق","حر","الأولى دائمًا","بلا سبب"],"a":0,"why":"تبرير مطلوب."},
  {"q":"الملف الرئيسي يخص:","opts":["المجموعة","الشركة وحدها","المصلحة","المراجع"],"a":0,"why":"على مستوى المجموعة."},
  {"q":"تأخر التوثيق:","opts":["قد يُعد مخالفة","لا أثر","مقبول","يزيد الخصم"],"a":0,"why":"التزام إجرائي."}],
 [{"q":"The number of methods in the law is:","opts":["Five","Three","Seven","Two"],"a":0,"why":"Five methods."},
  {"q":"The median of 950, 1000, 1020, 1050 and 980 is:","opts":["1,000,000","980,000","1,020,000","1,050,000"],"a":0,"why":"The fifth after sorting."},
  {"q":"The range width (highest minus lowest) is:","opts":["100,000","200,000","50,000","150,000"],"a":0,"why":"1.05 minus 0.95."},
  {"q":"A price of 1,200,000 against the range is:","opts":["Outside the range","Inside it","At the median","At the lowest"],"a":0,"why":"Above the top."},
  {"q":"The likely adjustment is:","opts":["200,000","100,000","50,000","Nil"],"a":0,"why":"1.2 minus 1.0."},
  {"q":"Choosing the method:","opts":["The most appropriate, documented","Free","Always the first","Without reason"],"a":0,"why":"Justification is required."},
  {"q":"The master file concerns:","opts":["The group","The company alone","The authority","The auditor"],"a":0,"why":"Group level."},
  {"q":"Late documentation:","opts":["May be a breach","Has no effect","Is accepted","Increases the credit"],"a":0,"why":"A procedural duty."}],
 BASE_AR%("الجزء الأول","٤","الفرض الخمسة لتسعير المعاملات بين الأطراف المرتبطة والملف المحلي والرئيسي"),
 BASE_EN%("part one","4","the five transfer pricing methods and the local and master file"))
