# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page
CR_AR="المستوى النهائي · الضرائب"; CR_EN="Final level · Taxation"
CH=[["الفكرة ببساطة","The idea"],["التفصيل","The detail"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]]
SRC_AR="منهج ESAA الرسمي — المستوى النهائي، مادة الضرائب، الجزء الأول، البند %s: «%s». الشرح والأمثلة والأسئلة من تأليفنا. النصوص القانونية والسعر المقرر يُقرآن من مصدرهما الرسمي: https://eta.gov.eg/ar/home — ولا ننقل نصوص القانون هنا."
SRC_EN="Official ESAA syllabus, final level, taxation, part one, item %s: %s. Explanations, examples and questions are ours. The legal text and the applicable rate are read from the official source: https://eta.gov.eg/ar/home - we do not reproduce the law's text here."
def pg(slug,t_ar,sub_ar,t_en,sub_en,tree_ar,tree_en,secs,mcq_ar,mcq_en,item_ar,item_en):
    import json
    data={"crumb_ar":CR_AR,"crumb_en":CR_EN,"chips":CH,"sections":secs,
      "ar":{"title":t_ar,"sub":sub_ar,"tree":tree_ar,"mcq":mcq_ar},
      "en":{"title":t_en,"sub":sub_en,"tree":tree_en,"mcq":mcq_en},
      "source_ar":SRC_AR%(item_ar[0],item_ar[1]),"source_en":SRC_EN%(item_en[0],item_en[1]),"slug":slug}
    p=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug+'.json')
    json.dump(data,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p,os.path.getsize(p))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"لما شركة تغيّر شكلها القانوني (تضامن تصبح مساهمة مثلًا)، أصولها ما اتغيرتش لكن قيمتها في الدفاتر القديمة بقت قديمة. إعادة التقييم بتقرّب الدفاتر من القيمة الحالية، والسؤال الضريبي: الفرق بين الدفترية والقيمة الجديدة هل يُفرض عليه ضريبة، أم يُعالج كتعديل للأساس فقط؟"},
 {"type":"table","title":"سؤالان منفصلان","head":["السؤال","الأثر"],"rows":[
  ["هل الفرق دخل خاضع؟","يُحدد بنص القانون"],
  ["ما الأساس الجديد للإهلاك؟","القيمة بعد إعادة التقييم"],
  ["هل يتغير الوعاء؟","بحسب المعالجة القانونية"],
  ["هل يُفصح في القوائم؟","نعم، مع بيان الأساس"]]},
 {"type":"note","t":"قاعدة: إعادة التقييم المحاسبية وإعادة التقييم الضريبية ليستا شيئًا واحدًا. القوائم تعرض القيمة الجديدة، والوعاء الضريبي يتبع نص القانون لا المعيار."}],
 "en":[{"type":"p","t":"When a company changes its legal form (a partnership becoming a company, for instance), its assets have not changed but their book values are now old. A revaluation brings the books closer to current value, and the tax question is whether the difference between book value and the new value is taxed, or only adjusts the basis."},
 {"type":"table","title":"Two separate questions","head":["Question","The effect"],"rows":[
  ["Is the difference taxable income?","Determined by the legal text"],
  ["What is the new depreciation basis?","The revalued amount"],
  ["Does the tax base change?","Per the legal treatment"],
  ["Is it disclosed in the statements?","Yes, with the basis stated"]]},
 {"type":"note","t":"The rule: an accounting revaluation and a tax revaluation are not the same thing. The statements show the new value; the tax base follows the law, not the standard."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"التغيير في الشكل القانوني لا يخلق أصلًا جديدًا، فالتكلفة التاريخية موجودة، لكن الشكل الجديد قد يُلزم بإعادة تقييم. والمعالجة الضريبية للفرق تُقرأ من نص القانون: هل يُعتبر ربمًا محققًا في تاريخ التحول، أم يُرحّل حتى البيع أو الاستخدام؟"},
 {"type":"table","title":"ما يتغير وما لا يتغير","head":["البند","المعالجة"],"rows":[
  ["الأصل نفسه","يبقى، لا يُستبدل"],
  ["التكلفة التاريخية","مرجع للفرق"],
  ["الأساس الضريبي","القيمة بعد إعادة التقييم"],
  ["الإهلاك التالي","يُحسب على الأساس الجديد"],
  ["الفرق","بحسب نص القانون"]]},
 {"type":"p","t":"ومن الناحية العملية، يُوثّق التحول بمستندات: قرار التحول، تقييم معتمد، وأساس الإهلاك الجديد، وإقرار ضريبي يوضح المعالجة. بلا هذا التوثيق يتحول الفرق إلى نزاع عند الفحص."},
 {"type":"note","t":"وسؤال متكرر: هل يُعاد حساب الإهلاك السابق؟ لا. إعادة التقييم تؤثر في الإهلاك من تاريخها، لا في سنوات سابقة."}],
 "en":[{"type":"p","t":"A change of legal form does not create a new asset: the historical cost exists, but the new form may require a revaluation. The tax treatment of the difference is read from the law: is it treated as realised at the date of conversion, or deferred until sale or use?"},
 {"type":"table","title":"What changes and what does not","head":["Item","Treatment"],"rows":[
  ["The asset itself","Stays; it is not replaced"],
  ["Historical cost","The reference for the difference"],
  ["The tax basis","The revalued amount"],
  ["Subsequent depreciation","On the new basis"],
  ["The difference","Per the legal text"]]},
 {"type":"p","t":"In practice the conversion is documented: the conversion resolution, an approved valuation, the new depreciation basis, and a tax return that states the treatment. Without that documentation the difference becomes a dispute on examination."},
 {"type":"note","t":"A recurring question: is earlier depreciation recomputed? No. A revaluation affects depreciation from its own date, not earlier years."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: شركة تضامن تحولت إلى شركة مساهمة. أصل تكلفته ٦٠٠٬٠٠٠، مجمع إهلاكه ١٠٠٬٠٠٠، قيمته السوقية المعتمدة ٩٠٠٬٠٠٠."},
 {"type":"calc","title":"من الدفترية إلى القيمة المعتمدة","lines":[
  ["التكلفة","٦٠٠٬٠٠٠"],
  ["مجمع الإهلاك","(١٠٠٬٠٠٠)"],
  ["القيمة الدفترية","٥٠٠٬٠٠٠"],
  ["القيمة السوقية المعتمدة","٩٠٠٬٠٠٠"],
  ["فرق إعادة التقييم","٤٠٠٬٠٠٠"],
  ["الأساس الجديد للإهلاك","٩٠٠٬٠٠٠"]]},
 {"type":"p","t":"ولو كان العمر المتبقي ٥ سنوات، فالإهلاك السنوي بعد التحول = ٩٠٠٬٠٠٠ ÷ ٥ = ١٨٠٬٠٠٠ بدلًا من ١٠٠٬٠٠٠ قبل التحول (٥٠٠٬٠٠٠ ÷ ٥)."},
 {"type":"calc","title":"أثر الأساس الجديد","lines":[
  ["الإهلاك قبل التحول","١٠٠٬٠٠٠ سنويًا"],
  ["الإهلاك بعده","١٨٠٬٠٠٠ سنويًا"],
  ["الفرق السنوي","+٨٠٬٠٠٠ مصروفًا"],
  ["أثر على الوعاء","(٨٠٬٠٠٠) سنويًا إن كان الإهلاك مُعتمدًا"],
  ["المعالجة الضريبية للفرق ٤٠٠٬٠٠٠","تُقرأ من نص القانون"]]},
 {"type":"note","t":"القراءة: إعادة التقييم غيّرت الأساس فزاد الإهلاك ٨٠٬٠٠٠ سنويًا، أما الفرق ٤٠٠٬٠٠٠ نفسه فمعالجته الضريبية ليست من المعيار بل من القانون — ومن هنا يبدأ معظم الخطأ في الامتحان."}],
 "en":[{"type":"p","t":"An illustrative example: a partnership converted into a joint stock company. An asset costs 600,000, its accumulated depreciation is 100,000 and its approved market value is 900,000."},
 {"type":"calc","title":"From book value to the approved value","lines":[
  ["Cost","600,000"],
  ["Accumulated depreciation","(100,000)"],
  ["Carrying amount","500,000"],
  ["Approved market value","900,000"],
  ["The revaluation difference","400,000"],
  ["The new depreciation basis","900,000"]]},
 {"type":"p","t":"With five years remaining, annual depreciation after conversion is 900,000 / 5 = 180,000 rather than 100,000 before it (500,000 / 5)."},
 {"type":"calc","title":"The effect of the new basis","lines":[
  ["Depreciation before","100,000 a year"],
  ["Depreciation after","180,000 a year"],
  ["The annual difference","+80,000 of expense"],
  ["Effect on the tax base","(80,000) a year where depreciation is allowed"],
  ["Tax treatment of the 400,000","Read from the legal text"]]},
 {"type":"note","t":"The reading: the revaluation changed the basis, lifting depreciation by 80,000 a year, while the tax treatment of the 400,000 itself comes from the law, not the standard - which is where most exam errors start."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الحالة","القرار"],"rows":[
  ["تحول الشكل","إعادة تقييم جوازًا أو إلزامًا"],
  ["الفرق","معالجته من القانون"],
  ["الإهلاك التالي","على الأساس الجديد"],
  ["السنوات السابقة","لا يُعاد حسابها"],
  ["التوثيق","قرار وتقييم وإقرار"]]},
 {"type":"p","t":"واحفظ الفصل بين السؤال المحاسبي (كيف تُعرض القيمة؟) والسؤال الضريبي (هل الفرق خاضع؟). الخلط بينهما هو أكثر ما يُخطئ فيه الدارسون في هذا البند."}],
 "en":[{"type":"table","title":"What is examined","head":["Case","The answer"],"rows":[
  ["A change of form","A revaluation, permitted or required"],
  ["The difference","Treated per the law"],
  ["Subsequent depreciation","On the new basis"],
  ["Earlier years","Not recomputed"],
  ["Documentation","Resolution, valuation and return"]]},
 {"type":"p","t":"Keep the two questions apart: how the value is presented (accounting) and whether the difference is taxable (tax). Confusing them is the most common error in this item."}]})

pg('es2-53',"إعادة التقييم عند تغيير الشكل القانوني","الفرق بين الدفترية والقيمة المعتمدة، والأساس الجديد للإهلاك",
 "Revaluation on a change of legal form","The difference from book value, and the new depreciation basis",
 [{"t":"التحول","kids":["قرار","تقييم","أساس جديد"]},{"t":"الفرق","kids":["محاسبي","ضريبي"]},{"t":"الأثر","kids":["إهلاك","وعاء"]}],
 [{"t":"Conversion","kids":["Resolution","Valuation","New basis"]},{"t":"The difference","kids":["Accounting","Tax"]},{"t":"Effect","kids":["Depreciation","Tax base"]}],
 S,
 [{"q":"إعادة التقييم تؤثر في الإهلاك:","opts":["من تاريخها","رجعيًا","لا تؤثر","في البيع فقط"],"a":0,"why":"لا يُعاد حساب السابق."},
  {"q":"تكلفة ٦٠٠٬٠٠٠ ومجمع ١٠٠٬٠٠٠ تعني دفترية:","opts":["٥٠٠٬٠٠٠","٦٠٠٬٠٠٠","٧٠٠٬٠٠٠","٤٠٠٬٠٠٠"],"a":0,"why":"٦٠٠ − ١٠٠."},
  {"q":"قيمة معتمدة ٩٠٠٬٠٠٠ ودفترية ٥٠٠٬٠٠٠ تعني فرقًا:","opts":["٤٠٠٬٠٠٠","٣٠٠٬٠٠٠","٥٠٠٬٠٠٠","١٬٤٠٠٬٠٠٠"],"a":0,"why":"٩٠٠ − ٥٠٠."},
  {"q":"إهلاك ٩٠٠٬٠٠٠ على ٥ سنوات:","opts":["١٨٠٬٠٠٠","١٠٠٬٠٠٠","٩٠٬٠٠٠","٢٢٥٬٠٠٠"],"a":0,"why":"٩٠٠ ÷ ٥."},
  {"q":"الفرق السنوي في الإهلاك:","opts":["٨٠٬٠٠٠","١٠٠٬٠٠٠","٤٠٠٬٠٠٠","٥٠٬٠٠٠"],"a":0,"why":"١٨٠ − ١٠٠."},
  {"q":"المعالجة الضريبية للفرق تُحدد:","opts":["بنص القانون","بالمعيار فقط","برأي المراجع","بالسوق"],"a":0,"why":"المعيار ليس حاكمًا هنا."},
  {"q":"الأساس الجديد للإهلاك:","opts":["القيمة بعد إعادة التقييم","التكلفة الأصلية","القيمة السوقية للغير","صفر"],"a":0,"why":"الأساس يتغير."},
  {"q":"التوثيق يشمل:","opts":["قرار وتقييم وإقرار","لا شيء","شهادة فقط","إقرار فقط"],"a":0,"why":"قابلية التحقق."}],
 [{"q":"A revaluation affects depreciation:","opts":["From its own date","Retrospectively","Not at all","Only on sale"],"a":0,"why":"Earlier years are not recomputed."},
  {"q":"Cost 600,000 with 100,000 accumulated gives a carrying amount of:","opts":["500,000","600,000","700,000","400,000"],"a":0,"why":"600 - 100."},
  {"q":"An approved value of 900,000 against 500,000 gives a difference of:","opts":["400,000","300,000","500,000","1,400,000"],"a":0,"why":"900 - 500."},
  {"q":"Depreciation of 900,000 over five years is:","opts":["180,000","100,000","90,000","225,000"],"a":0,"why":"900 / 5."},
  {"q":"The annual depreciation difference is:","opts":["80,000","100,000","400,000","50,000"],"a":0,"why":"180 - 100."},
  {"q":"The tax treatment of the difference is set by:","opts":["The legal text","The standard alone","The auditor's view","The market"],"a":0,"why":"The standard does not govern here."},
  {"q":"The new depreciation basis is:","opts":["The revalued amount","Original cost","A third party's value","Zero"],"a":0,"why":"The basis changes."},
  {"q":"Documentation includes:","opts":["A resolution, a valuation and a return","Nothing","A certificate only","A return only"],"a":0,"why":"Verifiability."}],
 ("٣","الأرباح الناتجة من إعادة التقييم عند تغيير الشكل القانوني"),("3","profits arising on revaluation when the legal form changes"))
