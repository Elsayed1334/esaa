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
 {"type":"p","t":"في المحاسبة بعض المبالغ لا تمر بقائمة الدخل: تُسجل مباشرة في حقوق الملكية أو ضمن الدخل الشامل. والسؤال الضريبي: هل تعفى لأنها لم تدخل الربح، أم تُضاف للوعاء لأنها دخل تحقق فعلًا؟"},
 {"type":"table","title":"حالتان","head":["الحالة","السؤال"],"rows":[
  ["بند في الدخل الشامل","يُضاف للوعاء أم لا؟"],
  ["بند في حقوق الملكية","معالجته بحسب النص"],
  ["فرق ترجمة","يُقرأ حكمه"],
  ["إعادة تقييم","بحسب النص"]]},
 {"type":"note","t":"قاعدة: مكان البند في القوائم لا يحدد معالجته الضريبية. المعيار يعرض، والقانون يفرض، وقد يختلفان."}],
 "en":[{"type":"p","t":"In accounting some amounts never pass through the income statement: they go straight to equity or into other comprehensive income. The tax question: are they exempt because they never entered profit, or added to the base because income was in fact realised?"},
 {"type":"table","title":"Two cases","head":["Case","The question"],"rows":[
  ["An item in other comprehensive income","Added to the base or not?"],
  ["An item in equity","Its treatment per the text"],
  ["A translation difference","Its rule is read"],
  ["A revaluation","Per the text"]]},
 {"type":"note","t":"The rule: where an item sits in the statements does not decide its tax treatment. The standard presents; the law charges; the two may differ."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"قرار وزير المالية ١٧٢ لسنة ٢٠١٥ ومعيار المحاسبة ٢٤ نظّما معالجة المبالغ التي تُعالج خارج قائمة الدخل. والتطبيق يبدأ بجرد هذه المبالغ من قائمة الدخل الشامل والتغير في حقوق الملكية، ثم تكييف كل بند."},
 {"type":"table","title":"من الجرد إلى التكييف","head":["الخطوة","ما يُفعل"],"rows":[
  ["١","جرد بنود الدخل الشامل"],
  ["٢","تكييف كل بند"],
  ["٣","تحديد الإضافة أو الخصم"],
  ["٤","الإفصاح في الإقرار"]]},
 {"type":"p","t":"والأثر العملي: بند قد يُعفى لأنه لم يتحقق (كفرق إعادة تقييم غير محقق)، وبند آخر يُضاف لأنه دخل تحقق ولو لم يمر بالربح. والخلط بين الحالتين ينتج وعاءً ناقصًا أو مضاعفًا."},
 {"type":"note","t":"وسؤال متكرر: هل يُضاف كل بند في الدخل الشامل؟ لا؛ التكييف لكل بند على حدة، وليس الحكم واحدًا لكل ما هو خارج قائمة الدخل."}],
 "en":[{"type":"p","t":"Minister of Finance Decree 172 of 2015 and accounting standard 24 set the treatment of amounts dealt with outside the income statement. Application starts by listing them from other comprehensive income and the statement of changes in equity, then classifying each."},
 {"type":"table","title":"From listing to classification","head":["Step","What is done"],"rows":[
  ["1","List the other comprehensive income items"],
  ["2","Classify each item"],
  ["3","Decide whether it is added or deducted"],
  ["4","Disclose in the return"]]},
 {"type":"p","t":"The practical effect: one item may be exempt because it is unrealised (an unrealised revaluation difference) while another is added because income was realised even though it never passed through profit. Mixing the two produces a base that is either short or doubled."},
 {"type":"note","t":"A recurring question: is every item in other comprehensive income added? No; each is classified on its own, and there is no single rule for everything outside the income statement."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: ربح محاسبي ٤٬٠٠٠٬٠٠٠، فرق إعادة تقييم غير محقق ٨٠٠٬٠٠٠ في الدخل الشامل، ومبلغ ٢٠٠٬٠٠٠ دخل تحقق سُجل خارج قائمة الدخل ويُضاف للوعاء."},
 {"type":"calc","title":"الوعاء بعد التكييف","lines":[
  ["الربح المحاسبي","٤٬٠٠٠٬٠٠٠"],
  ["+ دخل تحقق سُجل خارج القائمة","٢٠٠٬٠٠٠"],
  ["فرق إعادة التقييم غير المحقق","لا يُضاف"],
  ["الوعاء","٤٬٢٠٠٬٠٠٠"],
  ["الضريبة ٢٢٫٥٪","٩٤٥٬٠٠٠"]]},
 {"type":"p","t":"ولو أُضيف فرق إعادة التقييم ٨٠٠٬٠٠٠ خطأً، لصار الوعاء ٥٬٠٠٠٬٠٠٠ والضريبة ١٬١٢٥٬٠٠٠ — أي ١٨٠٬٠٠٠ زيادة على دخل لم يتحقق."},
 {"type":"calc","title":"أثر الإضافة الخاطئة","lines":[
  ["الوعاء الصحيح","٤٬٢٠٠٬٠٠٠"],
  ["الوعاء لو أُضيف غير المحقق","٥٬٠٠٠٬٠٠٠"],
  ["الضريبة الصحيحة","٩٤٥٬٠٠٠"],
  ["الضريبة الخاطئة","١٬١٢٥٬٠٠٠"],
  ["الفرق","١٨٠٬٠٠٠"]]},
 {"type":"note","t":"القراءة: ٩٤٥٬٠٠٠ هي الضريبة الصحيحة في المثال، والزيادة ١٨٠٬٠٠٠ ناتجة عن فرض ضريبة على دخل لم يتحقق. والقرار ١٧٢ ومعيار ٢٤ يُقرآن في تفاصيلهما."}],
 "en":[{"type":"p","t":"An illustrative example: accounting profit of 4,000,000, an unrealised revaluation difference of 800,000 in other comprehensive income, and 200,000 of realised income recorded outside the income statement that is added to the base."},
 {"type":"calc","title":"The base after classification","lines":[
  ["Accounting profit","4,000,000"],
  ["+ Realised income recorded outside profit","200,000"],
  ["The unrealised revaluation difference","Not added"],
  ["The base","4,200,000"],
  ["Tax at 22.5%","945,000"]]},
 {"type":"p","t":"Adding the 800,000 revaluation difference would give a base of 5,000,000 and tax of 1,125,000 - 180,000 too much on income that was never realised."},
 {"type":"calc","title":"The effect of the wrong addition","lines":[
  ["The correct base","4,200,000"],
  ["The base with the unrealised item added","5,000,000"],
  ["The correct tax","945,000"],
  ["The wrong tax","1,125,000"],
  ["The difference","180,000"]]},
 {"type":"note","t":"The reading: 945,000 is the correct tax in the example, and the 180,000 comes from charging tax on income never realised. Decree 172 and standard 24 are read in their detail."}]})

pg('es2-67',"المبالغ المعالجة خارج قائمة الدخل","الدخل الشامل، وحقوق الملكية، وقرار ١٧٢",
 "Amounts dealt with outside the income statement","Other comprehensive income, equity, and Decree 172",
 [{"t":"المصدر","kids":["دخل شامل","حقوق ملكية"]},{"t":"التكييف","kids":["محقق","غير محقق"]},{"t":"الأثر","kids":["إضافة","خصم"]}],
 [{"t":"The source","kids":["OCI","Equity"]},{"t":"Classification","kids":["Realised","Unrealised"]},{"t":"Effect","kids":["Add","Deduct"]}],
 S,
 [{"q":"مكان البند في القوائم:","opts":["لا يحدد المعالجة الضريبية","يحددها","يمنعها","يكفي"],"a":0,"why":"المعيار يعرض والقانون يفرض."},
  {"q":"٤٬٠٠٠٬٠٠٠ + ٢٠٠٬٠٠٠ يساوي:","opts":["٤٬٢٠٠٬٠٠٠","٤٬٨٠٠٬٠٠٠","٣٬٨٠٠٬٠٠٠","٥٬٠٠٠٬٠٠٠"],"a":0,"why":"الوعاء."},
  {"q":"٤٬٢٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["٩٤٥٬٠٠٠","٩٠٠٬٠٠٠","١٬١٢٥٬٠٠٠","٨٥٠٬٠٠٠"],"a":0,"why":"الضريبة."},
  {"q":"٥٬٠٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["١٬١٢٥٬٠٠٠","٩٤٥٬٠٠٠","١٬٠٠٠٬٠٠٠","٨٨٠٬٠٠٠"],"a":0,"why":"الوعاء الخاطئ."},
  {"q":"فرق إعادة التقييم غير المحقق:","opts":["لا يُضاف","يُضاف","يُضاعف","يُخصم مرتين"],"a":0,"why":"لم يتحقق."},
  {"q":"الدخل المحقق المسجل خارج القائمة:","opts":["يُضاف","لا يُضاف","يُهمل","يُرحّل"],"a":0,"why":"تحقق فعلًا."},
  {"q":"كل بند خارج القائمة:","opts":["يُكيَّف على حدة","حكم واحد للكل","يُعفى","يُضاف"],"a":0,"why":"تكييف فردي."},
  {"q":"الفرق ١٨٠٬٠٠٠ نتيجة:","opts":["ضريبة على غير المحقق","خطأ حسابي","سعر أعلى","إعفاء"],"a":0,"why":"تكييف خاطئ."}],
 [{"q":"Where an item sits in the statements:","opts":["Does not decide its tax treatment","Decides it","Prevents it","Is enough"],"a":0,"why":"The standard presents, the law charges."},
  {"q":"4,000,000 + 200,000 equals:","opts":["4,200,000","4,800,000","3,800,000","5,000,000"],"a":0,"why":"The base."},
  {"q":"4,200,000 x 22.5% equals:","opts":["945,000","900,000","1,125,000","850,000"],"a":0,"why":"The tax."},
  {"q":"5,000,000 x 22.5% equals:","opts":["1,125,000","945,000","1,000,000","880,000"],"a":0,"why":"The wrong base."},
  {"q":"An unrealised revaluation difference:","opts":["Is not added","Is added","Is doubled","Is deducted twice"],"a":0,"why":"It is unrealised."},
  {"q":"Realised income recorded outside profit:","opts":["Is added","Is not added","Is ignored","Is carried"],"a":0,"why":"It was realised."},
  {"q":"Every item outside the income statement:","opts":["Is classified on its own","Takes one rule","Is exempt","Is added"],"a":0,"why":"Individual classification."},
  {"q":"The 180,000 difference results from:","opts":["Taxing the unrealised","An arithmetic error","A higher rate","An exemption"],"a":0,"why":"Wrong classification."}],
 BASE_AR%("الجزء الأول","٧","المعالجة الضريبية للمبالغ المعالجة خارج قائمة الدخل وفق المعايير المحاسبية وقرار ١٧٢ لسنة ٢٠١٥"),
 BASE_EN%("part one","7","the tax treatment of amounts dealt with outside the income statement, and Decree 172 of 2015"))
