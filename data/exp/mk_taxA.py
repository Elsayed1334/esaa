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
 {"type":"p","t":"إيراد الاستثمار في الأدوات المالية (أرباح أسهم، عوائد، فروق بيع) ليس كربح النشاط: القانون يعطيه معالجة خاصة، وقد يكون له سعر أو إعفاء. البند ده عن الفصل بين إيراد النشاط وإيراد الاستثمار."},
 {"type":"table","title":"ثلاث صور للإيراد","head":["الصورة","السؤال"],"rows":[
  ["توزيعات أرباح","معالجتها بحسب النص"],
  ["عائد أدوات دين","وعاء أو إعفاء"],
  ["فرق بيع استثمار","رأسمالي أم عادي"]]},
 {"type":"note","t":"قاعدة: التصنيف يسبق الحساب. سهم مُتداول للاستثمار يختلف عن سهم في شركة تابعة، والمعالجة تتبع التصنيف لا الشكل."}],
 "en":[{"type":"p","t":"Income from investing in financial instruments (dividends, returns, gains on sale) is not business profit: the law gives it a special treatment, sometimes a separate rate or an exemption. This item is about separating activity income from investment income."},
 {"type":"table","title":"Three forms of income","head":["Form","The question"],"rows":[
  ["Dividends","Their treatment per the text"],
  ["A return on debt instruments","A separate base or exempt"],
  ["A gain on sale","Capital or ordinary"]]},
 {"type":"note","t":"The rule: classification precedes arithmetic. A share held as an investment differs from a share in a subsidiary, and treatment follows the classification, not the form."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"قانون ٩٥ لسنة ١٩٩٢ نظّم معالجة إيرادات الأوراق المالية، وعُدّل بقانون ٣٠ لسنة ٢٠٢٣. والتفاصيل (السعر، الإعفاء، الوعاء) تُقرأ من النصين وتعديلاتهما، لا تُستنتج من المعيار المحاسبي."},
 {"type":"table","title":"ما يُحدد قبل الحساب","head":["العنصر","المصدر"],"rows":[
  ["نوع الورقة","قانون ٩٥ وتعديلاته"],
  ["طبيعة الإيراد","توزيع أو عائد أو بيع"],
  ["السعر أو الإعفاء","النص الحاكم"],
  ["الإفصاح","الإقرار والقوائم"]]},
 {"type":"p","t":"وفي العمل تُفصل الإيرادات الاستثمارية في الإقرار عن ربح النشاط، ويُحتفظ بكشوف العمليات. والخلط بينهما ينتج ضريبة على النشاط بمبلغ ليس منه أو إغفالًا كاملًا."},
 {"type":"note","t":"وسؤال متكرر: هل فرق البيع إيراد عادي؟ التصنيف يحدده النص وطبيعة الورقة ومدة الاحتفاظ، ولا يُفترض أنه عادي لمجرد ظهوره في قائمة الدخل."}],
 "en":[{"type":"p","t":"Law 95 of 1992 set the treatment of income from securities and was amended by Law 30 of 2023. The detail (rate, exemption, base) is read from those texts and their amendments; it is not inferred from the accounting standard."},
 {"type":"table","title":"What is settled before computing","head":["Element","Source"],"rows":[
  ["The type of instrument","Law 95 and its amendments"],
  ["The nature of the income","Dividend, return or sale"],
  ["The rate or exemption","The governing text"],
  ["Disclosure","The return and the statements"]]},
 {"type":"p","t":"In practice investment income is shown separately in the return from activity profit, with transaction statements retained. Mixing them produces tax on the activity for an amount that is not its own, or omits it entirely."},
 {"type":"note","t":"A recurring question: is a gain on sale ordinary income? The classification is set by the text and by the instrument and holding period; it is not assumed ordinary merely because it appears in the income statement."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: منشأة عندها توزيعات ٤٠٠٬٠٠٠، وفرق بيع استثمار ٦٠٠٬٠٠٠، وربح نشاط ١٠٬٠٠٠٬٠٠٠. النسب ١٠٪ للتوزيعات و٢٢٫٥٪ للنشاط للتوضيح فقط."},
 {"type":"calc","title":"الفصل بين الوعاءين","lines":[
  ["ربح النشاط","١٠٬٠٠٠٬٠٠٠ × ٢٢٫٥٪ = ٢٬٢٥٠٬٠٠٠"],
  ["التوزيعات","٤٠٠٬٠٠٠ × ١٠٪ = ٤٠٬٠٠٠"],
  ["فرق البيع","يُكيَّف بحسب النص"],
  ["إجمالي الضريبة في المثال","٢٬٢٩٠٬٠٠٠ + ضريبة فرق البيع"],
  ["الخطأ الشائع","جمع كل شيء في وعاء النشاط"]]},
 {"type":"p","t":"لو جُمعت التوزيعات مع ربح النشاط، لخضعت ٤٠٠٬٠٠٠ لسعر ٢٢٫٥٪ = ٩٠٬٠٠٠ بدلًا من ٤٠٬٠٠٠ — فرق ٥٠٬٠٠٠ بلا سند."},
 {"type":"calc","title":"أثر الخلط","lines":[
  ["الصحيح للتوزيعات","٤٠٬٠٠٠"],
  ["لو خُلطت بالنشاط","٩٠٬٠٠٠"],
  ["الفرق","٥٠٬٠٠٠"],
  ["الوعاء","يجب فصله"],
  ["السبب","سعر مختلف"]]},
 {"type":"note","t":"القراءة: ٢٬٢٩٠٬٠٠٠ هي الضريبة على النشاط والتوزيعات في المثال، وفرق البيع له تكييفه. والسعران الحقيقيان يُقرآن من قانون ٩٥ وتعديلاته."}],
 "en":[{"type":"p","t":"An illustrative example: an entity has dividends of 400,000, a gain on sale of an investment of 600,000 and activity profit of 10,000,000. The 10% on dividends and 22.5% on activity are illustrative only."},
 {"type":"calc","title":"Separating the two bases","lines":[
  ["Activity profit","10,000,000 x 22.5% = 2,250,000"],
  ["Dividends","400,000 x 10% = 40,000"],
  ["The gain on sale","Classified per the text"],
  ["Total tax in the example","2,290,000 plus tax on the gain"],
  ["The common error","Putting everything in the activity base"]]},
 {"type":"p","t":"Had the dividends been combined with activity profit, the 400,000 would bear 22.5% = 90,000 instead of 40,000 - a 50,000 difference with no basis."},
 {"type":"calc","title":"The effect of mixing","lines":[
  ["Correct on the dividends","40,000"],
  ["If mixed with the activity","90,000"],
  ["The difference","50,000"],
  ["The base","Must be separated"],
  ["The cause","A different rate"]]},
 {"type":"note","t":"The reading: 2,290,000 is the tax on activity and dividends in the example, and the gain has its own classification. The real rates are read from Law 95 and its amendments."}]})

pg('es2-68',"إيرادات الاستثمارات والأدوات المالية","الفصل عن ربح النشاط، وقانون ٩٥ وتعديلاته",
 "Income from investments and financial instruments","Separating it from activity profit, and Law 95 and its amendments",
 [{"t":"الإيراد","kids":["توزيع","عائد","بيع"]},{"t":"الوعاء","kids":["نشاط","استثمار"]},{"t":"المصدر","kids":["قانون ٩٥","قانون ٣٠"]}],
 [{"t":"The income","kids":["Dividend","Return","Sale"]},{"t":"The base","kids":["Activity","Investment"]},{"t":"The source","kids":["Law 95","Law 30"]}],
 S,
 [{"q":"إيراد الاستثمار يُعامل:","opts":["بمعالجة خاصة","كربح نشاط","بلا ضريبة دائمًا","كخسارة"],"a":0,"why":"نص خاص."},
  {"q":"١٠٬٠٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["٢٬٢٥٠٬٠٠٠","٢٬٠٠٠٬٠٠٠","٢٬٥٠٠٬٠٠٠","١٬٠٠٠٬٠٠٠"],"a":0,"why":"ضريبة النشاط."},
  {"q":"٤٠٠٬٠٠٠ × ١٠٪ يساوي:","opts":["٤٠٬٠٠٠","٩٠٬٠٠٠","٤٬٠٠٠","٤٤٠٬٠٠٠"],"a":0,"why":"ضريبة التوزيعات."},
  {"q":"٤٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["٩٠٬٠٠٠","٤٠٬٠٠٠","٥٠٬٠٠٠","٢٢٥٬٠٠٠"],"a":0,"why":"لو خُلطت."},
  {"q":"الفرق بين المعالجتين:","opts":["٥٠٬٠٠٠","٤٠٬٠٠٠","٩٠٬٠٠٠","صفر"],"a":0,"why":"٩٠ − ٤٠."},
  {"q":"التصنيف يسبق:","opts":["الحساب","الإفصاح","التسجيل","الدفع"],"a":0,"why":"تصنيف أولًا."},
  {"q":"المصدر الحاكم:","opts":["قانون ٩٥ وتعديلاته","المعيار المحاسبي","العرف","القوائم"],"a":0,"why":"النص القانوني."},
  {"q":"فرق بيع الاستثمار:","opts":["يُكيَّف بحسب النص","إيراد نشاط دائمًا","معفى دائمًا","غير خاضع"],"a":0,"why":"تكييف خاص."}],
 [{"q":"Investment income is treated:","opts":["Under a special treatment","As activity profit","Always tax free","As a loss"],"a":0,"why":"A specific text."},
  {"q":"10,000,000 x 22.5% equals:","opts":["2,250,000","2,000,000","2,500,000","1,000,000"],"a":0,"why":"Tax on the activity."},
  {"q":"400,000 x 10% equals:","opts":["40,000","90,000","4,000","440,000"],"a":0,"why":"Tax on the dividends."},
  {"q":"400,000 x 22.5% equals:","opts":["90,000","40,000","50,000","225,000"],"a":0,"why":"If mixed."},
  {"q":"The difference between the treatments is:","opts":["50,000","40,000","90,000","Nil"],"a":0,"why":"90 minus 40."},
  {"q":"Classification precedes:","opts":["Arithmetic","Disclosure","Registration","Payment"],"a":0,"why":"Classify first."},
  {"q":"The governing source is:","opts":["Law 95 and its amendments","The accounting standard","Custom","The statements"],"a":0,"why":"The legal text."},
  {"q":"A gain on sale of an investment:","opts":["Is classified per the text","Is always activity income","Is always exempt","Is not taxable"],"a":0,"why":"A specific classification."}],
 BASE_AR%("الجزء الأول","٨","المعالجة الضريبية لإيرادات الاستثمارات والأدوات المالية وفق قانون ٩٥ لسنة ١٩٩٢ وقانون ٣٠ لسنة ٢٠٢٣"),
 BASE_EN%("part one","8","the tax treatment of income from investments and financial instruments under Law 95 of 1992 and Law 30 of 2023"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"بيع ورقة مالية أو حصة في شركة ينتج ربحًا رأسماليًا، لا ربحًا تشغيليًا. والسؤال: هل يُخضع هذا الربح، وبأي سعر، وهل يقع عليه ازدواج لأن الشركة نفسها خضعت على أرباحها؟ البند ده عن الربح الرأسمالي وتفادي الازدواج."},
 {"type":"table","title":"ثلاثة أسئلة","head":["السؤال","الأثر"],"rows":[
  ["هل البيع خاضع؟","بحسب النص"],
  ["ما السعر؟","يُقرأ من القانون"],
  ["هل يوجد ازدواج؟","معالجة خاصة"]]},
 {"type":"note","t":"قاعدة: الازدواج ليس خصمًا تلقائيًا. القانون يحدد متى يُعالج، ومن يتحمله، وبأي آلية — والاستنتاج بلا نص ينتج خصمًا بلا سند."}],
 "en":[{"type":"p","t":"Selling a security or a shareholding produces a capital gain, not an operating one. The questions are whether that gain is taxed, at what rate, and whether double taxation arises because the company itself was taxed on its profits. This item covers the capital gain and avoiding double taxation."},
 {"type":"table","title":"Three questions","head":["Question","Effect"],"rows":[
  ["Is the sale taxable?","Per the text"],
  ["What is the rate?","Read from the law"],
  ["Is there double taxation?","A specific treatment"]]},
 {"type":"note","t":"The rule: double taxation relief is not automatic. The law decides when it applies, who bears it and by what mechanism - and inferring it without a text produces a deduction with no basis."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"قانون ٣٠ لسنة ٢٠٢٣ عدّل معالجة الأرباح الرأسمالية وتداول الأوراق المالية وأرباح بيع الحصص. والتطبيق يبدأ من تصنيف العملية (تداول في سوق منظم أم بيع حصة)، ثم تحديد الوعاء (فرق البيع عن التكلفة)، ثم السعر أو الإعفاء."},
 {"type":"table","title":"ما يُحدد قبل الحساب","head":["العنصر","المصدر"],"rows":[
  ["نوع العملية","النص الحاكم"],
  ["الوعاء","فرق البيع عن التكلفة"],
  ["السعر أو الإعفاء","النص الحاكم"],
  ["الازدواج","نص خاص"]]},
 {"type":"p","t":"والتوثيق مهم: كشوف التداول، وتاريخ ومبلغ الشراء، وتكلفة البيع. وبلا تكلفة موثقة، يُقدَّر الفرق تقديرًا غير مواتٍ في العادة."},
 {"type":"note","t":"وسؤال متكرر: هل تُخصم خسارة البيع من ربح النشاط؟ الأثر بحسب النص، ولا يُفترض الخصم المطلق."}],
 "en":[{"type":"p","t":"Law 30 of 2023 amended the treatment of capital gains, securities trading and gains on the sale of shareholdings. Application starts with classifying the transaction (regulated market trading or a shareholding sale), then the base (proceeds less cost), then the rate or exemption."},
 {"type":"table","title":"What is settled before computing","head":["Element","Source"],"rows":[
  ["The type of transaction","The governing text"],
  ["The base","Proceeds less cost"],
  ["The rate or exemption","The governing text"],
  ["Double taxation","A specific text"]]},
 {"type":"p","t":"Documentation matters: trading statements, the purchase date and amount, and the cost of sale. Without a documented cost, the difference is usually estimated unfavourably."},
 {"type":"note","t":"A recurring question: is a loss on sale deducted from activity profit? The effect follows the text; an absolute deduction is not assumed."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: حصة اشتُريت بـ ٣٬٠٠٠٬٠٠٠ وبِيعت بـ ٤٬٢٠٠٬٠٠٠، فربح رأسمالي ١٬٢٠٠٬٠٠٠. النسبة ١٠٪ للتوضيح."},
 {"type":"calc","title":"الوعاء الرأسمالي","lines":[
  ["سعر البيع","٤٬٢٠٠٬٠٠٠"],
  ["التكلفة الموثقة","(٣٬٠٠٠٬٠٠٠)"],
  ["الربح الرأسمالي","١٬٢٠٠٬٠٠٠"],
  ["الضريبة ١٠٪","١٢٠٬٠٠٠"],
  ["لو طُبق سعر النشاط ٢٢٫٥٪","٢٧٠٬٠٠٠"]]},
 {"type":"p","t":"الفرق ١٥٠٬٠٠٠ يوضح أثر التصنيف: نفس الربح بسعرين مختلفين. ولو كان السعر النشاطي هو الحاكم لكانت الضريبة ٢٧٠٬٠٠٠ لا ١٢٠٬٠٠٠."},
 {"type":"calc","title":"أثر التصنيف","lines":[
  ["ضريبة الربح الرأسمالي","١٢٠٬٠٠٠"],
  ["ضريبة لو عُومل كالنشاط","٢٧٠٬٠٠٠"],
  ["الفرق","١٥٠٬٠٠٠"],
  ["الشرط","تصنيف صحيح + تكلفة موثقة"],
  ["بلا تكلفة","تقدير غير مواتٍ"]]},
 {"type":"note","t":"القراءة: ١٢٠٬٠٠٠ في المثال، والفرق ١٥٠٬٠٠٠ ثمن تصنيف خاطئ. والسعر الحقيقي يُقرأ من قانون ٣٠ لسنة ٢٠٢٣ وتعديلاته."}],
 "en":[{"type":"p","t":"An illustrative example: a shareholding bought for 3,000,000 and sold for 4,200,000, giving a capital gain of 1,200,000. The 10% rate is illustrative."},
 {"type":"calc","title":"The capital base","lines":[
  ["Sale proceeds","4,200,000"],
  ["Documented cost","(3,000,000)"],
  ["The capital gain","1,200,000"],
  ["Tax at 10%","120,000"],
  ["At the activity rate of 22.5%","270,000"]]},
 {"type":"p","t":"The 150,000 gap shows the effect of classification: the same gain at two different rates. Had the activity rate governed, the tax would be 270,000 rather than 120,000."},
 {"type":"calc","title":"The effect of classification","lines":[
  ["Tax on the capital gain","120,000"],
  ["Tax if treated as activity","270,000"],
  ["The difference","150,000"],
  ["The condition","Correct classification and a documented cost"],
  ["Without a cost","An unfavourable estimate"]]},
 {"type":"note","t":"The reading: 120,000 in the example, and the 150,000 is the price of a wrong classification. The real rate is read from Law 30 of 2023 and its amendments."}]})

pg('es2-69',"الأرباح الرأسمالية وتداول الأوراق المالية","الوعاء، والتصنيف، والازدواج",
 "Capital gains and securities trading","The base, the classification and double taxation",
 [{"t":"العملية","kids":["تداول","بيع حصة"]},{"t":"الوعاء","kids":["بيع","تكلفة","فرق"]},{"t":"الازدواج","kids":["نص خاص","أثر"]}],
 [{"t":"The transaction","kids":["Trading","Shareholding sale"]},{"t":"The base","kids":["Proceeds","Cost","Difference"]},{"t":"Double taxation","kids":["Own text","Effect"]}],
 S,
 [{"q":"الربح الرأسمالي وعاؤه:","opts":["فرق البيع عن التكلفة","الإيراد الكلي","الربح التشغيلي","رأس المال"],"a":0,"why":"فرق البيع."},
  {"q":"٤٬٢٠٠٬٠٠٠ − ٣٬٠٠٠٬٠٠٠ يساوي:","opts":["١٬٢٠٠٬٠٠٠","٧٬٢٠٠٬٠٠٠","١٬٠٠٠٬٠٠٠","٤٬٢٠٠٬٠٠٠"],"a":0,"why":"الربح."},
  {"q":"١٬٢٠٠٬٠٠٠ × ١٠٪ يساوي:","opts":["١٢٠٬٠٠٠","٢٧٠٬٠٠٠","١٢٬٠٠٠","١٥٠٬٠٠٠"],"a":0,"why":"الضريبة."},
  {"q":"١٬٢٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["٢٧٠٬٠٠٠","١٢٠٬٠٠٠","١٥٠٬٠٠٠","٢٤٠٬٠٠٠"],"a":0,"why":"سعر النشاط."},
  {"q":"الفرق بين السعرين:","opts":["١٥٠٬٠٠٠","١٢٠٬٠٠٠","٢٧٠٬٠٠٠","صفر"],"a":0,"why":"٢٧٠ − ١٢٠."},
  {"q":"بلا تكلفة موثقة:","opts":["تقدير غير مواتٍ","إعفاء","خصم كامل","لا ضريبة"],"a":0,"why":"الإثبات شرط."},
  {"q":"الازدواج يُعالج:","opts":["بنص خاص","تلقائيًا","بلا شروط","بالإهمال"],"a":0,"why":"ليس تلقائيًا."},
  {"q":"خسارة البيع تُخصم من النشاط:","opts":["بحسب النص","دائمًا","أبدًا","بضعفها"],"a":0,"why":"لا خصم مطلق."}],
 [{"q":"A capital gain's base is:","opts":["Proceeds less cost","Total revenue","Operating profit","Capital"],"a":0,"why":"Proceeds less cost."},
  {"q":"4,200,000 - 3,000,000 equals:","opts":["1,200,000","7,200,000","1,000,000","4,200,000"],"a":0,"why":"The gain."},
  {"q":"1,200,000 x 10% equals:","opts":["120,000","270,000","12,000","150,000"],"a":0,"why":"The tax."},
  {"q":"1,200,000 x 22.5% equals:","opts":["270,000","120,000","150,000","240,000"],"a":0,"why":"The activity rate."},
  {"q":"The difference between the rates is:","opts":["150,000","120,000","270,000","Nil"],"a":0,"why":"270 minus 120."},
  {"q":"Without a documented cost:","opts":["An unfavourable estimate","An exemption","A full deduction","No tax"],"a":0,"why":"Evidence is a condition."},
  {"q":"Double taxation is relieved:","opts":["By a specific text","Automatically","Without conditions","By ignoring it"],"a":0,"why":"Not automatic."},
  {"q":"A loss on sale is deducted from the activity:","opts":["Per the text","Always","Never","At double"],"a":0,"why":"No absolute deduction."}],
 BASE_AR%("الجزء الأول","٩","الأرباح الرأسمالية من تداول الأوراق المالية وأرباح بيع الحصص ومعالجة الازدواج الضريبي وفق قانون ٣٠ لسنة ٢٠٢٣"),
 BASE_EN%("part one","9","capital gains on securities trading and shareholdings, and double taxation relief under Law 30 of 2023"))
