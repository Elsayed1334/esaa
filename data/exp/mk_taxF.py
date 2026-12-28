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
 {"type":"p","t":"الخصم هو ما يجعل الضريبة على «القيمة المضافة» لا على كل المبيعات: تخصم ما سددته على مدخلاتك من ضريبة مخرجاتك. والخصم مشروط بالاستخدام وبالمستند."},
 {"type":"table","title":"شرطان","head":["الشرط","الأثر"],"rows":[
  ["الاستخدام في النشاط","خصم كامل"],
  ["استخدام مختلط","خصم جزئي"],
  ["بلا فاتورة","لا خصم"]]},
 {"type":"note","t":"قاعدة: الفاتورة شرط خصم لا إثبات لاحق. من اشترى بلا فاتورة صحيحة خسر الخصم ولو كان الشراء حقيقيًا."}],
 "en":[{"type":"p","t":"The credit is what makes the tax a tax on value added rather than on all sales: you deduct tax paid on inputs from tax on outputs. The credit is conditional on use and on documents."},
 {"type":"table","title":"Two conditions","head":["Condition","Effect"],"rows":[
  ["Use in the activity","A full credit"],
  ["Mixed use","A partial credit"],
  ["No invoice","No credit"]]},
 {"type":"note","t":"The rule: the invoice is a condition of the credit, not later evidence. Buying without a valid invoice loses the credit even where the purchase was real."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الخصم الجزئي يُحسب بأساس معقول (نسبة المبيعات الخاضعة إلى الإجمالي مثلًا). والأساس يُوثّق ويُطبق بثبات، ويُفصح عنه عند تغييره."},
 {"type":"table","title":"حالات الخصم","head":["الحالة","الخصم"],"rows":[
  ["مدخلات لنشاط خاضع","كامل"],
  ["مدخلات لنشاط معفى","لا خصم"],
  ["مختلط","بالنسبة"],
  ["مصروف عام","بحسب النشاط"]]},
 {"type":"p","t":"وهناك بنود لا يُسمح بخصمها أصلًا (مثل بعض المصروفات الشخصية أو غير المرتبطة بالنشاط)، وتُقرأ من النص. والخطأ الشائع خصم كل مدخلات الفواتير بلا فحص الاستخدام."},
 {"type":"note","t":"وسؤال متكرر: هل تُخصم ضريبة شراء سيارة أو أثاث للمكتب؟ بحسب الاستخدام والنص؛ لا يُفترض الخصم المطلق."}],
 "en":[{"type":"p","t":"A partial credit is computed on a reasonable basis (the share of taxable sales in the total, for example). The basis is documented, applied consistently and disclosed when it changes."},
 {"type":"table","title":"Credit cases","head":["Case","The credit"],"rows":[
  ["Inputs for a taxable activity","Full"],
  ["Inputs for an exempt activity","None"],
  ["Mixed","By proportion"],
  ["A general expense","Per the activity"]]},
 {"type":"p","t":"Some items are not creditable at all (certain personal or unrelated expenses), and that is read from the text. The common error is crediting every invoice without testing the use."},
 {"type":"note","t":"A recurring question: is tax on buying a car or office furniture creditable? Per the use and the text; an absolute credit is not assumed."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: مبيعات خاضعة ٨٠٠٬٠٠٠ ومعفاة ٢٠٠٬٠٠٠، ومدخلات عليها ضريبة ٨٤٬٠٠٠. السعر ١٤٪ للتوضيح."},
 {"type":"calc","title":"نسبة الخصم","lines":[
  ["إجمالي المبيعات","١٬٠٠٠٬٠٠٠"],
  ["الخاضع","٨٠٠٬٠٠٠ (٨٠٪)"],
  ["المعفى","٢٠٠٬٠٠٠ (٢٠٪)"],
  ["ضريبة المدخلات","٨٤٬٠٠٠"],
  ["القابل للخصم ٨٠٪","٦٧٬٢٠٠"]]},
 {"type":"calc","title":"الصافي","lines":[
  ["ضريبة المخرجات على ٨٠٠٬٠٠٠ × ١٤٪","١١٢٬٠٠٠"],
  ["− المدخلات القابلة للخصم","(٦٧٬٢٠٠)"],
  ["الصافي المستحق","٤٤٬٨٠٠"],
  ["غير القابل للخصم","١٦٬٨٠٠ (تكلفة)"]]},
 {"type":"note","t":"القراءة: ٤٤٬٨٠٠ مستحقة، والـ١٦٬٨٠٠ تكلفة لأنها تخص النشاط المعفى. ولو خُصمت المدخلات كاملة (٨٤٬٠٠٠) لصار المستحق ٢٨٬٠٠٠ — نقص ١٦٬٨٠٠ بلا سند."}],
 "en":[{"type":"p","t":"An illustrative example: taxable sales of 800,000 and exempt sales of 200,000, with input tax of 84,000. The 14% rate is illustrative."},
 {"type":"calc","title":"The credit proportion","lines":[
  ["Total sales","1,000,000"],
  ["Taxable","800,000 (80%)"],
  ["Exempt","200,000 (20%)"],
  ["Input tax","84,000"],
  ["Creditable at 80%","67,200"]]},
 {"type":"calc","title":"The net","lines":[
  ["Output tax on 800,000 at 14%","112,000"],
  ["- Creditable input tax","(67,200)"],
  ["Net due","44,800"],
  ["Not creditable","16,800 (a cost)"]]},
 {"type":"note","t":"The reading: 44,800 is due and the 16,800 is a cost because it relates to the exempt activity. Crediting all 84,000 would leave 28,000 due - 16,800 short with no basis."}]})

pg('es2-77',"الخصم على توريد السلع والتقييم","شرط الاستخدام، والخصم الجزئي، والفاتورة",
 "Input credit on supplies and apportionment","The use condition, the partial credit, and the invoice",
 [{"t":"الشرط","kids":["استخدام","فاتورة"]},{"t":"الحساب","kids":["كامل","جزئي","صفر"]}],
 [{"t":"The condition","kids":["Use","Invoice"]},{"t":"The computation","kids":["Full","Partial","None"]}],
 S,
 [{"q":"الخصم مشروط بـ:","opts":["الاستخدام والفاتورة","الربح","الحجم","الموقع"],"a":0,"why":"شرطان."},
  {"q":"٨٠٠٬٠٠٠ ÷ ١٬٠٠٠٬٠٠٠ يساوي:","opts":["٨٠٪","٢٠٪","٥٠٪","٩٠٪"],"a":0,"why":"نسبة الخاضع."},
  {"q":"٨٤٬٠٠٠ × ٨٠٪ يساوي:","opts":["٦٧٬٢٠٠","١٦٬٨٠٠","٨٤٬٠٠٠","٤٤٬٨٠٠"],"a":0,"why":"القابل للخصم."},
  {"q":"٨٠٠٬٠٠٠ × ١٤٪ يساوي:","opts":["١١٢٬٠٠٠","٨٤٬٠٠٠","٤٤٬٨٠٠","٦٧٬٢٠٠"],"a":0,"why":"المخرجات."},
  {"q":"١١٢٬٠٠٠ − ٦٧٬٢٠٠ يساوي:","opts":["٤٤٬٨٠٠","٢٨٬٠٠٠","١٦٬٨٠٠","٥٦٬٠٠٠"],"a":0,"why":"الصافي."},
  {"q":"غير القابل للخصم يُعالج:","opts":["تكلفة","إيرادًا","ترحيلًا دائمًا","استردادًا"],"a":0,"why":"يخص المعفى."},
  {"q":"الخصم الجزئي يُحسب:","opts":["بأساس معقول موثق","بالتقدير الحر","بلا أساس","بالنصف دائمًا"],"a":0,"why":"قابلية الدفاع."},
  {"q":"بلا فاتورة صحيحة:","opts":["لا خصم","خصم كامل","خصم نصف","تقدير"],"a":0,"why":"شرط الخصم."}],
 [{"q":"The credit is conditional on:","opts":["Use and invoice","Profit","Size","Location"],"a":0,"why":"Two conditions."},
  {"q":"800,000 / 1,000,000 equals:","opts":["80%","20%","50%","90%"],"a":0,"why":"The taxable share."},
  {"q":"84,000 x 80% equals:","opts":["67,200","16,800","84,000","44,800"],"a":0,"why":"The creditable part."},
  {"q":"800,000 x 14% equals:","opts":["112,000","84,000","44,800","67,200"],"a":0,"why":"Output tax."},
  {"q":"112,000 - 67,200 equals:","opts":["44,800","28,000","16,800","56,000"],"a":0,"why":"The net."},
  {"q":"The non-creditable part is treated as:","opts":["A cost","Income","Always carried","A refund"],"a":0,"why":"It relates to the exempt."},
  {"q":"A partial credit is computed:","opts":["On a reasonable, documented basis","Freely","Without a basis","Always at half"],"a":0,"why":"Defensibility."},
  {"q":"Without a valid invoice:","opts":["No credit","A full credit","Half","An estimate"],"a":0,"why":"A condition of the credit."}],
 BASE_AR%("الجزء الرابع (القيمة المضافة)","٧","الخصم من ضريبة القيمة المضافة على توريد السلع والتقييم"),
 BASE_EN%("part four (VAT)","7","the input credit on supplies and apportionment"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"لما يزيد ما سددته على مدخلاتك عن ضريبة مخرجاتك، يصبح لك رصيد دائن. السؤال: هل يُرد نقدًا أم يُرحّل؟ والرد مشروط بمستندات وشروط تُقرأ من القانون."},
 {"type":"table","title":"حالتان","head":["الحالة","المعالجة"],"rows":[
  ["رصيد دائن مستمر","رد أو ترحيل بحسب الشروط"],
  ["رصيد لمرة واحدة","ترحيل للفترة التالية"],
  ["ضريبة على آلات ومعدات","شروط تعليق"]]},
 {"type":"note","t":"قاعدة: الرصيد الدائن ليس حقًا تلقائيًا في الاسترداد النقدي. الشروط والمستندات هي التي تحوله من رصيد إلى مبلغ في البنك."}],
 "en":[{"type":"p","t":"When the tax you paid on inputs exceeds the tax on outputs, you have a credit balance. The question is whether it is refunded in cash or carried forward, and a refund is conditional on documents and conditions read from the law."},
 {"type":"table","title":"Two cases","head":["Case","Treatment"],"rows":[
  ["A continuing credit balance","Refund or carry per the conditions"],
  ["A one-off balance","Carried to the next period"],
  ["Tax on machinery","Conditions for suspension"]]},
 {"type":"note","t":"The rule: a credit balance is not an automatic right to cash. The conditions and documents are what turn a balance into money in the bank."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الرد يحتاج طلبًا ومستندات (فواتير المدخلات، إقرارات الفترات، كشوف بنكية)، ويُفحص قبل الصرف. والترحيل أبسط إجراءً وأقل مخاطرة، ولهذا يُختار حين لا تتحقق شروط الرد."},
 {"type":"table","title":"ما يُفحص","head":["العنصر","الأثر"],"rows":[
  ["صحة الفواتير","شرط الرد"],
  ["استمرارية الرصيد","أحد الشروط"],
  ["المستندات البنكية","إثبات السداد"],
  ["الآلات والمعدات","شروط خاصة"]]},
 {"type":"p","t":"وفي حالة الآلات والمعدات، قد يُعلَّق سداد الضريبة بشروط (استخدام في الإنتاج، مدة، مستندات)، والخطأ الشائع افتراض التعليق لكل شراء رأسمالي."},
 {"type":"note","t":"وسؤال متكرر: هل يُرد الرصيد تلقائيًا كل شهر؟ لا؛ الرد يحتاج طلبًا وشروطًا، وإلا رُحّل."}],
 "en":[{"type":"p","t":"A refund needs an application and documents (input invoices, period returns, bank statements) and is examined before payment. Carrying forward is simpler and lower risk, which is why it is chosen where the refund conditions are not met."},
 {"type":"table","title":"What is checked","head":["Element","Effect"],"rows":[
  ["The validity of invoices","A condition of the refund"],
  ["The continuity of the balance","One of the conditions"],
  ["Bank documents","Proof of payment"],
  ["Machinery","Special conditions"]]},
 {"type":"p","t":"For machinery, payment of the tax may be suspended on conditions (use in production, a period, documents), and the common error is assuming suspension for every capital purchase."},
 {"type":"note","t":"A recurring question: is the balance refunded automatically each month? No; a refund needs an application and conditions, otherwise it is carried forward."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: مخرجات ٥٠٬٠٠٠ ومدخلات ٨٠٬٠٠٠ في شهر، والمدخلات تخص نشاطًا خاضعًا بالكامل."},
 {"type":"calc","title":"الرصيد الدائن","lines":[
  ["ضريبة المخرجات","٥٠٬٠٠٠"],
  ["ضريبة المدخلات","٨٠٬٠٠٠"],
  ["الرصيد الدائن","٣٠٬٠٠٠"],
  ["لو رُحّل","يُخصم في الشهر التالي"],
  ["لو رُد","بعد استيفاء الشروط"]]},
 {"type":"p","t":"ولو كان الشهر التالي مخرجات ١٠٠٬٠٠٠ ومدخلات ٤٠٬٠٠٠، فالرصيد المرحّل ٣٠٬٠٠٠ يُخصم فيصبح المستحق ٣٠٬٠٠٠ لا ٦٠٬٠٠٠."},
 {"type":"calc","title":"الترحيل","lines":[
  ["مخرجات الشهر التالي","١٠٠٬٠٠٠"],
  ["مدخلات الشهر","(٤٠٬٠٠٠)"],
  ["الرصيد المرحّل","(٣٠٬٠٠٠)"],
  ["المستحق","٣٠٬٠٠٠"],
  ["لو أُهمل الترحيل","٦٠٬٠٠٠ — دفع مضاعف"]]},
 {"type":"note","t":"القراءة: ٣٠٬٠٠٠ رصيد دائن في الشهر الأول، ويُخصم في الشهر التالي فيصير المستحق ٣٠٬٠٠٠. وإهمال الترحيل يجعل المنشأة تدفع ٦٠٬٠٠٠ أي ضعف المستحق."}],
 "en":[{"type":"p","t":"An illustrative example: output tax of 50,000 and input tax of 80,000 in one month, with the inputs used wholly in a taxable activity."},
 {"type":"calc","title":"The credit balance","lines":[
  ["Output tax","50,000"],
  ["Input tax","80,000"],
  ["The credit balance","30,000"],
  ["If carried","Deducted in the next month"],
  ["If refunded","After the conditions are met"]]},
 {"type":"p","t":"If the next month has output tax of 100,000 and input tax of 40,000, the 30,000 carried reduces the amount due to 30,000 rather than 60,000."},
 {"type":"calc","title":"Carrying forward","lines":[
  ["Next month's output tax","100,000"],
  ["The month's input tax","(40,000)"],
  ["The balance carried","(30,000)"],
  ["Amount due","30,000"],
  ["If the carry is ignored","60,000 - double paid"]]},
 {"type":"note","t":"The reading: 30,000 is a credit balance in the first month, deducted the next, leaving 30,000 due. Ignoring the carry makes the business pay 60,000, twice what is due."}]})

pg('es2-78',"رد الضريبة والرصيد الدائن","الرد والترحيل، والمستندات، وتعليق الآلات",
 "VAT refunds and credit balances","Refund and carry-forward, the documents, and suspension for machinery",
 [{"t":"الرصيد","kids":["دائن","ترحيل","رد"]},{"t":"الشروط","kids":["مستند","استمرارية"]},{"t":"الآلات","kids":["تعليق","شروط"]}],
 [{"t":"The balance","kids":["Credit","Carry","Refund"]},{"t":"Conditions","kids":["Documents","Continuity"]},{"t":"Machinery","kids":["Suspension","Conditions"]}],
 S,
 [{"q":"٨٠٬٠٠٠ − ٥٠٬٠٠٠ يساوي:","opts":["٣٠٬٠٠٠","١٣٠٬٠٠٠","٢٠٬٠٠٠","٥٠٬٠٠٠"],"a":0,"why":"رصيد دائن."},
  {"q":"١٠٠٬٠٠٠ − ٤٠٬٠٠٠ − ٣٠٬٠٠٠ يساوي:","opts":["٣٠٬٠٠٠","٦٠٬٠٠٠","٩٠٬٠٠٠","١٠٬٠٠٠"],"a":0,"why":"المستحق."},
  {"q":"إهمال الترحيل يعني دفع:","opts":["٦٠٬٠٠٠","٣٠٬٠٠٠","٩٠٬٠٠٠","صفر"],"a":0,"why":"ضعف المستحق."},
  {"q":"الرد يحتاج:","opts":["طلبًا ومستندات","لا شيء","إقرارًا فقط","موافقة المورد"],"a":0,"why":"شروط الرد."},
  {"q":"الترحيل:","opts":["أبسط وأقل مخاطرة","ممنوع","أعقد","لا قيمة له"],"a":0,"why":"حين لا تتحقق الشروط."},
  {"q":"تعليق الآلات:","opts":["بشروط لا تلقائيًا","لكل شراء","ممنوع","بلا مستندات"],"a":0,"why":"شروط خاصة."},
  {"q":"الرصيد الدائن حق نقدي تلقائي:","opts":["لا","نعم","أحيانًا","دائمًا"],"a":0,"why":"يحتاج شروطًا."},
  {"q":"استمرارية الرصيد:","opts":["شرط للرد","غير مهمة","تكفي وحدها","تمنع الرد"],"a":0,"why":"من الشروط."}],
 [{"q":"80,000 - 50,000 equals:","opts":["30,000","130,000","20,000","50,000"],"a":0,"why":"A credit balance."},
  {"q":"100,000 - 40,000 - 30,000 equals:","opts":["30,000","60,000","90,000","10,000"],"a":0,"why":"Amount due."},
  {"q":"Ignoring the carry means paying:","opts":["60,000","30,000","90,000","Nil"],"a":0,"why":"Twice what is due."},
  {"q":"A refund needs:","opts":["An application and documents","Nothing","A return only","The supplier's approval"],"a":0,"why":"The refund conditions."},
  {"q":"Carrying forward is:","opts":["Simpler and lower risk","Prohibited","More complex","Worthless"],"a":0,"why":"Where the conditions fail."},
  {"q":"Suspension for machinery is:","opts":["Conditional, not automatic","For every purchase","Prohibited","Without documents"],"a":0,"why":"Special conditions."},
  {"q":"A credit balance is an automatic cash right:","opts":["No","Yes","Sometimes","Always"],"a":0,"why":"It needs conditions."},
  {"q":"The continuity of the balance is:","opts":["A condition of the refund","Irrelevant","Sufficient alone","A bar to refund"],"a":0,"why":"One of the conditions."}],
 BASE_AR%("الجزء الرابع (القيمة المضافة)","٨","رد الضريبة والرصيد الدائن وشروط تعليق الضريبة على الآلات والمعدات"),
 BASE_EN%("part four (VAT)","8","refunds, credit balances and suspension of tax on machinery"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"ضريبة الدمغة ورسم التنمية ضرائب على التصرفات والمستندات لا على الربح. تُفرض على أنواع محددة (تذاكر سفر، تأمين، أنشطة بنكية، محررات حكومية) بنسب أو فئات تُقرأ من القانون."},
 {"type":"table","title":"ثلاث خصائص","head":["الخاصية","الأثر"],"rows":[
  ["وعاء التصرف","لا الربح"],
  ["نسب أو فئات","تُقرأ من القانون"],
  ["تحصيل عند التصرف","توقيت مختلف"]]},
 {"type":"note","t":"قاعدة: الدمغة ليست ضريبة دخل، فلا تُخصم من الوعاء كأنها ضريبة على الربح، ولا تُحسب على أساس سنوي كأنها التزام دوري واحد."}],
 "en":[{"type":"p","t":"Stamp tax and the development fee are taxes on transactions and documents, not on profit. They apply to defined activities (travel tickets, insurance, banking, government instruments) at rates or fixed amounts read from the law."},
 {"type":"table","title":"Three features","head":["Feature","Effect"],"rows":[
  ["The base is the transaction","Not profit"],
  ["Rates or fixed amounts","Read from the law"],
  ["Collected at the transaction","A different timing"]]},
 {"type":"note","t":"The rule: stamp tax is not an income tax, so it is not deducted from the base as if it were a tax on profit, nor computed annually as a single periodic liability."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"التطبيق يبدأ من تصنيف النشاط: هل هو من الأنشطة الخاضعة للدمغة؟ ثم تحديد الفئة أو النسبة، ثم التحصيل والتوريد. والأنشطة المذكورة (السفر، التأمين وإعادة التأمين، البنوك، المحررات الحكومية) لها معالجات مختلفة."},
 {"type":"table","title":"أسئلة التطبيق","head":["السؤال","المصدر"],"rows":[
  ["هل النشاط خاضع؟","نص القانون"],
  ["الفئة أو النسبة","نص القانون"],
  ["من يحصل؟","طريقة التحصيل"],
  ["التوريد","المواعيد المقررة"]]},
 {"type":"p","t":"وفي التأمين، تُفرض الدمغة على الوثيقة أو القسط بحسب النص، وفي الأنشطة البنكية على المعاملات المحددة. والخطأ الشائع تطبيق فئة نشاط على نشاط آخر."},
 {"type":"note","t":"وسؤال متكرر: هل تُفرض الدمغة على كل عقد؟ لا؛ على ما يحدده القانون، والتوسع بالقياس مرفوض."}],
 "en":[{"type":"p","t":"Application starts by classifying the activity: is it among those subject to stamp tax? Then the fixed amount or rate, then collection and remittance. The activities named (travel, insurance and reinsurance, banking, government instruments) have different treatments."},
 {"type":"table","title":"Application questions","head":["Question","Source"],"rows":[
  ["Is the activity subject?","The legal text"],
  ["The amount or rate","The legal text"],
  ["Who collects?","The collection method"],
  ["Remittance","The set deadlines"]]},
 {"type":"p","t":"In insurance, stamp tax falls on the policy or the premium per the text; in banking, on defined transactions. The common error is applying one activity's rate to another."},
 {"type":"note","t":"A recurring question: is stamp tax charged on every contract? No; on what the law defines, and widening it by analogy is not accepted."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: وثيقة تأمين بقسط ١٠٠٬٠٠٠ ودمغة ١٪، وتذكرة سفر بـ ٢٠٬٠٠٠ بفئة ١٠٠ لكل تذكرة."},
 {"type":"calc","title":"حساب الدمغة","lines":[
  ["قسط التأمين","١٠٠٬٠٠٠"],
  ["الدمغة ١٪","١٬٠٠٠"],
  ["الإجمالي المحصل","١٠١٬٠٠٠"],
  ["تذكرة سفر","٢٠٬٠٠٠ + ١٠٠ = ٢٠٬١٠٠"],
  ["عدد ١٠ تذاكر","١٠٠٬٠٠٠ + ١٬٠٠٠ = ١٠١٬٠٠٠"]]},
 {"type":"p","t":"لاحظ الفرق: الدمغة على التأمين نسبة على القسط، وعلى التذاكر فئة ثابتة لكل تذكرة. الخلط بينهما ينتج رقمًا مختلفًا تمامًا مع نفس الإجمالي."},
 {"type":"calc","title":"أثر الخلط","lines":[
  ["١٠ تذاكر بفئة ١٠٠","١٬٠٠٠ دمغة"],
  ["لو طُبقت نسبة ١٪ على ١٠٠٬٠٠٠","١٬٠٠٠ — نفس الرقم"],
  ["لكن على ٢٠٠٬٠٠٠ إيراد","النسبة تعطي ٢٬٠٠٠ والفئة ١٬٠٠٠"],
  ["الصحيح","بحسب النص لكل نشاط"],
  ["القاعدة","لا قياس بين الأنشطة"]]},
 {"type":"note","t":"القراءة: الفئة الثابتة والنسبة يتصادفان هنا فقط، ويفترقان عند تغير القيمة. والنسب والفئات الحقيقية تُقرأ من القانون."}],
 "en":[{"type":"p","t":"An illustrative example: an insurance policy with a premium of 100,000 and 1% stamp tax, and a travel ticket of 20,000 with a fixed 100 per ticket."},
 {"type":"calc","title":"Computing the stamp tax","lines":[
  ["The insurance premium","100,000"],
  ["Stamp tax at 1%","1,000"],
  ["Total collected","101,000"],
  ["A travel ticket","20,000 + 100 = 20,100"],
  ["Ten tickets","100,000 + 1,000 = 101,000"]]},
 {"type":"p","t":"Note the difference: insurance bears a percentage of the premium, tickets a fixed amount each. Mixing them gives a different figure on the same total."},
 {"type":"calc","title":"The effect of mixing","lines":[
  ["Ten tickets at 100","1,000 of stamp tax"],
  ["A 1% rate on 100,000","1,000 - the same figure"],
  ["But on revenue of 200,000","1% gives 2,000, the fixed amount 1,000"],
  ["The correct approach","Per the text for each activity"],
  ["The rule","No analogy between activities"]]},
 {"type":"note","t":"The reading: the fixed amount and the rate coincide here only, and part once the value changes. The real rates and amounts are read from the law."}]})

pg('es2-79',"الدمغة ورسم التنمية في أنشطة بعينها","السفر والتأمين والبنوك والمحررات",
 "Stamp tax and the development fee in specific activities","Travel, insurance, banking and government instruments",
 [{"t":"التصنيف","kids":["نشاط","مستند"]},{"t":"الحساب","kids":["نسبة","فئة"]},{"t":"التحصيل","kids":["من يحصل","توريد"]}],
 [{"t":"Classification","kids":["Activity","Document"]},{"t":"Computation","kids":["Rate","Fixed"]},{"t":"Collection","kids":["Who collects","Remit"]}],
 S,
 [{"q":"الدمغة تُفرض على:","opts":["التصرفات والمستندات","الربح","الدخل الشخصي","رأس المال"],"a":0,"why":"ليست ضريبة دخل."},
  {"q":"١٠٠٬٠٠٠ × ١٪ يساوي:","opts":["١٬٠٠٠","١٠٠٬٠٠٠","١٠٬٠٠٠","١٠٠"],"a":0,"why":"الدمغة."},
  {"q":"٢٠٬٠٠٠ + ١٠٠ يساوي:","opts":["٢٠٬١٠٠","٢٠٬٠٠٠","٢٠٬١٠٠٠","٢١٬٠٠٠"],"a":0,"why":"تذكرة بفئة."},
  {"q":"١٠ تذاكر بفئة ١٠٠ تعني دمغة:","opts":["١٬٠٠٠","١٠٠","١٠٬٠٠٠","٢٬٠٠٠"],"a":0,"why":"١٠ × ١٠٠."},
  {"q":"على ٢٠٠٬٠٠٠ إيراد بنسبة ١٪:","opts":["٢٬٠٠٠","١٬٠٠٠","٢٠٠٬٠٠٠","٢٠٬٠٠٠"],"a":0,"why":"نسبة لا فئة."},
  {"q":"تطبيق فئة نشاط على نشاط آخر:","opts":["خطأ","صحيح","مقبول","مطلوب"],"a":0,"why":"لا قياس."},
  {"q":"الدمغة تُخصم من الوعاء كضريبة دخل:","opts":["لا","نعم","أحيانًا","بضعفها"],"a":0,"why":"طبيعة مختلفة."},
  {"q":"التحصيل:","opts":["بحسب طريقة النشاط","دائمًا من المصلحة","سنويًا","بلا توريد"],"a":0,"why":"طرق مختلفة."}],
 [{"q":"Stamp tax is charged on:","opts":["Transactions and documents","Profit","Personal income","Capital"],"a":0,"why":"Not an income tax."},
  {"q":"100,000 x 1% equals:","opts":["1,000","100,000","10,000","100"],"a":0,"why":"The stamp tax."},
  {"q":"20,000 + 100 equals:","opts":["20,100","20,000","21,000","2,010"],"a":0,"why":"A ticket at a fixed amount."},
  {"q":"Ten tickets at 100 means stamp tax of:","opts":["1,000","100","10,000","2,000"],"a":0,"why":"10 x 100."},
  {"q":"On revenue of 200,000 at 1%:","opts":["2,000","1,000","200,000","20,000"],"a":0,"why":"A rate, not a fixed amount."},
  {"q":"Applying one activity's rate to another is:","opts":["An error","Correct","Acceptable","Required"],"a":0,"why":"No analogy."},
  {"q":"Stamp tax is deducted from the base as income tax:","opts":["No","Yes","Sometimes","At double"],"a":0,"why":"A different nature."},
  {"q":"Collection:","opts":["Per the activity's method","Always by the authority","Annually","Without remittance"],"a":0,"why":"Different methods."}],
 BASE_AR%("الجزء الخامس (الدمغة ورسم التنمية)","١","التحاسب الضريبي لضريبة الدمغة ورسم التنمية في أنشطة بعينها"),
 BASE_EN%("part five (stamp tax and the development fee)","1","the tax treatment of stamp tax and the development fee in specific activities"))
