# -*- coding: utf-8 -*-
import json, os
def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))
CR = "المستوى المتوسط · المراجعة"; CE = "Intermediate level · Auditing"
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"التقرير هو المنتج الذي يقرأه الناس. ولذلك يُبنى على استنتاج موثق، لا على انطباع. والاستنتاج يجمع: التحريفات غير المصححة، والمخاطر التي بقيت بلا استجابة كافية، والأدلة التي لم تُحصل."},
 {"type":"table","title":"عناصر التقرير","head":["العنصر","وظيفته"],"rows":[
  ["العنوان والمرسل إليه","تحديد المهمة والجهة المخاطبة"],
  ["الرأي أولًا","الخلاصة في أعلى التقرير"],
  ["أساس الرأي","ما فُحص وما استُند إليه"],
  ["الاستمرار عند وجود شك","إفصاح واضح ومحدد"],
  ["الأمور الجوهرية للمراجعة","ما يستحق انتباه القارئ بلا تعديل الرأي"],
  ["مسؤوليات الإدارة والمراجع","توزيع واضح للمسؤولية"],
  ["توقيع ومكان وتاريخ","المراجع المسؤول وتاريخ كفاية العمل"]]},
 {"type":"note","t":"ترتيب العناصر ليس شكلًا: تقديم الرأي في الأعلى لأن القارئ يحتاجه أولًا، وتأخير التاريخ إلى ما بعد كفاية الأدلة لأن التاريخ يثبت تغطية الأحداث اللاحقة."}],
 "en":[{"type":"p","t":"The report is the product people read, so it rests on a documented conclusion rather than an impression. The conclusion pulls together uncorrected misstatements, risks left without an adequate response, and evidence that was never obtained."},
 {"type":"table","title":"Elements of the report","head":["Element","Function"],"rows":[
  ["Title and addressee","Identifies the engagement and the party addressed"],
  ["The opinion first","The conclusion at the top of the report"],
  ["Basis for opinion","What was examined and relied on"],
  ["Going concern where doubt exists","Clear and specific disclosure"],
  ["Key audit matters","What merits the reader's attention without modifying the opinion"],
  ["Responsibilities of management and the auditor","A clear allocation of responsibility"],
  ["Signature, place and date","The responsible auditor and the date evidence was sufficient"]]},
 {"type":"note","t":"The order is not decoration: the opinion comes first because the reader needs it first, and the date comes last because it certifies that evidence was sufficient and subsequent events were covered."}]})

S.append({"h_ar":"أنواع الرأي وقرارها","h_en":"The opinion types and how to decide","ar":[
 {"type":"p","t":"القرار يعتمد على سؤالين لا على سؤال واحد: هل المشكلة تحريف في القوائم أم نقص في الأدلة؟ ثم هل أثرها جوهري ومنتشر أم جوهري فقط؟"},
 {"type":"table","title":"مصفوفة القرار","head":["الحالة","الأثر","الرأي"],"rows":[
  ["تحريف في القوائم","جوهري غير منتشر","متحفظ"],
  ["تحريف في القوائم","جوهري ومنتشر","عكسي"],
  ["نقص أدلة","جوهري غير منتشر","متحفظ"],
  ["نقص أدلة","جوهري ومنتشر","امتناع عن الرأي"],
  ["لا مشكلة جوهرية","—","غير معدل"]]},
 {"type":"p","t":"و«الانتشار» يعني أن الأثر لا يقتصر على بند بل يمس صورة القوائم ككل، كعدم توحيد سياسة محاسبية يؤثر في كل البنود، أو نقص أدلة عن أغلب الأصول."},
 {"type":"note","t":"الخطأ الشائع: استخدام «الامتناع» عند وجود تحريف. الامتناع للنقص في الأدلة فقط. ومن عنده تحريف جوهري ومنتشر يستخدم الرأي العكسي، لأن القوائم مضللة لا مجهولة."}],
 "en":[{"type":"p","t":"The decision turns on two questions, not one: is the problem a misstatement in the statements or a lack of evidence? And is its effect material and pervasive, or material only?"},
 {"type":"table","title":"The decision matrix","head":["Situation","Effect","Opinion"],"rows":[
  ["Misstatement in the statements","Material but not pervasive","Qualified"],
  ["Misstatement in the statements","Material and pervasive","Adverse"],
  ["Lack of evidence","Material but not pervasive","Qualified"],
  ["Lack of evidence","Material and pervasive","Disclaimer"],
  ["No material problem","-","Unmodified"]]},
 {"type":"p","t":"Pervasive means the effect is not confined to one item but distorts the picture as a whole, such as a non-uniform accounting policy affecting every line, or missing evidence on most assets."},
 {"type":"note","t":"The common error: using a disclaimer where a misstatement exists. A disclaimer belongs to a lack of evidence. Where the statements are materially and pervasively misstated the adverse opinion is right, because the statements mislead rather than remain unknown."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"أهمية نسبية ٣٬٠٠٠٬٠٠٠. ظهر تحريف في الإيراد بقيمة ٦٬٢٤٠٬٠٠٠ ناتج عن تسجيل فواتير سنة تالية، ولم يُصحح، والشركة رفضت تصحيحه."},
 {"type":"calc","title":"تحديد النوع","lines":[
  ["التحريف","٦٬٢٤٠٬٠٠٠"],
  ["الأهمية النسبية","٣٬٠٠٠٬٠٠٠"],
  ["النسبة إلى الأهمية = ٦٬٢٤٠٬٠٠٠ ÷ ٣٬٠٠٠٬٠٠٠","٢٫٠٨ مرة"],
  ["الانتشار","الإيراد والمدينون والذمم الضريبية — أثر ممتد"],
  ["الرأي","عكسي"]]},
 {"type":"p","t":"وفي حالة أخرى: رفضت الإدارة تمكين المراجع من فحص مخزون يمثل ٤٠٪ من الأصول، بلا إجراءات بديلة ممكنة."},
 {"type":"calc","title":"قرار مختلف","lines":[
  ["البند غير المفحوص","٤٠٪ من الأصول"],
  ["طبيعة المشكلة","نقص أدلة لا تحريف"],
  ["الانتشار","يمس صورة المركز المالي"],
  ["الرأي","امتناع عن الرأي"]]},
 {"type":"note","t":"القراءة: الرقمان متقاربان في الحجم ومختلفان في النوع. الأول تحريف يُعرف أثره فيُدان، والثاني جهل لا يُدعى فيه علم. من يعرف الفرق يعرف نوع الرأي قبل أن يحسب."}],
 "en":[{"type":"p","t":"Materiality is 3,000,000. A revenue misstatement of 6,240,000 arises from recording the following year's invoices, is uncorrected, and the company refuses to correct it."},
 {"type":"calc","title":"Fixing the type","lines":[
  ["The misstatement","6,240,000"],
  ["Materiality","3,000,000"],
  ["Ratio to materiality = 6,240,000 / 3,000,000","2.08 times"],
  ["Pervasiveness","Revenue, receivables and tax liabilities - an extending effect"],
  ["Opinion","Adverse"]]},
 {"type":"p","t":"In a second case, management refuses to let the auditor inspect inventory representing 40% of assets, with no possible alternative procedures."},
 {"type":"calc","title":"A different decision","lines":[
  ["The uninspected item","40% of assets"],
  ["Nature of the problem","Lack of evidence, not misstatement"],
  ["Pervasiveness","It affects the picture of the financial position"],
  ["Opinion","Disclaimer of opinion"]]},
 {"type":"note","t":"The reading: two similar magnitudes with different natures. The first is a misstatement whose effect is known, so it is condemned; the second is ignorance where no knowledge can be claimed. Knowing the difference settles the opinion before any arithmetic."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"قواعد التقرير","head":["القاعدة","التفصيل"],"rows":[
  ["الرأي أولًا","القارئ يحتاج الخلاصة قبل الشرح"],
  ["الأمور الجوهرية لا تعدل الرأي","إفصاح لا تحفظ"],
  ["تاريخ التقرير","بعد كفاية الأدلة لا قبلها"],
  ["الشك في الاستمرار","فقرة واضحة لا رأي معدل تلقائيًا"],
  ["معلومات أخرى","قراءتها ومقارنتها بالقوائم إلزامي"],
  ["تغيير الرأي بين سنة وأخرى","يُشرح في التقرير"]]},
 {"type":"p","t":"وأضف: لا يُستخدم تعبير «رأي متحفظ» بلا وصف للبند وأثره. التقرير الذي يقول «متحفظ» ولا يقول في ماذا لا يفيد قارئه."}],
 "en":[{"type":"table","title":"Reporting rules","head":["Rule","Detail"],"rows":[
  ["The opinion comes first","The reader needs the conclusion before the explanation"],
  ["Key audit matters do not modify the opinion","Disclosure, not qualification"],
  ["The report date","After evidence is sufficient, never before"],
  ["Going concern doubt","A clear paragraph, not an automatic modified opinion"],
  ["Other information","Reading it and comparing it to the statements is mandatory"],
  ["A changed opinion year on year","Explained in the report"]]},
 {"type":"p","t":"One more: never write \"qualified opinion\" without naming the item and its effect. A report that says qualified but not in what leaves its reader where they started."}]})

dump('es1-45',{"crumb_ar":CR,"crumb_en":CE,"chips":[["الفكرة ببساطة","The idea"],["أنواع الرأي","Opinion types"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],"sections":S,
 "ar":{"title":"الاستنتاجات وتقرير المراجع","sub":"عناصر التقرير، ومصفوفة أنواع الرأي، والانتشار","tree":[{"t":"العناصر","kids":["الرأي","الأساس","الاستمرار","الأمور الجوهرية"]},{"t":"القرار","kids":["تحريف أم نقص أدلة","جوهري","منتشر"]},{"t":"الأنواع","kids":["غير معدل","متحفظ","عكسي","امتناع"]}],"mcq":[
 {"q":"يُقدم الرأي في أعلى التقرير لأن:","opts":["القارئ يحتاج الخلاصة أولًا","الشكل التقليدي","المعيار يفرض الترتيب","يسهل الطباعة"],"a":0,"why":"وظيفة القارئ."},
 {"q":"تحريف جوهري غير منتشر يعني:","opts":["رأيًا متحفظًا","رأيًا عكسيًا","امتناعًا","رأيًا غير معدل"],"a":0,"why":"مصفوفة القرار."},
 {"q":"تحريف جوهري ومنتشر يعني:","opts":["رأيًا عكسيًا","متحفظًا","امتناعًا","غير معدل"],"a":0,"why":"القوائم مضللة."},
 {"q":"نقص أدلة جوهري ومنتشر يعني:","opts":["امتناعًا عن الرأي","رأيًا عكسيًا","متحفظًا","غير معدل"],"a":0,"why":"لا يمكن إبداء رأي."},
 {"q":"تحريف ٦٬٢٤٠٬٠٠٠ مع أهمية ٣٬٠٠٠٬٠٠٠ يعني:","opts":["٢٫٠٨ مرة الأهمية","تحت الأهمية","مرتين بالضبط","نصف الأهمية"],"a":0,"why":"٦٫٢٤ ÷ ٣."},
 {"q":"رفض فحص مخزون ٤٠٪ من الأصول بلا بديل يعني:","opts":["نقص أدلة","تحريفًا","رأيًا عكسيًا","لا مشكلة"],"a":0,"why":"الطبيعة تحدد."},
 {"q":"الأمور الجوهرية للمراجعة:","opts":["لا تعدل الرأي","تعدل الرأي","بديل عن الأساس","سرية"],"a":0,"why":"إفصاح لا تحفظ."},
 {"q":"تاريخ التقرير يُثبت:","opts":["كفاية الأدلة وتغطية الأحداث اللاحقة","تاريخ التوقيع فقط","تاريخ الاجتماع","تاريخ الفاتورة"],"a":0,"why":"دلالة التاريخ."},
 {"q":"الشك الجوهري في الاستمرار:","opts":["فقرة إفصاح واضحة","رأي معدل تلقائيًا","لا إفصاح","رأي عكسي دائمًا"],"a":0,"why":"إفصاح محدد."},
 {"q":"الامتناع يُستخدم عند:","opts":["نقص الأدلة","التحريف","الغش","تغيير السياسة"],"a":0,"why":"الجواب الوحيد."},
 {"q":"قراءة المعلومات الأخرى إلزامية لأن:","opts":["قد تتناقض مع القوائم","تحتوي الأتعاب","تحتوي أسماء الشركاء","تُرسل للجهة"],"a":0,"why":"الاتساق."},
 {"q":"تعبير «متحفظ» بلا وصف البند:","opts":["لا يفيد القارئ","مقبول","مطلوب","يكفي"],"a":0,"why":"يجب التحديد."}]},
 "en":{"title":"Conclusions and the auditor's report","sub":"The elements of the report, the opinion matrix, and pervasiveness","tree":[{"t":"Elements","kids":["Opinion","Basis","Going concern","Key matters"]},{"t":"Decision","kids":["Misstatement or missing evidence","Material","Pervasive"]},{"t":"Types","kids":["Unmodified","Qualified","Adverse","Disclaimer"]}],"mcq":[
 {"q":"The opinion is placed first because:","opts":["The reader needs the conclusion first","Tradition","The standard requires it","It prints better"],"a":0,"why":"The reader's need."},
 {"q":"A material but not pervasive misstatement means:","opts":["A qualified opinion","An adverse opinion","A disclaimer","An unmodified opinion"],"a":0,"why":"The decision matrix."},
 {"q":"A material and pervasive misstatement means:","opts":["An adverse opinion","Qualified","Disclaimer","Unmodified"],"a":0,"why":"The statements mislead."},
 {"q":"Material and pervasive missing evidence means:","opts":["A disclaimer of opinion","An adverse opinion","Qualified","Unmodified"],"a":0,"why":"No opinion can be given."},
 {"q":"A 6,240,000 misstatement against 3,000,000 materiality is:","opts":["2.08 times materiality","Below materiality","Exactly twice","Half of materiality"],"a":0,"why":"6.24 / 3."},
 {"q":"Refusing inspection of inventory at 40% of assets with no alternative means:","opts":["A lack of evidence","A misstatement","An adverse opinion","No problem"],"a":0,"why":"Nature decides."},
 {"q":"Key audit matters:","opts":["Do not modify the opinion","Modify the opinion","Replace the basis","Are confidential"],"a":0,"why":"Disclosure, not qualification."},
 {"q":"The report date certifies:","opts":["Sufficient evidence and coverage of subsequent events","The signing date only","The meeting date","The invoice date"],"a":0,"why":"What the date means."},
 {"q":"A material going concern doubt calls for:","opts":["A clear disclosure paragraph","An automatic modified opinion","No disclosure","Always an adverse opinion"],"a":0,"why":"Specific disclosure."},
 {"q":"A disclaimer is used for:","opts":["Missing evidence","A misstatement","Fraud","A policy change"],"a":0,"why":"The only correct answer."},
 {"q":"Reading other information is mandatory because:","opts":["It may contradict the statements","It contains the fee","It names the partners","It goes to the regulator"],"a":0,"why":"Consistency."},
 {"q":"Writing \"qualified\" without naming the item:","opts":["Does not help the reader","Is acceptable","Is required","Is sufficient"],"a":0,"why":"Specificity is required."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ٩: «الاستنتاجات والتقرير». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة المتعلقة بالرأي والتقرير تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "source_en":"Official ESAA syllabus, intermediate level, auditing, item 9: conclusions and the report. Explanations, examples and questions are ours. The standard texts on the opinion and the report are read from their official source: https://www.iaasb.org/"})
