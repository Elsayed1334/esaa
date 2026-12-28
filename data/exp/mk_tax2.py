# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CR_AR="المستوى النهائي · الضرائب"; CR_EN="Final level · Taxation"
CH=[["الفكرة ببساطة","The idea"],["التفصيل","The detail"],["مثال رقمي","Worked example"]]
SRC_AR="منهج ESAA الرسمي — المستوى النهائي، مادة الضرائب، الجزء الأول، البند %s: «%s». الشرح والأمثلة والأسئلة من تأليفنا. النصوص القانونية والسعر المقرر يُقرآن من مصدرهما الرسمي: https://eta.gov.eg/ar/home — ولا ننقل نصوص القانون هنا."
SRC_EN="Official ESAA syllabus, final level, taxation, part one, item %s: %s. Explanations, examples and questions are ours. The legal text and the applicable rate are read from the official source: https://eta.gov.eg/ar/home - we do not reproduce the law's text here."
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
 {"type":"p","t":"الخسارة الضريبية تُرحّل لتخصم من أرباح لاحقة، لكن هذا الحق مش مطلق: لما ملكية رأس المال تتغير تغيرًا جوهريًا، القانون يقيّد الترحيل حتى لا تُشترى شركة خاسرة من أجل خسائرها فقط. البند ده عن حدوده."},
 {"type":"table","title":"ما يقرره القانون","head":["السؤال","المصدر"],"rows":[
  ["هل يُسمح بالترحيل بعد التغيير؟","نص القانون"],
  ["نسبة التغيير التي تُفعّل القيد؟","نص القانون"],
  ["هل تُلغى الخسائر أم تُقيّد؟","نص القانون"],
  ["الإفصاح في الإقرار؟","نعم"]]},
 {"type":"note","t":"قاعدة: الخسارة حق مرتبط بالشخص الاعتباري ونشاطه، لا سلعة تُنقل مع الأسهم. وأي إجابة تفترض أن الخسائر تنتقل بحرية تُعد خطأً."}],
 "en":[{"type":"p","t":"A tax loss is carried forward against later profits, but that right is not absolute: where the ownership of the capital changes materially, the law restricts the carry-forward so that a loss-making company is not bought for its losses alone. This item is about those limits."},
 {"type":"table","title":"What the law decides","head":["Question","Source"],"rows":[
  ["Is carry-forward allowed after the change?","The legal text"],
  ["What change triggers the restriction?","The legal text"],
  ["Are the losses cancelled or restricted?","The legal text"],
  ["Disclosure in the return?","Yes"]]},
 {"type":"note","t":"The rule: a loss is a right tied to the entity and its activity, not a commodity that travels with the shares. Any answer that assumes losses move freely is wrong."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الترحيل العادي يعمل بترتيب: تُخصم الخسارة من أرباح السنة التالية، وما تبقى يُرحّل، مع حدود زمنية يحددها القانون. وعند تغيير الملكية يُسأل أولًا: هل التغيير جوهري بالمعنى الذي يعنيه النص؟ ثم: ما أثر ذلك على الرصيد المرحّل؟"},
 {"type":"table","title":"ترتيب الحساب","head":["الخطوة","ما يُفعل"],"rows":[
  ["١","تحديد الخسارة المرحلة الافتتاحية"],
  ["٢","فحص تغيير الملكية"],
  ["٣","تطبيق قيد القانون إن انطبق"],
  ["٤","خصم المسموح من ربح السنة"],
  ["٥","ترحيل الباقي والإفصاح"]]},
 {"type":"p","t":"ولاحظ الفرق بين خسارة محاسبية وخسارة ضريبية: الأولى نتيجة القوائم، والثانية تُحسب بعد التعديلات. الترحيل يتعلق بالضريبية، والخلط بينهما ينتج رقمًا خاطئًا من أول خطوة."},
 {"type":"note","t":"وسؤال متكرر: هل تغيير الملكية يلغي الخسائر تلقائيًا؟ ليس تلقائيًا — الأثر بحسب النص وبحسب نسبة التغيير وطبيعته، ولهذا يُقرأ النص قبل الحساب."}],
 "en":[{"type":"p","t":"Ordinary carry-forward works in order: the loss is set against the next year's profit, the remainder is carried forward, within the time limits the law sets. On a change of ownership the first question is whether the change is material in the sense the text means, and the second is what that does to the carried balance."},
 {"type":"table","title":"The order of the calculation","head":["Step","What is done"],"rows":[
  ["1","Establish the opening carried loss"],
  ["2","Test the change of ownership"],
  ["3","Apply the legal restriction where it bites"],
  ["4","Deduct what is allowed from the year's profit"],
  ["5","Carry the rest forward and disclose"]]},
 {"type":"p","t":"Note the difference between an accounting loss and a tax loss: the first comes from the statements, the second is computed after adjustments. Carry-forward concerns the tax loss, and mixing them produces a wrong number at the first step."},
 {"type":"note","t":"A recurring question: does a change of ownership cancel the losses automatically? Not automatically - the effect depends on the text, the size of the change and its nature, which is why the text is read before the arithmetic."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: خسارة ضريبية مرحلة ٢٬٠٠٠٬٠٠٠، وربح السنة ٥٠٠٬٠٠٠، وتغيّرت الملكية تغيرًا يفرض قيدًا على الترحيل."},
 {"type":"calc","title":"قبل التغيير (ترحيل عادي)","lines":[
  ["خسارة مرحلة","٢٬٠٠٠٬٠٠٠"],
  ["ربح السنة","٥٠٠٬٠٠٠"],
  ["الوعاء","صفر"],
  ["الخسارة المرحلة بعد السنة","١٬٥٠٠٬٠٠٠"],
  ["الضريبة","صفر"]]},
 {"type":"calc","title":"بعد التغيير (مع قيد القانون)","lines":[
  ["ربح السنة","٥٠٠٬٠٠٠"],
  ["الخسارة المتاحة بعد القيد","تُحدد بنص القانون"],
  ["الوعاء الخاضع","بحسب ما يسمح به النص"],
  ["الضريبة","الوعاء × السعر المقرر (يُقرأ)"],
  ["الإفصاح","بيان التغيير وأثره"]]},
 {"type":"note","t":"القراءة: نفس الخسارة ونفس الربح، لكن النتيجة الضريبية اختلفت لأن حق الترحيل تغيّر. المثال يوضح الميكانيكا، والمبلغ المسموح يبقى رهن نص القانون."}],
 "en":[{"type":"p","t":"An illustrative example: a carried tax loss of 2,000,000, profit for the year of 500,000, and a change of ownership that restricts carry-forward."},
 {"type":"calc","title":"Before the change (ordinary carry-forward)","lines":[
  ["Carried loss","2,000,000"],
  ["Profit for the year","500,000"],
  ["The tax base","Nil"],
  ["Loss carried after the year","1,500,000"],
  ["Tax","Nil"]]},
 {"type":"calc","title":"After the change (with the legal restriction)","lines":[
  ["Profit for the year","500,000"],
  ["Loss available after the restriction","Set by the legal text"],
  ["The taxable base","Per what the text allows"],
  ["Tax","Base x the applicable rate (read)"],
  ["Disclosure","State the change and its effect"]]},
 {"type":"note","t":"The reading: same loss, same profit, a different tax result because the right to carry forward changed. The example shows the mechanics; the amount allowed stays a matter of the legal text."}]})

pg('es2-54',"ترحيل الخسائر عند التغيير في ملكية رأس المال","حق الترحيل وحدوده، وترتيب الحساب",
 "Carrying losses forward when the ownership of capital changes","The right to carry forward, its limits, and the order of the calculation",
 [{"t":"الخسارة","kids":["محاسبية","ضريبية"]},{"t":"التغيير","kids":["نسبة","طبيعة"]},{"t":"الأثر","kids":["قيد","ترحيل"]}],
 [{"t":"The loss","kids":["Accounting","Tax"]},{"t":"The change","kids":["Size","Nature"]},{"t":"Effect","kids":["Restriction","Carry-forward"]}],
 S,
 [{"q":"الخسارة المرحلة تُخصم من:","opts":["أرباح لاحقة","الإيراد فقط","رأس المال","الاحتياطي"],"a":0,"why":"ترحيل للأمام."},
  {"q":"٢٬٠٠٠٬٠٠٠ خسارة و٥٠٠٬٠٠٠ ربح تعني وعاءً:","opts":["صفرًا","٥٠٠٬٠٠٠","١٬٥٠٠٬٠٠٠","٢٬٠٠٠٬٠٠٠"],"a":0,"why":"تخصم كاملة."},
  {"q":"الخسارة المتبقية بعد السنة:","opts":["١٬٥٠٠٬٠٠٠","٢٬٠٠٠٬٠٠٠","٥٠٠٬٠٠٠","٢٬٥٠٠٬٠٠٠"],"a":0,"why":"٢ − ٠٫٥."},
  {"q":"تغيير الملكية أثره:","opts":["بحسب نص القانون","إلغاء تلقائي","لا أثر","زيادة الخسارة"],"a":0,"why":"النص هو الحاكم."},
  {"q":"الترحيل يتعلق بالخسارة:","opts":["الضريبية","المحاسبية فقط","الاثنتين معًا","لا شيء"],"a":0,"why":"الضريبية بعد التعديلات."},
  {"q":"الخسارة سلعة تُنقل مع الأسهم:","opts":["لا","نعم","أحيانًا","دائمًا"],"a":0,"why":"مرتبطة بالنشاط."},
  {"q":"قبل الحساب يجب:","opts":["قراءة النص","تطبيق السعر","إعداد القوائم","لا شيء"],"a":0,"why":"النص يحدد القيد."},
  {"q":"الإفصاح عن التغيير:","opts":["مطلوب","اختياري","ممنوع","لا معنى له"],"a":0,"why":"قابلية التحقق."}],
 [{"q":"A carried loss is set against:","opts":["Later profits","Revenue only","Capital","Reserves"],"a":0,"why":"Carried forward."},
  {"q":"A loss of 2,000,000 against profit of 500,000 gives a base of:","opts":["Nil","500,000","1,500,000","2,000,000"],"a":0,"why":"Fully absorbed."},
  {"q":"The loss remaining after the year is:","opts":["1,500,000","2,000,000","500,000","2,500,000"],"a":0,"why":"2 minus 0.5."},
  {"q":"The effect of a change of ownership is:","opts":["Per the legal text","An automatic cancellation","No effect","An increase in the loss"],"a":0,"why":"The text governs."},
  {"q":"Carry-forward concerns the loss that is:","opts":["Tax","Accounting only","Both together","Neither"],"a":0,"why":"The tax loss after adjustments."},
  {"q":"A loss is a commodity that travels with the shares:","opts":["No","Yes","Sometimes","Always"],"a":0,"why":"It is tied to the activity."},
  {"q":"Before the arithmetic you must:","opts":["Read the legal text","Apply the rate","Prepare the statements","Nothing"],"a":0,"why":"The text sets the restriction."},
  {"q":"Disclosing the change is:","opts":["Required","Optional","Prohibited","Pointless"],"a":0,"why":"Verifiability."}],
 ("٦","أحكام ترحيل الخسائر في حالة التغيير في ملكية رأس المال"),("6","carrying losses forward where the ownership of capital changes"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الوعاء المستقل نشاط يُحاسب ضريبيًا على حدة، بسعر مقرر له، ولا يُجمع مع الوعاء العام للشركة ولا يُخصم منه. والفكرة إن بعض الأنشطة تُفرض عليها ضريبة بنسبتها بغض النظر عن نتيجة الشركة ككل."},
 {"type":"table","title":"الفرق عن الوعاء العام","head":["الوجه","الوعاء العام","الوعاء المستقل"],"rows":[
  ["الأساس","ربح النشاط كله","إيراد النشاط المحدد"],
  ["السعر","السعر العام","سعر مقرر خاص"],
  ["الخسائر","تُخصم وتُرحّل","لا تُخلط بالعام"],
  ["الإقرار","وعاء واحد","وعاء منفصل"]]},
 {"type":"note","t":"قاعدة: الوعاء المستقل لا يتأثر بخسارة الوعاء العام، ولا تُستخدم خسارته لتخفيض الوعاء العام. الخلط بينهما يخفض الضريبة خطأً."}],
 "en":[{"type":"p","t":"A separate tax base is an activity taxed on its own, at a rate set for it, neither combined with the company's general base nor deducted from it. The idea is that certain activities bear a tax at their own rate regardless of the company's overall result."},
 {"type":"table","title":"How it differs from the general base","head":["Aspect","General base","Separate base"],"rows":[
  ["The basis","Profit of the whole activity","Revenue of the defined activity"],
  ["The rate","The general rate","A specific set rate"],
  ["Losses","Deducted and carried","Not mixed with the general"],
  ["The return","One base","A separate base"]]},
 {"type":"note","t":"The rule: a separate base is unaffected by a loss in the general base, and its own loss is not used to reduce the general base. Mixing them understates the tax."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"التطبيق العملي يحتاج ثلاثة قرارات: هل النشاط من الأنشطة التي لها وعاء مستقل؟ ما إيراده الخاضع تحديدًا؟ وما السعر المقرر له؟ والثلاثة تُقرأ من القانون، لا تُستنتج من القوائم."},
 {"type":"table","title":"ما يُحسب وما يُستبعد","head":["البند","المعالجة"],"rows":[
  ["إيراد النشاط المستقل","يُحسب في وعائه"],
  ["مصروفاته المرتبطة","تُخصم منه إن سمح النص"],
  ["خسائر الوعاء العام","لا تُخصم منه"],
  ["خسارته","لا تُخصم من العام"],
  ["الإفصاح","وعاء منفصل في الإقرار"]]},
 {"type":"p","t":"والخطأ الشائع في الامتحان: حساب الوعاء المستقل على «صافي ربح الشركة» بدلًا من إيراد النشاط المحدد. والصواب أن الوعاء المستقل يُبنى من نشاطه هو، ثم يُضاف ناتجه إلى الالتزام الكلي بلا خلط."},
 {"type":"note","t":"وسؤال متكرر: هل يُسمح بترحيل خسارة الوعاء المستقل؟ الأثر بحسب النص الخاص به، ولا يُفترض أنه يتبع قواعد الوعاء العام."}],
 "en":[{"type":"p","t":"In practice three decisions are needed: is the activity one with a separate base? What is its taxable revenue exactly? And what is the rate set for it? All three are read from the law; none is inferred from the statements."},
 {"type":"table","title":"What is counted and what is excluded","head":["Item","Treatment"],"rows":[
  ["Revenue of the separate activity","Counted in its own base"],
  ["Its related expenses","Deducted where the text allows"],
  ["Losses of the general base","Not deducted from it"],
  ["Its own loss","Not deducted from the general"],
  ["Disclosure","A separate base in the return"]]},
 {"type":"p","t":"The common exam error is computing the separate base on the company's net profit rather than on the defined activity's revenue. The correct approach builds the base from its own activity, then adds the result to the total liability without mixing."},
 {"type":"note","t":"A recurring question: may a separate base's loss be carried forward? The effect follows its own text; it is not assumed to follow the general base's rules."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: نشاط له وعاء مستقل بإيراد ٥٬٠٠٠٬٠٠٠ ومصروفات مرتبطة ٣٬٠٠٠٬٠٠٠، والشركة كلها ربحها العام ٢٠٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"بناء الوعاء المستقل","lines":[
  ["إيراد النشاط المستقل","٥٬٠٠٠٬٠٠٠"],
  ["المصروفات المرتبطة","(٣٬٠٠٠٬٠٠٠)"],
  ["وعاء النشاط","٢٬٠٠٠٬٠٠٠"],
  ["الضريبة = الوعاء × السعر المقرر","يُقرأ من القانون"],
  ["الوعاء العام","٢٠٬٠٠٠٬٠٠٠ × السعر العام"]]},
 {"type":"p","t":"ولو خُصم وعاء النشاط من الوعاء العام خطأً، لانخفض الوعاء العام ٢٬٠٠٠٬٠٠٠ بلا سند. والصحيح أن الاثنين يُحسبان كل على حدة ثم يُجمع الالتزام."},
 {"type":"calc","title":"أثر الخلط (خطأ)","lines":[
  ["الوعاء العام الصحيح","٢٠٬٠٠٠٬٠٠٠"],
  ["الوعاء المستقل","٢٬٠٠٠٬٠٠٠"],
  ["لو خُصم من العام","١٨٬٠٠٠٬٠٠٠ — خطأ"],
  ["الفرق في الوعاء العام","٢٬٠٠٠٬٠٠٠"],
  ["الصواب","حساب كل وعاء على حدة"]]},
 {"type":"note","t":"القراءة: الوعاء المستقل لا يُخصم من العام ولا يُضاف إليه في الوعاء نفسه؛ يُحسب منفصلًا ويُجمع الالتزام النهائي فقط. والسعران يُقرآن من القانون."}],
 "en":[{"type":"p","t":"An illustrative example: an activity with a separate base, revenue of 5,000,000 and related expenses of 3,000,000, while the company's general profit is 20,000,000."},
 {"type":"calc","title":"Building the separate base","lines":[
  ["Revenue of the separate activity","5,000,000"],
  ["Related expenses","(3,000,000)"],
  ["The activity's base","2,000,000"],
  ["Tax = base x the set rate","Read from the law"],
  ["The general base","20,000,000 x the general rate"]]},
 {"type":"p","t":"Deducting the activity's base from the general base would cut the general base by 2,000,000 with no basis. The right approach computes each separately and then adds the liabilities."},
 {"type":"calc","title":"The effect of mixing (an error)","lines":[
  ["The correct general base","20,000,000"],
  ["The separate base","2,000,000"],
  ["Deducted from the general","18,000,000 - wrong"],
  ["The error in the general base","2,000,000"],
  ["The correct approach","Compute each base separately"]]},
 {"type":"note","t":"The reading: a separate base is neither deducted from nor merged into the general base; it is computed on its own and only the final liabilities are added. Both rates are read from the law."}]})

pg('es2-55',"التحاسب الضريبي للأوعية المستقلة","وعاء منفصل بسعر مقرر، بلا خلط مع الوعاء العام",
 "The tax treatment of separate tax bases","A separate base at its own rate, never mixed with the general base",
 [{"t":"الوعاء","kids":["نشاط محدد","إيراد","مصروف"]},{"t":"السعر","kids":["مقرر","يُقرأ"]},{"t":"الفصل","kids":["لا خصم","لا خلط"]}],
 [{"t":"The base","kids":["Defined activity","Revenue","Expense"]},{"t":"The rate","kids":["Set","Read"]},{"t":"Separation","kids":["No deduction","No mixing"]}],
 S,
 [{"q":"الوعاء المستقل يُحسب على:","opts":["نشاطه المحدد","ربح الشركة","رأس المال","الإيراد الكلي"],"a":0,"why":"نشاط محدد."},
  {"q":"٥٬٠٠٠٬٠٠٠ إيراد و٣٬٠٠٠٬٠٠٠ مصروف تعني وعاءً:","opts":["٢٬٠٠٠٬٠٠٠","٨٬٠٠٠٬٠٠٠","٣٬٠٠٠٬٠٠٠","٥٬٠٠٠٬٠٠٠"],"a":0,"why":"٥ − ٣."},
  {"q":"خسارة الوعاء العام تُخصم من المستقل:","opts":["لا","نعم","أحيانًا","دائمًا"],"a":0,"why":"فصل تام."},
  {"q":"سعر الوعاء المستقل:","opts":["مقرر له ويُقرأ","السعر العام","صفر","سعر السوق"],"a":0,"why":"سعر خاص."},
  {"q":"الوعاء المستقل يُخصم من العام:","opts":["لا","نعم","بنصفه","بحسب الربح"],"a":0,"why":"لا خلط."},
  {"q":"الالتزام النهائي:","opts":["يجمع الوعاءين بعد حسابهما","يخصم أحدهما","يختار الأكبر","لا يُحسب"],"a":0,"why":"الجمع بعد الفصل."},
  {"q":"الإقرار يعرض:","opts":["وعاء منفصل","وعاءً واحدًا","لا وعاء","الإيراد فقط"],"a":0,"why":"عرض منفصل."},
  {"q":"٢٠٬٠٠٠٬٠٠٠ عام و٢٬٠٠٠٬٠٠٠ مستقل لو خُلطا خطأً يصبح العام:","opts":["١٨٬٠٠٠٬٠٠٠","٢٢٬٠٠٠٬٠٠٠","٢٠٬٠٠٠٬٠٠٠","٢٬٠٠٠٬٠٠٠"],"a":0,"why":"خصم بلا سند."}],
 [{"q":"A separate base is computed on:","opts":["Its defined activity","The company's profit","Capital","Total revenue"],"a":0,"why":"A defined activity."},
  {"q":"Revenue of 5,000,000 with expenses of 3,000,000 gives a base of:","opts":["2,000,000","8,000,000","3,000,000","5,000,000"],"a":0,"why":"5 minus 3."},
  {"q":"A loss in the general base is deducted from the separate base:","opts":["No","Yes","Sometimes","Always"],"a":0,"why":"Fully separate."},
  {"q":"The separate base's rate is:","opts":["Set for it and read","The general rate","Zero","The market rate"],"a":0,"why":"Its own rate."},
  {"q":"The separate base is deducted from the general base:","opts":["No","Yes","Half of it","Depending on profit"],"a":0,"why":"No mixing."},
  {"q":"The final liability:","opts":["Adds the two bases after computing each","Deducts one","Takes the larger","Is not computed"],"a":0,"why":"Add after separating."},
  {"q":"The return shows:","opts":["A separate base","One base","No base","Revenue only"],"a":0,"why":"Separate presentation."},
  {"q":"20,000,000 general and 2,000,000 separate, wrongly mixed, gives a general base of:","opts":["18,000,000","22,000,000","20,000,000","2,000,000"],"a":0,"why":"A deduction with no basis."}],
 ("١١","التحاسب الضريبي للأوعية المستقلة"),("11","the tax treatment of separate tax bases"))
