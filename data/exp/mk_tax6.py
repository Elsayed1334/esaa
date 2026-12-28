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
 {"type":"p","t":"قبل أي حساب، لازم تعرف: مين الخاضع؟ وعلى أي أساس؟ ومين المسؤول عن الإقرار؟ البند ده هو بوابة الجزء الأول كله: النطاق والالتزامات الإجرائية ودور المحاسب."},
 {"type":"table","title":"ثلاثة أسئلة","head":["السؤال","الأثر"],"rows":[
  ["هل الشخص خاضع؟","نطاق الضريبة"],
  ["ما الوعاء؟","الربح المعدل"],
  ["من يقدم الإقرار؟","الممول، ودور المحاسب مساعدة"]]},
 {"type":"note","t":"قاعدة: المحاسب يُعد ويُحسب ويساعد، لكن الالتزام القانوني على الممول. من يخلط بين الدورين يفترض مسؤولية ليست له."}],
 "en":[{"type":"p","t":"Before any arithmetic you need three answers: who is taxable? On what basis? And who files? This item is the gateway to the whole of part one: scope, procedural duties and the accountant's role."},
 {"type":"table","title":"Three questions","head":["Question","Effect"],"rows":[
  ["Is the person taxable?","The scope of the tax"],
  ["What is the base?","Adjusted profit"],
  ["Who files?","The taxpayer; the accountant assists"]]},
 {"type":"note","t":"The rule: the accountant prepares, computes and assists, but the legal duty sits with the taxpayer. Confusing the two assumes a liability that is not yours."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"النطاق يحدد أنواع الأشخاص الاعتبارية الخاضعة (شركات الأموال، شركات الأشخاص، الهيئات، وغيرها) والاستثناءات. ثم تأتي الالتزامات: القيد في السجلات، الإقرار في موعده، وسداد الضريبة، والتعاون مع الفحص."},
 {"type":"table","title":"ما يترتب على النطاق","head":["الالتزام","المعنى"],"rows":[
  ["الإمساك بالدفاتر","سجلات منظمة ومحفوظة"],
  ["تقديم الإقرار","في المواعيد المقررة"],
  ["السداد","بحسب النص"],
  ["الفحص","التعاون وتقديم المستندات"]]},
 {"type":"p","t":"وفي حالة عدم تقديم الإقرار أو عدم كفاية المستندات، يُلجأ إلى التقدير. والتقدير ليس عقوبة في أصله، لكنه نتيجة فقدان الأساس الموثق، ولهذا يُعد الإقرار المدعوم أفضل حماية."},
 {"type":"note","t":"وسؤال متكرر: هل التقدير يعني أن الضريبة أعلى دائمًا؟ لا، لكنه يزيل قدرتك على إثبات الرقم الصحيح، فتصبح النتيجة خارج سيطرتك."}],
 "en":[{"type":"p","t":"Scope defines which legal persons are taxable (companies, partnerships, bodies and others) and which are excluded. Duties follow: keeping records, filing on time, paying, and cooperating with an examination."},
 {"type":"table","title":"What scope brings","head":["Duty","Meaning"],"rows":[
  ["Keeping books","Orderly, retained records"],
  ["Filing the return","Within the set deadlines"],
  ["Payment","As the text requires"],
  ["Examination","Cooperation and documents"]]},
 {"type":"p","t":"Where no return is filed or the documents are insufficient, an assessment follows. An assessment is not a penalty in itself; it is the result of losing a documented basis, which is why a supported return is the best protection."},
 {"type":"note","t":"A recurring question: does an assessment always mean more tax? No, but it removes your ability to prove the right figure, so the outcome leaves your control."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: شركة إيرادها ١٠٬٠٠٠٬٠٠٠ ومصروفاتها ٨٬٠٠٠٬٠٠٠، فأساس الربح ٢٬٠٠٠٬٠٠٠، والسعر يُقرأ من القانون (نستخدم ٢٢٫٥٪ للتوضيح)."},
 {"type":"calc","title":"من الربح المحاسبي إلى الوعاء","lines":[
  ["الإيراد","١٠٬٠٠٠٬٠٠٠"],
  ["المصروفات","(٨٬٠٠٠٬٠٠٠)"],
  ["الربح المحاسبي","٢٬٠٠٠٬٠٠٠"],
  ["الوعاء بعد التعديلات (المثال)","٢٬٠٠٠٬٠٠٠"],
  ["الضريبة ٢٢٫٥٪","٤٥٠٬٠٠٠"]]},
 {"type":"p","t":"ولو لم يُقدم إقرار ولم تُقدم مستندات، فقد تُقدّر المصلحة الإيراد أعلى، فترتفع الضريبة بلا أن يكون الربح الحقيقي قد تغيّر — وهذا هو أثر فقدان الأساس الموثق."},
 {"type":"calc","title":"أثر فقدان التوثيق","lines":[
  ["الوعاء الموثق","٢٬٠٠٠٬٠٠٠ → ٤٥٠٬٠٠٠ ضريبة"],
  ["تقدير بإيراد أعلى ١٢٬٠٠٠٬٠٠٠","الوعاء ٤٬٠٠٠٬٠٠٠"],
  ["الضريبة على التقدير ٢٢٫٥٪","٩٠٠٬٠٠٠"],
  ["الفرق","٤٥٠٬٠٠٠"],
  ["السبب","غياب المستند لا غياب الربح"]]},
 {"type":"note","t":"القراءة: ٤٥٠٬٠٠٠ هي الضريبة على الوعاء الموثق، والتقدير ضاعفها في المثال لا لأن النشاط تغيّر بل لأن الأساس لم يُثبت. والسعر الحقيقي يُقرأ من القانون."}],
 "en":[{"type":"p","t":"An illustrative example: a company with revenue of 10,000,000 and expenses of 8,000,000, giving a profit basis of 2,000,000, with the rate read from the law (22.5% used for illustration)."},
 {"type":"calc","title":"From accounting profit to the base","lines":[
  ["Revenue","10,000,000"],
  ["Expenses","(8,000,000)"],
  ["Accounting profit","2,000,000"],
  ["The base after adjustments (example)","2,000,000"],
  ["Tax at 22.5%","450,000"]]},
 {"type":"p","t":"Where no return and no documents are filed, the authority may assess revenue higher, so the tax rises although the real profit has not changed - that is the effect of losing a documented basis."},
 {"type":"calc","title":"The effect of losing the evidence","lines":[
  ["The documented base","2,000,000 -> 450,000 of tax"],
  ["Assessed at revenue of 12,000,000","A base of 4,000,000"],
  ["Tax on the assessment at 22.5%","900,000"],
  ["The difference","450,000"],
  ["The cause","Missing documents, not missing profit"]]},
 {"type":"note","t":"The reading: 450,000 is the tax on the documented base, and the assessment doubled it in the example not because the activity changed but because the basis was not evidenced. The real rate is read from the law."}]})

pg('es2-63',"الأحكام العامة للضريبة على أرباح الأشخاص الاعتبارية","النطاق والالتزامات الإجرائية ودور المحاسب",
 "General rules of the tax on corporate profits","Scope, procedural duties and the accountant's role",
 [{"t":"النطاق","kids":["خاضع","مستثنى"]},{"t":"الالتزامات","kids":["إقرار","سداد","فحص"]},{"t":"التقدير","kids":["سبب","أثر"]}],
 [{"t":"Scope","kids":["Taxable","Excluded"]},{"t":"Duties","kids":["Return","Payment","Examination"]},{"t":"Assessment","kids":["Cause","Effect"]}],
 S,
 [{"q":"الالتزام القانوني بالإقرار على:","opts":["الممول","المحاسب","المراجع","المصلحة"],"a":0,"why":"الدور مساعدة."},
  {"q":"١٠٬٠٠٠٬٠٠٠ − ٨٬٠٠٠٬٠٠٠ يساوي:","opts":["٢٬٠٠٠٬٠٠٠","١٨٬٠٠٠٬٠٠٠","٨٬٠٠٠٬٠٠٠","١٠٬٠٠٠٬٠٠٠"],"a":0,"why":"الربح."},
  {"q":"٢٬٠٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["٤٥٠٬٠٠٠","٤٠٠٬٠٠٠","٩٠٠٬٠٠٠","٢٢٥٬٠٠٠"],"a":0,"why":"الضريبة."},
  {"q":"٤٬٠٠٠٬٠٠٠ × ٢٢٫٥٪ يساوي:","opts":["٩٠٠٬٠٠٠","٤٥٠٬٠٠٠","٨٠٠٬٠٠٠","١٬٠٠٠٬٠٠٠"],"a":0,"why":"على التقدير."},
  {"q":"التقدير نتيجة:","opts":["فقدان أساس موثق","ربح أعلى","سعر أعلى","خطأ المصلحة"],"a":0,"why":"لا مستند."},
  {"q":"السعر:","opts":["يُقرأ من القانون","ثابت في كل الحالات","صفر","يُتفق عليه"],"a":0,"why":"النص الحاكم."},
  {"q":"الإمساك بالدفاتر:","opts":["التزام","اختيار","غير مطلوب","ممنوع"],"a":0,"why":"شرط الإثبات."},
  {"q":"عدم تقديم المستندات:","opts":["يُضعف الموقف","لا أثر","يزيد الخصم","يعفي"],"a":0,"why":"يؤدي للتقدير."}],
 [{"q":"The legal duty to file sits with:","opts":["The taxpayer","The accountant","The auditor","The authority"],"a":0,"why":"The role is to assist."},
  {"q":"10,000,000 - 8,000,000 equals:","opts":["2,000,000","18,000,000","8,000,000","10,000,000"],"a":0,"why":"The profit."},
  {"q":"2,000,000 x 22.5% equals:","opts":["450,000","400,000","900,000","225,000"],"a":0,"why":"The tax."},
  {"q":"4,000,000 x 22.5% equals:","opts":["900,000","450,000","800,000","1,000,000"],"a":0,"why":"On the assessment."},
  {"q":"An assessment results from:","opts":["Losing a documented basis","Higher profit","A higher rate","An authority error"],"a":0,"why":"No documents."},
  {"q":"The rate is:","opts":["Read from the law","Fixed in every case","Zero","Agreed"],"a":0,"why":"The text governs."},
  {"q":"Keeping books is:","opts":["A duty","Optional","Not required","Prohibited"],"a":0,"why":"A condition of proof."},
  {"q":"Not providing documents:","opts":["Weakens the position","Has no effect","Increases the credit","Exempts"],"a":0,"why":"It leads to an assessment."}],
 BASE_AR%("الجزء الأول","١","الأحكام العامة للضريبة على أرباح الأشخاص الاعتبارية"),
 BASE_EN%("part one","1","the general rules of the tax on corporate profits"))
