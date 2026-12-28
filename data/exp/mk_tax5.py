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
 {"type":"p","t":"عائد أذون وسندات الخزانة لا يُحاسب كربح نشاط عادي: القانون يعطيه وعاءً مستقلًا وسعرًا خاصًا وتحصيلًا في تاريخ الاستحقاق. الفهم يبدأ من أنه وعاء منفصل، لا بند داخل الوعاء العام."},
 {"type":"table","title":"ثلاث خصائص","head":["الخاصية","الأثر"],"rows":[
  ["وعاء مستقل","لا يُجمع مع ربح النشاط"],
  ["سعر خاص","يُقرأ من القانون"],
  ["تحصيل في الاستحقاق","توقيت مختلف عن العام"]]},
 {"type":"note","t":"قاعدة: العائد على الأذون والسندات لا يتحول إلى ربح نشاط لأنه ظهر في قائمة الدخل. المحاسبة تعرضه، والقانون يفرض عليه وعاءه الخاص."}],
 "en":[{"type":"p","t":"The return on treasury bills and bonds is not taxed as ordinary business profit: the law gives it a separate base, its own rate and collection at maturity. Understanding starts from its being a separate base, not a line inside the general one."},
 {"type":"table","title":"Three features","head":["Feature","Effect"],"rows":[
  ["A separate base","Not combined with the activity's profit"],
  ["Its own rate","Read from the law"],
  ["Collected at maturity","A timing different from the general"]]},
 {"type":"note","t":"The rule: a return on bills and bonds does not become business profit because it appears in the income statement. Accounting presents it; the law charges it on its own base."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"التطبيق يحتاج تحديد الوعاء (العائد أو فرق الشراء والاسترداد)، والسعر المقرر، وتوقيت التوريد. والقانون ١٨ لسنة ٢٠١٩ نظّم التحاسب على هذا العائد، وتفاصيله تُقرأ من نصه."},
 {"type":"table","title":"ما يُحدد قبل الحساب","head":["العنصر","المصدر"],"rows":[
  ["ما هو الوعاء؟","نص القانون"],
  ["السعر","نص القانون"],
  ["التوقيت","تاريخ الاستحقاق"],
  ["الإعفاءات","نص القانون"]]},
 {"type":"p","t":"وفي العمل، تُفصل هذه العوائد في الإقرار عن ربح النشاط، ويُحتفظ بكشوف الإصدار والاسترداد. والخلط بينهما يُنتج ضريبة على النشاط بمبلغ ليس منه، أو إغفال الوعاء المستقل كليًا."},
 {"type":"note","t":"وسؤال متكرر: هل يُخصم مصروف مرتبط بالوعاء المستقل من الوعاء العام؟ لا؛ الفصل يمنع الخلط في الاتجاهين."}],
 "en":[{"type":"p","t":"Application needs the base (the return or the difference between purchase and redemption), the set rate and the timing of remittance. Law 18 of 2019 governs the treatment of this return, and its detail is read from its text."},
 {"type":"table","title":"What is settled before computing","head":["Element","Source"],"rows":[
  ["What is the base?","The legal text"],
  ["The rate","The legal text"],
  ["Timing","The maturity date"],
  ["Exemptions","The legal text"]]},
 {"type":"p","t":"In practice these returns are shown separately in the return from the activity's profit, with issue and redemption statements retained. Mixing them produces tax on the activity for an amount that is not its own, or omits the separate base entirely."},
 {"type":"note","t":"A recurring question: is an expense relating to the separate base deducted from the general base? No; separation blocks mixing in both directions."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: أذون خزانة اشتُريت بـ ٩٥٠٬٠٠٠ واستُردت بـ ١٬٠٠٠٬٠٠٠، وربح النشاط ٢٠٬٠٠٠٬٠٠٠. النسبة ٢٠٪ للتوضيح فقط."},
 {"type":"calc","title":"الوعاء المستقل","lines":[
  ["قيمة الاسترداد","١٬٠٠٠٬٠٠٠"],
  ["سعر الشراء","(٩٥٠٬٠٠٠)"],
  ["العائد (الوعاء المستقل)","٥٠٬٠٠٠"],
  ["الضريبة عليه ٢٠٪","١٠٬٠٠٠"],
  ["ربح النشاط","٢٠٬٠٠٠٬٠٠٠ × السعر العام"]]},
 {"type":"p","t":"ولو أُضيف العائد ٥٠٬٠٠٠ إلى ربح النشاط، لخضع للسعر العام بدلًا من سعر الوعاء المستقل — وهو خطأ في التكييف لا في الجمع."},
 {"type":"calc","title":"أثر الخلط","lines":[
  ["الصحيح","٥٠٬٠٠٠ × ٢٠٪ = ١٠٬٠٠٠"],
  ["لو خُلط مع النشاط","٥٠٬٠٠٠ × السعر العام"],
  ["الفرق","بحسب فرق السعرين"],
  ["الوعاء العام","يجب أن يبقى ٢٠٬٠٠٠٬٠٠٠"],
  ["القاعدة","فصل الوعاءين"]]},
 {"type":"note","t":"القراءة: الـ٥٠٬٠٠٠ عائد مستقل بضريبة ١٠٬٠٠٠ في المثال، ولا يدخل في وعاء النشاط. والسعر الحقيقي يُقرأ من القانون."}],
 "en":[{"type":"p","t":"An illustrative example: a treasury bill bought for 950,000 and redeemed at 1,000,000, with activity profit of 20,000,000. The 20% rate is illustrative only."},
 {"type":"calc","title":"The separate base","lines":[
  ["Redemption value","1,000,000"],
  ["Purchase price","(950,000)"],
  ["The return (the separate base)","50,000"],
  ["Tax on it at 20%","10,000"],
  ["Activity profit","20,000,000 x the general rate"]]},
 {"type":"p","t":"Adding the 50,000 to activity profit would tax it at the general rate instead of the separate base's rate - an error of classification, not of addition."},
 {"type":"calc","title":"The effect of mixing","lines":[
  ["Correct","50,000 x 20% = 10,000"],
  ["If mixed with the activity","50,000 x the general rate"],
  ["The difference","The gap between the two rates"],
  ["The general base","Must stay at 20,000,000"],
  ["The rule","Keep the two bases apart"]]},
 {"type":"note","t":"The reading: the 50,000 is a separate return taxed at 10,000 in the example and does not enter the activity's base. The real rate is read from the law."}]})

pg('es2-61',"عائد أذون وسندات الخزانة كوعاء مستقل","الفرق بين الشراء والاسترداد، والسعر، والتوقيت",
 "The return on treasury bills and bonds as a separate base","The difference between purchase and redemption, the rate, and the timing",
 [{"t":"الوعاء","kids":["عائد","فرق","استرداد"]},{"t":"الخصائص","kids":["سعر خاص","توقيت","فصل"]}],
 [{"t":"The base","kids":["Return","Difference","Redemption"]},{"t":"Features","kids":["Own rate","Timing","Separation"]}],
 S,
 [{"q":"عائد الأذون يُحاسب:","opts":["بوعاء مستقل","كربح نشاط","بلا ضريبة","كخسارة"],"a":0,"why":"وعاء منفصل."},
  {"q":"١٬٠٠٠٬٠٠٠ − ٩٥٠٬٠٠٠ يساوي:","opts":["٥٠٬٠٠٠","٩٥٠٬٠٠٠","١٬٩٥٠٬٠٠٠","١٠٠٬٠٠٠"],"a":0,"why":"العائد."},
  {"q":"٥٠٬٠٠٠ × ٢٠٪ يساوي:","opts":["١٠٬٠٠٠","٥٬٠٠٠","٢٠٬٠٠٠","١٬٠٠٠"],"a":0,"why":"الضريبة."},
  {"q":"إضافة العائد لربح النشاط:","opts":["خطأ تكييف","صحيح","مطلوب","محايد"],"a":0,"why":"وعاء مختلف."},
  {"q":"التوقيت:","opts":["عند الاستحقاق","عند الشراء","شهريًا","سنويًا"],"a":0,"why":"تاريخ الاستحقاق."},
  {"q":"السعر:","opts":["يُقرأ من القانون","السعر العام","صفر","سعر السوق"],"a":0,"why":"سعر خاص."},
  {"q":"مصروف مرتبط بالوعاء المستقل يُخصم من العام:","opts":["لا","نعم","بالنصف","أحيانًا"],"a":0,"why":"فصل في الاتجاهين."},
  {"q":"الإقرار يعرض العائد:","opts":["منفصلًا","مدمجًا","لا يعرضه","في المرفقات فقط"],"a":0,"why":"عرض منفصل."}],
 [{"q":"The return on bills is taxed:","opts":["On a separate base","As business profit","Not at all","As a loss"],"a":0,"why":"A separate base."},
  {"q":"1,000,000 - 950,000 equals:","opts":["50,000","950,000","1,950,000","100,000"],"a":0,"why":"The return."},
  {"q":"50,000 x 20% equals:","opts":["10,000","5,000","20,000","1,000"],"a":0,"why":"The tax."},
  {"q":"Adding the return to activity profit is:","opts":["A classification error","Correct","Required","Neutral"],"a":0,"why":"A different base."},
  {"q":"The timing is:","opts":["At maturity","On purchase","Monthly","Annually"],"a":0,"why":"The maturity date."},
  {"q":"The rate is:","opts":["Read from the law","The general rate","Zero","The market rate"],"a":0,"why":"Its own rate."},
  {"q":"An expense of the separate base is deducted from the general:","opts":["No","Yes","At half","Sometimes"],"a":0,"why":"Separated both ways."},
  {"q":"The return is shown in the return:","opts":["Separately","Combined","Not at all","In an appendix only"],"a":0,"why":"Separate presentation."}],
 BASE_AR%("الجزء الثاني (الضريبة المستقطعة من المنبع)","٤","التحاسب الضريبي لوعاء عائد أذون وسندات الخزانة كوعاء مستقل وأحكام قانون ١٨ لسنة ٢٠١٩"),
 BASE_EN%("part two (withholding tax)","4","the tax treatment of the return on treasury bills and bonds as a separate base, and Law 18 of 2019"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الضريبة المؤجلة رقم محاسبي مبني على فرق بين القيمة الدفترية والأساس الضريبي، فإذا كان الأساس الضريبي نفسه غير مؤكد (بسبب فحص أو نزاع)، فالرقم المؤجل غير مؤكد أيضًا. البند ده عن مراجعة القياس لا عن حسابه الأول."},
 {"type":"table","title":"سلسلة الاحتياط","head":["الحلقة","ما يُراجع"],"rows":[
  ["الأساس الضريبي","مطابقته للإقرار"],
  ["الفرق المؤقت","حسابه واتجاهه"],
  ["السعر","المتوقع تطبيقه"],
  ["الإفصاح","بيان عدم اليقين"]]},
 {"type":"note","t":"قاعدة: لا تُبنى ضريبة مؤجلة على أساس ضريبي متوقع لم يُعتمد بعد، إلا مع إفصاح واضح عن عدم اليقين."}],
 "en":[{"type":"p","t":"Deferred tax is an accounting number built on the difference between carrying amount and tax base, so where the tax base itself is uncertain (because of an examination or a dispute) the deferred number is uncertain too. This item is about reviewing the measurement, not making it the first time."},
 {"type":"table","title":"The chain of assurance","head":["Link","What is reviewed"],"rows":[
  ["The tax base","Agreement with the return"],
  ["The temporary difference","Its computation and direction"],
  ["The rate","The one expected to apply"],
  ["Disclosure","A statement of the uncertainty"]]},
 {"type":"note","t":"The rule: deferred tax is not built on an unapproved expected tax base without clear disclosure of the uncertainty."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"المراجعة تبدأ من الإقرار: هل الأساس المستخدم مطابق لما قُدم فعلًا؟ ثم تُراجع الفروق المؤقتة بندًا بندًا، ثم يُراجع السعر المستخدم (الساري أم المتوقع)، ثم يُفحص الإفصاح."},
 {"type":"table","title":"نقاط الفحص","head":["النقطة","الخطر"],"rows":[
  ["أساس غير مطابق","رقم مؤجل خاطئ"],
  ["فرق في الاتجاه الخطأ","أصل بدل التزام"],
  ["سعر غير ساري","مبالغة أو نقص"],
  ["إفصاح ناقص","عدم قابلية التحقق"]]},
 {"type":"p","t":"وفي حالة نزاع ضريبي، تُقيّم احتمالية النتيجة ويُفصح عن الأثر المحتمل. والاعتراف بأصل ضريبي مؤجل مشروط بتوقع أرباح مستقبلية كافية، وهذا تقييم لا حساب."},
 {"type":"note","t":"وسؤال متكرر: هل يُعاد قياس الضريبة المؤجلة عند تغيير السعر؟ نعم من تاريخ سريانه، والفرق يُحمّل للدخل (أو لحقوق الملكية إن كان البند الأصلي فيها)."}],
 "en":[{"type":"p","t":"The review starts from the return: is the basis used the one actually filed? Then the temporary differences are reviewed item by item, then the rate used (current or expected), then the disclosure."},
 {"type":"table","title":"Points of review","head":["Point","Risk"],"rows":[
  ["A basis that does not match","A wrong deferred number"],
  ["A difference in the wrong direction","An asset instead of a liability"],
  ["A rate not in force","Overstatement or understatement"],
  ["Incomplete disclosure","Unverifiability"]]},
 {"type":"p","t":"In a tax dispute the likely outcome is assessed and the possible effect disclosed. Recognising a deferred tax asset depends on expecting sufficient future profits, which is judgement, not arithmetic."},
 {"type":"note","t":"A recurring question: is deferred tax remeasured when the rate changes? Yes, from its effective date, and the difference goes to income (or to equity where the original item was in equity)."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: فرق مؤقت ٣٬٠٠٠٬٠٠٠، والسعر الساري ٢٢٫٥٪، وسعر متوقع ٢٠٪ من السنة القادمة، والنزاع على ١٬٠٠٠٬٠٠٠ من الفرق."},
 {"type":"calc","title":"القياس ثم المراجعة","lines":[
  ["الفرق المؤقت","٣٬٠٠٠٬٠٠٠"],
  ["الالتزام بالسعر الساري ٢٢٫٥٪","٦٧٥٬٠٠٠"],
  ["لو طُبق السعر المتوقع ٢٠٪","٦٠٠٬٠٠٠"],
  ["الفرق","٧٥٬٠٠٠"],
  ["الجزء محل النزاع ١٬٠٠٠٬٠٠٠","يُفصح عنه كعدم يقين"]]},
 {"type":"p","t":"والقاعدة أن السعر المستخدم هو الساري أو المتوقع تطبيقه عند انعكاس الفرق، لا السعر الذي نتمناه. والجزء محل النزاع لا يُحذف بلا سند، لكن يُفصح عن أثره المحتمل."},
 {"type":"calc","title":"أثر النزاع","lines":[
  ["الالتزام كما هو","٦٧٥٬٠٠٠"],
  ["لو خُفض الفرق إلى ٢٬٠٠٠٬٠٠٠","٤٥٠٬٠٠٠"],
  ["أثر محتمل","٢٢٥٬٠٠٠"],
  ["المعالجة","إفصاح لا شطب"],
  ["السبب","عدم يقين لا حكم نهائي"]]},
 {"type":"note","t":"القراءة: ٦٧٥٬٠٠٠ هو الالتزام في المثال، والفرق ٧٥٬٠٠٠ يوضح أثر اختيار السعر، و٢٢٥٬٠٠٠ هو الأثر المحتمل للنزاع الذي يُفصح عنه."}],
 "en":[{"type":"p","t":"An illustrative example: a temporary difference of 3,000,000, a rate in force of 22.5%, an expected rate of 20% from next year, and a dispute over 1,000,000 of the difference."},
 {"type":"calc","title":"Measure, then review","lines":[
  ["The temporary difference","3,000,000"],
  ["The liability at 22.5% in force","675,000"],
  ["At an expected 20%","600,000"],
  ["The difference","75,000"],
  ["The disputed 1,000,000","Disclosed as an uncertainty"]]},
 {"type":"p","t":"The rule is that the rate used is the one in force or expected when the difference reverses, not the one we would prefer. The disputed part is not removed without basis, but its possible effect is disclosed."},
 {"type":"calc","title":"The effect of the dispute","lines":[
  ["The liability as recorded","675,000"],
  ["If the difference fell to 2,000,000","450,000"],
  ["The possible effect","225,000"],
  ["Treatment","Disclosure, not write-off"],
  ["The reason","Uncertainty, not a final ruling"]]},
 {"type":"note","t":"The reading: 675,000 is the liability in the example, the 75,000 shows the effect of the rate choice, and 225,000 is the possible effect of the dispute that is disclosed."}]})

pg('es2-62',"المراجعة الضريبية لقياس الضريبة المؤجلة","الأساس الضريبي، والفرق، والسعر، والإفصاح",
 "Reviewing the measurement of deferred tax","The tax base, the difference, the rate and the disclosure",
 [{"t":"الأساس","kids":["إقرار","نزاع"]},{"t":"القياس","kids":["فرق","سعر"]},{"t":"الإفصاح","kids":["عدم يقين","أثر"]}],
 [{"t":"The base","kids":["Return","Dispute"]},{"t":"Measurement","kids":["Difference","Rate"]},{"t":"Disclosure","kids":["Uncertainty","Effect"]}],
 S,
 [{"q":"الضريبة المؤجلة تُبنى على:","opts":["فرق بين الدفترية والأساس الضريبي","الربح فقط","الإيراد","رأس المال"],"a":0,"why":"الفرق المؤقت."},
  {"q":"٣٬٠٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["٦٧٥٬٠٠٠","٦٠٠٬٠٠٠","٧٥٬٠٠٠","٤٥٠٬٠٠٠"],"a":0,"why":"الالتزام."},
  {"q":"٣٬٠٠٠٬٠٠٠ × ٢٠٪ يساوي:","opts":["٦٠٠٬٠٠٠","٦٧٥٬٠٠٠","٧٥٬٠٠٠","٤٥٠٬٠٠٠"],"a":0,"why":"سعر آخر."},
  {"q":"٢٬٠٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["٤٥٠٬٠٠٠","٦٧٥٬٠٠٠","٢٢٥٬٠٠٠","٥٠٠٬٠٠٠"],"a":0,"why":"بعد خفض الفرق."},
  {"q":"٦٧٥٬٠٠٠ − ٤٥٠٬٠٠٠ يساوي:","opts":["٢٢٥٬٠٠٠","٧٥٬٠٠٠","١٢٥٬٠٠٠","٣٥٠٬٠٠٠"],"a":0,"why":"أثر النزاع."},
  {"q":"النزاع يُعالج:","opts":["بالإفصاح","بالشطب","بالتجاهل","بالتأجيل"],"a":0,"why":"عدم يقين."},
  {"q":"تغيير السعر يُعيد القياس:","opts":["من تاريخ سريانه","رجعيًا","لا يُعيده","في البيع"],"a":0,"why":"تاريخ السريان."},
  {"q":"أصل ضريبي مؤجل يُعترف به:","opts":["بتوقع أرباح كافية","دائمًا","أبدًا","بحسب السعر"],"a":0,"why":"تقييم مستقبلي."}],
 [{"q":"Deferred tax is built on:","opts":["The difference between carrying amount and tax base","Profit only","Revenue","Capital"],"a":0,"why":"The temporary difference."},
  {"q":"3,000,000 x 22.5% equals:","opts":["675,000","600,000","75,000","450,000"],"a":0,"why":"The liability."},
  {"q":"3,000,000 x 20% equals:","opts":["600,000","675,000","75,000","450,000"],"a":0,"why":"A different rate."},
  {"q":"2,000,000 x 22.5% equals:","opts":["450,000","675,000","225,000","500,000"],"a":0,"why":"After reducing the difference."},
  {"q":"675,000 - 450,000 equals:","opts":["225,000","75,000","125,000","350,000"],"a":0,"why":"The dispute effect."},
  {"q":"A dispute is handled by:","opts":["Disclosure","Write-off","Ignoring it","Deferral"],"a":0,"why":"Uncertainty."},
  {"q":"A rate change remeasures:","opts":["From its effective date","Retrospectively","Not at all","On sale"],"a":0,"why":"The effective date."},
  {"q":"A deferred tax asset is recognised:","opts":["Expecting sufficient future profits","Always","Never","By the rate"],"a":0,"why":"A forward assessment."}],
 BASE_AR%("الجزء الثالث (الضريبة المؤجلة)","٢","المعالجة الضريبية لقياس وتحديد قيمة الالتزامات والأصول الضريبية لحساب الضريبة المؤجلة والإفصاح عنها"),
 BASE_EN%("part three (deferred tax)","2","the tax treatment of measuring and determining tax liabilities and assets for deferred tax, and the disclosure"))
