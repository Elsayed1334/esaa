# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CR_AR="المستوى المتوسط · المراجعة"; CR_EN="Intermediate level · Auditing"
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
 {"type":"p","t":"الأحداث اللاحقة هي ما يقع بين تاريخ القوائم وتاريخ تقرير المراجع. والقاعدة الأساسية: هل الحدث يثبت ظرفًا كان موجودًا في نهاية السنة (يُعدّل الأرقام)، أم ظرفًا جديدًا نشأ بعدها (يُفصح عنه فقط)؟"},
 {"type":"table","title":"نوعان","head":["النوع","المعالجة"],"rows":[
  ["يعدّل الأرقام","تعديل القوائم"],
  ["لا يعدّل","إفصاح إن كان جوهريًا"]]},
 {"type":"note","t":"قاعدة: التصنيف يسبق المعالجة. من يعدّل القوائم لحدث جديد يخفي السنة التي كانت، ومن يُفصح عن حدث معدّل يترك رقمًا خاطئًا."}],
 "en":[{"type":"p","t":"Subsequent events are what happens between the date of the statements and the date of the auditor's report. The core rule: does the event confirm a condition that existed at year end (adjust the figures), or is it a new condition arising afterwards (disclose only)?"},
 {"type":"table","title":"Two types","head":["Type","Treatment"],"rows":[
  ["Adjusting","Adjust the statements"],
  ["Non-adjusting","Disclose where material"]]},
 {"type":"note","t":"The rule: classification precedes treatment. Adjusting for a new event hides the year that was; merely disclosing an adjusting event leaves a wrong figure."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"أمثلة معدِّلة: حكم قضائي في نزاع قائم، أو إفلاس عميل كانت مديونيته قائمة. وأمثلة غير معدِّلة: انخفاض قيمة أصل بعد نهاية السنة، أو اندماج، أو توزيعات أُعلنت بعدها."},
 {"type":"table","title":"تصنيف سريع","head":["الحدث","التصنيف"],"rows":[
  ["حكم في نزاع قائم","معدّل"],
  ["إفلاس مدين قائم","معدّل"],
  ["شراء أصل بعد السنة","غير معدّل"],
  ["توزيعات معلنة بعدها","غير معدّل"]]},
 {"type":"p","t":"وتبقى مسؤولية المراجع حتى تاريخ تقريره، فإذا علم بحدث جوهري بعد التقرير وقبل النشر، تتحرك المسؤولية بحسب المعيار: تعديل أو إبلاغ من يتولى النشر."},
 {"type":"note","t":"وسؤال متكرر: هل يبحث المراجع عن كل حدث لاحق؟ لا؛ إجراءاته مصممة لتغطية الفترة حتى تاريخ التقرير بأدلة كافية، لا لمسح كل شيء."}],
 "en":[{"type":"p","t":"Adjusting examples: a court ruling on an existing dispute, or a customer's bankruptcy where the receivable existed. Non-adjusting: a fall in an asset's value after year end, a business combination, or dividends declared afterwards."},
 {"type":"table","title":"Quick classification","head":["Event","Type"],"rows":[
  ["A ruling on an existing dispute","Adjusting"],
  ["A debtor's bankruptcy, debt existing","Adjusting"],
  ["Buying an asset after year end","Non-adjusting"],
  ["Dividends declared after","Non-adjusting"]]},
 {"type":"p","t":"Responsibility runs to the date of the report, so a material event learned after that date and before issue moves the duty per the standard: adjust, or tell whoever is to publish."},
 {"type":"note","t":"A recurring question: does the auditor search for every subsequent event? No; procedures are designed to cover the period to the report date with sufficient evidence, not to sweep everything."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: مدينون ٥٬٠٠٠٬٠٠٠، والأهمية النسبية ٣٠٠٬٠٠٠، وأُفلس مدين بعد نهاية السنة برصيد ٤٠٠٬٠٠٠ كان قائمًا في نهاية السنة."},
 {"type":"calc","title":"حدث معدّل","lines":[
  ["رصيد المدين","٤٠٠٬٠٠٠"],
  ["الأهمية النسبية","٣٠٠٬٠٠٠"],
  ["الحكم","معدّل وجوهري"],
  ["المعالجة","تكوين مخصص ٤٠٠٬٠٠٠"],
  ["الأثر على الربح","(٤٠٠٬٠٠٠)"]]},
 {"type":"p","t":"ولو كان الإفلاس لمدين جديد برصيد نشأ بعد نهاية السنة بـ ١٬٠٠٠٬٠٠٠، فالحدث غير معدّل، ويُفصح عنه إن كان جوهريًا بلا تعديل أرقام السنة الماضية."},
 {"type":"calc","title":"حدث غير معدّل","lines":[
  ["الرصيد الناشئ بعد السنة","١٬٠٠٠٬٠٠٠"],
  ["التصنيف","غير معدّل"],
  ["المعالجة","إفصاح"],
  ["تعديل أرقام السنة","لا"],
  ["القاعدة","الظرف نشأ بعد السنة"]]},
 {"type":"note","t":"القراءة: ٤٠٠٬٠٠٠ معدّل لأنه ظرف قائم، و١٬٠٠٠٬٠٠٠ غير معدّل لأنه نشأ بعدها. والتصنيف هو كل الفرق."}],
 "en":[{"type":"p","t":"An illustrative example: receivables of 5,000,000, materiality of 300,000, and a debtor owing 400,000 at year end going bankrupt after it."},
 {"type":"calc","title":"An adjusting event","lines":[
  ["The debtor's balance","400,000"],
  ["Materiality","300,000"],
  ["The judgement","Adjusting and material"],
  ["Treatment","Provide 400,000"],
  ["Effect on profit","(400,000)"]]},
 {"type":"p","t":"Had the bankruptcy concerned a new debtor whose 1,000,000 arose after year end, the event is non-adjusting: disclose it where material, without changing last year's figures."},
 {"type":"calc","title":"A non-adjusting event","lines":[
  ["The balance arising after year end","1,000,000"],
  ["Classification","Non-adjusting"],
  ["Treatment","Disclosure"],
  ["Adjusting last year","No"],
  ["The rule","The condition arose after year end"]]},
 {"type":"note","t":"The reading: 400,000 is adjusting because the condition existed, and 1,000,000 is non-adjusting because it arose later. The classification is the whole difference."}]})

pg('es1-64',"الأحداث اللاحقة لتاريخ القوائم","معدّل وغير معدّل، والمسؤولية حتى تاريخ التقرير",
 "Events after the reporting date","Adjusting and non-adjusting, and the duty to the report date",
 [{"t":"النوعان","kids":["معدّل","غير معدّل"]},{"t":"المسؤولية","kids":["تاريخ التقرير","بعد النشر"]}],
 [{"t":"Two types","kids":["Adjusting","Non-adjusting"]},{"t":"Responsibility","kids":["Report date","After issue"]}],
 S,
 [{"q":"الحدث المعدّل:","opts":["يثبت ظرفًا قائمًا","ينشئ ظرفًا جديدًا","لا أثر","إفصاح فقط"],"a":0,"why":"ظرف قائم."},
  {"q":"إفلاس مدين قائم برصيد ٤٠٠٬٠٠٠:","opts":["معدّل","غير معدّل","لا أثر","إفصاح فقط"],"a":0,"why":"ظرف كان قائمًا."},
  {"q":"٤٠٠٬٠٠٠ مقابل حد ٣٠٠٬٠٠٠:","opts":["جوهري","غير جوهري","لا يهم","يُلغي الرأي"],"a":0,"why":"أعلى من الحد."},
  {"q":"شراء أصل بعد السنة:","opts":["غير معدّل","معدّل","يُعدّل النقد","يُلغي القوائم"],"a":0,"why":"ظرف جديد."},
  {"q":"توزيعات معلنة بعد السنة:","opts":["غير معدّلة","معدّلة","تُلغى","لا تُفصح"],"a":0,"why":"أُعلنت بعدها."},
  {"q":"المسؤولية تنتهي عند:","opts":["تاريخ التقرير","نهاية السنة","النشر","لا تنتهي"],"a":0,"why":"حتى تاريخ التقرير."},
  {"q":"حدث جوهري بعد التقرير:","opts":["إجراء بحسب المعيار","يُهمل","لا أثر","يُعدّل تلقائيًا"],"a":0,"why":"تعديل أو إبلاغ."},
  {"q":"الحدث غير المعدّل الجوهري:","opts":["يُفصح عنه","يُعدّل","يُهمل","يُلغى"],"a":0,"why":"إفصاح."}],
 [{"q":"An adjusting event:","opts":["Confirms a condition that existed","Creates a new condition","Has no effect","Is disclosure only"],"a":0,"why":"A pre-existing condition."},
  {"q":"A debtor with 400,000 going bankrupt:","opts":["Adjusting","Non-adjusting","No effect","Disclosure only"],"a":0,"why":"The condition existed."},
  {"q":"400,000 against a 300,000 threshold is:","opts":["Material","Immaterial","Irrelevant","Fatal to the opinion"],"a":0,"why":"Above the threshold."},
  {"q":"Buying an asset after year end is:","opts":["Non-adjusting","Adjusting","Adjusts cash","Cancels the statements"],"a":0,"why":"A new condition."},
  {"q":"Dividends declared after year end are:","opts":["Non-adjusting","Adjusting","Cancelled","Not disclosed"],"a":0,"why":"Declared afterwards."},
  {"q":"Responsibility ends at:","opts":["The report date","Year end","Issue","Never"],"a":0,"why":"To the report date."},
  {"q":"A material event after the report:","opts":["Act per the standard","Ignore it","No effect","Automatic adjustment"],"a":0,"why":"Adjust or notify."},
  {"q":"A material non-adjusting event is:","opts":["Disclosed","Adjusted","Ignored","Cancelled"],"a":0,"why":"Disclosure."}],
 "منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ١٠: «الأحداث اللاحقة». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "Official ESAA syllabus, intermediate level, auditing, item 10: subsequent events. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/")
