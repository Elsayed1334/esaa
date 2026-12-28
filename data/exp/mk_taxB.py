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
 {"type":"p","t":"لما شركة قابضة تستلم توزيعات من شركة تابعة، فرض الضريبة على التوزيعات يعني فرضها مرتين على نفس الربح: مرة عند التابعة ومرة عند القابضة. الإعفاء داخل المجموعة موجود لمنع هذا الازدواج."},
 {"type":"table","title":"ثلاث حالات","head":["الحالة","المعالجة"],"rows":[
  ["توزيع داخل المجموعة","إعفاء وفق شروط"],
  ["توزيع من شركة خارج المجموعة","معالجة عادية"],
  ["إعادة توزيع","بحسب النص"]]},
 {"type":"note","t":"قاعدة: الإعفاء مشروط. نسبة الملكية، وطبيعة الشركتين، ومدة الاحتفاظ — كلها شروط تُقرأ من النص. ومن يتجاهلها يطبق إعفاءً بلا سند."}],
 "en":[{"type":"p","t":"When a holding company receives dividends from a subsidiary, taxing the dividend means taxing the same profit twice: once at the subsidiary and once at the holding company. An exemption within the group exists to prevent that double taxation."},
 {"type":"table","title":"Three cases","head":["Case","Treatment"],"rows":[
  ["A distribution inside the group","Exempt subject to conditions"],
  ["A distribution from outside the group","Ordinary treatment"],
  ["A redistribution","Per the text"]]},
 {"type":"note","t":"The rule: the exemption is conditional. The ownership percentage, the nature of the two companies and the holding period are all conditions read from the text. Ignoring them applies an exemption with no basis."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"قانون ٣٠ لسنة ٢٠٢٣ نظّم إعفاء التوزيعات بين شركات المجموعة (القابضة، الأم، التابعة) ومعالجة الازدواج. والتطبيق يبدأ بإثبات العلاقة (ملكية ونسبة)، ثم إثبات أن التوزيع من ربح خضع للضريبة، ثم تطبيق الإعفاء."},
 {"type":"table","title":"شروط يجب إثباتها","head":["الشرط","الإثبات"],"rows":[
  ["العلاقة بين الشركتين","هيكل الملكية"],
  ["نسبة الملكية","سجل المساهمين"],
  ["مصدر التوزيع","قرار التوزيع والقوائم"],
  ["الاحتفاظ","تواريخ الملكية"]]},
 {"type":"p","t":"وفي حال عدم تحقق الشرط، يُعامل التوزيع معاملة عادية. والخطأ الشائع تطبيق الإعفاء على أي توزيع بين شركتين تربطهما مصلحة، دون فحص النسبة أو طبيعة العلاقة."},
 {"type":"note","t":"وسؤال متكرر: هل الإعفاء يشمل التوزيع من شركة زميلة؟ النص يحدد الشركات المشمولة، ولا يُوسّع الإعفاء بالقياس."}],
 "en":[{"type":"p","t":"Law 30 of 2023 set the exemption for distributions within a group (holding, parent, subsidiary) and the treatment of the double taxation. Application starts by evidencing the relationship (ownership and percentage), then that the distribution came from taxed profit, then applying the exemption."},
 {"type":"table","title":"Conditions to evidence","head":["Condition","Evidence"],"rows":[
  ["The relationship","The ownership structure"],
  ["The ownership percentage","The shareholders' register"],
  ["The source of the distribution","The distribution resolution and statements"],
  ["The holding","Ownership dates"]]},
 {"type":"p","t":"Where a condition fails, the distribution takes the ordinary treatment. The common error is applying the exemption to any distribution between two connected companies without testing the percentage or the nature of the relationship."},
 {"type":"note","t":"A recurring question: does the exemption cover a distribution from an associate? The text names the companies covered, and an exemption is not widened by analogy."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: تابعة حققت ربحًا ١٠٬٠٠٠٬٠٠٠ وخضعت للضريبة، ووزّعت ٦٬٠٠٠٬٠٠٠ على الأم التي تملك ١٠٠٪. النسب ٢٢٫٥٪ و١٠٪ للتوضيح."},
 {"type":"calc","title":"دون إعفاء (ازدواج)","lines":[
  ["ربح التابعة","١٠٬٠٠٠٬٠٠٠"],
  ["ضريبتها ٢٢٫٥٪","٢٬٢٥٠٬٠٠٠"],
  ["التوزيع","٦٬٠٠٠٬٠٠٠"],
  ["ضريبة على التوزيع ١٠٪","٦٠٠٬٠٠٠"],
  ["إجمالي الضريبة","٢٬٨٥٠٬٠٠٠"]]},
 {"type":"p","t":"ومع الإعفاء داخل المجموعة، تُلغى الـ٦٠٠٬٠٠٠ ويبقى العبء ٢٬٢٥٠٬٠٠٠ فقط — أي أن الربح خُضع مرة واحدة لا مرتين."},
 {"type":"calc","title":"مع الإعفاء","lines":[
  ["ضريبة التابعة","٢٬٢٥٠٬٠٠٠"],
  ["ضريبة التوزيع","صفر (إعفاء مشروط)"],
  ["الإجمالي","٢٬٢٥٠٬٠٠٠"],
  ["الوفر","٦٠٠٬٠٠٠"],
  ["الشرط","تحقق شروط النص"]]},
 {"type":"note","t":"القراءة: الإعفاء وفّر ٦٠٠٬٠٠٠ في المثال، لكنه مشروط بالملكية ومصدر الربح. وبلا إثبات الشروط، تعود الـ٦٠٠٬٠٠٠ مستحقة."}],
 "en":[{"type":"p","t":"An illustrative example: a subsidiary made a taxed profit of 10,000,000 and distributed 6,000,000 to its wholly owned parent. The 22.5% and 10% rates are illustrative."},
 {"type":"calc","title":"Without relief (double taxation)","lines":[
  ["The subsidiary's profit","10,000,000"],
  ["Its tax at 22.5%","2,250,000"],
  ["The distribution","6,000,000"],
  ["Tax on the distribution at 10%","600,000"],
  ["Total tax","2,850,000"]]},
 {"type":"p","t":"With relief inside the group the 600,000 falls away and the burden is 2,250,000 - the profit is taxed once, not twice."},
 {"type":"calc","title":"With relief","lines":[
  ["The subsidiary's tax","2,250,000"],
  ["Tax on the distribution","Nil (conditional relief)"],
  ["Total","2,250,000"],
  ["The saving","600,000"],
  ["The condition","The text's conditions met"]]},
 {"type":"note","t":"The reading: relief saved 600,000 in the example, but it is conditional on ownership and the source of the profit. Without evidencing the conditions, the 600,000 becomes due again."}]})

pg('es2-70',"إعفاء التوزيعات بين شركات المجموعة","الشروط، ومصدر الربح، ومنع الازدواج",
 "Relief on distributions within a group","The conditions, the source of the profit, and preventing double taxation",
 [{"t":"العلاقة","kids":["قابضة","أم","تابعة"]},{"t":"الشروط","kids":["ملكية","ربح خاضع"]},{"t":"الأثر","kids":["إعفاء","وفر"]}],
 [{"t":"The relationship","kids":["Holding","Parent","Subsidiary"]},{"t":"Conditions","kids":["Ownership","Taxed profit"]},{"t":"Effect","kids":["Relief","Saving"]}],
 S,
 [{"q":"الإعفاء يمنع:","opts":["الازدواج","الخسارة","الإفصاح","التسجيل"],"a":0,"why":"ضريبة مرتين."},
  {"q":"١٠٬٠٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["٢٬٢٥٠٬٠٠٠","٢٬٠٠٠٬٠٠٠","٦٠٠٬٠٠٠","٢٬٨٥٠٬٠٠٠"],"a":0,"why":"ضريبة التابعة."},
  {"q":"٦٬٠٠٠٬٠٠٠ × ١٠٪ يساوي:","opts":["٦٠٠٬٠٠٠","٢٢٥٬٠٠٠","٦٠٬٠٠٠","٢٬٢٥٠٬٠٠٠"],"a":0,"why":"ضريبة التوزيع."},
  {"q":"الإجمالي دون إعفاء:","opts":["٢٬٨٥٠٬٠٠٠","٢٬٢٥٠٬٠٠٠","٦٠٠٬٠٠٠","٣٬٠٠٠٬٠٠٠"],"a":0,"why":"٢٫٢٥ + ٠٫٦."},
  {"q":"الوفر بالإعفاء:","opts":["٦٠٠٬٠٠٠","٢٬٢٥٠٬٠٠٠","٢٬٨٥٠٬٠٠٠","صفر"],"a":0,"why":"ضريبة التوزيع."},
  {"q":"الإعفاء:","opts":["مشروط","مطلق","تلقائي","اختياري دائمًا"],"a":0,"why":"شروط النص."},
  {"q":"من شركة زميلة:","opts":["بحسب النص لا القياس","معفى دائمًا","خاضع دائمًا","لا حكم"],"a":0,"why":"لا توسيع بالقياس."},
  {"q":"مصدر التوزيع يجب أن يكون:","opts":["ربحًا خضع للضريبة","أي مبلغ","رأس مال","قرضًا"],"a":0,"why":"منع الازدواج."}],
 [{"q":"The relief prevents:","opts":["Double taxation","A loss","Disclosure","Registration"],"a":0,"why":"Taxing twice."},
  {"q":"10,000,000 x 22.5% equals:","opts":["2,250,000","2,000,000","600,000","2,850,000"],"a":0,"why":"The subsidiary's tax."},
  {"q":"6,000,000 x 10% equals:","opts":["600,000","225,000","60,000","2,250,000"],"a":0,"why":"Tax on the distribution."},
  {"q":"The total without relief is:","opts":["2,850,000","2,250,000","600,000","3,000,000"],"a":0,"why":"2.25 plus 0.6."},
  {"q":"The saving from relief is:","opts":["600,000","2,250,000","2,850,000","Nil"],"a":0,"why":"The distribution tax."},
  {"q":"The relief is:","opts":["Conditional","Absolute","Automatic","Always optional"],"a":0,"why":"The text's conditions."},
  {"q":"From an associate:","opts":["Per the text, not by analogy","Always exempt","Always taxable","No rule"],"a":0,"why":"No widening by analogy."},
  {"q":"The source of the distribution must be:","opts":["Profit that was taxed","Any amount","Capital","A loan"],"a":0,"why":"To prevent double taxation."}],
 BASE_AR%("الجزء الأول","١٠","إعفاء التوزيعات بين شركات المجموعة والمعالجة الضريبية للازدواج وفق قانون ٣٠ لسنة ٢٠٢٣"),
 BASE_EN%("part one","10","relief on distributions within a group and the double taxation treatment under Law 30 of 2023"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"لما تدفع منشأة مبلغًا لغير مقيم مقابل خدمة، تُستقطع منه ضريبة وتُورد نيابة عنه. البند ده أول بنود الجزء الثاني: من يُستقطع منه، وما الإعفاءات، وكيف يُكيَّف «مقابل الخدمات»."},
 {"type":"table","title":"ثلاث خطوات","head":["الخطوة","السؤال"],"rows":[
  ["١","هل المدفوع لغير مقيم؟"],
  ["٢","هل هو مقابل خدمة؟"],
  ["٣","هل ينطبق إعفاء؟"]]},
 {"type":"note","t":"قاعدة: الاستقطاع التزام على الدافع. من يدفع بلا استقطاع يتحمل الفرق والغرامة، ولو كان المستفيد أجنبيًا لا يمكن ملاحقته محليًا."}],
 "en":[{"type":"p","t":"When a business pays a non-resident for a service, tax is withheld from the payment and remitted on their behalf. This is the first item of part two: who bears the withholding, what exemptions apply, and how consideration for services is classified."},
 {"type":"table","title":"Three steps","head":["Step","The question"],"rows":[
  ["1","Is the payment to a non-resident?"],
  ["2","Is it consideration for a service?"],
  ["3","Does an exemption apply?"]]},
 {"type":"note","t":"The rule: withholding is the payer's duty. Paying without withholding leaves the payer bearing the difference and a penalty, even where the foreign recipient cannot be pursued locally."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الاستقطاع يقع على المبلغ المسدد للخارج مقابل خدمة، ويُورد في المواعيد المقررة. وهناك إعفاءات بنص (بعض المبالغ أو الجهات)، وتُقرأ من القانون لا من العرف."},
 {"type":"table","title":"ما يُفحص قبل الدفع","head":["العنصر","الأثر"],"rows":[
  ["صفة المستفيد","مقيم أم غير مقيم"],
  ["طبيعة المبلغ","خدمة أم غيرها"],
  ["الإعفاء","بحسب النص"],
  ["التوريد","في الموعد"]]},
 {"type":"p","t":"والتوثيق: عقد يوضح الخدمة، وفاتورة، وإثبات الاستقطاع والتوريد. وبلا توثيق، يُعامَل المبلغ كأنه لم يُستقطع منه، وتظهر المسؤولية على الدافع."},
 {"type":"note","t":"وسؤال متكرر: هل يتحمل المستفيد الأجنبي الضريبة أم الدافع؟ الضريبة على المستفيد، لكن الالتزام بالتوريد على الدافع — والفرق بين الاثنين هو مصدر معظم الأخطاء."}],
 "en":[{"type":"p","t":"Withholding falls on amounts paid abroad for a service and is remitted within the set deadlines. Exemptions exist by text (for certain amounts or bodies) and are read from the law, not from custom."},
 {"type":"table","title":"What is checked before paying","head":["Element","Effect"],"rows":[
  ["The recipient's status","Resident or non-resident"],
  ["The nature of the amount","Service or otherwise"],
  ["The exemption","Per the text"],
  ["Remittance","On time"]]},
 {"type":"p","t":"Documentation: a contract stating the service, an invoice, and evidence of withholding and remittance. Without it, the amount is treated as if nothing was withheld, and the liability surfaces on the payer."},
 {"type":"note","t":"A recurring question: does the foreign recipient bear the tax or the payer? The tax is the recipient's, but the duty to remit is the payer's - and that gap is the source of most errors."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: دفعت منشأة ٢٬٠٠٠٬٠٠٠ لغير مقيم مقابل خدمة استشارية. النسبة ٢٠٪ للتوضيح."},
 {"type":"calc","title":"الاستقطاع والتوريد","lines":[
  ["قيمة الخدمة","٢٬٠٠٠٬٠٠٠"],
  ["الاستقطاع ٢٠٪","٤٠٠٬٠٠٠"],
  ["الصافي المسدد للمستفيد","١٬٦٠٠٬٠٠٠"],
  ["المورد للمصلحة","٤٠٠٬٠٠٠"],
  ["لو لم يُستقطع","المسؤولية على الدافع"]]},
 {"type":"p","t":"ولو دُفع المبلغ كاملًا ٢٬٠٠٠٬٠٠٠ بلا استقطاع، فالمنشأة مدينة بـ٤٠٠٬٠٠٠ من مالها، وقد تتحمل غرامة — ولا تستطيع استردادها من مستفيد أجنبي بسهولة."},
 {"type":"calc","title":"أثر عدم الاستقطاع","lines":[
  ["المدفوع","٢٬٠٠٠٬٠٠٠"],
  ["المستقطع الصحيح","٤٠٠٬٠٠٠"],
  ["المستقطع الفعلي","صفر"],
  ["العبء على الدافع","٤٠٠٬٠٠٠ + غرامة محتملة"],
  ["السبب","إخلال بالتزام التوريد"]]},
 {"type":"note","t":"القراءة: ٤٠٠٬٠٠٠ تُستقطع وتُورد في المثال، والخطأ يجعلها عبئًا على الدافع. والنسبة الحقيقية تُقرأ من القانون."}],
 "en":[{"type":"p","t":"An illustrative example: a business paid 2,000,000 to a non-resident for a consultancy service. The 20% rate is illustrative."},
 {"type":"calc","title":"Withholding and remittance","lines":[
  ["The value of the service","2,000,000"],
  ["Withholding at 20%","400,000"],
  ["Net paid to the recipient","1,600,000"],
  ["Remitted to the authority","400,000"],
  ["If nothing was withheld","The liability falls on the payer"]]},
 {"type":"p","t":"Paying the full 2,000,000 without withholding leaves the business owing 400,000 of its own money, possibly with a penalty - and recovery from a foreign recipient is not easy."},
 {"type":"calc","title":"The effect of not withholding","lines":[
  ["Amount paid","2,000,000"],
  ["The correct withholding","400,000"],
  ["Actually withheld","Nil"],
  ["The burden on the payer","400,000 plus a possible penalty"],
  ["The cause","Breach of the remittance duty"]]},
 {"type":"note","t":"The reading: 400,000 is withheld and remitted in the example, and the error turns it into the payer's burden. The real rate is read from the law."}]})

pg('es2-71',"المبالغ المسددة لغير المقيمين","من يتحمل، ومن يورد، والإعفاءات",
 "Amounts paid to non-residents","Who bears the tax, who remits, and the exemptions",
 [{"t":"الدفع","kids":["غير مقيم","خدمة"]},{"t":"الالتزام","kids":["استقطاع","توريد"]},{"t":"الإعفاء","kids":["نص","شرط"]}],
 [{"t":"The payment","kids":["Non-resident","Service"]},{"t":"The duty","kids":["Withhold","Remit"]},{"t":"Exemption","kids":["Text","Condition"]}],
 S,
 [{"q":"الاستقطاع التزام على:","opts":["الدافع","المستفيد فقط","المصلحة","المراجع"],"a":0,"why":"التوريد على الدافع."},
  {"q":"٢٬٠٠٠٬٠٠٠ × ٢٠٪ يساوي:","opts":["٤٠٠٬٠٠٠","٢٠٠٬٠٠٠","١٬٦٠٠٬٠٠٠","٤٠٬٠٠٠"],"a":0,"why":"الاستقطاع."},
  {"q":"الصافي المسدد:","opts":["١٬٦٠٠٬٠٠٠","٢٬٠٠٠٬٠٠٠","٤٠٠٬٠٠٠","١٬٨٠٠٬٠٠٠"],"a":0,"why":"٢ − ٠٫٤."},
  {"q":"بلا استقطاع:","opts":["العبء على الدافع","لا شيء","إعفاء تلقائي","العبء على المصلحة"],"a":0,"why":"إخلال بالتزام."},
  {"q":"الإعفاءات:","opts":["بنص","بالعرف","بالتقدير","بالاتفاق"],"a":0,"why":"النص الحاكم."},
  {"q":"الضريبة على:","opts":["المستفيد","الدافع","الاثنين","لا أحد"],"a":0,"why":"الالتزام بالتوريد مختلف."},
  {"q":"التوثيق يشمل:","opts":["عقد وفاتورة وإثبات توريد","لا شيء","العقد فقط","الفاتورة فقط"],"a":0,"why":"قابلية التحقق."},
  {"q":"المقابل غير الخدمي:","opts":["يُكيَّف أولًا","يُستقطع منه دائمًا","معفى دائمًا","لا حكم"],"a":0,"why":"التكييف قبل الحساب."}],
 [{"q":"Withholding is the duty of:","opts":["The payer","The recipient only","The authority","The auditor"],"a":0,"why":"Remittance sits with the payer."},
  {"q":"2,000,000 x 20% equals:","opts":["400,000","200,000","1,600,000","40,000"],"a":0,"why":"The withholding."},
  {"q":"The net paid is:","opts":["1,600,000","2,000,000","400,000","1,800,000"],"a":0,"why":"2 minus 0.4."},
  {"q":"Without withholding:","opts":["The burden falls on the payer","Nothing happens","Automatic exemption","The authority bears it"],"a":0,"why":"A breach of the duty."},
  {"q":"Exemptions are:","opts":["By text","By custom","By estimate","By agreement"],"a":0,"why":"The text governs."},
  {"q":"The tax is on:","opts":["The recipient","The payer","Both","Neither"],"a":0,"why":"The remittance duty is different."},
  {"q":"Documentation includes:","opts":["A contract, an invoice and remittance evidence","Nothing","The contract only","The invoice only"],"a":0,"why":"Verifiability."},
  {"q":"Non-service consideration:","opts":["Is classified first","Is always withheld from","Is always exempt","Has no rule"],"a":0,"why":"Classify before computing."}],
 BASE_AR%("الجزء الثاني","١","المبالغ المسددة للخارج أو للداخل لغير المقيمين عن الضريبة والخاضعة للإعفاءات ومقابل الخدمات"),
 BASE_EN%("part two","1","amounts paid to non-residents, the exemptions, and consideration for services"))
