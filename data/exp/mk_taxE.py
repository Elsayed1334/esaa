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
 {"type":"p","t":"التصدير ليس كالبيع المحلي: الدولة تشجع التصدير فتجعله بسعر صفري ويُسمح بخصم المدخلات، بخلاف الإعفاء. والاستيراد من غير مقيم قد يُلزم المستورد بالتقييم الذاتي. البند ده عن الاتجاهين."},
 {"type":"table","title":"ثلاث حالات","head":["الحالة","المعالجة"],"rows":[
  ["تصدير سلعة أو خدمة","سعر صفري + خصم"],
  ["استيراد من غير مقيم","تقييم ذاتي غالبًا"],
  ["خدمة محلية","السعر العام"]]},
 {"type":"note","t":"قاعدة: السعر الصفري يختلف عن الإعفاء في اتجاه الخصم فقط، وهو فرق يحدد تكلفة المنشأة. من يعامل التصدير كإعفاء يخسر خصم مدخلاته."}],
 "en":[{"type":"p","t":"Export is not like a local sale: the state encourages it by taxing at a zero rate with input tax creditable, unlike an exemption. An import from a non-resident may require the importer to self-assess. This item covers both directions."},
 {"type":"table","title":"Three cases","head":["Case","Treatment"],"rows":[
  ["Exporting goods or services","Zero rate with a credit"],
  ["Importing from a non-resident","Usually self-assessment"],
  ["A local service","The general rate"]]},
 {"type":"note","t":"The rule: a zero rate differs from an exemption only in the credit - and that difference sets the business's cost. Treating an export as exempt loses the input credit."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"شرط السعر الصفري أن يتحقق التصدير بمستنداته: بيان جمركي أو مستند تصدير معتمد. وبلا مستند، قد يُعامل التوريد بالسعر العام رغم أن البضاعة خرجت."},
 {"type":"table","title":"شروط ومستندات","head":["الشرط","المستند"],"rows":[
  ["خروج البضاعة","بيان جمركي"],
  ["الخدمة لغير مقيم","عقد وإثبات"],
  ["التحصيل","كشف بنكي"],
  ["الخصم","فواتير المدخلات"]]},
 {"type":"p","t":"وفي الاستيراد، يُحسب الوعاء من قيمة الاستيراد مضافًا إليها الرسوم، ثم تُفرض الضريبة، ويُوردها المستورد. والخطأ الشائع إغفال الرسوم الجمركية عند بناء الوعاء."},
 {"type":"note","t":"وسؤال متكرر: هل كل خدمة لغير مقيم تُعد تصديرًا؟ لا؛ الشرط أن تُستهلك خارج البلاد بمستند، وليس مجرد أن الدافع أجنبي."}],
 "en":[{"type":"p","t":"The zero rate requires the export to be evidenced: a customs declaration or an approved export document. Without it, the supply may be treated at the general rate even though the goods left."},
 {"type":"table","title":"Conditions and documents","head":["Condition","Document"],"rows":[
  ["Goods leaving","A customs declaration"],
  ["A service to a non-resident","A contract and evidence"],
  ["Collection","A bank statement"],
  ["The credit","Input invoices"]]},
 {"type":"p","t":"On import, the base is the import value plus duties, then tax is charged and remitted by the importer. The common error is omitting customs duties when building the base."},
 {"type":"note","t":"A recurring question: is every service to a non-resident an export? No; the condition is consumption outside the country, evidenced, not merely that the payer is foreign."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: صادرات ١٬٠٠٠٬٠٠٠ بضريبة صفرية ومدخلات عليها ضريبة ٥٦٬٠٠٠، ومقارنتها بتوريد محلي بنفس القيمة. السعر ١٤٪ للتوضيح."},
 {"type":"calc","title":"التصدير (سعر صفري)","lines":[
  ["قيمة التصدير","١٬٠٠٠٬٠٠٠"],
  ["ضريبة المخرجات ٠٪","صفر"],
  ["ضريبة المدخلات","٥٦٬٠٠٠"],
  ["الرصيد الدائن (يُسترد أو يُرحّل)","٥٦٬٠٠٠"],
  ["التكلفة الصافية","صفر"]]},
 {"type":"calc","title":"الإعفاء بدلًا من الصفري","lines":[
  ["قيمة التوريد المعفى","١٬٠٠٠٬٠٠٠"],
  ["ضريبة المخرجات","صفر"],
  ["ضريبة المدخلات","لا تُخصم"],
  ["التكلفة","٥٦٬٠٠٠"],
  ["الفرق عن الصفري","٥٦٬٠٠٠"]]},
 {"type":"note","t":"القراءة: السعر الصفري يعيد ٥٦٬٠٠٠ أو يُرحّلها، والإعفاء يجعلها تكلفة. نفس الرقم ونفس النشاط، والفرق في المعالجة فقط — وهذا هو السؤال المتكرر."}],
 "en":[{"type":"p","t":"An illustrative example: exports of 1,000,000 at a zero rate with input tax of 56,000, compared with a local supply of the same value. The 14% rate is illustrative."},
 {"type":"calc","title":"The export (zero rate)","lines":[
  ["Export value","1,000,000"],
  ["Output tax at 0%","Nil"],
  ["Input tax","56,000"],
  ["A credit balance (refunded or carried)","56,000"],
  ["The net cost","Nil"]]},
 {"type":"calc","title":"Exemption instead of the zero rate","lines":[
  ["The exempt supply value","1,000,000"],
  ["Output tax","Nil"],
  ["Input tax","Not creditable"],
  ["The cost","56,000"],
  ["The difference from the zero rate","56,000"]]},
 {"type":"note","t":"The reading: the zero rate refunds or carries the 56,000 while an exemption turns it into cost. Same figure, same activity, different treatment - and that is the recurring question."}]})

pg('es2-75',"الخدمات المصدرة والمستوردة","السعر الصفري، والمستندات، وقيمة الاستيراد",
 "Exported and imported services","The zero rate, the documents, and the import value",
 [{"t":"التصدير","kids":["صفري","مستند","خصم"]},{"t":"الاستيراد","kids":["قيمة","رسوم","تقييم ذاتي"]}],
 [{"t":"Export","kids":["Zero","Document","Credit"]},{"t":"Import","kids":["Value","Duties","Self-assessment"]}],
 S,
 [{"q":"التصدير يُعامل:","opts":["بسعر صفري مع خصم","بالإعفاء بلا خصم","بالسعر العام","بلا ضريبة مطلقًا"],"a":0,"why":"تشجيع التصدير."},
  {"q":"ضريبة مدخلات ٥٦٬٠٠٠ في الصفري:","opts":["تُسترد أو تُرحّل","تُهمل","تصير تكلفة","تُضاعف"],"a":0,"why":"رصيد دائن."},
  {"q":"في الإعفاء نفس المدخلات:","opts":["تكلفة","تُسترد","تُرحّل","تُضاعف"],"a":0,"why":"لا خصم."},
  {"q":"الفرق بين الصفري والإعفاء:","opts":["٥٦٬٠٠٠","صفر","١٤٬٠٠٠","١٬٠٠٠٬٠٠٠"],"a":0,"why":"قيمة الخصم."},
  {"q":"قيمة الاستيراد تُبنى من:","opts":["قيمة الاستيراد + الرسوم","السعر المعلن فقط","الربح","رأس المال"],"a":0,"why":"إغفال الرسوم خطأ."},
  {"q":"بلا مستند تصدير:","opts":["قد يُعامل بالسعر العام","يُعفى تلقائيًا","لا ضريبة","يُلغى التوريد"],"a":0,"why":"الإثبات شرط."},
  {"q":"خدمة لغير مقيم:","opts":["تُعد تصديرًا إن استُهلكت بالخارج","تصديرًا دائمًا","محلية دائمًا","معفاة"],"a":0,"why":"مكان الاستهلاك."},
  {"q":"المستورد يورد الضريبة:","opts":["بتقييم ذاتي","لا يوردها","عبر المورد","عبر المصلحة"],"a":0,"why":"الالتزام عليه."}],
 [{"q":"An export is treated:","opts":["At a zero rate with a credit","As exempt with no credit","At the general rate","With no tax at all"],"a":0,"why":"Export is encouraged."},
  {"q":"Input tax of 56,000 under the zero rate is:","opts":["Refunded or carried","Ignored","A cost","Doubled"],"a":0,"why":"A credit balance."},
  {"q":"Under an exemption the same input tax is:","opts":["A cost","Refunded","Carried","Doubled"],"a":0,"why":"No credit."},
  {"q":"The difference between the zero rate and exemption is:","opts":["56,000","Nil","14,000","1,000,000"],"a":0,"why":"The credit value."},
  {"q":"The import base is built from:","opts":["Import value plus duties","The stated price only","Profit","Capital"],"a":0,"why":"Omitting duties is an error."},
  {"q":"Without an export document:","opts":["It may be treated at the general rate","It is automatically exempt","No tax applies","The supply is cancelled"],"a":0,"why":"Evidence is a condition."},
  {"q":"A service to a non-resident:","opts":["Is an export where consumed abroad","Is always an export","Is always local","Is exempt"],"a":0,"why":"Place of consumption."},
  {"q":"The importer remits the tax:","opts":["By self-assessment","Never","Through the supplier","Through the authority"],"a":0,"why":"The duty is theirs."}],
 BASE_AR%("الجزء الرابع (القيمة المضافة)","٥","التحاسب الضريبي للخدمات المصدرة والمستوردة من وإلى غير المقيمين"),
 BASE_EN%("part four (VAT)","5","exported and imported services and non-residents"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"التسجيل هو البوابة: من يسجل يصبح ممولًا يورد الضريبة ويخصم مدخلاته. والخدمات بالعملة الأجنبية تحتاج تحويلًا بسعر مناسب، والتوريد الإلكتروني غيّر شكل الالتزام (إقرار ودفع بلا ورق)."},
 {"type":"table","title":"ثلاثة محاور","head":["المحور","الأثر"],"rows":[
  ["التسجيل","بداية الالتزام"],
  ["العملة","سعر التحويل"],
  ["التوريد الإلكتروني","إقرار ودفع آلي"]]},
 {"type":"note","t":"قاعدة: التسجيل ليس اختيارًا تجاريًا. تجاوز الحد المقرر يُلزم بالتسجيل، والتأخر فيه يُنتج التزامًا عن فترة لم تكن مسجلًا فيها."}],
 "en":[{"type":"p","t":"Registration is the gateway: whoever registers becomes a taxpayer who remits tax and credits inputs. Foreign-currency services need conversion at an appropriate rate, and electronic filing changed the shape of the duty (a return and payment without paper)."},
 {"type":"table","title":"Three axes","head":["Axis","Effect"],"rows":[
  ["Registration","Where the duty begins"],
  ["Currency","The conversion rate"],
  ["Electronic filing","Automated return and payment"]]},
 {"type":"note","t":"The rule: registration is not a commercial choice. Crossing the set threshold requires it, and late registration creates a liability for the period before."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"التسجيل يترتب على بلوغ حد أعمال محدد في فترة معينة، ويُقرأ الحد من القانون. وبعد التسجيل تصبح الفواتير والإقرارات إلزامية في مواعيدها."},
 {"type":"table","title":"ما يجب ضبطه","head":["العنصر","المطلوب"],"rows":[
  ["الحد","يُقرأ من القانون"],
  ["الفاتورة","بيانات كاملة"],
  ["الإقرار","دوري في موعده"],
  ["العملة الأجنبية","سعر تحويل موثق"]]},
 {"type":"p","t":"وفي العملة الأجنبية، يُستخدم سعر البنك المركزي في تاريخ مناسب ويُوثق. والاختلاف في السعر بين تاريخ الفاتورة وتاريخ السداد يُعالج بحسب النص، لا باجتهاد."},
 {"type":"note","t":"وسؤال متكرر: هل التأخر في التسجيل يعفي من ضريبة الفترة السابقة؟ لا؛ الالتزام يبقى ويُحسب من تاريخ وجوب التسجيل."}],
 "en":[{"type":"p","t":"Registration follows reaching a set turnover threshold in a defined period, with the threshold read from the law. After registration, invoices and returns become mandatory on their dates."},
 {"type":"table","title":"What must be controlled","head":["Element","Requirement"],"rows":[
  ["The threshold","Read from the law"],
  ["The invoice","Complete particulars"],
  ["The return","Periodic and on time"],
  ["Foreign currency","A documented conversion rate"]]},
 {"type":"p","t":"For foreign currency, the central bank rate at an appropriate date is used and documented. A rate difference between the invoice date and the settlement date is treated per the text, not by judgement."},
 {"type":"note","t":"A recurring question: does late registration exempt the earlier period's tax? No; the liability remains and is computed from the date registration was due."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: خدمة بـ ١٠٬٠٠٠ دولار، سعر التحويل عند الفاتورة ٥٠، وعند السداد ٥٢. السعر العام ١٤٪ للتوضيح."},
 {"type":"calc","title":"التحويل والضريبة","lines":[
  ["القيمة بالدولار","١٠٬٠٠٠"],
  ["سعر الفاتورة","٥٠"],
  ["القيمة بالجنيه","٥٠٠٬٠٠٠"],
  ["الضريبة ١٤٪","٧٠٬٠٠٠"],
  ["لو استُخدم سعر السداد ٥٢","٥٢٠٬٠٠٠ قيمة و٧٢٬٨٠٠ ضريبة"]]},
 {"type":"p","t":"الفرق ٢٬٨٠٠ ناتج عن اختيار سعر مختلف. والقاعدة أن يُوثّق السعر المستخدم وتاريخه، وأن يُطبق بثبات، وإلا صار الرقم قابلًا للتغيير بحسب المصلحة."},
 {"type":"calc","title":"أثر اختيار السعر","lines":[
  ["بسعر ٥٠","٧٠٬٠٠٠"],
  ["بسعر ٥٢","٧٢٬٨٠٠"],
  ["الفرق","٢٬٨٠٠"],
  ["الشرط","سعر موثق وثابت"],
  ["المرجع","سعر البنك المركزي"]]},
 {"type":"note","t":"القراءة: ٧٠٬٠٠٠ بسعر الفاتورة و٧٢٬٨٠٠ بسعر السداد، والفرق ٢٬٨٠٠ يوضح لماذا يُوثّق السعر. والسعر الحقيقي للضريبة يُقرأ من القانون."}],
 "en":[{"type":"p","t":"An illustrative example: a service of 10,000 dollars, with an exchange rate of 50 at the invoice and 52 at settlement. The 14% rate is illustrative."},
 {"type":"calc","title":"Conversion and tax","lines":[
  ["The value in dollars","10,000"],
  ["The invoice rate","50"],
  ["The value in pounds","500,000"],
  ["Tax at 14%","70,000"],
  ["At the settlement rate of 52","520,000 value and 72,800 tax"]]},
 {"type":"p","t":"The 2,800 difference comes from choosing a different rate. The rule is that the rate used and its date are documented and applied consistently, otherwise the figure becomes adjustable by the authority."},
 {"type":"calc","title":"The effect of the rate choice","lines":[
  ["At 50","70,000"],
  ["At 52","72,800"],
  ["The difference","2,800"],
  ["The condition","A documented, consistent rate"],
  ["The reference","The central bank rate"]]},
 {"type":"note","t":"The reading: 70,000 at the invoice rate and 72,800 at the settlement rate, and the 2,800 shows why the rate is documented. The real tax rate is read from the law."}]})

pg('es2-76',"التسجيل والخدمات بالعملة الأجنبية والتوريد الإلكتروني","الحد، والفاتورة، وسعر التحويل",
 "Registration, foreign-currency services and electronic remittance","The threshold, the invoice, and the conversion rate",
 [{"t":"التسجيل","kids":["حد","فاتورة","إقرار"]},{"t":"العملة","kids":["سعر","تاريخ","توثيق"]}],
 [{"t":"Registration","kids":["Threshold","Invoice","Return"]},{"t":"Currency","kids":["Rate","Date","Evidence"]}],
 S,
 [{"q":"التسجيل يترتب على:","opts":["بلوغ الحد","الاختيار","الربح","عدد العاملين"],"a":0,"why":"حد أعمال."},
  {"q":"١٠٬٠٠٠ × ٥٠ يساوي:","opts":["٥٠٠٬٠٠٠","٥٢٠٬٠٠٠","٧٠٬٠٠٠","١٠٠٬٠٠٠"],"a":0,"why":"القيمة بالجنيه."},
  {"q":"٥٠٠٬٠٠٠ × ١٤٪ يساوي:","opts":["٧٠٬٠٠٠","٧٢٬٨٠٠","٢٬٨٠٠","٥٠٬٠٠٠"],"a":0,"why":"الضريبة."},
  {"q":"١٠٬٠٠٠ × ٥٢ يساوي:","opts":["٥٢٠٬٠٠٠","٥٠٠٬٠٠٠","٧٢٬٨٠٠","٥٢٬٠٠٠"],"a":0,"why":"بسعر السداد."},
  {"q":"الفرق في الضريبة:","opts":["٢٬٨٠٠","٧٠٬٠٠٠","١٬٤٠٠","صفر"],"a":0,"why":"٧٢٫٨ − ٧٠."},
  {"q":"سعر التحويل يجب أن يكون:","opts":["موثقًا وثابتًا","أعلى سعر","أدنى سعر","بلا مرجع"],"a":0,"why":"قابلية الدفاع."},
  {"q":"التأخر في التسجيل:","opts":["لا يعفي الفترة السابقة","يعفيها","يُلغي الالتزام","يُخفض الضريبة"],"a":0,"why":"الالتزام من تاريخ الوجوب."},
  {"q":"التوريد الإلكتروني:","opts":["إقرار ودفع آلي","اختياري","لا وجود له","للشركات الكبيرة فقط"],"a":0,"why":"شكل الالتزام تغيّر."}],
 [{"q":"Registration follows:","opts":["Crossing the threshold","A choice","Profit","Headcount"],"a":0,"why":"A turnover threshold."},
  {"q":"10,000 x 50 equals:","opts":["500,000","520,000","70,000","100,000"],"a":0,"why":"The value in pounds."},
  {"q":"500,000 x 14% equals:","opts":["70,000","72,800","2,800","50,000"],"a":0,"why":"The tax."},
  {"q":"10,000 x 52 equals:","opts":["520,000","500,000","72,800","52,000"],"a":0,"why":"At the settlement rate."},
  {"q":"The difference in tax is:","opts":["2,800","70,000","1,400","Nil"],"a":0,"why":"72.8 minus 70."},
  {"q":"The conversion rate must be:","opts":["Documented and consistent","The highest","The lowest","Without a reference"],"a":0,"why":"Defensibility."},
  {"q":"Late registration:","opts":["Does not exempt the earlier period","Exempts it","Cancels the liability","Reduces the tax"],"a":0,"why":"The duty runs from the due date."},
  {"q":"Electronic filing is:","opts":["An automated return and payment","Optional","Nonexistent","For large companies only"],"a":0,"why":"The duty's shape changed."}],
 BASE_AR%("الجزء الرابع (القيمة المضافة)","٦","التسجيل والخدمات بالعملة الأجنبية وتوريد الضريبة إلكترونيًا"),
 BASE_EN%("part four (VAT)","6","registration, foreign-currency services and electronic remittance"))
