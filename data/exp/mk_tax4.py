# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CR_AR="المستوى النهائي · الضرائب"; CR_EN="Final level · Taxation"
CH=[["الفكرة ببساطة","The idea"],["التفصيل","The detail"],["مثال رقمي","Worked example"]]
SRC_AR="منهج ESAA الرسمي — المستوى النهائي، مادة الضرائب، الجزء الثاني (الضريبة المستقطعة من المنبع)، البند %s: «%s». الشرح والأمثلة والأسئلة من تأليفنا. قانون الضريبة على الدخل وقانون ١٨ لسنة ٢٠١٩ تُقرأ من مصدرها الرسمي: https://eta.gov.eg/ar/home — ولا ننقل نصوص القانون هنا."
SRC_EN="Official ESAA syllabus, final level, taxation, part two (withholding tax), item %s: %s. Explanations, examples and questions are ours. Law 67 of 2016 and its amendments, the applicable rate and the exemption schedule are read from the official source: https://eta.gov.eg/ar/home - we do not reproduce the law's text here."
def pg(slug,t_ar,sub_ar,t_en,sub_en,tree_ar,tree_en,secs,mcq_ar,mcq_en,item_ar,item_en):
    data={"crumb_ar":CR_AR,"crumb_en":CR_EN,"chips":CH,"sections":secs,
      "ar":{"title":t_ar,"sub":sub_ar,"tree":tree_ar,"mcq":mcq_ar},
      "en":{"title":t_en,"sub":sub_en,"tree":tree_en,"mcq":mcq_en},
      "source_ar":SRC_AR%(item_ar[0],item_ar[1]),"source_en":SRC_EN%(item_en[0],item_en[1]),"slug":slug}
    p=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug+'.json')
    json.dump(data,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p,os.path.getsize(p))


S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الضريبة المستقطعة من المنبع تُفرض على مبالغ تُدفع، لكن ليس كل مبلغ مدفوع مقابل خدمة. البند ده عن الحد الفاصل: إيه اللي يُعد مقابل خدمة فيُستقطع منه، وإيه اللي مش مقابل خدمة فلا يُستقطع منه."},
 {"type":"table","title":"الفرق الجوهري","head":["المبلغ","المعالجة"],"rows":[
  ["مقابل خدمة","يُستقطع منه"],
  ["ثمن سلعة","ليس مقابل خدمة"],
  ["سداد تكلفة فعلية","بحسب تكييفه"],
  ["مبلغ لا مقابل له","لا استقطاع"]]},
 {"type":"note","t":"قاعدة: التكييف يسبق الحساب. من يبدأ بضرب المبلغ في النسبة قبل أن يقرر إن كان مقابل خدمة أو لا، ينتج رقمًا لا يمكن الدفاع عنه."}],
 "en":[{"type":"p","t":"Withholding tax is charged on amounts paid, but not every amount paid is consideration for a service. This item is about the dividing line: what counts as consideration for a service and is therefore withheld from, and what is not and therefore is not."},
 {"type":"table","title":"The essential difference","head":["The amount","Treatment"],"rows":[
  ["Consideration for a service","Withheld from"],
  ["The price of goods","Not consideration for a service"],
  ["Reimbursement of an actual cost","Per how it is classified"],
  ["An amount with no consideration","No withholding"]]},
 {"type":"note","t":"The rule: classification comes before arithmetic. Multiplying an amount by a rate before deciding whether it is consideration for a service produces a number no one can defend."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"القانون يضع حالات لا تُعد مقابل خدمات، وعددها محدد. والمنطق الجامع لها: أن المبلغ يقابل شيئًا آخر غير خدمة (سلعة، أو سداد تكلفة، أو مبلغ لا علاقة له بخدمة)، أو أن الاستقطاع عنه يقع على جهة أخرى."},
 {"type":"table","title":"أسئلة التكييف","head":["السؤال","الأثر"],"rows":[
  ["ما الذي دُفع مقابله؟","خدمة أو غيرها"],
  ["من يتحمل العبء؟","الممول"],
  ["هل الدفع لغير مقيم؟","قد يختلف"],
  ["هل هناك نص خاص؟","يُقدّم على العام"]]},
 {"type":"p","t":"وفي التطبيق، يُوثّق كل دفع بمرجعه التعاقدي ونوعه، ويُفصل في الإقرار بين ما استُقطع منه وما لم يُستقطع. والخلط بين البنود هو أكثر ما ينتج فروقًا عند الفحص."},
 {"type":"note","t":"وسؤال متكرر: هل المصروف المُعاد سداده (Reimbursement) مقابل خدمة؟ ليس تلقائيًا؛ العبرة بما يقابله، وطريقة إثباته. وهذا هو موضع الالتباس الأول في هذا البند."}],
 "en":[{"type":"p","t":"The law lists cases that are not consideration for services, and the number is fixed. The logic running through them: the amount corresponds to something other than a service (goods, a cost reimbursement, or an amount unrelated to a service), or the withholding falls on another party."},
 {"type":"table","title":"Classification questions","head":["Question","Effect"],"rows":[
  ["What was paid for?","A service or something else"],
  ["Who bears the charge?","The taxpayer"],
  ["Is the payment to a non-resident?","May differ"],
  ["Is there a special rule?","It prevails over the general one"]]},
 {"type":"p","t":"In practice every payment is documented by its contractual reference and its nature, and the return separates what was withheld from and what was not. Mixing the categories is the usual source of differences on examination."},
 {"type":"note","t":"A recurring question: is a reimbursed expense consideration for a service? Not automatically; what matters is what it corresponds to and how it is evidenced. That is the first point of confusion in this item."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: دفعت منشأة ١٬٠٠٠٬٠٠٠ مقابل خدمة استشارية، و٤٠٠٬٠٠٠ ثمن سلعة، و١٠٠٬٠٠٠ سداد تكلفة سفر موثقة. والنسبة في المثال ٥٪ للتوضيح فقط."},
 {"type":"calc","title":"الفصل قبل الحساب","lines":[
  ["مقابل خدمة استشارية","١٬٠٠٠٬٠٠٠"],
  ["ثمن سلعة","٤٠٠٬٠٠٠ — ليس مقابل خدمة"],
  ["سداد تكلفة موثقة","١٠٠٬٠٠٠ — يُكيَّف أولًا"],
  ["المبلغ الخاضع في المثال","١٬٠٠٠٬٠٠٠"],
  ["الاستقطاع ٥٪","٥٠٬٠٠٠"]]},
 {"type":"p","t":"ولو ضُرب الإجمالي ١٬٥٠٠٬٠٠٠ في النسبة، لكان الاستقطاع ٧٥٬٠٠٠ — أي ٢٥٬٠٠٠ زيادة بلا سند، لأن ثمن السلعة ليس مقابل خدمة."},
 {"type":"calc","title":"أثر الخطأ","lines":[
  ["الصحيح","٥٠٬٠٠٠"],
  ["الخطأ (على الإجمالي)","٧٥٬٠٠٠"],
  ["الفرق","٢٥٬٠٠٠"],
  ["السبب","تطبيق النسبة على غير مقابل خدمة"],
  ["القاعدة","كيِّف ثم احسب"]]},
 {"type":"note","t":"القراءة: ٥٠٬٠٠٠ هي المستقطعة الصحيحة في المثال، والزيادة ٢٥٬٠٠٠ ناتجة عن حساب قبل التكييف. والنسبة الحقيقية تُقرأ من القانون."}],
 "en":[{"type":"p","t":"An illustrative example: a business paid 1,000,000 for a consultancy service, 400,000 for goods, and 100,000 as a documented travel cost reimbursement. The 5% rate is illustrative only."},
 {"type":"calc","title":"Separate before computing","lines":[
  ["Consideration for a consultancy service","1,000,000"],
  ["Price of goods","400,000 - not a service"],
  ["A documented cost reimbursement","100,000 - classify first"],
  ["The amount subject in the example","1,000,000"],
  ["Withholding at 5%","50,000"]]},
 {"type":"p","t":"Applying the rate to the 1,500,000 total would give 75,000 - 25,000 too much with no basis, because the price of goods is not consideration for a service."},
 {"type":"calc","title":"The effect of the error","lines":[
  ["Correct","50,000"],
  ["Wrong (on the total)","75,000"],
  ["The difference","25,000"],
  ["The cause","A rate applied to what is not a service"],
  ["The rule","Classify, then compute"]]},
 {"type":"note","t":"The reading: 50,000 is the correct withholding in the example, and the extra 25,000 comes from computing before classifying. The real rate is read from the law."}]})

pg('es2-59',"ما لا يُعد مقابل خدمات في الضريبة المستقطعة","الحد الفاصل بين الخدمة وغيرها",
 "What is not consideration for services","The dividing line between a service and everything else",
 [{"t":"الدفع","kids":["خدمة","سلعة","سداد"]},{"t":"القرار","kids":["تكييف","استقطاع"]}],
 [{"t":"The payment","kids":["Service","Goods","Reimbursement"]},{"t":"The decision","kids":["Classify","Withhold"]}],
 S,
 [{"q":"ثمن سلعة:","opts":["ليس مقابل خدمة","مقابل خدمة","خدمة معفاة","وعاء مستقل"],"a":0,"why":"تكييف مختلف."},
  {"q":"١٬٠٠٠٬٠٠٠ × ٥٪ يساوي:","opts":["٥٠٬٠٠٠","٢٥٬٠٠٠","٧٥٬٠٠٠","١٠٠٬٠٠٠"],"a":0,"why":"الاستقطاع الصحيح."},
  {"q":"١٬٥٠٠٬٠٠٠ × ٥٪ يساوي:","opts":["٧٥٬٠٠٠","٥٠٬٠٠٠","٢٥٬٠٠٠","١٠٠٬٠٠٠"],"a":0,"why":"حساب على الإجمالي."},
  {"q":"الفرق بينهما:","opts":["٢٥٬٠٠٠","٥٠٬٠٠٠","١٠٬٠٠٠","لا فرق"],"a":0,"why":"نتيجة الخطأ."},
  {"q":"الترتيب الصحيح:","opts":["تكييف ثم حساب","حساب ثم تكييف","حساب فقط","تكييف فقط"],"a":0,"why":"التكييف أولًا."},
  {"q":"عدد الحالات التي ليست مقابل خدمة:","opts":["محدد في القانون","غير محدد","متروك للعرف","لا يوجد"],"a":0,"why":"قائمة محددة."},
  {"q":"المصروف المُعاد سداده:","opts":["يُكيَّف بحسب ما يقابله","مقابل خدمة دائمًا","غير خاضع دائمًا","وعاء مستقل"],"a":0,"why":"ليس تلقائيًا."},
  {"q":"النص الخاص:","opts":["يُقدّم على العام","يُلغى","لا وجود له","يُطبّق لاحقًا"],"a":0,"why":"قاعدة التفسير."}],
 [{"q":"The price of goods:","opts":["Is not consideration for a service","Is consideration for a service","Is an exempt service","Is a separate base"],"a":0,"why":"A different classification."},
  {"q":"1,000,000 x 5% equals:","opts":["50,000","25,000","75,000","100,000"],"a":0,"why":"The correct withholding."},
  {"q":"1,500,000 x 5% equals:","opts":["75,000","50,000","25,000","100,000"],"a":0,"why":"Computed on the total."},
  {"q":"The difference is:","opts":["25,000","50,000","10,000","None"],"a":0,"why":"The result of the error."},
  {"q":"The correct order is:","opts":["Classify, then compute","Compute, then classify","Compute only","Classify only"],"a":0,"why":"Classification first."},
  {"q":"The cases that are not consideration for a service are:","opts":["Fixed in the law","Undefined","Left to custom","Nonexistent"],"a":0,"why":"A defined list."},
  {"q":"A reimbursed expense:","opts":["Is classified by what it corresponds to","Is always a service","Is always out of scope","Is a separate base"],"a":0,"why":"Not automatic."},
  {"q":"A special rule:","opts":["Prevails over the general one","Is void","Does not exist","Applies later"],"a":0,"why":"An interpretive rule."}],
 ("٢","ما هي المبالغ التي لا تُعد مقابل خدمات (١٠ أنواع)"),("2","the amounts that are not consideration for services"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الفرع الأجنبي أو التابع بيشتغل لصالح المقر الرئيسي، فمصروفاته مش كلها مقبولة: المقبول هو ما يخصه فعلًا، وله سند، ولا يُحمّل المقر الرئيسي نتيجة نشاطه هو. البند ده عن شروط اعتماد تلك المصروفات."},
 {"type":"table","title":"ثلاثة شروط عامة","head":["الشرط","المعنى"],"rows":[
  ["الارتباط","المصروف يخص نشاط الفرع"],
  ["الإثبات","مستند وتخصيص واضح"],
  ["الحدود","لا يُحمّل مصروف المقر وحده"]]},
 {"type":"note","t":"قاعدة: مبدأ الطول الكامل للذراع يطبق هنا أيضًا؛ فالمصروف بين أطراف مرتبطة يجب أن يكون بسعر يمكن الدفاع عنه، لا بأي رقم اتفق عليه."}],
 "en":[{"type":"p","t":"A foreign branch or subsidiary works for the head office, so not all of its costs are accepted: what is accepted relates to it, is evidenced, and does not load the head office's own result onto it. This item covers the conditions for accepting those costs."},
 {"type":"table","title":"Three general conditions","head":["Condition","Meaning"],"rows":[
  ["Connection","The cost relates to the branch's activity"],
  ["Evidence","Documentation and clear allocation"],
  ["Limits","The head office's own cost is not loaded on it"]]},
 {"type":"note","t":"The rule: the arm's length principle applies here too; a cost between related parties must be at a defensible price, not at whatever number was agreed."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"التطبيق يبدأ بتخصيص المصروف: ما يخص الفرع مباشرة يُحمّل عليه، وما يخص المقر لا يُحمّل، وما يخدم الاثنين يُخصّص بأساس معقول (إيراد، عدد عاملين، مساحة) ويُوثّق الأساس."},
 {"type":"table","title":"أنواع المصروفات","head":["النوع","المعالجة"],"rows":[
  ["مباشر للفرع","يُحمّل كاملًا"],
  ["خاص بالمقر","لا يُحمّل"],
  ["مشترك","تخصيص بأساس معلن"],
  ["مصروف بلا سند","لا يُعتمد"]]},
 {"type":"p","t":"والتوثيق هو ما يحمي المعالجة عند الفحص: عقد بين الطرفين، أساس التخصيص، مستندات المصروف، وسياسة مكتوبة تُطبق بثبات من سنة لأخرى. وتغيير الأساس بلا سبب يُضعف الموقف."},
 {"type":"note","t":"وسؤال متكرر: هل تُقبل مصروفات المقر الإدارية العامة كاملة؟ لا؛ تُقبل الحصة المخصصة للفرع بأساس معقول ومُوثّق، لا الكل."}],
 "en":[{"type":"p","t":"Application starts with allocating the cost: what relates directly to the branch is charged to it, what belongs to the head office is not, and what serves both is allocated on a reasonable basis (revenue, headcount, space) with the basis documented."},
 {"type":"table","title":"Types of cost","head":["Type","Treatment"],"rows":[
  ["Direct to the branch","Charged in full"],
  ["Belongs to the head office","Not charged"],
  ["Shared","Allocated on a stated basis"],
  ["Undocumented","Not accepted"]]},
 {"type":"p","t":"Documentation is what protects the treatment on examination: a contract between the parties, the allocation basis, the cost documents and a written policy applied consistently year to year. Changing the basis without cause weakens the position."},
 {"type":"note","t":"A recurring question: are the head office's general administrative costs accepted in full? No; the share allocated to the branch on a reasonable, documented basis is accepted, not the whole."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: مصروفات المقر الرئيسي ١٢٬٠٠٠٬٠٠٠، وإيراد الفرع ٤٠٬٠٠٠٬٠٠٠ وإيراد المجموعة ١٠٠٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"التخصيص بأساس الإيراد","lines":[
  ["مصروفات المقر","١٢٬٠٠٠٬٠٠٠"],
  ["نسبة الفرع = ٤٠ ÷ ١٠٠","٤٠٪"],
  ["الحصة المحمّلة","٤٬٨٠٠٬٠٠٠"],
  ["لو حُملت كاملة","١٢٬٠٠٠٬٠٠٠ — مرفوض"],
  ["الفرق","٧٬٢٠٠٬٠٠٠"]]},
 {"type":"p","t":"لو تغيّر الأساس إلى عدد العاملين وأعطى نسبة ٣٠٪، لصارت الحصة ٣٬٦٠٠٬٠٠٠. والأساس يجوز تغييره لو تغيّر النشاط، بشرط الإفصاح والثبات بعد ذلك."},
 {"type":"calc","title":"حساسية الأساس","lines":[
  ["أساس الإيراد ٤٠٪","٤٬٨٠٠٬٠٠٠"],
  ["أساس العاملين ٣٠٪","٣٬٦٠٠٬٠٠٠"],
  ["الفرق","١٬٢٠٠٬٠٠٠"],
  ["الأثر على الوعاء","١٬٢٠٠٬٠٠٠ مصروفًا"],
  ["الشرط","أساس معقول وموثق وثابت"]]},
 {"type":"note","t":"القراءة: ٤٬٨٠٠٬٠٠٠ هي الحصة المعقولة في المثال، والفرق بين الأساسين ١٬٢٠٠٬٠٠٠ يوضح لماذا يُوثّق الأساس: هو الذي يحدد الرقم."}],
 "en":[{"type":"p","t":"An illustrative example: head office costs of 12,000,000, branch revenue of 40,000,000 and group revenue of 100,000,000."},
 {"type":"calc","title":"Allocation on revenue","lines":[
  ["Head office costs","12,000,000"],
  ["The branch share = 40 / 100","40%"],
  ["The amount charged","4,800,000"],
  ["If charged in full","12,000,000 - rejected"],
  ["The difference","7,200,000"]]},
 {"type":"p","t":"Changing the basis to headcount, giving 30%, would charge 3,600,000. The basis may change where the activity changes, provided it is disclosed and then applied consistently."},
 {"type":"calc","title":"Sensitivity to the basis","lines":[
  ["Revenue basis, 40%","4,800,000"],
  ["Headcount basis, 30%","3,600,000"],
  ["The difference","1,200,000"],
  ["Effect on the base","1,200,000 of expense"],
  ["The condition","Reasonable, documented, consistent"]]},
 {"type":"note","t":"The reading: 4,800,000 is the reasonable share in the example, and the 1,200,000 gap between bases shows why the basis is documented: it sets the number."}]})

pg('es2-60',"مصروفات الفرع والمقر الرئيسي في الضريبة","شروط الاعتماد وأساس التخصيص",
 "Branch and head office costs for tax","The conditions for acceptance and the allocation basis",
 [{"t":"الارتباط","kids":["مباشر","مشترك","مقر"]},{"t":"الإثبات","kids":["عقد","أساس","سياسة"]}],
 [{"t":"Connection","kids":["Direct","Shared","Head office"]},{"t":"Evidence","kids":["Contract","Basis","Policy"]}],
 S,
 [{"q":"مصروف خاص بالمقر:","opts":["لا يُحمّل على الفرع","يُحمّل كاملًا","يُحمّل بالنصف","اختياري"],"a":0,"why":"لا ارتباط."},
  {"q":"١٢٬٠٠٠٬٠٠٠ × ٤٠٪ يساوي:","opts":["٤٬٨٠٠٬٠٠٠","٣٬٦٠٠٬٠٠٠","١٬٢٠٠٬٠٠٠","٧٬٢٠٠٬٠٠٠"],"a":0,"why":"الحصة."},
  {"q":"١٢٬٠٠٠٬٠٠٠ × ٣٠٪ يساوي:","opts":["٣٬٦٠٠٬٠٠٠","٤٬٨٠٠٬٠٠٠","١٬٢٠٠٬٠٠٠","٧٬٢٠٠٬٠٠٠"],"a":0,"why":"أساس آخر."},
  {"q":"الفرق بين الأساسين:","opts":["١٬٢٠٠٬٠٠٠","٤٬٨٠٠٬٠٠٠","٧٬٢٠٠٬٠٠٠","٦٠٠٬٠٠٠"],"a":0,"why":"٤٫٨ − ٣٫٦."},
  {"q":"تحميل الكل ١٢٬٠٠٠٬٠٠٠:","opts":["مرفوض","صحيح","مقبول بالنصف","إلزامي"],"a":0,"why":"لا سند له."},
  {"q":"الأساس يجب أن يكون:","opts":["معقولًا وموثقًا","أعلى نسبة","اتفاقًا شفهيًا","متغيرًا سنويًا"],"a":0,"why":"قابلية الدفاع."},
  {"q":"تغيير الأساس:","opts":["يجوز بسبب مع الإفصاح","ممنوع","مطلوب سنويًا","بلا شرط"],"a":0,"why":"الثبات بعد التغيير."},
  {"q":"مصروف بلا سند:","opts":["لا يُعتمد","يُعتمد","يُقدّر","يُرحّل"],"a":0,"why":"الإثبات شرط."}],
 [{"q":"A head office cost:","opts":["Is not charged to the branch","Is charged in full","Is charged at half","Is optional"],"a":0,"why":"No connection."},
  {"q":"12,000,000 x 40% equals:","opts":["4,800,000","3,600,000","1,200,000","7,200,000"],"a":0,"why":"The share."},
  {"q":"12,000,000 x 30% equals:","opts":["3,600,000","4,800,000","1,200,000","7,200,000"],"a":0,"why":"A different basis."},
  {"q":"The difference between the bases is:","opts":["1,200,000","4,800,000","7,200,000","600,000"],"a":0,"why":"4.8 minus 3.6."},
  {"q":"Charging all 12,000,000 is:","opts":["Rejected","Correct","Accepted at half","Mandatory"],"a":0,"why":"No support for it."},
  {"q":"The basis must be:","opts":["Reasonable and documented","The highest share","An oral agreement","Changed yearly"],"a":0,"why":"Defensibility."},
  {"q":"Changing the basis:","opts":["Is allowed for cause, with disclosure","Is prohibited","Is required yearly","Needs no condition"],"a":0,"why":"Consistency afterwards."},
  {"q":"An undocumented cost:","opts":["Is not accepted","Is accepted","Is estimated","Is carried forward"],"a":0,"why":"Evidence is a condition."}],
 ("٣","شروط اعتماد مصروفات فرع الشركة التابعة في مصروفات المقر الرئيسي"),("3","the conditions for accepting a branch's costs within head office costs"))
