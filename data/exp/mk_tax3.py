# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CR_AR="المستوى النهائي · الضرائب"; CR_EN="Final level · Taxation"
CH=[["الفكرة ببساطة","The idea"],["التفصيل","The detail"],["مثال رقمي","Worked example"]]
SRC_AR="منهج ESAA الرسمي — المستوى النهائي، مادة الضرائب، الجزء الرابع (القيمة المضافة)، البند %s: «%s». الشرح والأمثلة والأسئلة من تأليفنا. القانون ٦٧ لسنة ٢٠١٦ وتعديلاته والسعر المقرر وجدول الإعفاءات تُقرأ من مصدرها الرسمي: https://eta.gov.eg/ar/home — ولا ننقل نصوص القانون هنا."
SRC_EN="Official ESAA syllabus, final level, taxation, part four (VAT), item %s: %s. Explanations, examples and questions are ours. Law 67 of 2016 and its amendments, the applicable rate and the exemption schedule are read from the official source: https://eta.gov.eg/ar/home - we do not reproduce the law's text here."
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
 {"type":"p","t":"في مصر ضريبتان مختلفتان تُخلطان كثيرًا: الضريبة على القيمة المضافة بسعرها العام، وضريبة الجدول التي تُفرض على سلع وخدمات بعينها بسعر خاص. والثالثة هي الإعفاء: بند لا تُفرض عليه الضريبة أصلًا. الفرق بين الثلاثة هو أول سؤال في كل مسألة."},
 {"type":"table","title":"ثلاث حالات","head":["الحالة","الأثر"],"rows":[
  ["خاضع للسعر العام","ضريبة على القيمة المضافة"],
  ["خاضع لضريبة الجدول","سعر خاص بالبند"],
  ["معفى","لا ضريبة، ولا خصم عنها"]]},
 {"type":"note","t":"قاعدة: الإعفاء ليس «سعرًا صفريًا»؛ الفرق أن الخصم على المدخلات المرتبطة بالسلعة المعفاة لا يُسترد. ومن هنا تنشأ معظم أخطاء التطبيق."}],
 "en":[{"type":"p","t":"Egypt has two different taxes that are often confused: value added tax at its general rate, and schedule tax charged on specific goods and services at its own rate. The third case is exemption: an item on which no tax is charged at all. Telling the three apart is the first question in any problem."},
 {"type":"table","title":"Three cases","head":["Case","The effect"],"rows":[
  ["Subject to the general rate","Value added tax"],
  ["Subject to schedule tax","A rate specific to that item"],
  ["Exempt","No tax, and no credit for input tax"]]},
 {"type":"note","t":"The rule: an exemption is not a zero rate; the difference is that input tax on goods and services used for the exempt supply is not recovered. That is where most application errors begin."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الضريبة على القيمة المضافة تُفرض على الفرق الذي تضيفه كل مرحلة، فيُخصم ما سُدد على المدخلات من الضريبة على المخرجات. وضريبة الجدول تُفرض على السلعة أو الخدمة بسعرها الخاص في الجدول، وقد تجتمع مع السعر العام في بعض الحالات بحسب نص الجدول."},
 {"type":"table","title":"ما يجب أن يُقرأ قبل الحساب","head":["البند","المصدر"],"rows":[
  ["هل البند في الجدول؟","جدول الضريبة"],
  ["ما سعره؟","نص القانون"],
  ["هل هو معفى؟","قائمة الإعفاءات"],
  ["هل يُخصم مدخلاته؟","قاعدة الخصم"]]},
 {"type":"p","t":"والفرق بين الإعفاء والسعر الصفري عملي: في الإعفاء لا تُفرض ضريبة على المخرجات ولا يُسمح بخصم ضريبة المدخلات، فتصبح الضريبة تكلفة. أما في الخاضع بسعر صفري فتُفرض بسعر صفر ويُسمح بالخصم، وهو ما ينطبق عادة على التصدير."},
 {"type":"note","t":"وسؤال متكرر: هل تُخصم ضريبة المدخلات المرتبطة بسلعة معفاة؟ لا. والاختبار يميل لسؤال الخصم لا لسؤال السعر."}],
 "en":[{"type":"p","t":"Value added tax is charged on the value each stage adds, so tax paid on inputs is credited against tax on outputs. Schedule tax is charged on the good or service at the rate in the schedule, and may in some cases sit alongside the general rate depending on the schedule's wording."},
 {"type":"table","title":"What to read before computing","head":["Item","Source"],"rows":[
  ["Is the item in the schedule?","The tax schedule"],
  ["At what rate?","The legal text"],
  ["Is it exempt?","The exemption list"],
  ["Is input tax creditable?","The deduction rule"]]},
 {"type":"p","t":"The difference between an exemption and a zero rate is practical: under an exemption no output tax is charged and no input tax is credited, so the tax becomes a cost. Under a zero rate the supply is taxed at zero and input tax is credited, which is normally how exports are treated."},
 {"type":"note","t":"A recurring question: is input tax on goods used for an exempt supply creditable? No. Exams tend to test the credit, not the rate."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي (السعر العام يُقرأ من القانون، ونستخدم ١٤٪ للتوضيح فقط): مبيعات خاضعة ١٬٠٠٠٬٠٠٠، ومشتريات عليها ضريبة مدخلات ٨٤٬٠٠٠."},
 {"type":"calc","title":"الخاضع للسعر العام","lines":[
  ["المبيعات","١٬٠٠٠٬٠٠٠"],
  ["ضريبة المخرجات ١٤٪","١٤٠٬٠٠٠"],
  ["ضريبة المدخلات المسددة","٨٤٬٠٠٠"],
  ["الصافي المستحق","٥٦٬٠٠٠"],
  ["التوريد للمصلحة","٥٦٬٠٠٠"]]},
 {"type":"p","t":"ولو كان نصف المبيعات معفى، فإن المدخلات المرتبطة به لا تُخصم. وبفرض أن ٤٢٬٠٠٠ من ضريبة المدخلات تخص النشاط المعفى:"},
 {"type":"calc","title":"أثر الإعفاء على الخصم","lines":[
  ["ضريبة مدخلات إجمالية","٨٤٬٠٠٠"],
  ["منها للمعفى","٤٢٬٠٠٠ (لا تُخصم)"],
  ["القابل للخصم","٤٢٬٠٠٠"],
  ["المخرجات الخاضعة (٥٠٠٬٠٠٠ × ١٤٪)","٧٠٬٠٠٠"],
  ["الصافي المستحق","٧٠٬٠٠٠ − ٤٢٬٠٠٠ = ٢٨٬٠٠٠"]]},
 {"type":"note","t":"القراءة: نفس النشاط ونفس المدخلات، لكن الإعفاء منع خصم ٤٢٬٠٠٠ فصارت تكلفة. الإعفاء أرخص للمستهلك وأغلى للمنشأة، وهذا جوهر الفرق بينه وبين السعر الصفري."}],
 "en":[{"type":"p","t":"An illustrative example (the general rate is read from the law; 14% is used for illustration only): taxable sales of 1,000,000 and purchases carrying input tax of 84,000."},
 {"type":"calc","title":"Subject to the general rate","lines":[
  ["Sales","1,000,000"],
  ["Output tax at 14%","140,000"],
  ["Input tax paid","84,000"],
  ["Net due","56,000"],
  ["Paid to the authority","56,000"]]},
 {"type":"p","t":"If half the sales were exempt, input tax relating to them is not creditable. Assuming 42,000 of the input tax belongs to the exempt activity:"},
 {"type":"calc","title":"The effect of exemption on the credit","lines":[
  ["Total input tax","84,000"],
  ["Of which exempt","42,000 (not creditable)"],
  ["Creditable","42,000"],
  ["Output tax on taxable sales (500,000 x 14%)","70,000"],
  ["Net due","70,000 - 42,000 = 28,000"]]},
 {"type":"note","t":"The reading: same activity, same inputs, but the exemption blocked 42,000 of credit so it became a cost. An exemption is cheaper for the consumer and dearer for the business, which is the essence of its difference from a zero rate."}]})

pg('es2-56',"الفرق بين القيمة المضافة وضريبة الجدول والإعفاءات","ثلاث حالات وسعران وأثر الخصم",
 "Value added tax, schedule tax and exemptions","Three cases, two rates, and the effect on the credit",
 [{"t":"الحالات","kids":["سعر عام","جدول","إعفاء"]},{"t":"الخصم","kids":["مدخلات","معفى","صفري"]}],
 [{"t":"The cases","kids":["General rate","Schedule","Exempt"]},{"t":"The credit","kids":["Inputs","Exempt","Zero"]}],
 S,
 [{"q":"ضريبة الجدول تُفرض:","opts":["بسعر خاص للبند","بالسعر العام","بلا سعر","على الربح"],"a":0,"why":"سعر في الجدول."},
  {"q":"١٬٠٠٠٬٠٠٠ × ١٤٪ يساوي:","opts":["١٤٠٬٠٠٠","٨٤٬٠٠٠","١٬١٤٠٬٠٠٠","٥٦٬٠٠٠"],"a":0,"why":"ضريبة المخرجات."},
  {"q":"١٤٠٬٠٠٠ − ٨٤٬٠٠٠ يساوي:","opts":["٥٦٬٠٠٠","٤٢٬٠٠٠","٢٢٤٬٠٠٠","٢٨٬٠٠٠"],"a":0,"why":"الصافي."},
  {"q":"ضريبة مدخلات سلعة معفاة:","opts":["لا تُخصم","تُخصم كاملة","تُخصم نصفها","تُرحّل"],"a":0,"why":"تكلفة."},
  {"q":"السعر الصفري:","opts":["يسمح بالخصم","يمنع الخصم","مثل الإعفاء","غير موجود"],"a":0,"why":"فرق جوهري."},
  {"q":"٥٠٠٬٠٠٠ × ١٤٪ يساوي:","opts":["٧٠٬٠٠٠","٤٢٬٠٠٠","٥٦٬٠٠٠","١٤٠٬٠٠٠"],"a":0,"why":"مخرجات الخاضع."},
  {"q":"٧٠٬٠٠٠ − ٤٢٬٠٠٠ يساوي:","opts":["٢٨٬٠٠٠","٣٨٬٠٠٠","٥٦٬٠٠٠","١٢٬٠٠٠"],"a":0,"why":"الصافي بعد الإعفاء."},
  {"q":"الإعفاء يعني:","opts":["لا ضريبة ولا خصم","ضريبة صفرية مع خصم","خصمًا مضاعفًا","إلغاء التسجيل"],"a":0,"why":"ليس سعرًا صفريًا."}],
 [{"q":"Schedule tax is charged:","opts":["At a rate specific to the item","At the general rate","At no rate","On profit"],"a":0,"why":"A rate in the schedule."},
  {"q":"1,000,000 x 14% equals:","opts":["140,000","84,000","1,140,000","56,000"],"a":0,"why":"Output tax."},
  {"q":"140,000 - 84,000 equals:","opts":["56,000","42,000","224,000","28,000"],"a":0,"why":"The net."},
  {"q":"Input tax on an exempt good is:","opts":["Not creditable","Fully creditable","Half creditable","Carried forward"],"a":0,"why":"A cost."},
  {"q":"A zero rate:","opts":["Allows the credit","Blocks the credit","Is the same as exemption","Does not exist"],"a":0,"why":"A material difference."},
  {"q":"500,000 x 14% equals:","opts":["70,000","42,000","56,000","140,000"],"a":0,"why":"Output on the taxable part."},
  {"q":"70,000 - 42,000 equals:","opts":["28,000","38,000","56,000","12,000"],"a":0,"why":"The net after exemption."},
  {"q":"Exemption means:","opts":["No tax and no credit","Zero tax with a credit","A double credit","Deregistration"],"a":0,"why":"Not a zero rate."}],
 ("٢","الفرق بين الضريبة على القيمة المضافة والضريبة على الجدول واستعراض قواعد الإعفاءات"),("2","the difference between VAT and schedule tax, and the exemption rules"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"المقاولات والتشييد لها معالجة خاصة في القيمة المضافة: التوريد قد يكون على مراحل، والتقييم الذاتي يجعل المنشأة تحسب الضريبة على نفسها وتوردها بدل أن يوردها المورد. الفهم يبدأ من تحديد مين الممول ومن بيورد الضريبة."},
 {"type":"table","title":"ثلاث كلمات مفتاحية","head":["الكلمة","المعنى"],"rows":[
  ["التوريد","ما يُقدم مقابل مقابل"],
  ["التقييم الذاتي","المنشأة تحسب وتورد عن نفسها"],
  ["التوريد المرحلي","ضريبة على كل مرحلة إنجاز"]]},
 {"type":"note","t":"قاعدة: في التقييم الذاتي المنشأة هي الممول والمسؤول في نفس الوقت؛ والخطأ في تحديد ذلك ينتج عدم توريد أو توريدًا مزدوجًا."}],
 "en":[{"type":"p","t":"Construction and contracting have their own treatment under VAT: a supply may run in stages, and self-assessment makes the business compute and pay tax on itself instead of the supplier paying it. Understanding starts from identifying who the taxpayer is and who remits."},
 {"type":"table","title":"Three key words","head":["Word","Meaning"],"rows":[
  ["Supply","What is provided for consideration"],
  ["Self-assessment","The business computes and remits on itself"],
  ["Staged supply","Tax on each stage of completion"]]},
 {"type":"note","t":"The rule: under self-assessment the business is both the taxpayer and the party liable; getting that wrong produces either no remittance or a double one."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"في عقود التشييد، التوقيت هو المشكلة: هل تُفرض الضريبة عند التوقيع، أم عند الفواتير المرحلية، أم عند التسليم؟ والقاعدة أن التوريد يُفرض عند حدوثه، والعقود طويلة الأجل تُقسّم بمراحل، فتُفرض على كل مرحلة عند إنجازها."},
 {"type":"table","title":"قرارات متتابعة","head":["السؤال","الأثر"],"rows":[
  ["هل النشاط خاضع؟","نعم في الأصل"],
  ["من الممول؟","المقاول أو من يُقيّم نفسه"],
  ["متى تُفرض؟","عند التوريد/المرحلة"],
  ["ما الوعاء؟","قيمة المقابل"],
  ["هل تُخصم المدخلات؟","بحسب ارتباطها"]]},
 {"type":"p","t":"وفي التقييم الذاتي تُحسب الضريبة على قيمة التوريد وتُورد في الإقرار، ويُحتفظ بالمستندات التي تُثبت القيمة والمرحلة. وبلا مستندات، يتحول التقييم الذاتي إلى تقدير من المصلحة."},
 {"type":"note","t":"وسؤال متكرر: هل تُفرض الضريبة على الدفعة المقدمة؟ التوقيت يتبع نص القانون وطبيعة العقد، ولا يُفترض أنه واحد في كل العقود."}],
 "en":[{"type":"p","t":"In construction contracts timing is the problem: is tax charged on signature, on stage invoices, or on handover? The rule is that tax is charged when the supply occurs, and long-term contracts are split into stages, each taxed when completed."},
 {"type":"table","title":"Successive decisions","head":["Question","Effect"],"rows":[
  ["Is the activity taxable?","Yes in principle"],
  ["Who is the taxpayer?","The contractor, or the party self-assessing"],
  ["When is it charged?","On supply or on the stage"],
  ["What is the base?","The value of the consideration"],
  ["Is input tax credited?","Per how it relates"]]},
 {"type":"p","t":"Under self-assessment the tax is computed on the value of the supply and remitted in the return, with documents evidencing the value and the stage retained. Without documents, self-assessment turns into an assessment by the authority."},
 {"type":"note","t":"A recurring question: is tax charged on an advance payment? Timing follows the legal text and the nature of the contract; it is not assumed to be the same in every contract."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: عقد تشييد ٤٬٨٠٠٬٠٠٠ على ثلاث مراحل متساوية، والسعر العام ١٤٪ للتوضيح فقط."},
 {"type":"calc","title":"المراحل","lines":[
  ["قيمة العقد","٤٬٨٠٠٬٠٠٠"],
  ["قيمة المرحلة","١٬٦٠٠٬٠٠٠"],
  ["ضريبة كل مرحلة ١٤٪","٢٢٤٬٠٠٠"],
  ["إجمالي الضريبة على ثلاث مراحل","٦٧٢٬٠٠٠"],
  ["مقارنة: ضريبة على العقد كاملًا","٤٬٨٠٠٬٠٠٠ × ١٤٪ = ٦٧٢٬٠٠٠"]]},
 {"type":"p","t":"النتيجة واحدة في الإجمالي، لكن التوقيت مختلف: من يورد على المراحل يدفع ٢٢٤٬٠٠٠ كل مرحلة، ومن يؤجل يدفع ٦٧٢٬٠٠٠ مرة واحدة — والتأجيل قد يُعد مخالفة في التوقيت."},
 {"type":"calc","title":"أثر التوقيت","lines":[
  ["دفع على المراحل","٢٢٤٬٠٠٠ × ٣"],
  ["دفع مؤجل","٦٧٢٬٠٠٠ في النهاية"],
  ["الفرق في الإجمالي","صفر"],
  ["الفرق في التوقيت","قد يوجب فرقًا أو غرامة"],
  ["القاعدة","الضريبة تُفرض عند التوريد"]]},
 {"type":"note","t":"القراءة: العدد نفسه لا يكفي؛ الاختبار يسأل عن التوقيت. ومن يورد على المراحل يكون مطابقًا، ومن يجمع كل شيء في النهاية قد يكون متأخرًا ولو دفع المبلغ كاملًا."}],
 "en":[{"type":"p","t":"An illustrative example: a construction contract of 4,800,000 in three equal stages, with the general rate of 14% used for illustration only."},
 {"type":"calc","title":"The stages","lines":[
  ["Contract value","4,800,000"],
  ["Value of one stage","1,600,000"],
  ["Tax on each stage at 14%","224,000"],
  ["Total tax over three stages","672,000"],
  ["For comparison, tax on the whole contract","4,800,000 x 14% = 672,000"]]},
 {"type":"p","t":"The total is the same, the timing is not: remitting by stage pays 224,000 each time, while deferring pays 672,000 at once - and deferral may itself breach the timing rule."},
 {"type":"calc","title":"The effect of timing","lines":[
  ["Paid by stage","224,000 x 3"],
  ["Paid on deferral","672,000 at the end"],
  ["Difference in total","Nil"],
  ["Difference in timing","May attract a difference or a penalty"],
  ["The rule","Tax is charged when the supply occurs"]]},
 {"type":"note","t":"The reading: the same total is not enough; the exam asks about timing. Remitting by stage complies, while lumping everything at the end may be late even if the full amount is paid."}]})

pg('es2-57',"المقاولات والتشييد والتقييم الذاتي في القيمة المضافة","توقيت التوريد، ومن يورد، والمراحل",
 "Construction, contracting and self-assessment under VAT","Timing of the supply, who remits, and the stages",
 [{"t":"التوريد","kids":["توقيت","مرحلة","قيمة"]},{"t":"الممول","kids":["مقاول","تقييم ذاتي"]},{"t":"الخصم","kids":["مدخلات","ارتباط"]}],
 [{"t":"The supply","kids":["Timing","Stage","Value"]},{"t":"The taxpayer","kids":["Contractor","Self-assessment"]},{"t":"The credit","kids":["Inputs","Link"]}],
 S,
 [{"q":"الضريبة تُفرض عند:","opts":["حدوث التوريد","توقيع العقد","نهاية المشروع","التحصيل فقط"],"a":0,"why":"قاعدة التوقيت."},
  {"q":"٤٬٨٠٠٬٠٠٠ ÷ ٣ يساوي:","opts":["١٬٦٠٠٬٠٠٠","١٬٢٠٠٬٠٠٠","٤٨٠٬٠٠٠","٢٬٤٠٠٬٠٠٠"],"a":0,"why":"قيمة المرحلة."},
  {"q":"١٬٦٠٠٬٠٠٠ × ١٤٪ يساوي:","opts":["٢٢٤٬٠٠٠","١٦٠٬٠٠٠","٦٧٢٬٠٠٠","٢٨٠٬٠٠٠"],"a":0,"why":"ضريبة المرحلة."},
  {"q":"٢٢٤٬٠٠٠ × ٣ يساوي:","opts":["٦٧٢٬٠٠٠","٤٤٨٬٠٠٠","٢٢٤٬٠٠٠","٧٩٢٬٠٠٠"],"a":0,"why":"إجمالي المراحل."},
  {"q":"التقييم الذاتي يعني:","opts":["المنشأة تحسب وتورد عن نفسها","المصلحة تحسب","المورد يورد","لا توريد"],"a":0,"why":"الممول والمسؤول واحد."},
  {"q":"التأجيل للمراحل كلها:","opts":["قد يخالف التوقيت","ممنوع دائمًا","مسموح دائمًا","يلغي الضريبة"],"a":0,"why":"التوقيت حاكم."},
  {"q":"الوعاء في المقاولات:","opts":["قيمة المقابل","الربح","التكلفة","رأس المال"],"a":0,"why":"قيمة التوريد."},
  {"q":"بلا مستندات:","opts":["تقييم من المصلحة","إلغاء الضريبة","خصم تلقائي","لا شيء"],"a":0,"why":"التوثيق شرط."}],
 [{"q":"Tax is charged:","opts":["When the supply occurs","On signing the contract","At project end","On collection only"],"a":0,"why":"The timing rule."},
  {"q":"4,800,000 / 3 equals:","opts":["1,600,000","1,200,000","480,000","2,400,000"],"a":0,"why":"The stage value."},
  {"q":"1,600,000 x 14% equals:","opts":["224,000","160,000","672,000","280,000"],"a":0,"why":"Tax on one stage."},
  {"q":"224,000 x 3 equals:","opts":["672,000","448,000","224,000","792,000"],"a":0,"why":"The three stages."},
  {"q":"Self-assessment means:","opts":["The business computes and remits on itself","The authority computes","The supplier remits","No remittance"],"a":0,"why":"Taxpayer and liable party are the same."},
  {"q":"Deferring all stages:","opts":["May breach the timing rule","Is always prohibited","Is always allowed","Cancels the tax"],"a":0,"why":"Timing governs."},
  {"q":"The base in construction is:","opts":["The consideration","Profit","Cost","Capital"],"a":0,"why":"The value of the supply."},
  {"q":"Without documents:","opts":["An assessment by the authority","The tax is cancelled","An automatic credit","Nothing"],"a":0,"why":"Documentation is a condition."}],
 ("٣","ضريبة الجدول: المقاولات والتشييد والتقييم الذاتي"),("3","schedule tax: construction, contracting and self-assessment"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الإعلان خدمة خاضعة، وصانع المحتوى اللي بياخد مقابل إعلان بيقدم خدمة إعلانية. والخدمات الإلكترونية اللي يقدمها غير مقيم لمستهلك مصري لها معالجة خاصة: التسجيل والتحصيل. البند ده عن تكييف النشاط الرقمي على قانون مكتوب للسلع."},
 {"type":"table","title":"ثلاث صور","head":["الصورة","التكييف"],"rows":[
  ["إعلان مدفوع","خدمة إعلانية خاضعة"],
  ["محتوى ممول","مقابل خدمة إعلانية"],
  ["خدمة إلكترونية من غير مقيم","تسجيل وتحصيل خاص"]]},
 {"type":"note","t":"قاعدة: العبرة بطبيعة الخدمة لا باسم المنصة. من يأخذ مقابلًا مقابل عرض إعلان يقدم خدمة، ولو كان يسميها «محتوى»."}],
 "en":[{"type":"p","t":"Advertising is a taxable service, and a content creator paid for an advertisement is supplying an advertising service. Electronic services supplied by a non-resident to an Egyptian consumer have their own treatment: registration and collection. This item is about fitting digital activity into a law written for goods."},
 {"type":"table","title":"Three forms","head":["Form","Treatment"],"rows":[
  ["Paid advertising","A taxable advertising service"],
  ["Sponsored content","Consideration for an advertising service"],
  ["An electronic service from a non-resident","Special registration and collection"]]},
 {"type":"note","t":"The rule: the nature of the service governs, not the platform's name. Taking consideration for displaying an advertisement is a supply, even if it is called content."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"التكييف يحتاج ثلاثة أسئلة: ما الخدمة المقدمة فعلًا؟ من المستفيد ومن يدفع؟ وأين يقع التوريد؟ والإجابة تحدد هل تُفرض الضريبة في مصر، ومن المسؤول عن توريدها."},
 {"type":"table","title":"ما يحدد المعالجة","head":["العنصر","الأثر"],"rows":[
  ["طبيعة الخدمة","إعلانية أو إلكترونية"],
  ["جهة الدفع","مقيم أو غير مقيم"],
  ["مكان الاستفادة","داخل مصر"],
  ["التسجيل","إلزامي عند الانطباق"]]},
 {"type":"p","t":"والعملية تُوثّق بعقد يوضح الخدمة وقيمتها وجهة الدفع، لأن المصلحة تنظر إلى الجوهر. وفي حالات غير المقيمين، قد يُلزم المستهلك أو الوسيط بالتقييم الذاتي عندما لا يكون المورد مسجلًا."},
 {"type":"note","t":"وسؤال متكرر: هل الهدية أو المنتج المجاني مقابل محتوى توريد؟ العبرة بالمقابل: لو كان هناك مقابل (نقدًا أو عينًا) فهناك توريد بخدمة، وقيمته تُقدّر."}],
 "en":[{"type":"p","t":"The classification needs three questions: what service is actually supplied? Who benefits and who pays? And where does the supply occur? The answers decide whether tax is due in Egypt and who must remit it."},
 {"type":"table","title":"What determines the treatment","head":["Element","Effect"],"rows":[
  ["The nature of the service","Advertising or electronic"],
  ["Who pays","Resident or non-resident"],
  ["Where it is consumed","Inside Egypt"],
  ["Registration","Mandatory where it applies"]]},
 {"type":"p","t":"The transaction is documented by a contract stating the service, its value and who pays, because the authority looks at substance. With non-residents, the consumer or an intermediary may be required to self-assess where the supplier is not registered."},
 {"type":"note","t":"A recurring question: is a free product given in exchange for content a supply? Consideration is the test: where there is consideration, in cash or in kind, there is a supply of a service, and its value is estimated."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: صانع محتوى حصل على ٣٠٠٬٠٠٠ مقابل إعلان، وعلى منتجات بقيمة سوقية ٥٠٬٠٠٠ مقابل مراجعة. السعر العام ١٤٪ للتوضيح."},
 {"type":"calc","title":"المقابل النقدي والعيني","lines":[
  ["مقابل الإعلان","٣٠٠٬٠٠٠"],
  ["قيمة المنتجات العينية","٥٠٬٠٠٠"],
  ["إجمالي قيمة التوريد","٣٥٠٬٠٠٠"],
  ["ضريبة المخرجات ١٤٪","٤٩٬٠٠٠"],
  ["لو أُغفل العيني","ضريبة ٤٢٬٠٠٠ فقط — نقص ٧٬٠٠٠"]]},
 {"type":"p","t":"الفرق ٧٬٠٠٠ هو ما يخسره الإقرار لو حُسب المقابل النقدي فقط. والعبرة أن المقابل العيني جزء من قيمة التوريد ويجب تقديره بسعره السوقي وتوثيقه."},
 {"type":"calc","title":"أثر التقدير","lines":[
  ["القيمة الصحيحة","٣٥٠٬٠٠٠"],
  ["القيمة الناقصة","٣٠٠٬٠٠٠"],
  ["فرق الوعاء","٥٠٬٠٠٠"],
  ["فرق الضريبة","٧٬٠٠٠"],
  ["الأثر","فرق مستحق + غرامة محتملة"]]},
 {"type":"note","t":"القراءة: ٤٩٬٠٠٠ هي الضريبة الصحيحة، والاعتماد على النقدي وحده ينقص ٧٬٠٠٠. وقيمة العيني تُقدّر ولا تُترك للاتفاق غير الموثق."}],
 "en":[{"type":"p","t":"An illustrative example: a content creator received 300,000 for an advertisement and products worth 50,000 at market value for a review. The general rate of 14% is used for illustration."},
 {"type":"calc","title":"Cash and in-kind consideration","lines":[
  ["Consideration for the advertisement","300,000"],
  ["Value of the products in kind","50,000"],
  ["Total value of the supply","350,000"],
  ["Output tax at 14%","49,000"],
  ["If the in-kind part is ignored","Only 42,000 - short by 7,000"]]},
 {"type":"p","t":"The 7,000 is what the return loses if only cash is counted. The point is that in-kind consideration forms part of the value of the supply, valued at market price and documented."},
 {"type":"calc","title":"The effect of valuation","lines":[
  ["The correct value","350,000"],
  ["The understated value","300,000"],
  ["Difference in the base","50,000"],
  ["Difference in tax","7,000"],
  ["The effect","Tax due plus a possible penalty"]]},
 {"type":"note","t":"The reading: 49,000 is the correct tax, and counting cash alone falls 7,000 short. The in-kind value is estimated, not left to an undocumented agreement."}]})

pg('es2-58',"الإعلانات وصناع المحتوى والخدمات الإلكترونية","تكييف النشاط الرقمي، والمقابل العيني، وغير المقيم",
 "Advertising, content creators and electronic services","Classifying digital activity, in-kind consideration and non-residents",
 [{"t":"الخدمة","kids":["إعلان","محتوى","إلكترونية"]},{"t":"المقابل","kids":["نقدي","عيني"]},{"t":"المكان","kids":["مقيم","غير مقيم"]}],
 [{"t":"The service","kids":["Advertising","Content","Electronic"]},{"t":"Consideration","kids":["Cash","In kind"]},{"t":"Place","kids":["Resident","Non-resident"]}],
 S,
 [{"q":"الإعلان خدمة:","opts":["خاضعة","معفاة","غير خاضعة","خارج النطاق"],"a":0,"why":"خدمة إعلانية."},
  {"q":"٣٠٠٬٠٠٠ + ٥٠٬٠٠٠ يساوي:","opts":["٣٥٠٬٠٠٠","٢٥٠٬٠٠٠","٣٠٠٬٠٠٠","٤٠٠٬٠٠٠"],"a":0,"why":"إجمالي التوريد."},
  {"q":"٣٥٠٬٠٠٠ × ١٤٪ يساوي:","opts":["٤٩٬٠٠٠","٤٢٬٠٠٠","٥٦٬٠٠٠","٣٥٬٠٠٠"],"a":0,"why":"المخرجات."},
  {"q":"إغفال العيني ينقص الضريبة:","opts":["٧٬٠٠٠","٥٬٠٠٠","١٤٬٠٠٠","لا شيء"],"a":0,"why":"٤٩ − ٤٢."},
  {"q":"العبرة في التكييف:","opts":["طبيعة الخدمة","اسم المنصة","حجم المتابعين","بلد المنصة"],"a":0,"why":"الجوهر لا الاسم."},
  {"q":"غير المقيم غير المسجل:","opts":["قد يُلزم المستهلك بالتقييم الذاتي","لا ضريبة أبدًا","يُعفى دائمًا","يُلغى التوريد"],"a":0,"why":"معالجة خاصة."},
  {"q":"المقابل العيني:","opts":["جزء من قيمة التوريد","لا يُحسب","يُحسب بالنصف","اختياري"],"a":0,"why":"له قيمة سوقية."},
  {"q":"توثيق التوريد:","opts":["عقد يوضح الخدمة والقيمة","لا شيء","صورة الإعلان فقط","شهادة بنكية فقط"],"a":0,"why":"قابلية التحقق."}],
 [{"q":"Advertising is a service that is:","opts":["Taxable","Exempt","Not taxable","Out of scope"],"a":0,"why":"An advertising service."},
  {"q":"300,000 + 50,000 equals:","opts":["350,000","250,000","300,000","400,000"],"a":0,"why":"The total supply value."},
  {"q":"350,000 x 14% equals:","opts":["49,000","42,000","56,000","35,000"],"a":0,"why":"Output tax."},
  {"q":"Ignoring the in-kind part understates the tax by:","opts":["7,000","5,000","14,000","Nothing"],"a":0,"why":"49 - 42."},
  {"q":"Classification turns on:","opts":["The nature of the service","The platform's name","The audience size","The platform's country"],"a":0,"why":"Substance over label."},
  {"q":"An unregistered non-resident:","opts":["May leave the consumer to self-assess","Never bears tax","Is always exempt","Cancels the supply"],"a":0,"why":"A special treatment."},
  {"q":"In-kind consideration:","opts":["Forms part of the supply value","Is ignored","Counts at half","Is optional"],"a":0,"why":"It has a market value."},
  {"q":"Documenting the supply needs:","opts":["A contract stating the service and value","Nothing","A screenshot only","A bank letter only"],"a":0,"why":"Verifiability."}],
 ("٤","الإعلانات وصناع المحتوى والخدمات الإلكترونية"),("4","advertising, content creators and electronic services"))
