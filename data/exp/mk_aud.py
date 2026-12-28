# -*- coding: utf-8 -*-
import json, os

def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))

# ============ es2-12 — going concern ============
S = []
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"الاستمرارية ليست رأيًا في مستقبل الشركة، بل حكم على قدرتها على الوفاء بالتزاماتها خلال فترة التقييم — اثنا عشر شهرًا على الأقل من تاريخ القوائم في المعتاد. والسؤال العملي: هل توجد حالة عدم يقين جوهرية تثير شكًا كبيرًا في هذه القدرة؟"},
  {"type":"p","t":"والمسؤولية مزدوجة: الإدارة تُعدّ التقييم وتفصح، والمراجع يقيّمه ويستنتج. ولا يحل المراجع محل الإدارة في إعداد التقييم، لكنه لا يقبله بلا فحص. والفرق بين الرأيين يُدار بالدليل لا بالتفاؤل."},
  {"type":"table","title":"المؤشرات","head":["المجموعة","أمثلة"],"rows":[
   ["مالية","صافي التزامات متداولة سالب، قروض قريبة الاستحقاق بلا تجديد، إخلال بتعهدات مالية، خسائر متكررة"],
   ["تشغيلية","فقدان عميل رئيسي، نقص في الإمداد، مشكلات عمالية، اعتماد على منتج واحد"],
   ["أخرى","دعاوى قضائية، تغيّر تشريعي، كوارث، توقف تمويل حكومي"]]},
  {"type":"note","t":"قاعدة: وجود مؤشر لا يعني عدم الاستمرارية. المؤشر يفتح الفحص، والدليل وحده يقرر النتيجة. من يستنتج من المؤشر مباشرة يخطئ في الاتجاهين."}],
 "en":[
  {"type":"p","t":"Going concern is not a view on a company's future but a judgment on its ability to meet obligations over the assessment period, normally at least twelve months from the reporting date. The practical question: is there a material uncertainty that casts significant doubt on that ability?"},
  {"type":"p","t":"Responsibility is shared: management prepares the assessment and discloses, and the auditor evaluates it and concludes. The auditor does not replace management in preparing the assessment but does not accept it unexamined. The gap between the two views is settled by evidence rather than optimism."},
  {"type":"table","title":"The indicators","head":["Group","Examples"],"rows":[
   ["Financial","Net current liabilities, borrowings due shortly with no renewal, covenant breach, recurring losses"],
   ["Operating","Loss of a major customer, supply shortage, labour problems, dependence on one product"],
   ["Other","Litigation, a change in law, a disaster, withdrawal of public funding"]]},
  {"type":"note","t":"The rule: an indicator does not mean the entity is not a going concern. The indicator opens the work, and evidence alone decides the conclusion. Concluding from the indicator alone errs in both directions."}]})

S.append({
 "h_ar":"إجراءات المراجع","h_en":"The auditor's procedures",
 "ar":[
  {"type":"calc","title":"التسلسل","lines":[
   ["١. فهم تقييم الإدارة وأساسه","الفرضيات والمدة والبيانات"],
   ["٢. تقييم العملية","من أعدّها، وهل راجعها الحوكمة"],
   ["٣. اختبار البيانات والافتراضات","بما فيها التدفقات المتوقعة"],
   ["٤. النظر في أحداث لاحقة","قروض جديدة أو سحب تمويل"],
   ["٥. طلب إقرارات مكتوبة","عن الخطط والنية"],
   ["٦. الاستنتاج","لا شك / شك جوهري / أساس غير مناسب"]]},
  {"type":"table","title":"الاستنتاج وأثره في التقرير","head":["الاستنتاج","الأثر"],"rows":[
   ["لا شك جوهري","رأي غير معدَّل"],
   ["شك جوهري مع إفصاح كافٍ","رأي غير معدَّل مع فقرة «حالة عدم يقين جوهرية»"],
   ["شك جوهري مع إفصاح غير كافٍ","رأي معدَّل (تحفظ)"],
   ["أساس الاستمرارية غير مناسب","رأي معاكس"]]},
  {"type":"p","t":"والفقرة الخاصة بحالة عدم اليقين الجوهرية ليست تحفظًا ولا تعديلًا للرأي: هي إشارة صريحة إلى أن القوائم أُعدت على أساس الاستمرارية مع وجود شك، وأن الإفصاح كافٍ. والخلط بينها وبين التحفظ خطأ شائع في الاختبار وفي الممارسة."},
  {"type":"note","t":"قاعدة: الحكم على كفاية الإفصاح جزء من الاستنتاج. شك جوهري مع إفصاح ناقص لا يُنتج رأيًا غير معدَّل مع فقرة، بل رأيًا معدَّلًا لأن الإفصاح نفسه غير كافٍ."}],
 "en":[
  {"type":"calc","title":"The sequence","lines":[
   ["1. Understand management's assessment and its basis","assumptions, period, data"],
   ["2. Evaluate the process","who prepared it, and whether governance reviewed it"],
   ["3. Test the data and assumptions","including the forecast cash flows"],
   ["4. Consider subsequent events","new borrowing or a withdrawal of funding"],
   ["5. Obtain written representations","on plans and intent"],
   ["6. Conclude","no doubt, material uncertainty, or an inappropriate basis"]]},
  {"type":"table","title":"The conclusion and its effect","head":["Conclusion","Effect"],"rows":[
   ["No material uncertainty","An unmodified opinion"],
   ["Material uncertainty with adequate disclosure","An unmodified opinion with a material uncertainty paragraph"],
   ["Material uncertainty with inadequate disclosure","A modified (qualified) opinion"],
   ["The going concern basis is inappropriate","An adverse opinion"]]},
  {"type":"p","t":"The material uncertainty paragraph is neither a qualification nor a modification of the opinion: it points explicitly to statements prepared on a going concern basis where doubt exists and disclosure is adequate. Confusing it with a qualification is a common error in exams and in practice."},
  {"type":"note","t":"The rule: judging the adequacy of disclosure is part of the conclusion. Material uncertainty with inadequate disclosure does not produce an unmodified opinion with a paragraph, but a modified opinion, because the disclosure itself is insufficient."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"شركة قوائمها بتاريخ ٣١ ديسمبر. الأصول المتداولة ٤٢٠، والالتزامات المتداولة ٥٦٠. قرض ٣٠٠ يستحق في سبتمبر من السنة التالية. التدفق النقدي المتوقع للسنة القادمة ٩٠ صافيًا، والاحتياطي النقدي ٢٥. ولم تُبرم اتفاقية تجديد."},
  {"type":"calc","title":"المؤشرات الكمية","lines":[
   ["نسبة التداول = ٤٢٠ ÷ ٥٦٠","٠٫٧٥"],
   ["رأس المال العامل = ٤٢٠ − ٥٦٠","−١٤٠"],
   ["السيولة المتاحة قبل السداد = ٢٥ + ٩٠","١١٥"],
   ["القرض المستحق ٣٠٠ مقابل سيولة ١١٥","فجوة ١٨٥"]]},
  {"type":"calc","title":"الأثر على الاستنتاج","lines":[
   ["هل توجد خطة تمويل موثقة؟","شرط لاستمرار الأساس"],
   ["هل توجد موافقة مبدئية من المُقرض؟","دليل يحتاج تأكيدًا كتابيًا"],
   ["هل الإفصاح يذكر الفجوة والمخاطرة؟","شرط لكفاية الإفصاح"],
   ["النتيجة بلا خطة ولا إفصاح","شك جوهري وإفصاح غير كافٍ ← تحفظ"]]},
  {"type":"note","t":"لاحظ أن الأرقام لا تحكم وحدها: فجوة ١٨٥ لا تعني توقفًا، لكنها تعني أن الأساس يحتاج خطة موثقة وتأكيدًا من المُقرض وإفصاحًا صريحًا. غياب الثلاثة هو ما يحوّل الشك إلى تحفظ."}],
 "en":[
  {"type":"p","t":"A company with a 31 December reporting date. Current assets 420 and current liabilities 560. A 300 loan falls due in September of the following year. The forecast net cash flow for the coming year is 90 and cash held is 25. No renewal facility has been signed."},
  {"type":"calc","title":"The quantitative indicators","lines":[
   ["Current ratio, 420 / 560","0.75"],
   ["Working capital, 420 - 560","-140"],
   ["Liquidity before repayment, 25 + 90","115"],
   ["The 300 loan against liquidity of 115","a gap of 185"]]},
  {"type":"calc","title":"The effect on the conclusion","lines":[
   ["Is there a documented funding plan?","a condition for the basis to hold"],
   ["Is there a lender's indicative agreement?","evidence needing written confirmation"],
   ["Does the disclosure state the gap and the risk?","a condition of adequate disclosure"],
   ["The result with no plan and no disclosure","material uncertainty and inadequate disclosure, so a qualification"]]},
  {"type":"note","t":"Note that the numbers do not decide alone: a gap of 185 does not mean failure, but it means the basis needs a documented plan, a lender confirmation and explicit disclosure. The absence of all three is what turns doubt into a qualification."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["فترة التقييم: ١٢ شهرًا على الأقل من تاريخ القوائم.","المؤشرات مالية وتشغيلية وأخرى.","المؤشر لا يقرر النتيجة، الدليل يقررها.","المراجع يقيّم تقييم الإدارة ولا يعده بدلًا عنها.","شك جوهري + إفصاح كافٍ = رأي غير معدَّل مع فقرة.","شك جوهري + إفصاح ناقص = رأي معدَّل.","أساس غير مناسب = رأي معاكس.","الإقرارات المكتوبة عن الخطط والنية جزء من الدليل.","الأحداث اللاحقة قد تحسم الشك أو تنفيه.","كفاية الإفصاح جزء من الاستنتاج لا ملحق له."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["نسبة التداول","٠٫٧٥"],
   ["رأس المال العامل","−١٤٠"],
   ["السيولة المتاحة","١١٥"],
   ["القرض المستحق","٣٠٠"],
   ["الفجوة","١٨٥"]]}],
 "en":[
  {"type":"ul","items":["The assessment period is at least twelve months from the reporting date.","Indicators are financial, operating and other.","An indicator does not decide; evidence does.","The auditor evaluates management's assessment, not replaces it.","Material uncertainty with adequate disclosure gives an unmodified opinion with a paragraph.","Material uncertainty with inadequate disclosure gives a modified opinion.","An inappropriate basis gives an adverse opinion.","Written representations on plans and intent are part of the evidence.","Subsequent events may settle or remove the doubt.","Adequacy of disclosure is part of the conclusion, not an annex."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Current ratio","0.75"],
   ["Working capital","-140"],
   ["Liquidity available","115"],
   ["The loan due","300"],
   ["The gap","185"]]}]})

dump('es2-12', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["الفكرة ببساطة","The idea"],["إجراءات المراجع","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"الاستمرارية: تقييم الإدارة وفحص المراجع",
  "sub":"المستوى النهائي · المراجعة — البند ٤ من منهج الجمعية: مؤشرات الاستمرارية، وإجراءات المراجع، وأثر الاستنتاج في التقرير، بمثال رقمي كامل.",
  "tree":[{"t":"المفهوم","kids":["فترة التقييم","الشك الجوهري","مسؤولية الإدارة","مسؤولية المراجع"]},
          {"t":"المؤشرات","kids":["مالية","تشغيلية","أخرى","الفحص"]},
          {"t":"الإجراءات","kids":["فهم التقييم","اختبار الافتراضات","أحداث لاحقة","إقرارات"]},
          {"t":"الاستنتاج","kids":["غير معدَّل","فقرة شك","تحفظ","معاكس"]}],
  "mcq":[
   {"q":"فترة تقييم الاستمرارية في المعتاد:","opts":["١٢ شهرًا على الأقل من تاريخ القوائم","٣ أشهر","٥ سنوات","حتى نهاية السنة المالية فقط"],"a":0,"why":"المدة المعيارية."},
   {"q":"من يُعدّ تقييم الاستمرارية:","opts":["الإدارة","المراجع","الجمعية العمومية","المُقرض"],"a":0,"why":"المراجع يقيّمه."},
   {"q":"نسبة تداول ٠٫٧٥ ورأس مال عامل سالب:","opts":["مؤشر يستدعي الفحص","دليل على التوقف","لا معنى له","يُلغي التقييم"],"a":0,"why":"مؤشر لا نتيجة."},
   {"q":"شك جوهري مع إفصاح كافٍ:","opts":["رأي غير معدَّل مع فقرة","رأي معاكس","تحفظ","لا رأي"],"a":0,"why":"الفقرة ليست تعديلًا."},
   {"q":"شك جوهري مع إفصاح ناقص:","opts":["رأي معدَّل","رأي غير معدَّل","لا أثر","رأي معاكس"],"a":0,"why":"الإفصاح غير كافٍ."},
   {"q":"أساس الاستمرارية غير مناسب:","opts":["رأي معاكس","تحفظ","فقرة","غير معدَّل"],"a":0,"why":"الأثر الأشد."},
   {"q":"المراجع يحل محل الإدارة في إعداد التقييم:","opts":["لا","نعم","عند الغياب","دائمًا"],"a":0,"why":"الفحص لا الإعداد."},
   {"q":"الإقرارات المكتوبة عن النية:","opts":["جزء من الدليل","لا قيمة لها","بديل عن الفحص","ممنوعة"],"a":0,"why":"دليل إضافي."},
   {"q":"فجوة ١٨٥ بين قرض ٣٠٠ وسيولة ١١٥:","opts":["تحتاج خطة وتأكيدًا وإفصاحًا","تعني التوقف","تُهمل","تُحل تلقائيًا"],"a":0,"why":"الأرقام تفتح الفحص."},
   {"q":"الأحداث اللاحقة:","opts":["قد تحسم الشك","لا تُنظر","تُهمل بعد التاريخ","تكفي وحدها"],"a":0,"why":"دليل قوي."},
   {"q":"كفاية الإفصاح:","opts":["جزء من الاستنتاج","ملحق اختياري","مسؤولية الجمعية","لا تُفحص"],"a":0,"why":"تحدد نوع الرأي."},
   {"q":"المؤشر التشغيلي مثال:","opts":["فقدان عميل رئيسي","إخلال بتعهد","دعوى قضائية","تغيّر تشريعي"],"a":0,"why":"تشغيلي لا مالي."}]},
 "en":{"title":"Going concern: management's assessment and the auditor's evaluation",
  "sub":"Final level · Auditing — syllabus item 4: indicators, the auditor's procedures, the effect on the report, with a full worked example.",
  "tree":[{"t":"The concept","kids":["The assessment period","Significant doubt","Management's duty","The auditor's duty"]},
          {"t":"Indicators","kids":["Financial","Operating","Other","The work"]},
          {"t":"Procedures","kids":["Understand the assessment","Test assumptions","Subsequent events","Representations"]},
          {"t":"Conclusion","kids":["Unmodified","A doubt paragraph","Qualified","Adverse"]}],
  "mcq":[
   {"q":"The going concern assessment period is normally:","opts":["At least twelve months from the reporting date","Three months","Five years","The financial year only"],"a":0,"why":"The standard period."},
   {"q":"Who prepares the assessment?","opts":["Management","The auditor","The general meeting","The lender"],"a":0,"why":"The auditor evaluates it."},
   {"q":"A current ratio of 0.75 with negative working capital is:","opts":["An indicator that calls for work","Proof of failure","Meaningless","A reason to stop"],"a":0,"why":"An indicator, not a conclusion."},
   {"q":"Material uncertainty with adequate disclosure:","opts":["An unmodified opinion with a paragraph","An adverse opinion","A qualification","No opinion"],"a":0,"why":"The paragraph is not a modification."},
   {"q":"Material uncertainty with inadequate disclosure:","opts":["A modified opinion","An unmodified opinion","No effect","An adverse opinion"],"a":0,"why":"The disclosure is insufficient."},
   {"q":"An inappropriate going concern basis gives:","opts":["An adverse opinion","A qualification","A paragraph","An unmodified opinion"],"a":0,"why":"The heaviest effect."},
   {"q":"The auditor replaces management in preparing the assessment:","opts":["No","Yes","Where absent","Always"],"a":0,"why":"Evaluation, not preparation."},
   {"q":"Written representations on intent are:","opts":["Part of the evidence","Worthless","A substitute for work","Banned"],"a":0,"why":"Supporting evidence."},
   {"q":"A gap of 185 between a 300 loan and 115 of liquidity:","opts":["Needs a plan, a confirmation and disclosure","Means failure","Is ignored","Resolves itself"],"a":0,"why":"Numbers open the work."},
   {"q":"Subsequent events:","opts":["May settle the doubt","Are not considered","Are ignored after the date","Suffice alone"],"a":0,"why":"Strong evidence."},
   {"q":"Adequacy of disclosure is:","opts":["Part of the conclusion","An optional annex","The Society's duty","Not examined"],"a":0,"why":"It sets the opinion type."},
   {"q":"An operating indicator is:","opts":["Loss of a major customer","A covenant breach","Litigation","A change in law"],"a":0,"why":"Operating rather than financial."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ٤: «الاستمرارية». الشرح والأمثلة والأسئلة من تأليفنا، والمعايير المشار إليها تُقرأ من نصها الرسمي الصادر عن المجلس الدولي لمعايير التأكد (IAASB) وعن الجمعية.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 4: going concern. Explanations, examples and questions are ours; the standards referred to are read from their official text issued by the IAASB and the Society."})

# ============ es2-13 — accounting estimates ============
S = []
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"التقدير المحاسبي رقم لا يمكن قياسه بدقة، فيُقدَّر بمدى. ومهمة المراجع ليست أن يجد «الرقم الصحيح» بل أن يحكم على معقولية تقدير الإدارة في ضوء المعيار المحاسبي والأدلة، وأن يكتشف ما إذا كان التقدير متحيزًا في اتجاه واحد."},
  {"type":"p","t":"والتحيز ليس اتهامًا بالنصب بل ظاهرة إحصائية: إدارة تختار دائمًا الطرف المتفائل من المدى تُنتج تقديرًا متحيزًا ولو كان كل اختيار منفردًا مبرَّرًا. والمراجع يقيس الاتجاه عبر السنوات وعبر البنود لا في تقدير واحد."},
  {"type":"table","title":"مخاطر التقدير","head":["العامل","الأثر"],"rows":[
   ["درجة عدم اليقين","كلما زاد المدى زادت المخاطرة"],
   ["تعقيد النموذج","افتراضات أكثر تعني أخطاء أكثر"],
   ["الأهمية النسبية","تقدير كبير يغيّر الصورة"],
   ["التحيز المحتمل","اختيار طرف المدى بانتظام"],
   ["البيانات المتاحة","غياب بيانات سوقية يرفع المخاطرة"]]},
  {"type":"note","t":"قاعدة: التقدير المعقول ليس الرقم الأوسط في المدى، بل الرقم الذي يدعمه دليل. والمدى نفسه تقدير، فلا يُستخدم كبديل عن الفحص."}],
 "en":[
  {"type":"p","t":"An accounting estimate is a number that cannot be measured precisely, so it is estimated as a range. The auditor's task is not to find the right number but to judge whether management's estimate is reasonable under the accounting standard and the evidence, and to detect whether it is biased in one direction."},
  {"type":"p","t":"Bias is not an accusation of fraud but a statistical phenomenon: management that always picks the optimistic end of the range produces a biased estimate even when each individual choice is defensible. The auditor measures the direction across years and across items, not in one estimate."},
  {"type":"table","title":"The risks in an estimate","head":["Factor","Effect"],"rows":[
   ["The degree of uncertainty","a wider range means more risk"],
   ["Model complexity","more assumptions mean more error"],
   ["Materiality","a large estimate changes the picture"],
   ["Possible bias","a consistent choice of one end"],
   ["Available data","no market data raises the risk"]]},
  {"type":"note","t":"The rule: a reasonable estimate is not the midpoint of the range but the number the evidence supports. The range is itself an estimate, so it does not replace the work."}]})

S.append({
 "h_ar":"إجراءات المراجع","h_en":"The auditor's procedures",
 "ar":[
  {"type":"calc","title":"ثلاثة مسارات","lines":[
   ["١. فحص كيف أعدّت الإدارة التقدير","البيانات والافتراضات والنموذج"],
   ["٢. مراجعة أحداث لاحقة تحسم التقدير","تحصيلات فعلية أو تسويات"],
   ["٣. إعداد تقدير مستقل ومقارنته","بمدى معقول يحدده المراجع"]]},
  {"type":"table","title":"مؤشرات التحيز","head":["المؤشر","الدلالة"],"rows":[
   ["التقدير دائمًا في طرف متحفظ","تحيز منهجي في الاتجاه الآخر"],
   ["تغيّر الافتراضات بلا سبب موثق","تعديل للنتيجة لا للواقع"],
   ["اختيار نقطة من المدى بلا دليل","تفضيل النتيجة"],
   ["مقارنة بالتقديرات السابقة","نمط متكرر في اتجاه واحد"],
   ["ضغط لتحقيق هدف أرباح","دافع للتحيز"]]},
  {"type":"p","t":"ولا يُطلب من المراجع أن يعيد بناء كل تقدير من الصفر: يُطلب أن يصل إلى نتيجة مدعومة. والإجراء يختلف بحسب المخاطرة: تقدير بسيط ببيانات كافية يُفحص بالتحليل والمراجعة، وتقدير معقد بمخاطرة عالية يحتاج تقديرًا مستقلًا أو خبيرًا."},
  {"type":"note","t":"قاعدة: إن خرج تقدير الإدارة عن مدى المراجع المعقول، فالنتيجة تحريف محتمل يُجمع مع غيره ويُقيَّم إجمالًا قبل الحكم على القوائم. التحريف الفردي الصغير ليس صغيرًا إذا تكرر في الاتجاه نفسه."}],
 "en":[
  {"type":"calc","title":"Three routes","lines":[
   ["1. Review how management made the estimate","data, assumptions and model"],
   ["2. Review subsequent events that settle it","actual collections or settlements"],
   ["3. Develop an independent estimate and compare","against a reasonable range the auditor sets"]]},
  {"type":"table","title":"Indicators of bias","head":["Indicator","What it suggests"],"rows":[
   ["The estimate always at the prudent end","systematic bias in the other direction"],
   ["Assumptions changed with no documented reason","adjusting the answer, not the facts"],
   ["A point in the range chosen with no support","a preferred outcome"],
   ["Comparison with prior estimates","a repeated pattern in one direction"],
   ["Pressure to hit an earnings target","an incentive to bias"]]},
  {"type":"p","t":"The auditor is not asked to rebuild every estimate from scratch but to reach a supported conclusion. The work varies with risk: a simple estimate with sufficient data is examined by analysis and review, and a complex, high-risk estimate needs an independent estimate or a specialist."},
  {"type":"note","t":"The rule: where management's estimate falls outside the auditor's reasonable range, the result is a likely misstatement, accumulated with others and judged in aggregate before concluding on the statements. A small individual misstatement is not small when it repeats in one direction."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"مخصص ضمانات: الإدارة قدّرت ٤٥ مليونًا بناءً على نسبة مطالبات ٣٪ من مبيعات ١٫٥ مليار. والمراجع بنى مدى معقولًا من ٤٤ إلى ٥٨ مليونًا بنسب مطالبات ٢٫٩٪ إلى ٣٫٩٪."},
  {"type":"calc","title":"الحساب","lines":[
   ["تقدير الإدارة = ٣٪ × ١٫٥ مليار","٤٥ مليونًا"],
   ["حد المراجع الأدنى = ٢٫٩٪ × ١٫٥ مليار","٤٣٫٥ مليونًا"],
   ["حد المراجع الأعلى = ٣٫٩٪ × ١٫٥ مليار","٥٨٫٥ مليونًا"],
   ["تقدير الإدارة داخل المدى لكن قريبًا من طرفه","دلالة تحيز محتمل"]]},
  {"type":"calc","title":"الاختبار الثاني","lines":[
   ["المطالبات الفعلية في السنة التالية","٥٢ مليونًا"],
   ["الفرق عن التقدير = ٥٢ − ٤٥","٧ ملايين نقص في المخصص"],
   ["نسبة الفرق إلى المخصص","١٥٫٦٪"],
   ["نسبة الفرق إلى الأهمية النسبية","بحسب ما يحدده المراجع"]]},
  {"type":"note","t":"القراءة: التقدير داخل المدى لا يعني السلامة. اقترابه المستمر من الطرف المنخفض مع مطالبات فعلية أعلى يعني تحيزًا، والتحيز المتكرر يُعالج كتحريف محتمل لا كتقدير مقبول."}],
 "en":[
  {"type":"p","t":"A warranty provision: management estimated 45 million on a 3% claims rate over sales of 1.5 billion. The auditor built a reasonable range of 44 to 58 million using claims rates of 2.9% to 3.9%."},
  {"type":"calc","title":"The arithmetic","lines":[
   ["Management's estimate, 3% x 1.5 billion","45 million"],
   ["The auditor's lower bound, 2.9% x 1.5 billion","43.5 million"],
   ["The auditor's upper bound, 3.9% x 1.5 billion","58.5 million"],
   ["The estimate sits inside the range but near its edge","a sign of possible bias"]]},
  {"type":"calc","title":"The second test","lines":[
   ["Actual claims in the following year","52 million"],
   ["The gap to the estimate, 52 - 45","7 million under-provided"],
   ["The gap as a share of the provision","15.6%"],
   ["The gap against materiality","as the auditor sets it"]]},
  {"type":"note","t":"The reading: an estimate inside the range is not automatically sound. A repeated position at the low end against higher actual claims is bias, and repeated bias is treated as a likely misstatement rather than an acceptable estimate."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["التقدير رقم بمدى لا رقم دقيق.","المطلوب معقولية التقدير لا الرقم الصحيح.","التحيز ظاهرة اتجاهية لا اتهام.","ثلاثة مسارات: فحص الإعداد، أحداث لاحقة، تقدير مستقل.","المدى المعقول يحدده المراجع بالدليل.","داخل المدى لا يعني السلامة.","الاقتراب المتكرر من طرف واحد مؤشر تحيز.","التحريفات المحتملة تُجمع وتُقيَّم إجمالًا.","التقدير المعقد يحتاج خبيرًا أو تقديرًا مستقلًا.","الافتراضات تُختبر وتُوثَّق أسباب تغيّرها."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["تقدير الإدارة","٤٥ مليونًا"],
   ["حد أدنى","٤٣٫٥"],
   ["حد أعلى","٥٨٫٥"],
   ["المطالبات الفعلية","٥٢"],
   ["النقص في المخصص","٧ ملايين"]]}],
 "en":[
  {"type":"ul","items":["An estimate is a number with a range, not a precise figure.","The test is reasonableness, not the right number.","Bias is directional, not an accusation.","Three routes: review the process, subsequent events, an independent estimate.","The auditor sets the reasonable range from evidence.","Inside the range does not mean sound.","A repeated position at one edge indicates bias.","Likely misstatements are accumulated and judged in aggregate.","A complex estimate needs a specialist or an independent estimate.","Assumptions are tested and changes documented."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Management's estimate","45 million"],
   ["Lower bound","43.5"],
   ["Upper bound","58.5"],
   ["Actual claims","52"],
   ["Under-provision","7 million"]]}]})

dump('es2-13', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["الفكرة ببساطة","The idea"],["الإجراءات","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"مراجعة التقديرات المحاسبية",
  "sub":"المستوى النهائي · المراجعة — البند ٥ من منهج الجمعية: مخاطر التقدير، والمسارات الثلاثة لفحصه، ومؤشرات التحيز، ومثال رقمي كامل على مخصص الضمانات.",
  "tree":[{"t":"المفهوم","kids":["المدى","عدم اليقين","التحيز","الأهمية"]},
          {"t":"الإجراءات","kids":["فحص الإعداد","أحداث لاحقة","تقدير مستقل","خبير"]},
          {"t":"التحيز","kids":["الاتجاه","التكرار","الدافع","التوثيق"]},
          {"t":"النتيجة","kids":["داخل المدى","خارج المدى","تجميع","الحكم"]}],
  "mcq":[
   {"q":"التقدير المحاسبي:","opts":["رقم بمدى","رقم دقيق","لا يخضع للمراجعة","رأي إداري حر"],"a":0,"why":"طبيعته."},
   {"q":"المطلوب من المراجع:","opts":["معقولية التقدير","الرقم الصحيح","إعادة بناء كل تقدير","اعتماد الإدارة"],"a":0,"why":"حكم لا استبدال."},
   {"q":"التحيز يُقاس:","opts":["بالاتجاه عبر الزمن والبنود","بتقدير واحد","بعدد الموظفين","بالميزانية"],"a":0,"why":"ظاهرة اتجاهية."},
   {"q":"تقدير الإدارة ٣٪ × ١٫٥ مليار:","opts":["٤٥ مليونًا","١٥ مليونًا","٥٨٫٥","٤٣٫٥"],"a":0,"why":"الحساب المباشر."},
   {"q":"تقدير داخل المدى:","opts":["لا يعني السلامة","يعني السلامة","يُلغي الفحص","يُقبل دائمًا"],"a":0,"why":"الموضع داخل المدى مهم."},
   {"q":"الاقتراب المتكرر من الطرف المنخفض:","opts":["مؤشر تحيز","دليل دقة","لا معنى له","مطلوب"],"a":0,"why":"نمط لا صدفة."},
   {"q":"التحريفات المحتملة:","opts":["تُجمع وتُقيَّم إجمالًا","تُهمل","تُقيَّم فردًا فردًا فقط","تُبلَّغ فقط"],"a":0,"why":"الأثر التراكمي."},
   {"q":"تقدير معقد عالي المخاطرة:","opts":["يحتاج تقديرًا مستقلًا أو خبيرًا","يُقبل بلا فحص","يُترك للإدارة","يُلغى"],"a":0,"why":"مخاطرة أعلى."},
   {"q":"تغيّر الافتراضات بلا سبب موثق:","opts":["مؤشر تحيز","دليل تحسّن","لا أثر","مطلوب"],"a":0,"why":"تعديل النتيجة."},
   {"q":"المدى المعقول يحدده:","opts":["المراجع بالدليل","الإدارة","المُصدر","السوق"],"a":0,"why":"حكم مهني مدعوم."},
   {"q":"الأحداث اللاحقة:","opts":["دليل قوي على التقدير","لا تُستخدم","تُهمل","تكفي وحدها"],"a":0,"why":"تحسم التقدير."},
   {"q":"مطالبات فعلية ٥٢ وتقدير ٤٥:","opts":["نقص ٧ ملايين","زيادة ٧","لا فرق","تحريف صفر"],"a":0,"why":"٥٢ − ٤٥."}]},
 "en":{"title":"Reviewing accounting estimates",
  "sub":"Final level · Auditing — syllabus item 5: the risks in an estimate, three routes to examine it, indicators of bias, and a full worked example on a warranty provision.",
  "tree":[{"t":"The concept","kids":["The range","Uncertainty","Bias","Materiality"]},
          {"t":"Procedures","kids":["Review the process","Subsequent events","Independent estimate","A specialist"]},
          {"t":"Bias","kids":["Direction","Repetition","Incentive","Documentation"]},
          {"t":"The result","kids":["Inside the range","Outside it","Aggregation","Judgment"]}],
  "mcq":[
   {"q":"An accounting estimate is:","opts":["A number with a range","A precise figure","Outside audit","A free management view"],"a":0,"why":"Its nature."},
   {"q":"The auditor is required to judge:","opts":["Reasonableness","The right number","Every estimate from scratch","Management's view"],"a":0,"why":"Judgment, not substitution."},
   {"q":"Bias is measured:","opts":["By direction across time and items","By one estimate","By headcount","By budget"],"a":0,"why":"A directional phenomenon."},
   {"q":"A 3% rate on 1.5 billion gives:","opts":["45 million","15 million","58.5","43.5"],"a":0,"why":"The direct calculation."},
   {"q":"An estimate inside the range:","opts":["Is not automatically sound","Is sound","Removes the work","Is always accepted"],"a":0,"why":"Position within the range matters."},
   {"q":"A repeated position at the low end:","opts":["Indicates bias","Proves precision","Means nothing","Is required"],"a":0,"why":"A pattern, not chance."},
   {"q":"Likely misstatements are:","opts":["Accumulated and judged in aggregate","Ignored","Judged only individually","Only reported"],"a":0,"why":"Cumulative effect."},
   {"q":"A complex, high-risk estimate:","opts":["Needs an independent estimate or a specialist","Is accepted unexamined","Is left to management","Is removed"],"a":0,"why":"Higher risk."},
   {"q":"Assumptions changed with no documented reason:","opts":["Indicate bias","Show improvement","Have no effect","Are required"],"a":0,"why":"Adjusting the answer."},
   {"q":"The reasonable range is set by:","opts":["The auditor on evidence","Management","The issuer","The market"],"a":0,"why":"A supported judgment."},
   {"q":"Subsequent events are:","opts":["Strong evidence on the estimate","Unusable","Ignored","Sufficient alone"],"a":0,"why":"They settle the estimate."},
   {"q":"Actual claims of 52 against an estimate of 45:","opts":["A 7 million under-provision","A 7 million over-provision","No difference","Zero misstatement"],"a":0,"why":"52 - 45."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ٥: «مراجعة التقديرات المحاسبية». الشرح والأمثلة والأسئلة من تأليفنا، ومعيار التقديرات المحاسبية يُقرأ من نصه الرسمي الصادر عن المجلس الدولي لمعايير التأكد.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 5: review of accounting estimates. Explanations, examples and questions are ours; the standard on accounting estimates is read from its official text issued by the IAASB."})

# ============ es2-14 — fair value measurement ============
S = []
S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"قياس القيمة العادلة تقدير بدرجة أعلى من الحرية: لا سعر سوق مباشر في كثير من الحالات، فتُستخدم نماذج ومدخلات. ومهمة المراجع أن يحكم على النموذج والمدخلات والافتراضات وعلى الإفصاح عن درجة عدم اليقين — لا أن يقرر القيمة بنفسه."},
  {"type":"p","t":"والمعيار المحاسبي يرتب المدخلات في ثلاث درجات: مدخلات مستوى أول من أسعار أسواق نشطة لنفس الأصل، ومستوى ثانٍ من أسعار قابلة للملاحظة لأصول مشابهة، ومستوى ثالث من مدخلات غير قابلة للملاحظة. والدرجة تحدد حجم الفحص وحجم الإفصاح."},
  {"type":"table","title":"الدرجات وأثرها","head":["الدرجة","المدخل","أثرها على المراجعة"],"rows":[
   ["الأولى","سعر من سوق نشط","فحص مصدر السعر وتوقيته"],
   ["الثانية","مدخلات قابلة للملاحظة","فحص المصدر والاتساق"],
   ["الثالثة","مدخلات غير قابلة للملاحظة","فحص النموذج والافتراضات والحساسية"]]},
  {"type":"note","t":"قاعدة: المدخلات غير القابلة للملاحظة ليست خطأً، لكنها تفرض على المراجع أن يفهم كيف أثّرت في القيمة وأن يفحص حساسيتها، وأن يتأكد من الإفصاح عنها."}],
 "en":[
  {"type":"p","t":"Fair value measurement is an estimate with more freedom: a direct market price is often absent, so models and inputs are used. The auditor judges the model, the inputs and the assumptions, and the disclosure of the uncertainty, rather than deciding the value."},
  {"type":"p","t":"The accounting standard ranks inputs in three levels: level one from quoted prices in an active market for the same asset, level two from observable prices for similar assets, and level three from unobservable inputs. The level sets how much work and how much disclosure are needed."},
  {"type":"table","title":"The levels and their effect","head":["Level","The input","Effect on the audit"],"rows":[
   ["One","A price from an active market","Test the source and the timing"],
   ["Two","Observable inputs","Test the source and consistency"],
   ["Three","Unobservable inputs","Test the model, the assumptions and sensitivity"]]},
  {"type":"note","t":"The rule: unobservable inputs are not an error, but they require the auditor to understand how they moved the value, to test their sensitivity and to confirm they are disclosed."}]})

S.append({
 "h_ar":"إجراءات المراجع","h_en":"The auditor's procedures",
 "ar":[
  {"type":"calc","title":"التسلسل","lines":[
   ["١. فهم عملية القياس","من أعدّها وبأي نموذج"],
   ["٢. تقييم النموذج","مناسبته للأصل وظروفه"],
   ["٣. اختبار المدخلات","مصدرها وتوقيتها واتساقها"],
   ["٤. اختبار الحساسية","أثر تغيّر المدخل الرئيسي"],
   ["٥. خبير عند الحاجة","لتقييم نماذج معقدة"],
   ["٦. الإفصاح","الدرجة والافتراضات والحساسية"]]},
  {"type":"table","title":"مؤشرات الخطر","head":["المؤشر","الدلالة"],"rows":[
   ["نموذج داخلي بلا مقارنة خارجية","دليل ضعيف على المعقولية"],
   ["مدخلات غير قابلة للملاحظة بوزن كبير","عدم يقين مرتفع"],
   ["تغيّر النموذج بلا سبب","تحيّز محتمل"],
   ["قياس في سوق غير نشط","سعر لا يمثل القيمة العادلة تلقائيًا"],
   ["إفصاح مختصر عن الدرجة الثالثة","خطر على كفاية الإفصاح"]]},
  {"type":"p","t":"ولا يُطلب من المراجع أن يعيد تقييم الأصل بنفسه، لكنه مسؤول عن الحكم على معقولية القياس. والفرق بين الحالتين هو الفرق بين أن تقول «النموذج معقول ومدخلاته مدعومة» وأن تقول «الإدارة قالت إنه معقول»."},
  {"type":"note","t":"قاعدة: اختبار الحساسية هو أقوى إجراء في الدرجة الثالثة. إن كان تغيّر معقول في مدخل واحد يغيّر القيمة بنسبة جوهرية، فعدم اليقين جوهري ويجب أن يظهر في الإفصاح."}],
 "en":[
  {"type":"calc","title":"The sequence","lines":[
   ["1. Understand the measurement process","who prepared it and with which model"],
   ["2. Evaluate the model","its suitability for the asset and its circumstances"],
   ["3. Test the inputs","their source, timing and consistency"],
   ["4. Test sensitivity","the effect of a change in the key input"],
   ["5. Use a specialist where needed","to evaluate complex models"],
   ["6. Disclosure","the level, the assumptions and the sensitivity"]]},
  {"type":"table","title":"Risk indicators","head":["Indicator","What it suggests"],"rows":[
   ["An internal model with no external comparison","weak evidence of reasonableness"],
   ["Unobservable inputs carrying large weight","high uncertainty"],
   ["A model changed with no reason","possible bias"],
   ["A measurement in an inactive market","a price that is not automatically fair value"],
   ["Thin disclosure on level three","a risk to adequate disclosure"]]},
  {"type":"p","t":"The auditor is not asked to revalue the asset but is responsible for judging whether the measurement is reasonable. The difference is between saying the model is sound and its inputs supported, and saying management said it was reasonable."},
  {"type":"note","t":"The rule: sensitivity testing is the strongest procedure at level three. Where a plausible change in one input moves the value materially, the uncertainty is material and must appear in the disclosure."}]})

S.append({
 "h_ar":"مثال رقمي كامل","h_en":"A full worked example",
 "ar":[
  {"type":"p","t":"عقار استثماري بمدخلات غير قابلة للملاحظة: تدفقات سنوية ١٢ مليونًا، ونمو ٢٪، ومعدل خصم ٨٪. الإدارة قيّمته على هذا الأساس."},
  {"type":"calc","title":"القياس الأساسي","lines":[
   ["القيمة = ١٢ × ١٫٠٢ ÷ (٠٫٠٨ − ٠٫٠٢)","٢٠٤ ملايين"],
   ["لو ارتفع معدل الخصم إلى ٩٪","١٢ × ١٫٠٢ ÷ ٠٫٠٧ = ١٧٤٫٩"],
   ["لو انخفض إلى ٧٪","١٢ × ١٫٠٢ ÷ ٠٫٠٥ = ٢٤٤٫٨"],
   ["المدى من تغيّر نقطة واحدة في الخصم","١٧٤٫٩ إلى ٢٤٤٫٨"]]},
  {"type":"calc","title":"الأثر على الفحص والإفصاح","lines":[
   ["تغيّر ١٪ في الخصم يحرك القيمة ٣٠ مليونًا","جوهرية محتملة"],
   ["هل الإفصاح يذكر المدى والافتراض؟","شرط الكفاية"],
   ["هل توجد مقارنة بصفقات مماثلة؟","دليل خارجي مساعد"],
   ["غياب الاثنين","قصور في الإفصاح لا في الحساب"]]},
  {"type":"note","t":"القراءة: الحساب سليم والقياس معقول، لكن تغيّر نقطة واحدة يحرك القيمة ٣٠ مليونًا، فهذا عدم يقين جوهري يجب أن يُفصح عنه بمدى. والقصور هنا في الإفصاح لا في المعادلة."}],
 "en":[
  {"type":"p","t":"An investment property with unobservable inputs: annual flows of 12 million, 2% growth and an 8% discount rate. Management valued it on that basis."},
  {"type":"calc","title":"The base measurement","lines":[
   ["Value, 12 x 1.02 / (0.08 - 0.02)","204 million"],
   ["At a 9% discount rate","12 x 1.02 / 0.07 = 174.9"],
   ["At 7%","12 x 1.02 / 0.05 = 244.8"],
   ["The range from a one point change in the rate","174.9 to 244.8"]]},
  {"type":"calc","title":"The effect on work and disclosure","lines":[
   ["A one point change moves value by 30 million","potentially material"],
   ["Does the disclosure state the range and the assumption?","a condition of adequacy"],
   ["Is there a comparison with comparable transactions?","supporting external evidence"],
   ["Absent both","a disclosure gap rather than an arithmetic one"]]},
  {"type":"note","t":"The reading: the arithmetic is sound and the measurement reasonable, but a one point change moves value by 30 million, so this is material uncertainty that must be disclosed as a range. The gap is in disclosure, not in the formula."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["القيمة العادلة تقدير بدرجات مدخلات.","ثلاث درجات: سوق نشط، قابل للملاحظة، غير قابل للملاحظة.","الدرجة تحدد حجم الفحص والإفصاح.","المراجع يحكم على النموذج والمدخلات لا على القيمة وحدها.","اختبار الحساسية أقوى إجراء في الدرجة الثالثة.","تغيّر معقول في مدخل واحد قد يجعل عدم اليقين جوهريًا.","السوق غير النشط لا يعطي قيمة عادلة تلقائيًا.","تغيّر النموذج بلا سبب مؤشر تحيز.","الخبير يُستخدم لتقييم النماذج المعقدة.","قصور الإفصاح عن المدى يعالج بتعديل الرأي لا بتعديل الحساب."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["التدفق السنوي","١٢ مليونًا"],
   ["النمو","٢٪"],
   ["الخصم","٨٪"],
   ["القيمة","٢٠٤"],
   ["مدى الخصم ٧–٩٪","١٧٤٫٩ – ٢٤٤٫٨"]]}],
 "en":[
  {"type":"ul","items":["Fair value is an estimate with input levels.","Three levels: active market, observable, unobservable.","The level sets the work and the disclosure.","The auditor judges the model and the inputs, not the value alone.","Sensitivity testing is the strongest procedure at level three.","A plausible change in one input can make the uncertainty material.","An inactive market does not give fair value automatically.","A model changed with no reason indicates bias.","A specialist is used to evaluate complex models.","A disclosure gap on the range is met by modifying the opinion, not the arithmetic."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["Annual flow","12 million"],
   ["Growth","2%"],
   ["The discount rate","8%"],
   ["The value","204"],
   ["The 7-9% range","174.9 to 244.8"]]}]})

dump('es2-14', {
 "crumb_ar":"المستوى النهائي · المراجعة","crumb_en":"Final level · Auditing",
 "chips":[["الفكرة ببساطة","The idea"],["الإجراءات","Procedures"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]],
 "sections":S,
 "ar":{"title":"مراجعة قياس القيمة العادلة",
  "sub":"المستوى النهائي · المراجعة — البند ٦ من منهج الجمعية: درجات المدخلات الثلاث، وإجراءات المراجع، واختبار الحساسية، والإفصاح، بمثال رقمي كامل.",
  "tree":[{"t":"المفهوم","kids":["القيمة العادلة","المدخلات","الدرجات","عدم اليقين"]},
          {"t":"الإجراءات","kids":["فهم العملية","النموذج","المدخلات","الحساسية"]},
          {"t":"المخاطر","kids":["نموذج داخلي","سوق غير نشط","تغيّر النموذج","الإفصاح"]},
          {"t":"النتيجة","kids":["معقول","غير مدعوم","قصور إفصاح","تعديل"]}],
  "mcq":[
   {"q":"درجات المدخلات:","opts":["ثلاث","اثنتان","أربع","لا درجات"],"a":0,"why":"المستوى المحاسبي."},
   {"q":"المستوى الأول:","opts":["سعر من سوق نشط لنفس الأصل","مدخل غير قابل للملاحظة","تقدير الإدارة","سعر مشابه"],"a":0,"why":"أقوى دليل."},
   {"q":"المستوى الثالث:","opts":["مدخلات غير قابلة للملاحظة","أسعار سوق نشط","أسعار مشابهة","لا مدخلات"],"a":0,"why":"أعلى عدم يقين."},
   {"q":"المراجع يحكم على:","opts":["النموذج والمدخلات والإفصاح","القيمة النهائية فقط","رأي الإدارة","السعر السوقي"],"a":0,"why":"حكم مهني."},
   {"q":"أقوى إجراء في الدرجة الثالثة:","opts":["اختبار الحساسية","فحص السعر","السؤال الشفهي","الإقرار"],"a":0,"why":"أثر المدخل."},
   {"q":"سوق غير نشط:","opts":["لا يعطي قيمة عادلة تلقائيًا","يعطيها دائمًا","يُلغي القياس","يكفي"],"a":0,"why":"يحتاج تعديلًا."},
   {"q":"تغيّر النموذج بلا سبب:","opts":["مؤشر تحيز","دليل تحسّن","لا أثر","مطلوب"],"a":0,"why":"تعديل النتيجة."},
   {"q":"القيمة ١٢ × ١٫٠٢ ÷ ٠٫٠٦:","opts":["٢٠٤","١٧٤٫٩","٢٤٤٫٨","١٢٠"],"a":0,"why":"الحساب."},
   {"q":"الخصم ٩٪ بدل ٨٪:","opts":["يخفض القيمة إلى ١٧٤٫٩","يرفعها","لا أثر","يُلغي القياس"],"a":0,"why":"المقام يكبر."},
   {"q":"قصور الإفصاح عن المدى:","opts":["يُعالج بتعديل الرأي","يُهمل","يُعالج بتعديل الحساب","لا يخص المراجع"],"a":0,"why":"كفاية الإفصاح."},
   {"q":"الخبير يُستخدم عند:","opts":["نماذج معقدة","كل قياس","لا يُستخدم","الأسعار النشطة"],"a":0,"why":"تقييم النموذج."},
   {"q":"مدخلات غير قابلة للملاحظة:","opts":["ليست خطأً لكنها تفرض فحصًا وإفصاحًا","خطأ دائمًا","ممنوعة","تُقبل بلا فحص"],"a":0,"why":"الحكم على الأثر."}]},
 "en":{"title":"Reviewing fair value measurement",
  "sub":"Final level · Auditing — syllabus item 6: the three input levels, the auditor's procedures, sensitivity testing and disclosure, with a full worked example.",
  "tree":[{"t":"The concept","kids":["Fair value","Inputs","Levels","Uncertainty"]},
          {"t":"Procedures","kids":["Understand the process","The model","The inputs","Sensitivity"]},
          {"t":"Risks","kids":["An internal model","An inactive market","A model change","Disclosure"]},
          {"t":"The result","kids":["Reasonable","Unsupported","A disclosure gap","Modification"]}],
  "mcq":[
   {"q":"The input levels are:","opts":["Three","Two","Four","None"],"a":0,"why":"The accounting standard."},
   {"q":"Level one is:","opts":["A quoted price in an active market for the same asset","An unobservable input","Management's estimate","A similar price"],"a":0,"why":"The strongest evidence."},
   {"q":"Level three is:","opts":["Unobservable inputs","Active market prices","Similar prices","No inputs"],"a":0,"why":"The highest uncertainty."},
   {"q":"The auditor judges:","opts":["The model, the inputs and the disclosure","The final value only","Management's view","The market price"],"a":0,"why":"A professional judgment."},
   {"q":"The strongest procedure at level three is:","opts":["Sensitivity testing","Price testing","Verbal enquiry","A representation"],"a":0,"why":"The effect of the input."},
   {"q":"An inactive market:","opts":["Does not give fair value automatically","Always does","Removes the measurement","Suffices"],"a":0,"why":"It needs adjustment."},
   {"q":"A model changed with no reason:","opts":["Indicates bias","Shows improvement","Has no effect","Is required"],"a":0,"why":"Adjusting the answer."},
   {"q":"12 x 1.02 / 0.06 equals:","opts":["204","174.9","244.8","120"],"a":0,"why":"The arithmetic."},
   {"q":"A 9% discount rate instead of 8%:","opts":["Lowers the value to 174.9","Raises it","Has no effect","Removes the measurement"],"a":0,"why":"The denominator grows."},
   {"q":"A disclosure gap on the range:","opts":["Is met by modifying the opinion","Is ignored","Is met by changing the arithmetic","Is not the auditor's concern"],"a":0,"why":"Adequacy of disclosure."},
   {"q":"A specialist is used where:","opts":["Models are complex","In every measurement","Never","Prices are active"],"a":0,"why":"Evaluating the model."},
   {"q":"Unobservable inputs:","opts":["Are not an error but require work and disclosure","Are always an error","Are banned","Are accepted unexamined"],"a":0,"why":"Judging the effect."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى النهائي، مادة المراجعة، البند ٦: «مراجعة قياس القيمة العادلة». الشرح والأمثلة والأسئلة من تأليفنا، ومعيار قياس القيمة العادلة ومعيار المراجعة المتعلق به يُقرآن من نصهما الرسمي.",
 "source_en":"Official ESAA syllabus, final level, auditing, item 6: review of fair value measurement. Explanations, examples and questions are ours; the fair value standard and the related auditing standard are read from their official texts."})
