# -*- coding: utf-8 -*-
import json, os

def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))

# ============ es2-15 — prospective financial information (item 7) ============
S = []
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"المعلومات المالية المستقبلية أرقام عن فترة لم تحدث، تُبنى على افتراضات. ومهمة المراجع ليست أن يقول إن الأرقام ستتحقق — وهذا مستحيل — بل أن يقول إنها جُمعت على أساس الافتراضات المعلنة، وإن الافتراضات معقولة في سياقها، وإن العرض متسق مع القوائم التاريخية."},
  {"type":"p","t":"ولهذا يكون التقرير بحدود صريحة: لا رأي على قابلية التحقق. ومن يقرأ تقريرًا يفهم منه ضمانًا للنتيجة يكون قد أساء القراءة، والمراجع مسؤول عن أن يكون التقرير واضحًا في هذا الحد."},
  {"type":"table","title":"نوعان من المعلومات","head":["النوع","الأساس"],"rows":[
   ["توقع (forecast)","افتراضات تعكس ما تتوقعه الإدارة فعلًا"],
   ["تصور (projection)","افتراضات افتراضية «ماذا لو» لا بالضرورة الواقع المتوقع"]]},
  {"type":"note","t":"قاعدة: الافتراضات تُصنَّف إلى افتراضات عامة وافتراضات خاصة بالمنشأة. المراجع يقيّم المعقولية في إطارها، ولا يقيّم حسن النية وحده."}],
 "en":[
  {"type":"p","t":"Prospective financial information is a set of numbers for a period that has not happened, built on assumptions. The auditor's task is not to say the numbers will be achieved, which is impossible, but that they were compiled on the disclosed assumptions, that the assumptions are reasonable in their context, and that the presentation is consistent with the historical statements."},
  {"type":"p","t":"The report is therefore explicitly bounded: no opinion on achievability. A reader who takes the report as a guarantee of the outcome has misread it, and the auditor is responsible for making that limit clear."},
  {"type":"table","title":"Two kinds","head":["Type","The basis"],"rows":[
   ["A forecast","assumptions reflecting what management actually expects"],
   ["A projection","hypothetical what-if assumptions, not necessarily the expected outcome"]]},
  {"type":"note","t":"The rule: assumptions are classified as general and entity-specific. The auditor judges reasonableness within that frame, not good faith alone."}]})

S.append({
 "h_ar":"إجراءات المراجع","h_en":"The auditor's procedures",
 "ar":[
  {"type":"calc","title":"التسلسل","lines":[
   ["١. الغرض والاستخدام المقصود","تحدد مستوى الفحص"],
   ["٢. فحص التجميع","الحساب واتساق البنود"],
   ["٣. تقييم الافتراضات","مقارنة بالأداء التاريخي والسوق"],
   ["٤. الاتساق مع القوائم التاريخية","نقطة البداية والتصنيف"],
   ["٥. العرض والإفصاح","تصنيف الافتراضات وتاريخ الإعداد"],
   ["٦. التقرير","رأي سلبي أو إيجابي بحسب نوع المهمة"]]},
  {"type":"table","title":"ما لا يفعله المراجع","head":["الحد","السبب"],"rows":[
   ["لا يضمن تحقق الأرقام","المستقبل غير قابل للضمان"],
   ["لا يعبّر عن رأي في جدوى المشروع","خارج نطاق المهمة"],
   ["لا يقبل افتراضًا لمجرد أن الإدارة تؤمن به","المعقولية تحتاج دليلًا"],
   ["لا يخفي افتراضًا جوهريًا","الإفصاح شرط"]]},
  {"type":"p","t":"وفرق مهم بين مهمة الفحص ومهمة الإجراءات المتفق عليها: الفحص يعطي رأيًا عن التجميع والمعقولية، والإجراءات المتفق عليها تعطي تقريرًا بالنتائج الواقعية بلا رأي. والخلط بينهما في التقرير يضلل القارئ."},
  {"type":"note","t":"قاعدة: إن كانت الافتراضات غير معقولة أو التجميع غير متسق، فالنتيجة رأي سلبي أو تحفظ بحسب الجسامة، لا تقرير بلا رأي مع ملاحظة."}],
 "en":[
  {"type":"calc","title":"The sequence","lines":[
   ["1. Purpose and intended use","they set the level of work"],
   ["2. Test the compilation","the arithmetic and the consistency of items"],
   ["3. Evaluate the assumptions","against historical performance and the market"],
   ["4. Consistency with historical statements","the starting point and classification"],
   ["5. Presentation and disclosure","assumption classification and date of preparation"],
   ["6. The report","an adverse or a positive conclusion depending on the engagement"]]},
  {"type":"table","title":"What the auditor does not do","head":["The limit","The reason"],"rows":[
   ["Guarantee the figures","the future cannot be guaranteed"],
   ["Express a view on the project's viability","outside the engagement"],
   ["Accept an assumption because management believes it","reasonableness needs evidence"],
   ["Conceal a significant assumption","disclosure is a condition"]]},
  {"type":"p","t":"An important difference separates an examination from an agreed-upon procedures engagement: the examination gives an opinion on compilation and reasonableness, and agreed-upon procedures give a report of factual findings with no opinion. Mixing them in a report misleads the reader."},
  {"type":"note","t":"The rule: where assumptions are unreasonable or the compilation inconsistent, the result is an adverse opinion or a qualification by severity, not a no-opinion report with a note."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"شركة تعرض توقعات سنة قادمة: مبيعات ١٢٠ مليونًا بنمو ٢٠٪، وهامش إجمالي ٣٠٪، ومصاريف ثابتة ٢٤ مليونًا. والمبيعات التاريخية نمت ٦٪ سنويًا، والهامش ٢٦٪."},
  {"type":"calc","title":"بناء التوقع","lines":[
   ["الهامش الإجمالي = ١٢٠ × ٣٠٪","٣٦ مليونًا"],
   ["الربح التشغيلي = ٣٦ − ٢٤","١٢ مليونًا"],
   ["لو تحقق النمو التاريخي ٦٪ بدل ٢٠٪","مبيعات ١٠٦ ملايين"],
   ["وبهامش ٢٦٪ ومصاريف ٢٤","٥٫٥ مليون ربح تشغيلي"]]},
  {"type":"calc","title":"أثر الافتراض","lines":[
   ["الفرق في الربح التشغيلي = ١٢ − ٥٫٥","٦٫٥ مليون"],
   ["نسبة الفرق إلى الربح المتوقع","٥٤٪"],
   ["هل يوجد دليل على نمو ٢٠٪؟","عقود أو سوق جديد موثق"],
   ["بلا دليل","افتراض غير مدعوم ← تحفظ أو رأي سلبي"]]},
  {"type":"note","t":"القراءة: التوقع ليس خطأً حسابيًا، بل افتراضه الرئيسي يخالف التاريخ بلا دليل. والفرق ٥٤٪ في الربح يعني أن الافتراض جوهري، فيصبح الحكم على معقوليته هو جوهر المهمة."}],
 "en":[
  {"type":"p","t":"A company presents next-year projections: sales of 120 million at 20% growth, a 30% gross margin and fixed costs of 24 million. Historical sales grew 6% a year at a 26% margin."},
  {"type":"calc","title":"Building the projection","lines":[
   ["Gross profit, 120 x 30%","36 million"],
   ["Operating profit, 36 - 24","12 million"],
   ["At the historical 6% growth instead of 20%","sales of 106 million"],
   ["With a 26% margin and costs of 24","operating profit of 5.5 million"]]},
  {"type":"calc","title":"The effect of the assumption","lines":[
   ["The gap in operating profit, 12 - 5.5","6.5 million"],
   ["The gap as a share of projected profit","54%"],
   ["Is there evidence for 20% growth?","contracts or a documented new market"],
   ["With no evidence","an unsupported assumption, so a qualification or adverse opinion"]]},
  {"type":"note","t":"The reading: the projection is not an arithmetic error, but its key assumption contradicts history without evidence. A 54% gap in profit makes the assumption material, so judging its reasonableness is the heart of the engagement."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["المعلومات المستقبلية تُقيَّم على افتراضاتها لا على تحققها.","لا رأي على قابلية التحقق.","توقع = ما تتوقعه الإدارة، تصور = ماذا لو.","الافتراضات عامة وخاصة بالمنشأة.","الاتساق مع القوائم التاريخية شرط.","التجميع يُفحص حسابيًا.","الافتراض الجوهري بلا دليل ينتج تحفظًا أو رأيًا سلبيًا.","الإجراءات المتفق عليها لا تعطي رأيًا.","تصنيف الافتراضات وتاريخ الإعداد إفصاح إلزامي.","الغرض والاستخدام المقصود يحددان مستوى الفحص."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["المبيعات المتوقعة","١٢٠"],
   ["الهامش","٣٠٪"],
   ["الربح التشغيلي","١٢"],
   ["بالنمو التاريخي","١٠٦"],
   ["الربح بالافتراض التاريخي","٥٫٥"],
   ["الفرق","٥٤٪"]]}],
 "en":[
  {"type":"ul","items":["Prospective information is judged on its assumptions, not on achievement.","No opinion on achievability.","A forecast is what management expects, a projection is a what-if.","Assumptions are general and entity-specific.","Consistency with the historical statements is a condition.","The compilation is tested arithmetically.","A material assumption without evidence produces a qualification or an adverse opinion.","Agreed-upon procedures give no opinion.","Classification of assumptions and the date of preparation are required disclosure.","Purpose and intended use set the level of work."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Projected sales","120"],
   ["The margin","30%"],
   ["Operating profit","12"],
   ["At historical growth","106"],
   ["Profit on the historical basis","5.5"],
   ["The gap","54%"]]}]})

dump('es2-15', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["الفكرة ببساطة","The idea"],["الإجراءات","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"اختبار المعلومات المالية المستقبلية",
  "sub":"المستوى النهائي · المراجعة — البند ٧ من منهج الجمعية: التوقع والتصور، وتقييم الافتراضات والاتساق، وحدود التقرير، بمثال رقمي كامل.",
  "tree":[{"t":"المفهوم","kids":["توقع","تصور","الافتراضات","الحدود"]},
          {"t":"الإجراءات","kids":["الغرض","التجميع","الافتراضات","الاتساق"]},
          {"t":"التقرير","kids":["رأي","تحفظ","سلبي","إجراءات متفق عليها"]}],
  "mcq":[
   {"q":"المعلومات المستقبلية تُقيَّم على:","opts":["افتراضاتها","تحققها","عددها","شكلها"],"a":0,"why":"لا يمكن تقييم المستقبل."},
   {"q":"رأي المراجع على قابلية التحقق:","opts":["لا يعبّر عنه","يعبّر عنه دائمًا","يعبّر عنه في التصور","في التوقع فقط"],"a":0,"why":"حد التقرير."},
   {"q":"التصور (projection):","opts":["افتراضات «ماذا لو»","ما تتوقعه الإدارة","قوائم تاريخية","ميزانية معتمدة"],"a":0,"why":"افتراضية."},
   {"q":"التوقع (forecast):","opts":["ما تتوقعه الإدارة","ماذا لو","تصور حر","لا افتراضات"],"a":0,"why":"توقع فعلي."},
   {"q":"الاتساق المطلوب:","opts":["مع القوائم التاريخية","مع توقعات السوق","مع المنافسين","لا اتساق"],"a":0,"why":"نقطة البداية."},
   {"q":"افتراض جوهري بلا دليل:","opts":["تحفظ أو رأي سلبي","تقرير بلا رأي","قبول","إغفال"],"a":0,"why":"المعقولية تحتاج دليلًا."},
   {"q":"الإجراءات المتفق عليها:","opts":["لا تعطي رأيًا","تعطي رأيًا","تعطي ضمانًا مطلقًا","تساوي الفحص"],"a":0,"why":"فرق جوهري."},
   {"q":"١٢٠ × ٣٠٪ =","opts":["٣٦","٢٤","١٢","٣٠"],"a":0,"why":"الهامش."},
   {"q":"٣٦ − ٢٤ =","opts":["١٢","٦","٢٤","٣٦"],"a":0,"why":"الربح التشغيلي."},
   {"q":"نمو ٦٪ بدل ٢٠٪ على مبيعات ١٠٠:","opts":["١٠٦","١٢٠","٩٤","١١٠"],"a":0,"why":"الحساب."},
   {"q":"الإفصاح الإلزامي يشمل:","opts":["تصنيف الافتراضات وتاريخ الإعداد","أسماء الإدارة","المنافسين","التكاليف فقط"],"a":0,"why":"شفافية الافتراض."},
   {"q":"مستوى الفحص يحدده:","opts":["الغرض والاستخدام المقصود","حجم الشركة","الربح","عدد الصفحات"],"a":0,"why":"الغرض أولًا."}]},
 "en":{"title":"Examining prospective financial information",
  "sub":"Final level · Auditing — syllabus item 7: forecast and projection, evaluating assumptions and consistency, the limits of the report, with a full worked example.",
  "tree":[{"t":"The concept","kids":["Forecast","Projection","Assumptions","Limits"]},
          {"t":"Procedures","kids":["Purpose","Compilation","Assumptions","Consistency"]},
          {"t":"The report","kids":["Opinion","Qualification","Adverse","Agreed-upon procedures"]}],
  "mcq":[
   {"q":"Prospective information is judged on:","opts":["Its assumptions","Whether it happened","Its length","Its format"],"a":0,"why":"The future cannot be judged."},
   {"q":"The auditor expresses a view on achievability:","opts":["No","Always","For projections","For forecasts only"],"a":0,"why":"A limit of the report."},
   {"q":"A projection is:","opts":["A what-if set of assumptions","What management expects","Historical statements","An approved budget"],"a":0,"why":"Hypothetical."},
   {"q":"A forecast is:","opts":["What management expects","A what-if","A free projection","Free of assumptions"],"a":0,"why":"An actual expectation."},
   {"q":"The required consistency is with:","opts":["The historical statements","Market forecasts","Competitors","Nothing"],"a":0,"why":"The starting point."},
   {"q":"A material assumption without evidence gives:","opts":["A qualification or adverse opinion","A no-opinion report","Acceptance","Omission"],"a":0,"why":"Reasonableness needs evidence."},
   {"q":"Agreed-upon procedures:","opts":["Give no opinion","Give an opinion","Give absolute assurance","Equal an examination"],"a":0,"why":"A key difference."},
   {"q":"120 x 30% equals:","opts":["36","24","12","30"],"a":0,"why":"The margin."},
   {"q":"36 - 24 equals:","opts":["12","6","24","36"],"a":0,"why":"Operating profit."},
   {"q":"6% growth instead of 20% on sales of 100:","opts":["106","120","94","110"],"a":0,"why":"The arithmetic."},
   {"q":"Required disclosure includes:","opts":["Classification of assumptions and the date of preparation","Management names","Competitors","Costs only"],"a":0,"why":"Transparency of the assumption."},
   {"q":"The level of work is set by:","opts":["Purpose and intended use","Company size","Profit","Page count"],"a":0,"why":"Purpose first."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ٧: «اختبار المعلومات المالية المستقبلية». الشرح والأمثلة والأسئلة من تأليفنا، والمعيار المتعلق بفحص المعلومات المستقبلية يُقرأ من نصه الرسمي.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 7: examining prospective financial information. Explanations, examples and questions are ours; the related standard is read from its official text."})

# ============ es2-16 — other assurance engagements (item 8) =============
S = []
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"مهام التأكد الأخرى هي مهام يعطي فيها المهني استنتاجًا لرفع درجة الثقة في موضوع غير القوائم المالية التاريخية: استدامة، أو مؤشرات أداء، أو نظام رقابة، أو معلومات غير مالية. وهي تشترك مع المراجعة في المنهج وتختلف عنها في الموضوع ومستوى التأكد."},
  {"type":"p","t":"وثلاثة عناصر تحدد أي مهمة تأكد: الموضوع (ما يُقاس)، والمعيار (ما يُقاس به)، ومستوى التأكد (معقول أو محدود). ومن يخلط بين المستويين يقدّم ضمانًا أكبر مما عمل، وهذا أخطر خطأ في هذه المهام."},
  {"type":"table","title":"الفرق عن المراجعة","head":["الوجه","مراجعة القوائم","مهمة تأكد أخرى"],"rows":[
   ["الموضوع","قوائم مالية تاريخية","موضوع آخر (غير مالي غالبًا)"],
   ["المعيار","معايير المحاسبة والتأكد","معيار متفق عليه مناسب للموضوع"],
   ["المستوى","تأكد معقول عادةً","معقول أو محدود بحسب المهمة"],
   ["الصياغة","رأي إيجابي","استنتاج إيجابي أو سلبي"]]},
  {"type":"note","t":"قاعدة: التأكد المحدود لا يعني مهمة أقل جهدًا في التفكير بل إجراءات أقل عمقًا؛ والاستنتاج يُصاغ بصيغة سلبية («لم يظهر لنا ما يدفع للاعتقاد بأن…») لا إيجابية."}],
 "en":[
  {"type":"p","t":"Other assurance engagements are those where a professional gives a conclusion that raises confidence in a subject matter other than historical financial statements: sustainability, performance indicators, a control system or non-financial information. They share the method of an audit and differ in subject matter and level of assurance."},
  {"type":"p","t":"Three elements define any assurance engagement: the subject matter, the criteria used to measure it, and the level of assurance, reasonable or limited. Confusing the levels delivers more assurance than the work supports, the most serious error in these engagements."},
  {"type":"table","title":"Against an audit","head":["Face","A financial statement audit","Another assurance engagement"],"rows":[
   ["Subject matter","Historical financial statements","Another subject, often non-financial"],
   ["Criteria","Accounting and assurance standards","Suitable agreed criteria for that subject"],
   ["Level","Usually reasonable assurance","Reasonable or limited by the engagement"],
   ["Wording","A positive opinion","A positive or a negative conclusion"]]},
  {"type":"note","t":"The rule: limited assurance means fewer procedures rather than less thought; the conclusion is worded negatively, as nothing has come to our attention, rather than positively."}]})

S.append({
 "h_ar":"الإجراءات والتقرير","h_en":"Procedures and the report",
 "ar":[
  {"type":"calc","title":"التسلسل","lines":[
   ["١. قبول المهمة","موضوع مناسب ومعيار مناسب واستقلال"],
   ["٢. اتفاق الشروط","المستوى والمسؤوليات والحدود"],
   ["٣. فهم الموضوع","المصادر والرقابة على البيانات"],
   ["٤. إجراءات بحسب المستوى","فحص أعمق أو إجراءات محدودة"],
   ["٥. تقييم الأدلة","كفاية وملاءمة"],
   ["٦. الاستنتاج","إيجابي أو سلبي بصياغة دقيقة"]]},
  {"type":"table","title":"عناصر التقرير","head":["العنصر","المضمون"],"rows":[
   ["الموضوع والمعيار","ما قيس وبأي معيار"],
   ["المستوى","معقول أو محدود"],
   ["المسؤوليات","المُعدّ والمهني"],
   ["الحدود","ما لا يغطيه الاستنتاج"],
   ["الاستنتاج","صياغة تتفق مع المستوى"]]},
  {"type":"p","t":"والمعيار المناسب شرط جوهري: يجب أن يكون ملائمًا للموضوع، وكاملًا بما يكفي، وموثوقًا، ومحايدًا، ومفهومًا للقارئ. معيار ضعيف يجعل المهمة بلا معنى ولو كانت الإجراءات سليمة."},
  {"type":"note","t":"قاعدة: إذا لم يوجد معيار مناسب، فالمهمة ليست مهمة تأكد بل خدمة أخرى. والقبول بها كمهمة تأكد يضلل المستخدم."}],
 "en":[
  {"type":"calc","title":"The sequence","lines":[
   ["1. Accept the engagement","a suitable subject matter, suitable criteria, independence"],
   ["2. Agree the terms","the level, the responsibilities and the limits"],
   ["3. Understand the subject matter","the sources and the controls over the data"],
   ["4. Procedures at the level chosen","deeper examination or limited procedures"],
   ["5. Evaluate the evidence","sufficiency and appropriateness"],
   ["6. The conclusion","positive or negative, precisely worded"]]},
  {"type":"table","title":"The report's elements","head":["Element","Content"],"rows":[
   ["Subject matter and criteria","what was measured and against what"],
   ["The level","reasonable or limited"],
   ["Responsibilities","the preparer's and the practitioner's"],
   ["The limits","what the conclusion does not cover"],
   ["The conclusion","wording that matches the level"]]},
  {"type":"p","t":"Suitable criteria are a condition: relevant to the subject, complete enough, reliable, neutral and understandable to the reader. Weak criteria make the engagement meaningless even where the procedures are sound."},
  {"type":"note","t":"The rule: where no suitable criteria exist, the work is not an assurance engagement but another service. Accepting it as assurance misleads the user."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"مهمة تأكد محدود على مؤشر «نسبة الطاقة المتجددة من الاستهلاك» في تقرير استدامة: الشركة تقول ٤٢٪. والمراجع نفّذ إجراءات محدودة على بيانات الفواتير والمقاييس."},
  {"type":"calc","title":"الحساب","lines":[
   ["استهلاك الطاقة المتجددة ٤٢٠ ميجاواط ساعة","—"],
   ["الاستهلاك الكلي ١٠٠٠ ميجاواط ساعة","—"],
   ["النسبة = ٤٢٠ ÷ ١٠٠٠","٤٢٪"],
   ["تدقيق الحساب يطابق ما أعلنته الشركة","—"]]},
  {"type":"calc","title":"حدود المهمة","lines":[
   ["مستوى التأكد","محدود"],
   ["الإجراءات","استفسارات وتحليلات ومراجعة عينات"],
   ["لم تُنفَّذ إجراءات فحص كاملة على كل الفواتير","حد يجب ذكره"],
   ["الصياغة الصحيحة","«لم يظهر لنا ما يدفع للاعتقاد بأن النسبة غير معدة وفق المعيار»"]]},
  {"type":"note","t":"لاحظ أن الرقم صحيح وأن المهمة سليمة، لكن الصياغة هي موضع الخطر: لو كتب المراجع «النسبة ٤٢٪ صحيحة» فقد أعطى تأكيدًا معقولًا بلا عمل معقول. الصياغة السلبية ليست تحفظًا لغويًا بل تصريح بمستوى العمل."}],
 "en":[
  {"type":"p","t":"A limited assurance engagement on a sustainability report's renewable share of consumption: the company states 42%. The practitioner performed limited procedures on invoice and meter data."},
  {"type":"calc","title":"The arithmetic","lines":[
   ["Renewable consumption of 420 megawatt hours","-"],
   ["Total consumption of 1,000 megawatt hours","-"],
   ["The ratio, 420 / 1,000","42%"],
   ["Recomputing matches the company's figure","-"]]},
  {"type":"calc","title":"The limits of the engagement","lines":[
   ["The level of assurance","limited"],
   ["The procedures","enquiry, analysis and sample review"],
   ["No full examination of every invoice was performed","a limit to be stated"],
   ["The correct wording","nothing has come to our attention suggesting the ratio is not prepared in accordance with the criteria"]]},
  {"note":"","type":"note","t":"Note that the figure is correct and the engagement sound, but the wording is where the risk sits: writing the 42% is correct would give reasonable assurance without reasonable work. Negative wording is not verbal caution but a statement of the level of work."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["مهمة التأكد تعطي استنتاجًا على موضوع غير القوائم.","ثلاثة عناصر: الموضوع والمعيار ومستوى التأكد.","معقول أو محدود، والصياغة تتبع المستوى.","التأكد المحدود إجراءات أقل لا تفكير أقل.","المعيار يجب أن يكون ملائمًا وكاملًا وموثوقًا ومحايدًا ومفهومًا.","لا معيار مناسب ← ليست مهمة تأكد.","التأكد المعقول يعطي رأيًا إيجابيًا.","التأكد المحدود يعطي استنتاجًا سلبيًا.","اتفاق الشروط يحدد المستوى والحدود.","الاستقلال شرط في كل مهمة تأكد."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["الطاقة المتجددة","٤٢٠"],
   ["الاستهلاك الكلي","١٠٠٠"],
   ["النسبة","٤٢٪"],
   ["المستوى","محدود"]]}],
 "en":[
  {"type":"ul","items":["An assurance engagement gives a conclusion on a subject other than the statements.","Three elements: subject matter, criteria and level of assurance.","Reasonable or limited, and the wording follows the level.","Limited assurance means fewer procedures, not less thought.","Criteria must be relevant, complete, reliable, neutral and understandable.","No suitable criteria means it is not an assurance engagement.","Reasonable assurance gives a positive opinion.","Limited assurance gives a negative conclusion.","The engagement terms set the level and the limits.","Independence is a condition in every assurance engagement."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Renewable energy","420"],
   ["Total consumption","1,000"],
   ["The ratio","42%"],
   ["The level","limited"]]}]})

dump('es2-16', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["الفكرة ببساطة","The idea"],["الإجراءات والتقرير","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"مهام التأكد الأخرى: الإطار والمستويات",
  "sub":"المستوى النهائي · المراجعة — البند ٨ من منهج الجمعية: عناصر مهمة التأكد، والمعيار المناسب، ومستويا التأكد المعقول والمحدود، وصياغة الاستنتاج، بمثال رقمي.",
  "tree":[{"t":"العناصر","kids":["الموضوع","المعيار","المستوى","الاستقلال"]},
          {"t":"المستويات","kids":["معقول","محدود","الصياغة","الحدود"]},
          {"t":"التقرير","kids":["المسؤوليات","الحدود","الاستنتاج"]}],
  "mcq":[
   {"q":"مهمة التأكد تعطي:","opts":["استنتاجًا على موضوع","رأيًا على القوائم فقط","ضمانًا مطلقًا","لا شيء"],"a":0,"why":"موضوع غير القوائم."},
   {"q":"عناصر مهمة التأكد:","opts":["ثلاثة","اثنان","أربعة","لا عناصر"],"a":0,"why":"موضوع ومعيار ومستوى."},
   {"q":"التأكد المحدود:","opts":["إجراءات أقل لا تفكير أقل","لا إجراءات","ضمان مطلق","يساوي المعقول"],"a":0,"why":"فرق في العمق."},
   {"q":"صياغة التأكد المحدود:","opts":["سلبية","إيجابية","تأكيد قاطع","لا صياغة"],"a":0,"why":"لم يظهر لنا ما يدفع."},
   {"q":"المعيار المناسب:","opts":["ملائم وكامل وموثوق ومحايد","أي معيار","معيار الإدارة فقط","لا معيار"],"a":0,"why":"شروط المعيار."},
   {"q":"لا معيار مناسب:","opts":["ليست مهمة تأكد","مهمة تأكد عادية","تأكد معقول","تأكد محدود"],"a":0,"why":"شرط جوهري."},
   {"q":"التأكد المعقول يعطي:","opts":["رأيًا إيجابيًا","استنتاجًا سلبيًا","لا رأي","إقرارًا"],"a":0,"why":"الصياغة تتبع المستوى."},
   {"q":"٤٢٠ ÷ ١٠٠٠:","opts":["٤٢٪","٤٫٢٪","٠٫٤٢٪","٤٢٠٪"],"a":0,"why":"النسبة."},
   {"q":"الاستقلال في مهمة التأكد:","opts":["شرط","اختياري","غير مطلوب","للمراجعة فقط"],"a":0,"why":"شرط قبول."},
   {"q":"اتفاق الشروط يحدد:","opts":["المستوى والحدود","السعر فقط","المدة","الاسم"],"a":0,"why":"حماية الطرفين."},
   {"q":"كتابة «النسبة صحيحة» في تأكد محدود:","opts":["تمنح ضمانًا أكبر من العمل","صحيحة","مطلوبة","لا أثر"],"a":0,"why":"الخطر الأكبر."},
   {"q":"موضوع مهمة التأكد:","opts":["قد يكون غير مالي","مالي دائمًا","قوائم تاريخية فقط","لا يحدد"],"a":0,"why":"مثل الاستدامة."}]},
 "en":{"title":"Other assurance engagements: the framework and the levels",
  "sub":"Final level · Auditing — syllabus item 8: the elements of an assurance engagement, suitable criteria, reasonable and limited assurance, and wording the conclusion, with a worked example.",
  "tree":[{"t":"Elements","kids":["Subject matter","Criteria","Level","Independence"]},
          {"t":"Levels","kids":["Reasonable","Limited","Wording","Limits"]},
          {"t":"The report","kids":["Responsibilities","Limits","The conclusion"]}],
  "mcq":[
   {"q":"An assurance engagement gives:","opts":["A conclusion on a subject matter","An opinion on statements only","Absolute assurance","Nothing"],"a":0,"why":"A subject other than the statements."},
   {"q":"The elements are:","opts":["Three","Two","Four","None"],"a":0,"why":"Subject, criteria and level."},
   {"q":"Limited assurance means:","opts":["Fewer procedures, not less thought","No procedures","Absolute assurance","The same as reasonable"],"a":0,"why":"A difference in depth."},
   {"q":"Limited assurance is worded:","opts":["Negatively","Positively","As a firm assurance","With no wording"],"a":0,"why":"Nothing has come to our attention."},
   {"q":"Suitable criteria are:","opts":["Relevant, complete, reliable and neutral","Any criteria","Management's criteria","None"],"a":0,"why":"The conditions."},
   {"q":"With no suitable criteria:","opts":["It is not an assurance engagement","It is an ordinary one","Reasonable assurance","Limited assurance"],"a":0,"why":"A condition of acceptance."},
   {"q":"Reasonable assurance gives:","opts":["A positive opinion","A negative conclusion","No opinion","A representation"],"a":0,"why":"Wording follows the level."},
   {"q":"420 / 1,000 equals:","opts":["42%","4.2%","0.42%","420%"],"a":0,"why":"The ratio."},
   {"q":"Independence in an assurance engagement is:","opts":["A condition","Optional","Not required","Only for audits"],"a":0,"why":"A condition of acceptance."},
   {"q":"The engagement terms set:","opts":["The level and the limits","The price only","The duration","The name"],"a":0,"why":"Protection for both sides."},
   {"q":"Writing the ratio is correct under limited assurance:","opts":["Gives more assurance than the work","Is correct","Is required","Has no effect"],"a":0,"why":"The biggest risk."},
   {"q":"The subject matter may be:","opts":["Non-financial","Always financial","Only historical statements","Undefined"],"a":0,"why":"Sustainability, for example."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ٨: «مهام تأكد بخلاف مراجعة أو فحص معلومات مالية تاريخية». الشرح والأمثلة والأسئلة من تأليفنا، ومعيار مهام التأكد يُقرأ من نصه الرسمي.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 8: assurance engagements other than audits or reviews of historical financial information. Explanations, examples and questions are ours; the assurance standard is read from its official text."})
