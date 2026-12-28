# -*- coding: utf-8 -*-
import json, os
def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))
CH = [["الفكرة ببساطة","The idea"],["الإجراءات","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]]
CR = "المستوى المتوسط · المراجعة"; CE = "Intermediate level · Auditing"

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"دليل المراجعة هو كل ما يجمع المراجع من معلومات يستند إليها في استنتاجه. ويوصف بخاصيتين لا بواحدة: كافٍ (كمًّا) وملائم (نوعًا). الكفاية بلا ملاءمة دليل كثير عن سؤال خاطئ."},
 {"type":"table","title":"ترتيب موثوقية الدليل","head":["الدليل","الموثوقية"],"rows":[
  ["مصدر خارجي مستقل","أعلى"],
  ["دليل داخلي في ظل رقابة داخلية سليمة","مرتفع"],
  ["دليل داخلي في ظل رقابة ضعيفة","منخفض"],
  ["دليل مباشر (معاينة، فحص)","أقوى من الاستنتاج"],
  ["إقرار مكتوب من الإدارة","أدنى من الدليل الخارجي ولا يعوضه"]]},
 {"type":"p","t":"والدليل إقناعي لا قاطع: المراجع لا يبحث عن اليقين المطلق بل عن درجة تُبرر الرأي. ومن هنا يأتي الشك المهني: الدليل المتسق مع توقع المراجع يُفحص كما يُفحص المتعارض معه."},
 {"type":"note","t":"قاعدة: الإقرار المكتوب من الإدارة لا يُستخدم بديلًا عن إجراء، بل تأكيدًا لإجراء تم. من يستبدل الفحص بالإقرار يفقد الملاءمة قبل الكفاية."}],
 "en":[{"type":"p","t":"Audit evidence is all the information the auditor gathers to support the conclusion. It has two qualities, not one: sufficient (in quantity) and appropriate (in quality). Sufficiency without appropriateness is a lot of evidence about the wrong question."},
 {"type":"table","title":"Ordering the reliability of evidence","head":["Evidence","Reliability"],"rows":[
  ["An independent external source","Highest"],
  ["Internal evidence where internal control is sound","High"],
  ["Internal evidence where control is weak","Low"],
  ["Direct evidence (inspection, observation)","Stronger than inference"],
  ["A written management representation","Lower than external evidence and no substitute for it"]]},
 {"type":"p","t":"Evidence is persuasive rather than conclusive: the auditor seeks a degree that justifies the opinion, not absolute certainty. That is where scepticism comes in: evidence consistent with the auditor's expectation is tested as carefully as evidence that contradicts it."},
 {"type":"note","t":"The rule: a written representation is not a substitute for a procedure, but a confirmation of one performed. Replacing testing with a representation loses appropriateness before it loses sufficiency."}]})

S.append({"h_ar":"الإجراءات","h_en":"Procedures","ar":[
 {"type":"p","t":"الإجراءات سبعة، وكل منها يعطي نوعًا مختلفًا من الدليل. الامتحان يسأل عادة: أي إجراء يعطي الدليل الأقوى على هذا التأكيد؟"},
 {"type":"table","title":"الإجراء ونوع الدليل","head":["الإجراء","ما يثبته"],"rows":[
  ["الفحص (Inspection)","وجود مستند أو أصل وخصائصه"],
  ["المعاينة (Observation)","كيف يُنفذ الإجراء فعليًا في وقت المعاينة"],
  ["الاستفسار (Inquiry)","معلومات من أطراف داخلية وخارجية، ويحتاج تأييدًا"],
  ["التأكيد (Confirmation)","رأي طرف خارجي مستقل في رصيد أو شرط"],
  ["إعادة الحساب (Recalculation)","صحة الحساب الرياضي"],
  ["إعادة الأداء (Reperformance)","أن الإجراء أو الرقابة تعمل كما وصفتها الإدارة"],
  ["الإجراءات التحليلية (Analytics)","اتساق البيانات مع توقع المراجع"]]},
 {"type":"p","t":"والتأكيد الخارجي نوعان: إيجابي يطلب ردًّا في كل الأحوال، وسلبي يطلب ردًّا فقط عند الاعتراض. والسلبي لا يصلح حيث تكون المخاطر مرتفعة أو حيث لا يتوقع المراجع ردًّا كافيًا."},
 {"type":"note","t":"المعاينة تعطي دليلًا في لحظة التنفيذ فقط، ولا تثبت أن الإجراء تم في بقية السنة. لهذا تُستكمل بفحص سجلات أو إعادة أداء، ولا تُستخدم وحدها كدليل على تشغيل رقابة على مدار العام."}],
 "en":[{"type":"p","t":"There are seven procedures, and each yields a different kind of evidence. Exams usually ask which procedure gives the strongest evidence for a given assertion."},
 {"type":"table","title":"Procedure and the evidence it gives","head":["Procedure","What it establishes"],"rows":[
  ["Inspection","The existence and characteristics of a document or asset"],
  ["Observation","How a procedure is actually performed at the time of observation"],
  ["Inquiry","Information from internal or external parties, which needs corroboration"],
  ["Confirmation","An independent external party's view of a balance or term"],
  ["Recalculation","The arithmetical accuracy of a computation"],
  ["Reperformance","That a control or procedure operates as described"],
  ["Analytical procedures","Whether data is consistent with the auditor's expectation"]]},
 {"type":"p","t":"External confirmation has two forms: positive, which asks for a reply in every case, and negative, which asks for a reply only on disagreement. The negative form is unsuitable where risk is high or where the auditor does not expect enough replies."},
 {"type":"note","t":"Observation gives evidence only at the moment of performance; it does not show the control operated for the rest of the year. It is therefore supplemented by inspecting logs or reperformance, and is never used alone as evidence that a control operated throughout the period."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"رصيد العملاء ٤٬٠٠٠٬٠٠٠ موزع على ٥٠٠ عميل. سحب المراجع ١٠٠ عميل بقيمة ١٬٢٠٠٬٠٠٠ وأرسل تأكيدات إيجابية، فورد ٨٥ ردًّا بلا خلاف، و١٥ بلا رد."},
 {"type":"calc","title":"تقييم العينة","lines":[
  ["قيمة العينة","١٬٢٠٠٬٠٠٠ من ٤٬٠٠٠٬٠٠٠ = ٣٠٪"],
  ["ردود بلا خلاف","٨٥ من ١٠٠"],
  ["بلا رد","١٥ من ١٠٠ = ١٥٪"],
  ["الإجراء","متابعة الـ ١٥ بإجراءات بديلة لا بتوسيع العينة عشوائيًا"],
  ["مصدر الدليل البديل","فواتير وسندات شحن وإيصالات تحصيل لاحقة"]]},
 {"type":"p","t":"وبعد الإجراءات البديلة ظهر ٣ فروق بقيمة ٤٨٬٠٠٠ في العينة."},
 {"type":"calc","title":"تقدير التحريف","lines":[
  ["الفروق في العينة","٤٨٬٠٠٠"],
  ["نسبتها إلى قيمة العينة = ٤٨٬٠٠٠ ÷ ١٬٢٠٠٬٠٠٠","٤٪"],
  ["التقدير على المجتمع = ٤٪ × ٤٬٠٠٠٬٠٠٠","١٦٠٬٠٠٠"],
  ["مقارنة بالأهمية النسبية","بحسب ما يحدده المراجع"],
  ["إن كان الفرق ناتجًا عن خطأ منهجي","يُفحص المجتمع كله لا العينة"]]},
 {"type":"note","t":"القراءة: ١٥٪ بلا رد ليست تحريفًا، بل نقص دليل. و٤٪ فروق ليست ١٦٠٬٠٠٠ تلقائيًا، بل تقدير يخضع لطبيعة الخطأ وسببه. التمييز بين نقص الدليل والتحريف هو نصف الإجابة."}],
 "en":[{"type":"p","t":"Receivables of 4,000,000 are spread over 500 customers. The auditor selected 100 customers worth 1,200,000, sent positive confirmations, and received 85 replies with no difference; 15 did not reply."},
 {"type":"calc","title":"Assessing the sample","lines":[
  ["Sample value","1,200,000 of 4,000,000 = 30%"],
  ["Replies without difference","85 of 100"],
  ["No reply","15 of 100 = 15%"],
  ["The procedure","Follow up the 15 with alternative procedures, not by extending the sample at random"],
  ["Source of the alternative evidence","Invoices, shipping documents and subsequent receipts"]]},
 {"type":"p","t":"After the alternative procedures, three differences totalling 48,000 appeared in the sample."},
 {"type":"calc","title":"Projecting the misstatement","lines":[
  ["Differences in the sample","48,000"],
  ["As a share of sample value = 48,000 / 1,200,000","4%"],
  ["Projection to the population = 4% x 4,000,000","160,000"],
  ["Comparison with materiality","As determined by the auditor"],
  ["If the difference comes from a systematic error","Test the whole population, not the sample"]]},
 {"type":"note","t":"The reading: 15% with no reply is not a misstatement but a gap in evidence. And 4% of differences is not automatically 160,000; it is an estimate that depends on the nature and cause of the error. Separating missing evidence from misstatement is half the answer."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"ما يُسأل عنه كثيرًا","head":["السؤال","الجواب"],"rows":[
  ["أقوى دليل على وجود أصل","معاينة مباشرة"],
  ["أقوى دليل على حق الملكية","مستند خارجي (فاتورة، سند ملكية)"],
  ["دليل على تقييم بلا سعر سوق","خبير أو بديل تقييم موثق"],
  ["التأكيد السلبي","لا يصلح للمخاطر المرتفعة"],
  ["الإقرار المكتوب","لا يعوض إجراءً"],
  ["الاستفسار وحده","لا يكفي بلا تأييد"]]},
 {"type":"p","t":"وأضف قاعدة التوثيق: كل دليل يُسجل بمصدره وتاريخه والاستنتاج المبني عليه. الدليل غير الموثق لا يُحتسب في الملف، حتى لو جُمع فعلًا."}],
 "en":[{"type":"table","title":"Frequently examined points","head":["Question","Answer"],"rows":[
  ["Strongest evidence of an asset's existence","Direct inspection"],
  ["Strongest evidence of ownership","An external document (invoice, title deed)"],
  ["Evidence of valuation with no market price","An expert or a documented alternative valuation"],
  ["Negative confirmation","Unsuitable for high risk"],
  ["A written representation","Does not replace a procedure"],
  ["Inquiry alone","Insufficient without corroboration"]]},
 {"type":"p","t":"Add the documentation rule: every piece of evidence is recorded with its source, its date and the conclusion drawn from it. Evidence not documented does not count in the file, even where it was in fact obtained."}]})

dump('es1-42',{"crumb_ar":CR,"crumb_en":CE,"chips":CH,"sections":S,
 "ar":{"title":"أدلة المراجعة","sub":"الكفاية والملاءمة، وترتيب موثوقية المصادر، والإجراءات السبعة","tree":[{"t":"الخصائص","kids":["كافية","ملائمة","إقناعية"]},{"t":"المصادر","kids":["خارجي","داخلي","مباشر","استنتاجي"]},{"t":"الإجراءات","kids":["فحص","معاينة","استفسار","تأكيد","إعادة حساب","إعادة أداء","تحليلية"]}],"mcq":[
 {"q":"وصف الدليل بخاصيتين يعني:","opts":["كافٍ وملائم","كثير وسريع","مكتوب وموقع","داخلي وخارجي"],"a":0,"why":"كم ونوع."},
 {"q":"أقوى دليل على وجود مخزون:","opts":["معاينة مباشرة","إقرار الإدارة","استفسار أمين المخزن","دفتر الجرد"],"a":0,"why":"دليل مباشر."},
 {"q":"التأكيد السلبي يصلح حين:","opts":["تنخفض المخاطر ويتوقع المراجع ردودًا كافية","ترتفع المخاطر","لا توجد رقابة","يكون الرصيد جوهريًا ومعقدًا"],"a":0,"why":"شروط محددة."},
 {"q":"المعاينة وحدها لا تثبت تشغيل الرقابة على مدار العام لأنها:","opts":["دليل في لحظة التنفيذ","دليل داخلي","غير موثقة","مكلفة"],"a":0,"why":"تحدد بالزمن."},
 {"q":"٨٥ ردًّا من ١٠٠ و١٥ بلا رد تعني:","opts":["نقص دليل يستوجب إجراءات بديلة","تحريفًا بقيمة ١٥٪","رأيًا معدلًا تلقائيًا","إهمال العميل"],"a":0,"why":"لا رد ليس تحريفًا."},
 {"q":"فروق ٤٨٬٠٠٠ في عينة قيمتها ١٬٢٠٠٬٠٠٠ تُقدر على ٤٬٠٠٠٬٠٠٠ بـ:","opts":["١٦٠٬٠٠٠","٤٨٬٠٠٠","١٢٠٬٠٠٠","٢٤٠٬٠٠٠"],"a":0,"why":"٤٪ × ٤ ملايين."},
 {"q":"إن كان الفرق ناتجًا عن خطأ منهجي:","opts":["يُفحص المجتمع كله","يُعمم على العينة","يُهمل","يُقبل"],"a":0,"why":"الخطأ المتكرر يحتاج فحصًا شاملًا."},
 {"q":"أقوى دليل على حق الملكية:","opts":["مستند خارجي","إقرار الإدارة","سجل داخلي","استفسار"],"a":0,"why":"مصدر مستقل."},
 {"q":"الإقرار المكتوب من الإدارة:","opts":["لا يعوض إجراءً","يعوض كل إجراء","أقوى من التأكيد الخارجي","يُلغي العينة"],"a":0,"why":"أدنى موثوقية."},
 {"q":"إعادة الأداء تعني:","opts":["تنفيذ إجراء أو رقابة للتأكد أنها تعمل كما وصفت الإدارة","إعادة الحساب الرياضي","قراءة مستند","سؤال العميل"],"a":0,"why":"اختبار تشغيل."},
 {"q":"الاستفسار وحده:","opts":["لا يكفي بلا تأييد","يكفي دائمًا","أقوى من المعاينة","يكفي للمخاطر العالية"],"a":0,"why":"يحتاج تأييدًا."},
 {"q":"الدليل غير الموثق:","opts":["لا يُحتسب في الملف","يُحتسب","يُقبل شفهيًا","يُوثق لاحقًا بلا قيد"],"a":0,"why":"التوثيق شرط."}]},
 "en":{"title":"Audit evidence","sub":"Sufficiency and appropriateness, the reliability of sources, and the seven procedures","tree":[{"t":"Qualities","kids":["Sufficient","Appropriate","Persuasive"]},{"t":"Sources","kids":["External","Internal","Direct","Inferred"]},{"t":"Procedures","kids":["Inspection","Observation","Inquiry","Confirmation","Recalculation","Reperformance","Analytics"]}],"mcq":[
 {"q":"Describing evidence by two qualities means:","opts":["Sufficient and appropriate","Plentiful and quick","Written and signed","Internal and external"],"a":0,"why":"Quantity and quality."},
 {"q":"The strongest evidence of inventory existence:","opts":["Direct inspection","A management representation","Inquiry of the storekeeper","The count sheet"],"a":0,"why":"Direct evidence."},
 {"q":"Negative confirmation is suitable when:","opts":["Risk is low and enough replies are expected","Risk is high","Controls are absent","The balance is material and complex"],"a":0,"why":"Narrow conditions."},
 {"q":"Observation alone does not prove a control operated all year because it is:","opts":["Evidence at the moment of performance","Internal evidence","Undocumented","Costly"],"a":0,"why":"It is time-specific."},
 {"q":"85 replies of 100 with 15 silent means:","opts":["A gap in evidence requiring alternative procedures","A 15% misstatement","An automatic modified opinion","Client negligence"],"a":0,"why":"No reply is not a misstatement."},
 {"q":"Differences of 48,000 in a sample of 1,200,000 project to 4,000,000 as:","opts":["160,000","48,000","120,000","240,000"],"a":0,"why":"4% x 4 million."},
 {"q":"If the difference comes from a systematic error:","opts":["Test the whole population","Project from the sample","Ignore it","Accept it"],"a":0,"why":"A repeated error needs full testing."},
 {"q":"The strongest evidence of ownership:","opts":["An external document","A management representation","An internal record","Inquiry"],"a":0,"why":"An independent source."},
 {"q":"A written management representation:","opts":["Does not replace a procedure","Replaces every procedure","Outranks external confirmation","Removes the need to sample"],"a":0,"why":"Lower reliability."},
 {"q":"Reperformance means:","opts":["Executing a control or procedure to confirm it works as described","Recomputing the arithmetic","Reading a document","Asking the client"],"a":0,"why":"Testing operation."},
 {"q":"Inquiry alone:","opts":["Is insufficient without corroboration","Is always enough","Is stronger than observation","Suffices for high risk"],"a":0,"why":"It needs corroboration."},
 {"q":"Undocumented evidence:","opts":["Does not count in the file","Counts","Is accepted orally","Is documented later without a note"],"a":0,"why":"Documentation is a condition."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ٣: «أدلة المراجعة». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "source_en":"Official ESAA syllabus, intermediate level, auditing, item 3: audit evidence. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/"})
