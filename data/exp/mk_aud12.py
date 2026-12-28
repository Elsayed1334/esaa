# -*- coding: utf-8 -*-
import json, os
def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))
CR = "المستوى المتوسط · المراجعة"; CE = "Intermediate level · Auditing"
CH = [["الفكرة ببساطة","The idea"],["الإجراءات","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]]

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"المخصص المحدود مهمة تأكيد أقل من المراجعة وأكثر من لا شيء. مخرجاته ليست رأيًا، بل استنتاج «لم يصل إلى علمنا ما يدفعنا للاعتقاد بأن المعلومات المرحلية غير مطابقة». وهذا يسمى تأكيدًا محدودًا."},
 {"type":"table","title":"مراجعة أم مراجعة مرحلية؟","head":["الوجه","مراجعة كاملة","مراجعة مرحلية"],"rows":[
  ["المخرج","رأي","استنتاج بتأكيد محدود"],
  ["الإجراء الأساسي","فحص وتأكيدات وعينات","استفسار وإجراءات تحليلية"],
  ["فحص الرقابة","عند الاعتماد عليها","غير مطلوب"],
  ["تأكيدات خارجية","حسب الخطر","لا تُطلب إلا عند وجود مؤشر"],
  ["حجم الدليل","كافٍ للتأكيد المعقول","أقل بكثير"]]},
 {"type":"note","t":"لا تقل «رأي محدود». التأكيد المحدود يعني أن الإجراءات أقل، لا أن الرأي أضعف. والصياغة تحمل هذا المعنى بدقة، ومن يكتب «رأي» في مهمة مراجعة مرحلية يكتب ما لم يُطلب منه."}],
 "en":[{"type":"p","t":"A limited scope engagement is an assurance job lighter than an audit and heavier than nothing. Its output is not an opinion but a conclusion that nothing came to the auditor's attention suggesting the interim information does not conform. That is limited assurance."},
 {"type":"table","title":"Audit or review?","head":["Aspect","Full audit","Interim review"],"rows":[
  ["Output","An opinion","A conclusion with limited assurance"],
  ["Core procedures","Testing, confirmations, samples","Inquiry and analytical procedures"],
  ["Tests of controls","Where reliance is taken","Not required"],
  ["External confirmations","Driven by risk","Only where an indicator exists"],
  ["Volume of evidence","Sufficient for reasonable assurance","Considerably less"]]},
 {"type":"note","t":"Never say \"limited opinion\". Limited assurance means fewer procedures, not a weaker opinion. The wording carries that meaning precisely, and writing \"opinion\" in an interim review states something that was never asked."}]})

S.append({"h_ar":"الإجراءات","h_en":"Procedures","ar":[
 {"type":"p","t":"الإجراءات في المراجعة المرحلية تدور حول الفهم والاستفسار والتحليل، وتُكثف عند المؤشرات لا تُوزع بالتساوي."},
 {"type":"table","title":"ما يُنفذ","head":["الإجراء","الغرض"],"rows":[
  ["فهم المنشأة والسياسات","تحديد ما تغير عن آخر مراجعة"],
  ["استفسارات الإدارة","أحداث وأرقام غير معتادة"],
  ["إجراءات تحليلية","مقارنة بالربع المماثل والموازنة والمعدل"],
  ["قراءة محاضر مجلس الإدارة","قرارات وأحداث مؤثرة"],
  ["مراجعة الإجراءات اللاحقة","تحصيلات ومبيعات بعد نهاية الفترة"],
  ["فحص مستندي عند مؤشر","تأييد رقم غير متسق"]]},
 {"type":"p","t":"وإذا ظهر في الاستفسار أو التحليل ما يوحي بتحريف جوهري، وجب توسيع العمل وإبلاغ الإدارة ولجنة المراجعة. المخصص المحدود ليس تصريحًا بالمرور السريع."},
 {"type":"note","t":"سؤال يتكرر: هل تُبلغ عن الغش في المراجعة المرحلية؟ نعم، ما يصل إلى علم المراجع يُبلغ عنه، وتُحدد مسؤوليته بالأدلة التي حصل عليها لا بأدلة لم يطلبها."}],
 "en":[{"type":"p","t":"Procedures in an interim review centre on understanding, inquiry and analysis, and they intensify at indicators rather than spreading evenly."},
 {"type":"table","title":"What is performed","head":["Procedure","Purpose"],"rows":[
  ["Understanding the entity and its policies","Establish what changed since the last audit"],
  ["Inquiry of management","Unusual events and figures"],
  ["Analytical procedures","Compare with the same quarter, the budget and the ratio"],
  ["Reading board minutes","Decisions and significant events"],
  ["Review of subsequent activity","Collections and sales after the period end"],
  ["Documentary testing on an indicator","Corroborate an inconsistent figure"]]},
 {"type":"p","t":"If inquiry or analysis suggests a material misstatement, the work must be extended and management and the audit committee informed. A limited engagement is not permission for a quick pass."},
 {"type":"note","t":"A recurring question: is fraud reported in an interim review? Yes, whatever comes to the auditor's attention is reported, and responsibility is measured by the evidence obtained, not by evidence never requested."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"إيراد الربع ٢٥٬٠٠٠٬٠٠٠ بهامش إجمالي ١٨٪، وفي الربع المماثل من العام السابق كان الهامش ٢٤٪. والمدينون زادوا ٣٥٪."},
 {"type":"calc","title":"الإجراء التحليلي","lines":[
  ["الإيراد","٢٥٬٠٠٠٬٠٠٠"],
  ["الهامش الحالي ١٨٪","ربح إجمالي ٤٬٥٠٠٬٠٠٠"],
  ["الهامش السابق ٢٤٪","ربح إجمالي ٦٬٠٠٠٬٠٠٠"],
  ["الفرق","١٬٥٠٠٬٠٠٠ = ٦٪ من الإيراد"],
  ["حد المتابعة الذي وضعه المراجع","١٬٥٠٠٬٠٠٠"],
  ["القرار","الفرق بلغ الحد فيُستفسر ويُوسَّع الفحص"]]},
 {"type":"p","t":"وبالاستفسار ظهر أن الشركة خفضت الأسعار ٦٪ في حملة لمواجهة منافس، وأن المدينين زادوا لأن شروط البيع مُددت من ٣٠ إلى ٦٠ يومًا."},
 {"type":"calc","title":"هل التفسير كافٍ؟","lines":[
  ["خفض الأسعار","يفسر ٦٪ من الهامش"],
  ["تمديد الشروط","يفسر زيادة المدينين"],
  ["الفحص الإضافي","عينة تحصيلات بعد الفترة"],
  ["إن لم تكن التحصيلات متسقة","مؤشر على تحريف في الإيراد"],
  ["المخرج","استنتاج معدل أو إفصاح عن نقص الأدلة"]]},
 {"type":"note","t":"القراءة: التحليل لم يثبت خطأً ولم ينفه. وظيفته أن يوجه الاستفسار. والاستفسار وحده لا يكفي إذا كانت الأرقام اللاحقة تناقضه."}],
 "en":[{"type":"p","t":"Quarterly revenue is 25,000,000 at an 18% gross margin, against 24% in the same quarter last year, and receivables are up 35%."},
 {"type":"calc","title":"The analytical procedure","lines":[
  ["Revenue","25,000,000"],
  ["Current margin 18%","Gross profit 4,500,000"],
  ["Previous margin 24%","Gross profit 6,000,000"],
  ["The difference","1,500,000 = 6% of revenue"],
  ["The follow-up threshold the auditor set","1,500,000"],
  ["Decision","The difference reached the threshold, so inquire and extend testing"]]},
 {"type":"p","t":"Inquiry showed the company cut prices 6% in a campaign against a competitor, and receivables rose because credit terms were extended from 30 to 60 days."},
 {"type":"calc","title":"Is the explanation enough?","lines":[
  ["Price cut","Explains 6% of the margin"],
  ["Extended terms","Explains the rise in receivables"],
  ["Additional testing","A sample of post-period collections"],
  ["If collections are inconsistent","An indicator of misstated revenue"],
  ["The output","A modified conclusion or disclosure of insufficient evidence"]]},
 {"type":"note","t":"The reading: the analysis neither proved nor disproved an error. Its job is to direct the inquiry. And inquiry alone is not enough where later figures contradict it."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["«رأي محدود»","استنتاج بتأكيد محدود، لا رأي"],
  ["المراجعة المرحلية تشمل فحص رقابة","لا تشمل إلا عند الحاجة"],
  ["التأكيد المحدود يعني عملًا أقل جودة","يعني إجراءات أقل ونطاقًا أضيق"],
  ["لا إفصاح عن الغش في المخصص المحدود","يُبلغ بما يصل إلى علمه"],
  ["الاستفسار يكفي دائمًا","يحتاج تأييدًا عند المؤشرات"]]},
 {"type":"p","t":"واحفظ الصيغة: «لم يصل إلى علمنا ما يدفعنا للاعتقاد بأن...». هي علامة المهمة المحدودة، ومن يكتب «رأي» فقد خرج عن نطاق المهمة."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["A \"limited opinion\"","A conclusion with limited assurance, not an opinion"],
  ["An interim review includes tests of controls","It does not, except where needed"],
  ["Limited assurance means lower quality work","It means fewer procedures and a narrower scope"],
  ["No fraud reporting in a limited engagement","Whatever comes to the auditor's attention is reported"],
  ["Inquiry is always sufficient","It needs corroboration at indicators"]]},
 {"type":"p","t":"Learn the phrase: \"nothing has come to our attention that causes us to believe that...\". It is the mark of the limited engagement, and writing \"opinion\" steps outside the scope of the work."}]})

dump('es1-46',{"crumb_ar":CR,"crumb_en":CE,"chips":CH,"sections":S,
 "ar":{"title":"المخصص المحدود: مراجعة المعلومات المالية المرحلية","sub":"التأكيد المحدود، والإجراءات، وحدود المسؤولية","tree":[{"t":"النوع","kids":["تأكيد محدود","استنتاج لا رأي"]},{"t":"الإجراءات","kids":["فهم","استفسار","تحليلية","لاحقة"]},{"t":"الحدود","kids":["لا فحص رقابة","لا تأكيدات إلا عند مؤشر","إبلاغ"]}],"mcq":[
 {"q":"مخرج المخصص المحدود:","opts":["استنتاج بتأكيد محدود","رأي","شهادة","إقرار"],"a":0,"why":"ليس رأيًا."},
 {"q":"الإجراء الأساسي في المراجعة المرحلية:","opts":["الاستفسار والإجراءات التحليلية","فحص الرقابة","التأكيدات الخارجية","الجرد"],"a":0,"why":"طبيعة المهمة."},
 {"q":"«رأي محدود» تعبير:","opts":["خطأ","صحيح","مطلوب","معياري"],"a":0,"why":"التأكيد المحدود لا الرأي."},
 {"q":"إيراد ٢٥٬٠٠٠٬٠٠٠ بهامش ١٨٪ يعني ربحًا إجماليًا:","opts":["٤٬٥٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠","٢٬٥٠٠٬٠٠٠","٥٬٤٠٠٬٠٠٠"],"a":0,"why":"٢٥ × ١٨٪."},
 {"q":"الفرق بين هامش ٢٤٪ و١٨٪ على ٢٥٬٠٠٠٬٠٠٠:","opts":["١٬٥٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠","٩٠٠٬٠٠٠","٢٬٤٠٠٬٠٠٠"],"a":0,"why":"٦٪ × ٢٥ مليون."},
 {"q":"ارتفاع المدينين ٣٥٪ مع تمديد الشروط:","opts":["تفسير مقبول يحتاج تأييدًا","تحريف مؤكد","لا علاقة","إهمال"],"a":0,"why":"التأييد بالتحصيلات."},
 {"q":"الغش الذي يصل إلى علم المراجع في مهمة محدودة:","opts":["يُبلغ عنه","يُهمل","يُؤجل","سرّي"],"a":0,"why":"مسؤولية الإبلاغ."},
 {"q":"فحص الرقابة في المراجعة المرحلية:","opts":["غير مطلوب","مطلوب دائمًا","بديل عن التحليل","شرط للاستنتاج"],"a":0,"why":"لا يُطلب."},
 {"q":"التأكيدات الخارجية في المراجعة المرحلية:","opts":["تُطلب عند وجود مؤشر","تُطلب دائمًا","ممنوعة","بديل عن الاستفسار"],"a":0,"why":"حسب المؤشر."},
 {"q":"إذا ظهر مؤشر تحريف جوهري:","opts":["يُوسَّع العمل ويُبلغ","يُهمل","يُؤجل للمراجعة السنوية","يُلغى المخصص"],"a":0,"why":"توسيع وإبلاغ."},
 {"q":"الاستفسار وحده:","opts":["لا يكفي عند المؤشرات","يكفي دائمًا","أقوى من الفحص","بديل عن التحليل"],"a":0,"why":"يحتاج تأييدًا."},
 {"q":"التأكيد المحدود يعني:","opts":["إجراءات أقل ونطاقًا أضيق","عملًا أقل جودة","رأيًا أضعف","لا مسؤولية"],"a":0,"why":"فرق في النطاق."}],
 "tree_ar":0},
 "en":{"title":"Limited scope: review of interim financial information","sub":"Limited assurance, the procedures, and the limits of responsibility","tree":[{"t":"The type","kids":["Limited assurance","A conclusion, not an opinion"]},{"t":"Procedures","kids":["Understand","Inquire","Analytics","Subsequent"]},{"t":"Limits","kids":["No tests of controls","Confirmations only on indicators","Reporting"]}],"mcq":[
 {"q":"The output of a limited engagement is:","opts":["A conclusion with limited assurance","An opinion","A certificate","A representation"],"a":0,"why":"Not an opinion."},
 {"q":"The core procedures in an interim review are:","opts":["Inquiry and analytical procedures","Tests of controls","External confirmations","Inventory counts"],"a":0,"why":"The nature of the work."},
 {"q":"The phrase \"limited opinion\" is:","opts":["Wrong","Correct","Required","Standard"],"a":0,"why":"Limited assurance, not an opinion."},
 {"q":"Revenue of 25,000,000 at an 18% margin gives gross profit of:","opts":["4,500,000","6,000,000","2,500,000","5,400,000"],"a":0,"why":"25 x 18%."},
 {"q":"The gap between a 24% and an 18% margin on 25,000,000 is:","opts":["1,500,000","6,000,000","900,000","2,400,000"],"a":0,"why":"6% x 25 million."},
 {"q":"Receivables up 35% with extended terms is:","opts":["An acceptable explanation needing corroboration","A certain misstatement","Unrelated","Negligence"],"a":0,"why":"Corroborate with collections."},
 {"q":"Fraud that comes to the auditor's attention in a limited engagement:","opts":["Is reported","Is ignored","Is deferred","Is confidential"],"a":0,"why":"A reporting responsibility."},
 {"q":"Tests of controls in an interim review are:","opts":["Not required","Always required","A substitute for analysis","A condition of the conclusion"],"a":0,"why":"Not required."},
 {"q":"External confirmations in an interim review:","opts":["Are used where an indicator exists","Are always used","Are prohibited","Replace inquiry"],"a":0,"why":"Indicator driven."},
 {"q":"Where an indicator of material misstatement appears:","opts":["Extend the work and report","Ignore it","Defer to the annual audit","Cancel the engagement"],"a":0,"why":"Extend and report."},
 {"q":"Inquiry alone:","opts":["Is insufficient at indicators","Is always sufficient","Is stronger than testing","Replaces analysis"],"a":0,"why":"It needs corroboration."},
 {"q":"Limited assurance means:","opts":["Fewer procedures and a narrower scope","Lower quality work","A weaker opinion","No responsibility"],"a":0,"why":"A difference in scope."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ١١: «المخصص المحدود». الشرح والأمثلة والأسئلة من تأليفنا. رقم المعيار ومسمّاه ونصه يُقرآن من الموقع الرسمي لمجلس معايير المراجعة والتأكيد الدولي: https://www.iaasb.org/",
 "source_en":"Official ESAA syllabus, intermediate level, auditing, item 11: the limited scope engagement. Explanations, examples and questions are ours. The standard number, title and text are read from the official site of the International Auditing and Assurance Standards Board: https://www.iaasb.org/"})
