# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page

# ---------- es1-48 specific considerations: single statement and specific elements ----------
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الاعتبارات الخاصة تعني مهمة على جزء من القوائم: قائمة واحدة (مركز مالي أو دخل) أو عنصر أو حساب أو بند محدد. وما يتغير هو نطاق العمل والأهمية، لا أهداف التأكيد."},
 {"type":"table","title":"ما يتغير وما لا يتغير","head":["البند","الحكم"],"rows":[
  ["هدف التأكيد","لا يتغير: دليل كافٍ ورأي"],
  ["الأهمية النسبية","تُقاس على ما يُؤكد عليه"],
  ["الإطار المحاسبي","يجب أن يكون مقبولًا ومعلنًا"],
  ["التجميع والعرض","يُفحص في حدود القائمة أو البند"],
  ["قيد التوزيع","يُذكر عند الحاجة"]]},
 {"type":"note","t":"قاعدة: المراجع لا يفترض أن جزءًا من القوائم صحيح لأن الكل صحيح، ولا العكس. كل مهمة تُخطط لذاتها، وإن استفادت من فهم سابق."}],
 "en":[{"type":"p","t":"Specific considerations means an engagement on part of the statements: a single statement (financial position or income) or a specific element, account or item. What changes is the scope and materiality, not the objectives of assurance."},
 {"type":"table","title":"What changes and what does not","head":["Item","Position"],"rows":[
  ["The assurance objective","Unchanged: sufficient evidence and an opinion"],
  ["Materiality","Measured on what is being assured"],
  ["The framework","Must be acceptable and disclosed"],
  ["Aggregation and presentation","Tested within the statement or item"],
  ["A distribution restriction","Stated where needed"]]},
 {"type":"note","t":"The rule: the auditor does not assume a part is right because the whole is, nor the reverse. Each engagement is planned on its own, even where earlier understanding helps."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"في القائمة الواحدة يُسأل: هل الإطار يسمح بعرض قائمة واحدة؟ هل الإفصاح يوضح أنها ليست مجموعة كاملة؟ هل البنود المترابطة (مثل الذمم والالتزامات) ما زالت متسقة؟"},
 {"type":"table","title":"اختبارات القائمة الواحدة والبند","head":["الاختبار","السؤال"],"rows":[
  ["اكتمال القائمة","هل كل بنودها معروضة؟"],
  ["الترابط","هل تتفق مع السجلات والسنة السابقة؟"],
  ["الإفصاح","هل يوضح أن القوائم غير كاملة؟"],
  ["الأساس","هل هو مقبول ومعلن؟"],
  ["الأهمية","هل قيست على القائمة أو البند؟"]]},
 {"type":"p","t":"وفي البند المحدد، الخطر الأكبر أن يُفهم الرقم بلا سياقه: مخزون بلا تكلفة مبيعات، أو إيراد بلا مدينين. ولهذا يزيد وزن الإفصاح والسياق في هذا النوع من المهام."},
 {"type":"note","t":"والاستنتاج قد يكون معدلًا إذا كان البند نفسه محرفًا جوهريًا، حتى لو كانت بقية القوائم سليمة. الرأي يتبع ما أُكد عليه."}],
 "en":[{"type":"p","t":"For a single statement the questions are: does the framework allow a single statement? Does disclosure make clear it is not a complete set? Are linked items (receivables and liabilities, for example) still consistent?"},
 {"type":"table","title":"Tests for a single statement and an element","head":["Test","Question"],"rows":[
  ["Completeness of the statement","Are all its lines presented?"],
  ["Linkage","Do they agree with the records and the prior year?"],
  ["Disclosure","Does it state that the statements are not complete?"],
  ["The basis","Is it acceptable and disclosed?"],
  ["Materiality","Was it measured on the statement or the item?"]]},
 {"type":"p","t":"With a specific element the greatest risk is a figure read without its context: inventory without cost of sales, or revenue without receivables. Disclosure and context therefore weigh more heavily in this kind of engagement."},
 {"type":"note","t":"The conclusion may be modified where the item itself is materially misstated, even if the rest of the statements is sound. The opinion follows what was assured."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"مهمة على قائمة المركز المالي فقط: أصول ١٢٠٬٠٠٠٬٠٠٠، والتزامات ٨٥٬٠٠٠٬٠٠٠، والمخزون ١٨٬٠٠٠٬٠٠٠. ثم مهمة على بند المخزون وحده."},
 {"type":"calc","title":"حساب القائمة الواحدة","lines":[
  ["الأصول","١٢٠٬٠٠٠٬٠٠٠"],
  ["الالتزامات","٨٥٬٠٠٠٬٠٠٠"],
  ["حقوق الملكية = ١٢٠ − ٨٥","٣٥٬٠٠٠٬٠٠٠"],
  ["المخزون إلى الأصول = ١٨ ÷ ١٢٠","١٥٪"],
  ["الأهمية على القائمة","تُقاس على الأصول أو الحقوق"]]},
 {"type":"p","t":"وفي مهمة البند وحده، الأهمية تُقاس على المخزون ١٨٬٠٠٠٬٠٠٠، فيصبح حدّ ٥٪ منه ٩٠٠٬٠٠٠ بدلًا من ٦٬٠٠٠٬٠٠٠ على الأصول."},
 {"type":"calc","title":"أثر تغيير الأهمية","lines":[
  ["الأهمية على الأصول ١٢٠٬٠٠٠٬٠٠٠ بـ ٥٪","٦٬٠٠٠٬٠٠٠"],
  ["الأهمية على المخزون ١٨٬٠٠٠٬٠٠٠ بـ ٥٪","٩٠٠٬٠٠٠"],
  ["فرق الحساسية","٦٫٧ مرة أدق"],
  ["الأثر على العمل","عينة أوسع وفحص أعمق للبند"],
  ["المبرر","المستخدم يقرأ البند وحده"]]},
 {"type":"note","t":"القراءة: نفس الشركة ونفس الأرقام، وحساسية مختلفة تمامًا. من يستخدم أهمية القوائم في مهمة بند واحد يقبل تحريفًا جوهريًا في ذلك البند."}],
 "en":[{"type":"p","t":"An engagement on the statement of financial position alone: assets 120,000,000, liabilities 85,000,000, inventory 18,000,000. Then an engagement on inventory alone."},
 {"type":"calc","title":"Computing the single statement","lines":[
  ["Assets","120,000,000"],
  ["Liabilities","85,000,000"],
  ["Equity = 120 - 85","35,000,000"],
  ["Inventory to assets = 18 / 120","15%"],
  ["Materiality on the statement","Measured on assets or equity"]]},
 {"type":"p","t":"In the element engagement, materiality is measured on inventory of 18,000,000, so a 5% threshold becomes 900,000 rather than 6,000,000 on assets."},
 {"type":"calc","title":"The effect of changing materiality","lines":[
  ["Materiality on assets of 120,000,000 at 5%","6,000,000"],
  ["Materiality on inventory of 18,000,000 at 5%","900,000"],
  ["Difference in sensitivity","6.7 times tighter"],
  ["Effect on the work","A wider sample and deeper testing of the item"],
  ["The justification","The user reads the item alone"]]},
 {"type":"note","t":"The reading: the same company and the same figures, with a completely different sensitivity. Using statement materiality in an element engagement accepts a material misstatement of that element."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["قائمة واحدة تعني قوائم كاملة","إفصاح يوضح النقص"],
  ["أهمية القوائم تصلح للبند","تُقاس على البند"],
  ["سلامة القوائم تعني سلامة البند","كل مهمة تُخطط لذاتها"],
  ["البند بلا سياق مقبول","الإفصاح والسياق جزء من العمل"],
  ["لا قيد توزيع في هذه المهام","يُذكر عند الحاجة"]]},
 {"type":"p","t":"واحفظ الأثر الرقمي: أهمية البند قد تكون أضيق من أهمية القوائم بستة أضعاف أو أكثر، وهذا يغيّر حجم العينة لا شكل الرأي فقط."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["A single statement means a full set","Disclosure must state what is missing"],
  ["Statement materiality works for an element","Measure it on the element"],
  ["Sound statements mean a sound element","Each engagement is planned on its own"],
  ["An element without context is acceptable","Disclosure and context are part of the work"],
  ["No distribution restriction in these engagements","Stated where needed"]]},
 {"type":"p","t":"Remember the numeric effect: element materiality can be six times tighter than statement materiality, which changes the sample size and not only the wording of the opinion."}]})

page('es1-48', "الاعتبارات الخاصة: القائمة الواحدة والعناصر المحددة", "ما يتغير في النطاق والأهمية، وما لا يتغير في الهدف",
 "Specific considerations: a single statement and specific elements", "What changes in scope and materiality, and what does not change in the objective",
 [{"t":"النطاق","kids":["قائمة واحدة","عنصر","حساب","بند"]},{"t":"ما يتغير","kids":["الأهمية","التجميع","الإفصاح"]},{"t":"ما لا يتغير","kids":["الدليل","الرأي","الاستقلال"]}],
 [{"t":"Scope","kids":["One statement","Element","Account","Item"]},{"t":"What changes","kids":["Materiality","Aggregation","Disclosure"]},{"t":"What does not","kids":["Evidence","Opinion","Independence"]}],
 [{"q":"الاعتبارات الخاصة تعني مهمة على:","opts":["جزء من القوائم","القوائم كاملة","الرقابة الداخلية","التقرير الضريبي"],"a":0,"why":"جزء لا كل."},
  {"q":"الأهمية في مهمة البند تُقاس على:","opts":["البند","الأصول","الإيراد","رأس المال"],"a":0,"why":"ما يُؤكد عليه."},
  {"q":"أصول ١٢٠٬٠٠٠٬٠٠٠ والتزامات ٨٥٬٠٠٠٬٠٠٠ تعني حقوقًا:","opts":["٣٥٬٠٠٠٬٠٠٠","٢٥٬٠٠٠٬٠٠٠","٤٥٬٠٠٠٬٠٠٠","٢٠٥٬٠٠٠٬٠٠٠"],"a":0,"why":"١٢٠ − ٨٥."},
  {"q":"المخزون ١٨٬٠٠٠٬٠٠٠ إلى الأصول ١٢٠٬٠٠٠٬٠٠٠ يساوي:","opts":["١٥٪","١٨٪","١٢٪","٢٠٪"],"a":0,"why":"١٨ ÷ ١٢٠."},
  {"q":"أهمية ٥٪ على المخزون ١٨٬٠٠٠٬٠٠٠ تساوي:","opts":["٩٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠","١٨٠٬٠٠٠","٩٠٠٠٬٠٠٠"],"a":0,"why":"٥٪ من ١٨ مليون."},
  {"q":"قائمة واحدة يجب أن:","opts":["تفصح بأنها ليست مجموعة كاملة","تُسمى القوائم المالية","تُهمل الإفصاح","تُعرض بلا أساس"],"a":0,"why":"منع الالتباس."},
  {"q":"سلامة القوائم تعني سلامة البند:","opts":["غير صحيح","صحيح","صحيح دائمًا","لا علاقة"],"a":0,"why":"كل مهمة مستقلة."},
  {"q":"هدف التأكيد في المهام الخاصة:","opts":["لا يتغير","يتغير كليًا","يُلغى","يصبح مطلقًا"],"a":0,"why":"النطاق يتغير لا الهدف."},
  {"q":"إذا كان البند محرفًا جوهريًا:","opts":["الاستنتاج معدل","الاستنتاج غير معدل","تُلغى المهمة","لا إفصاح"],"a":0,"why":"الرأي يتبع ما أُكد."},
  {"q":"الإطار في المهام الخاصة يجب أن يكون:","opts":["مقبولًا ومعلنًا","أي إطار","غير معلن","إطارًا ضريبيًا فقط"],"a":0,"why":"شرط التأكيد."},
  {"q":"الإفصاح في مهمة البند:","opts":["أثقل وزنًا لأن السياق ناقص","أقل وزنًا","غير لازم","بديل عن الدليل"],"a":0,"why":"السياق جزء من الفهم."},
  {"q":"الاستفادة من فهم سابق للمنشأة:","opts":["مقبولة مع تخطيط مستقل للمهمة","بديل عن التخطيط","ممنوعة","تحدد الرأي"],"a":0,"why":"فهم يخدم لا يغني."}],
 [{"q":"Specific considerations means an engagement on:","opts":["Part of the statements","The statements in full","Internal control","A tax return"],"a":0,"why":"A part, not the whole."},
  {"q":"Materiality in an element engagement is measured on:","opts":["The element","Assets","Revenue","Equity"],"a":0,"why":"What is assured."},
  {"q":"Assets of 120,000,000 and liabilities of 85,000,000 give equity of:","opts":["35,000,000","25,000,000","45,000,000","205,000,000"],"a":0,"why":"120 - 85."},
  {"q":"Inventory of 18,000,000 against assets of 120,000,000 is:","opts":["15%","18%","12%","20%"],"a":0,"why":"18 / 120."},
  {"q":"A 5% materiality on inventory of 18,000,000 is:","opts":["900,000","6,000,000","180,000","9,000,000"],"a":0,"why":"5% of 18 million."},
  {"q":"A single statement must:","opts":["Disclose that it is not a complete set","Be titled the financial statements","Omit disclosure","Be presented without a basis"],"a":0,"why":"To prevent confusion."},
  {"q":"Sound statements mean a sound element:","opts":["Untrue","True","Always true","Unrelated"],"a":0,"why":"Each engagement stands alone."},
  {"q":"The assurance objective in specific engagements:","opts":["Does not change","Changes entirely","Disappears","Becomes absolute"],"a":0,"why":"Scope changes, not the objective."},
  {"q":"If the element is materially misstated:","opts":["The conclusion is modified","The conclusion is unmodified","The engagement is cancelled","No disclosure is needed"],"a":0,"why":"The opinion follows what was assured."},
  {"q":"The framework in specific engagements must be:","opts":["Acceptable and disclosed","Any framework","Undisclosed","Tax based only"],"a":0,"why":"A condition of assurance."},
  {"q":"Disclosure in an element engagement:","opts":["Weighs more because context is missing","Weighs less","Is unnecessary","Replaces evidence"],"a":0,"why":"Context is part of understanding."},
  {"q":"Using earlier understanding of the entity:","opts":["Is acceptable with independent planning of the engagement","Replaces planning","Is prohibited","Determines the opinion"],"a":0,"why":"It serves, it does not replace."}],
 S, ("١٣","الاعتبارات الخاصة"), ("13","specific considerations"))

# ---------- es1-49 service organisations ----------
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"المنشأة التي تقدم خدمات تؤدي إجراءات نيابة عن العميل: معالجة معاملات، أو الاحتفاظ بسجلات، أو إدارة أصول. وسؤال المراجع: هل يمكن الاعتماد على ما تفعله؟ وبأي دليل؟"},
 {"type":"table","title":"نوعان من الخدمة","head":["النوع","الأثر على رقابة العميل","ما يلزم"],"rows":[
  ["النوع الأول","الخدمة جزء من رقابة العميل الداخلية","فهم الرقابة وتقرير المراجع عن المنشأة"],
  ["النوع الثاني","الخدمة لا تُعد جزءًا من رقابة العميل","إجراءات على بيانات الخدمة مباشرة"]]},
 {"type":"p","t":"ويعتمد المراجع على أحد مصدرين: تقرير مراجع المنشأة المقدمة للخدمة (تقرير النوع الأول يصف التصميم، والنوع الثاني يصف التصميم والتشغيل)، أو إجراءات ينفذها هو على سجلات الخدمة."},
 {"type":"note","t":"قاعدة: تقرير النوع الأول لا يثبت أن الرقابة عملت، بل يثبت تصميمها فقط. من يعتمد عليه كدليل تشغيل يبني رأيه على نصف دليل."}],
 "en":[{"type":"p","t":"A service organisation performs procedures on the client's behalf: processing transactions, keeping records, or managing assets. The auditor's question is whether what it does can be relied on, and on what evidence."},
 {"type":"table","title":"Two types of service","head":["Type","Effect on the client's control","What is needed"],"rows":[
  ["Type 1","The service is part of the client's internal control","Understand the control and the service auditor's report"],
  ["Type 2","The service is not part of the client's internal control","Procedures on the service data directly"]]},
 {"type":"p","t":"The auditor relies on one of two sources: the service auditor's report (a Type 1 report describes design; a Type 2 report describes design and operating effectiveness), or procedures the auditor performs on the service records."},
 {"type":"note","t":"The rule: a Type 1 report does not show that a control operated, only that it was designed. Relying on it as operating evidence builds the opinion on half the evidence."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"قبل الاعتماد على تقرير المنشأة يُسأل: هل يغطي الفترة المطلوبة؟ هل يغطي الرقابة التي أعتمد عليها؟ هل وصف المرونة (complementary user entity controls) موجود وهل العميل ينفذها؟"},
 {"type":"table","title":"اختبار التقرير","head":["السؤال","أثره"],"rows":[
  ["الفترة المغطاة","تقرير لسنة سابقة لا يغطي الفترة الحالية"],
  ["نطاق الرقابة","رقابة غير مذكورة لا يُعتمد عليها"],
  ["رقابة العميل المكملة","إن لم تُنفذ يسقط الاعتماد"],
  ["نوع التقرير","الأول للتصميم والثاني للتصميم والتشغيل"],
  ["استثناءات التقرير","تُقرأ وتُقيَّم لا تُتجاوز"]]},
 {"type":"p","t":"وإن لم يوجد تقرير مناسب، فالبديل إجراءات مباشرة: فحص سجلات الخدمة، أو الحصول على تقرير من المنشأة، أو زيارة عند الضرورة. وإن تعذر كل ذلك، يصبح نقص الدليل خطرًا يجب أن يواجهه الرأي."},
 {"type":"note","t":"والخطأ الشائع: اعتبار تقرير المنشأة شهادة براءة. التقرير يصف رقابة في تاريخ أو فترة، ولا يعني أن بيانات عميلك بعينها صحيحة."}],
 "en":[{"type":"p","t":"Before relying on the service report the auditor asks: does it cover the required period? Does it cover the control relied on? Are complementary user entity controls described, and does the client operate them?"},
 {"type":"table","title":"Testing the report","head":["Question","Effect"],"rows":[
  ["Period covered","A prior year report does not cover the current period"],
  ["Scope of controls","A control not described cannot be relied on"],
  ["Complementary user controls","If not operated, reliance falls away"],
  ["Report type","Type 1 for design, Type 2 for design and operation"],
  ["Exceptions in the report","Read and assessed, never stepped over"]]},
 {"type":"p","t":"Where no suitable report exists, the alternative is direct procedures: inspecting the service records, obtaining a report from the organisation, or a visit where necessary. If all of that fails, the missing evidence becomes a risk the opinion must confront."},
 {"type":"note","t":"The common error: treating the service report as a certificate of cleanliness. It describes a control at a date or over a period; it does not mean your client's own data is correct."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"شركة تسجل ٣٥٠٬٠٠٠ معاملة سنويًا، و٩٠٪ منها تُعالج عند منشأة خدمات. تقرير المنشأة من النوع الثاني ويغطي الفترة، وفيه رقابة على مطابقة ملفات الإدخال."},
 {"type":"calc","title":"حجم الاعتماد","lines":[
  ["المعاملات السنوية","٣٥٠٬٠٠٠"],
  ["تُعالج عند المنشأة ٩٠٪","٣١٥٬٠٠٠"],
  ["تُعالج داخليًا","٣٥٬٠٠٠"],
  ["رقابة المنشأة المفحوصة","مطابقة ملفات الإدخال"],
  ["رقابة العميل المكملة","مراجعة تقرير الاستثناءات شهريًا"]]},
 {"type":"p","t":"وفحص المراجع ٢٥ حالة من رقابة المطابقة فوجد انحرافًا واحدًا، والحد المسموح ٥٪."},
 {"type":"calc","title":"تقييم التشغيل","lines":[
  ["العينة","٢٥ حالة"],
  ["الانحرافات","١"],
  ["المعدل = ١ ÷ ٢٥","٤٪"],
  ["الحد المسموح","٥٪"],
  ["الحكم","اعتماد ممكن مع متابعة الاستثناءات"],
  ["الشرط","تنفيذ رقابة العميل المكملة فعليًا"]]},
 {"type":"note","t":"القراءة: ٤٪ تحت ٥٪ لكنها قريبة، والاعتماد مشروط بتنفيذ رقابة العميل المكملة. ومن يعتمد على تقرير المنشأة بلا فحص هذه الرقابة يعتمد على نصف نظام."}],
 "en":[{"type":"p","t":"A company records 350,000 transactions a year, 90% of them processed at a service organisation. The service report is Type 2, covers the period, and includes a control over input file reconciliation."},
 {"type":"calc","title":"The scale of reliance","lines":[
  ["Annual transactions","350,000"],
  ["Processed at the service organisation, 90%","315,000"],
  ["Processed internally","35,000"],
  ["The service control tested","Input file reconciliation"],
  ["The complementary user control","Monthly review of the exception report"]]},
 {"type":"p","t":"The auditor tested 25 instances of the reconciliation control and found one deviation; the tolerable rate is 5%."},
 {"type":"calc","title":"Assessing operation","lines":[
  ["Sample","25 items"],
  ["Deviations","1"],
  ["Rate = 1 / 25","4%"],
  ["Tolerable rate","5%"],
  ["Judgement","Reliance is possible with follow-up of exceptions"],
  ["The condition","The complementary user control is actually operated"]]},
 {"type":"note","t":"The reading: 4% is under 5% but close, and reliance is conditional on the client operating its complementary control. Relying on the service report without testing that control relies on half a system."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["تقرير النوع الأول يثبت التشغيل","يثبت التصميم فقط"],
  ["تقرير المنشأة شهادة على بيانات العميل","يصف رقابة لا بيانات بعينها"],
  ["الفترة غير مهمة","تقرير فترة سابقة لا يغطي الحالية"],
  ["رقابة العميل المكملة اختيارية","شرط لسقوط الاعتماد"],
  ["لا بديل بلا تقرير","الإجراءات المباشرة بديل"]]},
 {"type":"p","t":"واحفظ السلسلة: نوع الخدمة يحدد الحاجة، ونوع التقرير يحدد ما يُثبت، ورقابة العميل المكملة تُحدد اكتمال الاعتماد. ثلاثة أسئلة تكفي للحكم."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["A Type 1 report proves operation","It proves design only"],
  ["The service report certifies the client's data","It describes a control, not specific data"],
  ["The period does not matter","A prior period report does not cover the current one"],
  ["Complementary user controls are optional","They are a condition of reliance"],
  ["No report means no alternative","Direct procedures are the alternative"]]},
 {"type":"p","t":"Remember the chain: the type of service decides the need, the type of report decides what is proven, and the complementary user control decides whether reliance is complete. Three questions settle it."}]})

page('es1-49', "المنشآت التي تقدم خدمات", "نوعا الخدمة، ونوعا التقرير، ورقابة العميل المكملة",
 "Service organisations", "The two types of service, the two types of report, and complementary user controls",
 [{"t":"الخدمة","kids":["نوع أول","نوع ثان"]},{"t":"الدليل","kids":["تقرير تصميم","تقرير تشغيل","إجراءات مباشرة"]},{"t":"الشروط","kids":["الفترة","النطاق","رقابة مكملة"]}],
 [{"t":"Service","kids":["Type 1","Type 2"]},{"t":"Evidence","kids":["Design report","Operating report","Direct procedures"]},{"t":"Conditions","kids":["Period","Scope","Complementary controls"]}],
 [{"q":"المنشأة التي تقدم خدمات تؤدي:","opts":["إجراءات نيابة عن العميل","مراجعة القوائم","إعداد التقارير الضريبية","الرقابة على المراجع"],"a":0,"why":"خدمة لا مراجعة."},
  {"q":"تقرير النوع الأول يثبت:","opts":["التصميم","التشغيل","التصميم والتشغيل","الأرقام"],"a":0,"why":"تصميم فقط."},
  {"q":"تقرير النوع الثاني يثبت:","opts":["التصميم والتشغيل","التصميم فقط","لا شيء","الأرقام"],"a":0,"why":"تشغيل أيضًا."},
  {"q":"٣٥٠٬٠٠٠ معاملة و٩٠٪ عند المنشأة تعني:","opts":["٣١٥٬٠٠٠","٣٥٬٠٠٠","٣٠٠٬٠٠٠","٢٨٠٬٠٠٠"],"a":0,"why":"٣٥٠ × ٩٠٪."},
  {"q":"انحراف واحد في ٢٥ حالة يعني:","opts":["٤٪","٥٪","٢٪","١٠٪"],"a":0,"why":"١ ÷ ٢٥."},
  {"q":"٤٪ وحد مسموح ٥٪ يعني:","opts":["اعتماد ممكن مع متابعة","لا اعتماد مطلقًا","اعتماد كامل بلا شرط","إلغاء الإجراءات"],"a":0,"why":"تحت الحد."},
  {"q":"رقابة العميل المكملة:","opts":["شرط لاكتمال الاعتماد","اختيارية","غير مهمة","بديل عن التقرير"],"a":0,"why":"إن لم تُنفذ سقط الاعتماد."},
  {"q":"تقرير لفترة سابقة:","opts":["لا يغطي الفترة الحالية","يغطيها","يكفي دائمًا","يُعمم"],"a":0,"why":"الفترة شرط."},
  {"q":"رقابة غير مذكورة في التقرير:","opts":["لا يُعتمد عليها","يُعتمد عليها","تُفترض","تُلغى"],"a":0,"why":"النطاق يحدد."},
  {"q":"بلا تقرير مناسب البديل:","opts":["إجراءات مباشرة على سجلات الخدمة","لا شيء","إقرار الإدارة فقط","رأي معدل دائمًا"],"a":0,"why":"بديل عملي."},
  {"q":"تقرير المنشأة يعني أن بيانات العميل صحيحة:","opts":["غير صحيح","صحيح","صحيح جزئيًا","دائمًا"],"a":0,"why":"يصف رقابة لا بيانات."},
  {"q":"إن تعذر كل دليل على الخدمة:","opts":["يصبح نقص الدليل خطرًا يواجه الرأي","يُهمل","يُفترض السلامة","تُلغى المهمة"],"a":0,"why":"الأثر على الرأي."}],
 [{"q":"A service organisation performs:","opts":["Procedures on the client's behalf","The audit of the statements","Tax reporting","Oversight of the auditor"],"a":0,"why":"A service, not an audit."},
  {"q":"A Type 1 report proves:","opts":["Design","Operation","Design and operation","The figures"],"a":0,"why":"Design only."},
  {"q":"A Type 2 report proves:","opts":["Design and operation","Design only","Nothing","The figures"],"a":0,"why":"Operation as well."},
  {"q":"350,000 transactions with 90% at the service organisation gives:","opts":["315,000","35,000","300,000","280,000"],"a":0,"why":"350 x 90%."},
  {"q":"One deviation in 25 items is:","opts":["4%","5%","2%","10%"],"a":0,"why":"1 / 25."},
  {"q":"4% against a 5% tolerable rate means:","opts":["Reliance possible with follow-up","No reliance at all","Full reliance with no condition","Cancel the procedures"],"a":0,"why":"Below the limit."},
  {"q":"Complementary user entity controls are:","opts":["A condition of complete reliance","Optional","Irrelevant","A substitute for the report"],"a":0,"why":"Without them reliance falls."},
  {"q":"A report for an earlier period:","opts":["Does not cover the current period","Covers it","Is always enough","Is extrapolated"],"a":0,"why":"Period is a condition."},
  {"q":"A control not described in the report:","opts":["Cannot be relied on","May be relied on","Is assumed","Is void"],"a":0,"why":"Scope defines it."},
  {"q":"With no suitable report the alternative is:","opts":["Direct procedures on the service records","Nothing","A management representation only","Always a modified opinion"],"a":0,"why":"A practical alternative."},
  {"q":"A service report means the client's data is correct:","opts":["Untrue","True","Partly true","Always"],"a":0,"why":"It describes a control, not the data."},
  {"q":"If no evidence on the service can be obtained:","opts":["The missing evidence becomes a risk the opinion faces","It is ignored","Soundness is assumed","The engagement is cancelled"],"a":0,"why":"The effect on the opinion."}],
 S, ("١٤","المنشآت التي تقدم خدمات"), ("14","service organisations"))
