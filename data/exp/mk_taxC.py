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
 {"type":"p","t":"الضريبة المؤجلة تُنشأ من فرق بين القيمة الدفترية والأساس الضريبي للبند. الفرق نوعان: خاضع للضريبة (ينشئ التزامًا) وقابل للخصم (ينشئ أصلًا). المفتاح أن تفهم الاتجاه قبل الحساب."},
 {"type":"table","title":"اتجاه الفرق","head":["الحالة","الناتج"],"rows":[
  ["قيمة دفترية أكبر من الأساس","التزام مؤجل"],
  ["قيمة دفترية أقل من الأساس","أصل مؤجل"],
  ["فرق دائم (غير مؤقت)","لا ضريبة مؤجلة"]]},
 {"type":"note","t":"قاعدة: الفرق الدائم لا يؤجل، والفرق المؤقت يؤجل. من يعامل كل فرق كأنه مؤقت ينشئ ضريبة مؤجلة من لا شيء."}],
 "en":[{"type":"p","t":"Deferred tax arises from a difference between the carrying amount of an item and its tax base. There are two directions: taxable (creating a liability) and deductible (creating an asset). The key is to know the direction before the arithmetic."},
 {"type":"table","title":"The direction of the difference","head":["Case","Result"],"rows":[
  ["Carrying amount above the base","A deferred liability"],
  ["Carrying amount below the base","A deferred asset"],
  ["A permanent difference","No deferred tax"]]},
 {"type":"note","t":"The rule: a permanent difference is not deferred; a temporary one is. Treating every difference as temporary creates deferred tax out of nothing."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الأساس الضريبي للأصل هو ما يُخصم مستقبلًا منه، وللالتزام ما يُخصم مستقبلًا منه. والقياس بسعر الضريبة المتوقع عند انعكاس الفرق، لا بأي سعر آخر."},
 {"type":"table","title":"خطوات القياس","head":["الخطوة","ما يُفعل"],"rows":[
  ["١","حدد القيمة الدفترية"],
  ["٢","حدد الأساس الضريبي"],
  ["٣","حدد الفرق واتجاهه"],
  ["٤","اضربه في السعر المتوقع"]]},
 {"type":"p","t":"وبعض البنود لا يُعترف بها كأصل مؤجل (مثل جزء من خسائر ضريبية) إلا عند توقع أرباح كافية. والاعتراف قرار مُقيَّم، وليس تطبيقًا آليًا للسعر على الفرق."},
 {"type":"note","t":"وسؤال متكرر: هل كل التزام مؤجل يُعترف به؟ في الأصل نعم، لكن هناك استثناءات في البنود التي لا تؤثر في الربح المحاسبي ولا في الربح الضريبي عند نشوئها — وتُقرأ من المعيار."}],
 "en":[{"type":"p","t":"The tax base of an asset is what will be deducted from it in future; for a liability, what will be deducted from it. Measurement uses the tax rate expected when the difference reverses, not any other rate."},
 {"type":"table","title":"The steps of measurement","head":["Step","What is done"],"rows":[
  ["1","Establish the carrying amount"],
  ["2","Establish the tax base"],
  ["3","Establish the difference and its direction"],
  ["4","Multiply by the expected rate"]]},
 {"type":"p","t":"Some items are not recognised as a deferred asset (part of a tax loss, for example) unless sufficient future profits are expected. Recognition is a judged decision, not the automatic application of a rate to a difference."},
 {"type":"note","t":"A recurring question: is every deferred liability recognised? In principle yes, but there are exceptions for items that affect neither accounting nor taxable profit on inception - and they are read from the standard."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: أصل تكلفته ١٬٠٠٠٬٠٠٠، الإهلاك المحاسبي ٢٠٠٬٠٠٠، والإهلاك الضريبي المسموح ٢٥٠٬٠٠٠. السعر المتوقع ٢٢٫٥٪ للتوضيح."},
 {"type":"calc","title":"الفرق المؤقت","lines":[
  ["التكلفة","١٬٠٠٠٬٠٠٠"],
  ["الإهلاك المحاسبي","(٢٠٠٬٠٠٠)"],
  ["القيمة الدفترية","٨٠٠٬٠٠٠"],
  ["الأساس الضريبي (١٬٠٠٠٬٠٠٠ − ٢٥٠٬٠٠٠)","٧٥٠٬٠٠٠"],
  ["الفرق الخاضع","٥٠٬٠٠٠"]]},
 {"type":"calc","title":"الالتزام المؤجل","lines":[
  ["الفرق الخاضع","٥٠٬٠٠٠"],
  ["السعر المتوقع ٢٢٫٥٪","١١٬٢٥٠"],
  ["الالتزام المؤجل","١١٬٢٥٠"],
  ["القيد","مدين مصروف ضريبة مؤجلة / دائن التزام"],
  ["ملاحظة","الفرق سيُعكس عند البيع أو الاستخدام"]]},
 {"type":"note","t":"القراءة: ١١٬٢٥٠ التزام مؤجل ناتج عن ٥٠٬٠٠٠ فرق. ولو كان الإهلاك الضريبي أقل من المحاسبي (٢٠٠٬٠٠٠ مقابل ١٥٠٬٠٠٠) لكان الفرق في الاتجاه الآخر وأنشأ أصلًا مؤجلًا."}],
 "en":[{"type":"p","t":"An illustrative example: an asset costing 1,000,000, accounting depreciation of 200,000 and tax depreciation allowed of 250,000. The expected rate of 22.5% is illustrative."},
 {"type":"calc","title":"The temporary difference","lines":[
  ["Cost","1,000,000"],
  ["Accounting depreciation","(200,000)"],
  ["Carrying amount","800,000"],
  ["Tax base (1,000,000 - 250,000)","750,000"],
  ["The taxable difference","50,000"]]},
 {"type":"calc","title":"The deferred liability","lines":[
  ["The taxable difference","50,000"],
  ["At the expected 22.5%","11,250"],
  ["The deferred liability","11,250"],
  ["The entry","Dr deferred tax expense / Cr liability"],
  ["Note","The difference reverses on sale or use"]]},
 {"type":"note","t":"The reading: 11,250 is a deferred liability arising from a 50,000 difference. Had tax depreciation been lower than accounting (150,000 against 200,000), the difference would run the other way and create a deferred asset."}]})

pg('es2-72',"الضريبة المؤجلة ومعيار المحاسبة ٢٤","الأساس الضريبي، والاتجاه، والقياس بالسعر المتوقع",
 "Deferred tax and accounting standard 24","The tax base, the direction, and measurement at the expected rate",
 [{"t":"الأساس","kids":["دفترية","ضريبية"]},{"t":"الاتجاه","kids":["خاضع","قابل للخصم"]},{"t":"القياس","kids":["سعر متوقع","اعتراف"]}],
 [{"t":"The base","kids":["Carrying","Tax"]},{"t":"Direction","kids":["Taxable","Deductible"]},{"t":"Measurement","kids":["Expected rate","Recognition"]}],
 S,
 [{"q":"قيمة دفترية أكبر من الأساس تعني:","opts":["التزامًا مؤجلًا","أصلًا مؤجلًا","لا فرقًا","إعفاءً"],"a":0,"why":"فرق خاضع."},
  {"q":"١٬٠٠٠٬٠٠٠ − ٢٠٠٬٠٠٠ يساوي:","opts":["٨٠٠٬٠٠٠","٧٥٠٬٠٠٠","١٬٢٠٠٬٠٠٠","٩٠٠٬٠٠٠"],"a":0,"why":"القيمة الدفترية."},
  {"q":"١٬٠٠٠٬٠٠٠ − ٢٥٠٬٠٠٠ يساوي:","opts":["٧٥٠٬٠٠٠","٨٠٠٬٠٠٠","٦٥٠٬٠٠٠","٩٥٠٬٠٠٠"],"a":0,"why":"الأساس الضريبي."},
  {"q":"٨٠٠٬٠٠٠ − ٧٥٠٬٠٠٠ يساوي:","opts":["٥٠٬٠٠٠","١٠٠٬٠٠٠","٢٥٬٠٠٠","١٥٠٬٠٠٠"],"a":0,"why":"الفرق."},
  {"q":"٥٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["١١٬٢٥٠","٥٬٠٠٠","٢٢٬٥٠٠","١٠٬٠٠٠"],"a":0,"why":"الالتزام المؤجل."},
  {"q":"الفرق الدائم:","opts":["لا يؤجل","يؤجل دائمًا","يُضاعف","يُخصم"],"a":0,"why":"ليس مؤقتًا."},
  {"q":"القياس بسعر:","opts":["متوقع عند الانعكاس","تاريخ النشوء","السوق","صفر"],"a":0,"why":"سعر الانعكاس."},
  {"q":"أصل مؤجل جزئي:","opts":["عند توقع أرباح كافية","دائمًا كاملًا","أبدًا","بحسب السعر"],"a":0,"why":"تقييم مستقبلي."}],
 [{"q":"A carrying amount above the base means:","opts":["A deferred liability","A deferred asset","No difference","An exemption"],"a":0,"why":"A taxable difference."},
  {"q":"1,000,000 - 200,000 equals:","opts":["800,000","750,000","1,200,000","900,000"],"a":0,"why":"Carrying amount."},
  {"q":"1,000,000 - 250,000 equals:","opts":["750,000","800,000","650,000","950,000"],"a":0,"why":"Tax base."},
  {"q":"800,000 - 750,000 equals:","opts":["50,000","100,000","25,000","150,000"],"a":0,"why":"The difference."},
  {"q":"50,000 x 22.5% equals:","opts":["11,250","5,000","22,500","10,000"],"a":0,"why":"The deferred liability."},
  {"q":"A permanent difference:","opts":["Is not deferred","Is always deferred","Is doubled","Is deducted"],"a":0,"why":"It is not temporary."},
  {"q":"Measurement uses the rate:","opts":["Expected on reversal","At inception","Market","Zero"],"a":0,"why":"The reversal rate."},
  {"q":"A deferred asset is recognised:","opts":["Where sufficient profits are expected","Always in full","Never","By the rate"],"a":0,"why":"A forward assessment."}],
 BASE_AR%("الجزء الثالث","١","الضريبة المؤجلة ومعيار المحاسبة المصري رقم ٢٤"),
 BASE_EN%("part three","1","deferred tax and Egyptian accounting standard 24"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الضريبة المؤجلة رقم محاسبي، فمكانها القوائم لا الإقرار. لكن الإقرار قد يحتاج بيانها، وقد يؤثر عرضها على قراءة المركز المالي. البند ده عن العرض: التزام أم أصل، ومتى تُقاص."},
 {"type":"table","title":"ثلاث قواعد عرض","head":["القاعدة","المعنى"],"rows":[
  ["التصنيف","التزام أو أصل لا صافيًا في الوعاء"],
  ["المقاصة","بشروط لا تلقائيًا"],
  ["الإفصاح","مكونات وأسباب"]]},
 {"type":"note","t":"قاعدة: الضريبة المؤجلة لا تُخصم من الوعاء الضريبي ولا تُضاف إليه. من يخصمها من الضريبة المستحقة يخلط بين المحاسبة والالتزام القانوني."}],
 "en":[{"type":"p","t":"Deferred tax is an accounting number, so it belongs in the statements, not the return. The return may need it disclosed, and its presentation affects how the financial position reads. This item is about presentation: liability or asset, and when to offset."},
 {"type":"table","title":"Three presentation rules","head":["Rule","Meaning"],"rows":[
  ["Classification","Liability or asset, not netted into the base"],
  ["Offset","Conditional, not automatic"],
  ["Disclosure","Components and causes"]]},
 {"type":"note","t":"The rule: deferred tax is neither deducted from nor added to the tax base. Deducting it from the tax due confuses accounting with the legal liability."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"العرض يبدأ بتصنيف البنود: التزامات مؤجلة وأصول مؤجلة، ويُقاس كل منها على حدة. والمقاصة مسموحة بشروط (نفس الجهة الضريبية ونفس الأصل الخاضع)، ولا تُفترض."},
 {"type":"table","title":"ما يُفحص","head":["العنصر","الأثر"],"rows":[
  ["تصنيف البند","التزام/أصل"],
  ["المقاصة","شروط متحققة"],
  ["الحركة خلال السنة","إفصاح"],
  ["الأثر على الوعاء","صفر"]]},
 {"type":"p","t":"والخطأ الشائع أن تُستخدم الضريبة المؤجلة لتخفيض الضريبة المستحقة في الإقرار. والصحيح أنها بند محاسبي يُعرض في القوائم، والالتزام القانوني يُحسب من الوعاء والقانون."},
 {"type":"note","t":"وسؤال متكرر: هل تُقاص الضريبة المؤجلة مع الضريبة الجارية؟ بشروط، لا بشكل مطلق — وتُقرأ من المعيار."}],
 "en":[{"type":"p","t":"Presentation starts with classifying the items: deferred liabilities and deferred assets, each measured separately. Offsetting is permitted on conditions (the same tax authority and the same taxable entity) and is not assumed."},
 {"type":"table","title":"What is checked","head":["Element","Effect"],"rows":[
  ["The classification","Liability or asset"],
  ["Offsetting","Conditions met"],
  ["Movement in the year","Disclosure"],
  ["Effect on the tax base","Nil"]]},
 {"type":"p","t":"The common error is using deferred tax to reduce the tax due in the return. It is an accounting item presented in the statements, while the legal liability is computed from the base and the law."},
 {"type":"note","t":"A recurring question: may deferred tax be offset against current tax? On conditions, not absolutely - and that is read from the standard."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: التزام مؤجل افتتاحي ٢٠٠٬٠٠٠، وأصل مؤجل ٨٠٬٠٠٠، وحركة السنة زيادة في الالتزام ١٠٠٬٠٠٠. والضريبة الجارية ٥٠٠٬٠٠٠."},
 {"type":"calc","title":"العرض في القوائم","lines":[
  ["التزام مؤجل افتتاحي","٢٠٠٬٠٠٠"],
  ["+ حركة السنة","١٠٠٬٠٠٠"],
  ["الالتزام الختامي","٣٠٠٬٠٠٠"],
  ["الأصل المؤجل","٨٠٬٠٠٠ (بند منفصل)"],
  ["الضريبة الجارية","٥٠٠٬٠٠٠ (بند منفصل)"]]},
 {"type":"p","t":"ولو خُصم الالتزام ٣٠٠٬٠٠٠ من الضريبة الجارية في الإقرار، لصار المستحق ٢٠٠٬٠٠٠ — أي تخفيض ٣٠٠٬٠٠٠ بلا سند قانوني."},
 {"type":"calc","title":"أثر الخلط","lines":[
  ["الضريبة الجارية الصحيحة","٥٠٠٬٠٠٠"],
  ["لو خُصم الالتزام المؤجل","٢٠٠٬٠٠٠"],
  ["الفرق","٣٠٠٬٠٠٠"],
  ["الصواب","عرض منفصل"],
  ["القاعدة","المؤجلة لا تخفض الوعاء"]]},
 {"type":"note","t":"القراءة: ٥٠٠٬٠٠٠ مستحقة قانونًا، والـ٣٠٠٬٠٠٠ التزام محاسبي يُعرض في القوائم. والخلط بينهما هو أخطر خطأ في هذا البند."}],
 "en":[{"type":"p","t":"An illustrative example: an opening deferred liability of 200,000, a deferred asset of 80,000, and a movement in the year adding 100,000 to the liability. Current tax is 500,000."},
 {"type":"calc","title":"Presentation in the statements","lines":[
  ["Opening deferred liability","200,000"],
  ["+ Movement in the year","100,000"],
  ["Closing liability","300,000"],
  ["The deferred asset","80,000 (a separate caption)"],
  ["Current tax","500,000 (a separate caption)"]]},
 {"type":"p","t":"Deducting the 300,000 liability from current tax in the return would leave 200,000 due - a 300,000 reduction with no legal basis."},
 {"type":"calc","title":"The effect of mixing","lines":[
  ["The correct current tax","500,000"],
  ["If the deferred liability is deducted","200,000"],
  ["The difference","300,000"],
  ["The right approach","Separate presentation"],
  ["The rule","Deferred tax does not reduce the base"]]},
 {"type":"note","t":"The reading: 500,000 is legally due and the 300,000 is an accounting liability presented in the statements. Confusing them is the most serious error in this item."}]})

pg('es2-73',"عرض الضريبة المؤجلة في الإقرار والقوائم","التصنيف، وشروط المقاصة، والإفصاح",
 "Presenting deferred tax in the return and the statements","Classification, the conditions for offsetting, and disclosure",
 [{"t":"التصنيف","kids":["التزام","أصل"]},{"t":"المقاصة","kids":["شروط","لا تلقائي"]},{"t":"الإفصاح","kids":["حركة","سبب"]}],
 [{"t":"Classification","kids":["Liability","Asset"]},{"t":"Offset","kids":["Conditions","Not automatic"]},{"t":"Disclosure","kids":["Movement","Cause"]}],
 S,
 [{"q":"الضريبة المؤجلة مكانها:","opts":["القوائم","الوعاء الضريبي","الخصم من المستحق","لا مكان"],"a":0,"why":"بند محاسبي."},
  {"q":"٢٠٠٬٠٠٠ + ١٠٠٬٠٠٠ يساوي:","opts":["٣٠٠٬٠٠٠","٢٥٠٬٠٠٠","١٠٠٬٠٠٠","٤٠٠٬٠٠٠"],"a":0,"why":"الالتزام الختامي."},
  {"q":"٥٠٠٬٠٠٠ − ٣٠٠٬٠٠٠ يساوي:","opts":["٢٠٠٬٠٠٠","٣٠٠٬٠٠٠","٨٠٠٬٠٠٠","٥٠٠٬٠٠٠"],"a":0,"why":"لو خُصم خطأً."},
  {"q":"الفرق الناتج عن الخلط:","opts":["٣٠٠٬٠٠٠","٢٠٠٬٠٠٠","٨٠٬٠٠٠","صفر"],"a":0,"why":"قيمة الالتزام."},
  {"q":"المقاصة:","opts":["بشروط","دائمًا","أبدًا","بالتقدير"],"a":0,"why":"شروط المعيار."},
  {"q":"الأصل المؤجل يُعرض:","opts":["منفصلًا","مخصومًا من الالتزام دائمًا","داخل الوعاء","لا يُعرض"],"a":0,"why":"تصنيف منفصل."},
  {"q":"الضريبة المؤجلة تخفض الوعاء:","opts":["لا","نعم","أحيانًا","بضعفها"],"a":0,"why":"ليست بندًا ضريبيًا حاكمًا."},
  {"q":"الإفصاح يشمل:","opts":["حركة السنة وأسبابها","الرقم فقط","لا شيء","السعر فقط"],"a":0,"why":"قابلية الفهم."}],
 [{"q":"Deferred tax belongs in:","opts":["The statements","The tax base","A deduction from the amount due","Nowhere"],"a":0,"why":"An accounting item."},
  {"q":"200,000 + 100,000 equals:","opts":["300,000","250,000","100,000","400,000"],"a":0,"why":"The closing liability."},
  {"q":"500,000 - 300,000 equals:","opts":["200,000","300,000","800,000","500,000"],"a":0,"why":"If wrongly deducted."},
  {"q":"The difference from mixing is:","opts":["300,000","200,000","80,000","Nil"],"a":0,"why":"The liability amount."},
  {"q":"Offsetting is:","opts":["Conditional","Always","Never","A judgement"],"a":0,"why":"The standard's conditions."},
  {"q":"A deferred asset is presented:","opts":["Separately","Always netted against the liability","Inside the base","Not at all"],"a":0,"why":"Separate classification."},
  {"q":"Deferred tax reduces the base:","opts":["No","Yes","Sometimes","At double"],"a":0,"why":"It does not govern the base."},
  {"q":"Disclosure includes:","opts":["The movement and its causes","The number only","Nothing","The rate only"],"a":0,"why":"Understandability."}],
 BASE_AR%("الجزء الثالث","٣","عرض الضريبة المؤجلة في الإقرار الضريبي والقوائم"),
 BASE_EN%("part three","3","presenting deferred tax in the tax return and the statements"))
