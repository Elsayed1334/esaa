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
 {"type":"p","t":"لما شركة تحقق ربحًا في الخارج، قد يُفرض عليه ضريبة هناك، وتُفرض عليه أيضًا في مصر. الازدواج يعني فرض الضريبة مرتين على نفس الربح، والقانون يعطي آلية لتخفيفه: خصم أو إعفاء بحسب النص."},
 {"type":"table","title":"ثلاث حالات","head":["الحالة","المعالجة"],"rows":[
  ["ربح بالخارج وضريبة هناك","تخفيف ازدواج"],
  ["خسارة بالخارج","معالجة خاصة"],
  ["ربح بالخارج بلا ضريبة هناك","يخضع محليًا"]]},
 {"type":"note","t":"قاعدة: الخسارة في الخارج ليست «مصروفًا» بلا حدود؛ لها نص، وقد تُرحّل أو تُستبعد بحسب ما يقرره. وتطبيق قاعدة الربح على الخسارة خطأ متكرر."}],
 "en":[{"type":"p","t":"When a company earns profit abroad it may be taxed there and again in Egypt. Double taxation means the same profit taxed twice, and the law provides relief: a credit or an exemption depending on the text."},
 {"type":"table","title":"Three cases","head":["Case","Treatment"],"rows":[
  ["Profit abroad with foreign tax","Relief from double taxation"],
  ["A loss abroad","A specific treatment"],
  ["Profit abroad with no foreign tax","Taxable locally"]]},
 {"type":"note","t":"The rule: a loss abroad is not an expense without limit; it has its own text and may be carried or excluded. Applying the profit rule to a loss is a repeated error."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"آلية الخصم تعني: تُحسب الضريبة المصرية على الربح العالمي، ثم يُخصم منها ما سُدد بالخارج، بحد أقصى هو الضريبة المستحقة محليًا على ذلك الربح. فلا ينتج عن الخصم استرداد، ولا تخفيض لضريبة نشاط محلي."},
 {"type":"table","title":"حدود الخصم","head":["الحالة","النتيجة"],"rows":[
  ["الضريبة الأجنبية أقل","يُخصم كاملها"],
  ["الضريبة الأجنبية أعلى","يُخصم بحد الضريبة المحلية"],
  ["لا ضريبة أجنبية","لا خصم"],
  ["خسارة بالخارج","بحسب نصها"]]},
 {"type":"p","t":"والتوثيق هنا أهم من الحساب: شهادة سداد الضريبة الأجنبية، وإقرار الخارج، وترجمة معتمدة عند الحاجة. وبلا مستند، لا خصم — ولو كان السداد حقيقيًا."},
 {"type":"note","t":"وسؤال متكرر: هل يُخصم الفرق إذا كانت الضريبة الأجنبية أعلى؟ لا؛ الحد هو الضريبة المحلية، والباقي لا يُرحّل ولا يُسترد إلا بنص."}],
 "en":[{"type":"p","t":"The credit works like this: Egyptian tax is computed on worldwide profit, then the tax paid abroad is credited against it, capped at the Egyptian tax due on that profit. So a credit never produces a refund or reduces tax on local activity."},
 {"type":"table","title":"The limits of the credit","head":["Case","Result"],"rows":[
  ["Foreign tax is lower","Credited in full"],
  ["Foreign tax is higher","Credited up to the local tax"],
  ["No foreign tax","No credit"],
  ["A loss abroad","Per its own text"]]},
 {"type":"p","t":"Documentation matters more than the arithmetic here: the foreign tax payment certificate, the foreign return and a certified translation where needed. Without documents there is no credit, even where payment was real."},
 {"type":"note","t":"A recurring question: is the excess credited where foreign tax is higher? No; the cap is the local tax, and the excess is neither carried nor refunded without a text."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: ربح فرع بالخارج ٢٬٠٠٠٬٠٠٠ سُددت عليه ضريبة أجنبية ٣٠٠٬٠٠٠، والضريبة المحلية على هذا الربح ٢٢٫٥٪ = ٤٥٠٬٠٠٠."},
 {"type":"calc","title":"الخصم في الحد","lines":[
  ["الربح الأجنبي","٢٬٠٠٠٬٠٠٠"],
  ["الضريبة المحلية عليه ٢٢٫٥٪","٤٥٠٬٠٠٠"],
  ["الضريبة الأجنبية المسددة","٣٠٠٬٠٠٠"],
  ["الخصم المسموح","٣٠٠٬٠٠٠ (أقل من الحد)"],
  ["الصافي المستحق محليًا","١٥٠٬٠٠٠"]]},
 {"type":"p","t":"ولو كانت الضريبة الأجنبية ٦٠٠٬٠٠٠، فالخصم يُحد بـ ٤٥٠٬٠٠٠ فقط، ويصبح المستحق محليًا صفرًا، والفرق ١٥٠٬٠٠٠ لا يُسترد ولا يُرحّل بلا نص."},
 {"type":"calc","title":"الحالة المعاكسة","lines":[
  ["الضريبة الأجنبية","٦٠٠٬٠٠٠"],
  ["الحد المحلي","٤٥٠٬٠٠٠"],
  ["الخصم المسموح","٤٥٠٬٠٠٠"],
  ["المستحق محليًا","صفر"],
  ["الفرق غير المسترد","١٥٠٬٠٠٠"]]},
 {"type":"note","t":"القراءة: ١٥٠٬٠٠٠ مستحقة في الحالة الأولى، وصفر في الثانية، والفرق في الحالة الثانية يضيع بلا نص. والسعر الحقيقي يُقرأ من القانون."}],
 "en":[{"type":"p","t":"An illustrative example: foreign branch profit of 2,000,000 taxed abroad by 300,000, with local tax on that profit at 22.5% = 450,000."},
 {"type":"calc","title":"The credit within the cap","lines":[
  ["The foreign profit","2,000,000"],
  ["Local tax on it at 22.5%","450,000"],
  ["Foreign tax paid","300,000"],
  ["Credit allowed","300,000 (below the cap)"],
  ["Net due locally","150,000"]]},
 {"type":"p","t":"Had the foreign tax been 600,000, the credit would be capped at 450,000, the local amount due would be nil, and the 150,000 excess would be neither refunded nor carried without a text."},
 {"type":"calc","title":"The reverse case","lines":[
  ["Foreign tax","600,000"],
  ["The local cap","450,000"],
  ["Credit allowed","450,000"],
  ["Due locally","Nil"],
  ["The unrelieved excess","150,000"]]},
 {"type":"note","t":"The reading: 150,000 due in the first case and nil in the second, with the excess in the second lost absent a text. The real rate is read from the law."}]})

pg('es2-66',"الازدواج الضريبي والخسائر بالخارج","الخصم وحدوده، وتوثيق السداد، والخسارة",
 "Double taxation and losses abroad","The credit and its cap, evidencing payment, and the loss",
 [{"t":"الازدواج","kids":["ربح خارجي","ضريبة أجنبية"]},{"t":"الخصم","kids":["حد محلي","مستند"]},{"t":"الخسارة","kids":["نص خاص","ترحيل"]}],
 [{"t":"Double taxation","kids":["Foreign profit","Foreign tax"]},{"t":"The credit","kids":["Local cap","Evidence"]},{"t":"The loss","kids":["Own text","Carry"]}],
 S,
 [{"q":"الخصم يُحد بـ:","opts":["الضريبة المحلية","الضريبة الأجنبية","الإيراد","رأس المال"],"a":0,"why":"حد الخصم."},
  {"q":"٢٬٠٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["٤٥٠٬٠٠٠","٣٠٠٬٠٠٠","٦٠٠٬٠٠٠","٢٢٥٬٠٠٠"],"a":0,"why":"الضريبة المحلية."},
  {"q":"٤٥٠٬٠٠٠ − ٣٠٠٬٠٠٠ يساوي:","opts":["١٥٠٬٠٠٠","٢٥٠٬٠٠٠","١٠٠٬٠٠٠","صفر"],"a":0,"why":"المستحق."},
  {"q":"لو الضريبة الأجنبية ٦٠٠٬٠٠٠ فالخصم:","opts":["٤٥٠٬٠٠٠","٦٠٠٬٠٠٠","١٥٠٬٠٠٠","صفر"],"a":0,"why":"الحد المحلي."},
  {"q":"الفرق غير المسترد في الحالة الثانية:","opts":["١٥٠٬٠٠٠","٤٥٠٬٠٠٠","٦٠٠٬٠٠٠","صفر"],"a":0,"why":"٦٠٠ − ٤٥٠."},
  {"q":"بلا مستند سداد:","opts":["لا خصم","خصم كامل","خصم نصف","تقدير"],"a":0,"why":"الإثبات شرط."},
  {"q":"الخسارة بالخارج:","opts":["لها نص خاص","مصروف بلا حد","تُهمل","تُضاعف"],"a":0,"why":"لا تُقاس بقاعدة الربح."},
  {"q":"الخصم ينتج استردادًا:","opts":["لا","نعم","أحيانًا","دائمًا"],"a":0,"why":"لا استرداد."}],
 [{"q":"The credit is capped at:","opts":["The local tax","The foreign tax","Revenue","Capital"],"a":0,"why":"The cap."},
  {"q":"2,000,000 x 22.5% equals:","opts":["450,000","300,000","600,000","225,000"],"a":0,"why":"Local tax."},
  {"q":"450,000 - 300,000 equals:","opts":["150,000","250,000","100,000","Nil"],"a":0,"why":"Amount due."},
  {"q":"With foreign tax of 600,000 the credit is:","opts":["450,000","600,000","150,000","Nil"],"a":0,"why":"The local cap."},
  {"q":"The unrelieved excess in the second case is:","opts":["150,000","450,000","600,000","Nil"],"a":0,"why":"600 minus 450."},
  {"q":"Without evidence of payment:","opts":["No credit","Full credit","Half credit","An estimate"],"a":0,"why":"Evidence is a condition."},
  {"q":"A loss abroad:","opts":["Has its own text","Is an unlimited expense","Is ignored","Is doubled"],"a":0,"why":"The profit rule does not apply."},
  {"q":"A credit produces a refund:","opts":["No","Yes","Sometimes","Always"],"a":0,"why":"No refund."}],
 BASE_AR%("الجزء الأول","٥","معالجة الازدواج الضريبي على إيرادات وأرباح الأنشطة المحققة بالخارج، وحالة تحقق خسائر بالخارج"),
 BASE_EN%("part one","5","relief from double taxation on income and profits earned abroad, and losses incurred abroad"))
