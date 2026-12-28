# -*- coding: utf-8 -*-
import json, os
def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))
CH = [["الفكرة ببساطة","The idea"],["الخطوات","The steps"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]]
CR = "المستوى المتوسط · المراجعة"; CE = "Intermediate level · Auditing"
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"خطر المراجعة هو احتمال أن يعطي المراجع رأيًا غير مناسب بينما القوائم محرفة جوهريًا. وهو يتكون من ثلاثة أجزاء: خطر متأصل، وخطر رقابة، وخطر اكتشاف."},
 {"type":"table","title":"المكونات ومن يسيطر عليها","head":["المكوّن","المعنى","من يتحكم فيه"],"rows":[
  ["خطر متأصل","احتمال التحريف قبل أي رقابة","طبيعة البند والبيئة"],
  ["خطر رقابة","ألا تمنع الرقابة الداخلية التحريف أو تكشفه","تصميم المنشأة وتشغيلها"],
  ["خطر الاكتشاف","ألا يكشفه المراجع","إجراءات المراجع وحكمه"]]},
 {"type":"p","t":"والمخاطر تُقيَّم على مستويين: مستوى القوائم ككل (مثل ضعف الإدارة أو شك في الاستمرار)، ومستوى البند والتأكيد (مثل تقييم المخزون أو اكتمال الإيراد). التقييم الأول يوجه الطابع العام للعمل، والثاني يوجه الإجراءات."},
 {"type":"note","t":"قاعدة: خطر الاكتشاف هو الجزء الوحيد الذي يملكه المراجع. حين يرتفع الخطر المتأصل أو خطر الرقابة لا يملك تغييرهما، بل يخفض خطر الاكتشاف بتوسيع الإجراءات أو تغيير طبيعتها وتوقيتها."}],
 "en":[{"type":"p","t":"Audit risk is the risk that the auditor expresses an inappropriate opinion while the statements are materially misstated. It has three components: inherent risk, control risk and detection risk."},
 {"type":"table","title":"The components and who controls them","head":["Component","Meaning","Controlled by"],"rows":[
  ["Inherent risk","The likelihood of misstatement before any control","The nature of the item and the environment"],
  ["Control risk","That internal control fails to prevent or detect the misstatement","The entity's design and operation of controls"],
  ["Detection risk","That the auditor fails to detect it","The auditor's procedures and judgement"]]},
 {"type":"p","t":"Risk is assessed at two levels: the financial statement level (weak management, going concern doubt) and the assertion level (inventory valuation, revenue completeness). The first shapes the general character of the work; the second drives the specific procedures."},
 {"type":"note","t":"The rule: detection risk is the only part the auditor owns. When inherent or control risk rises, the auditor cannot change them, but can lower detection risk by extending procedures or changing their nature and timing."}]})

S.append({"h_ar":"الخطوات","h_en":"The steps","ar":[
 {"type":"p","t":"تقييم المخاطر ليس استمارة تُملأ، بل سلسلة تبدأ بالفهم وتنتهي بإجراء مرتبط بخطر محدد."},
 {"type":"table","title":"السلسلة","head":["الخطوة","مخرجها"],"rows":[
  ["فهم المنشأة وبيئتها","القطاع، الأنظمة، هيكل الملكية، السياسات المحاسبية"],
  ["إجراءات تحليلية أولية","مؤشرات غير متسقة تستوجب فحصًا"],
  ["تحديد المخاطر","قائمة مخاطر موصوفة لا مصنفة فقط"],
  ["ربط المخاطر بالتأكيدات","أي تأكيد مهدد: الوجود، الاكتمال، التقييم"],
  ["تصميم الإجراءات","إجراء لكل خطر جوهري وموثق"]]},
 {"type":"p","t":"والفهم يجب أن يشمل الرقابة الداخلية بمكوناتها المعروفة: بيئة الرقابة، وتقييم المخاطر لدى المنشأة، وأنظمة المعلومات والاتصال، وأنشطة الرقابة، والمتابعة. والمراجع يفهمها ليقرر أين يعتمد عليها، لا ليصممها."},
 {"type":"note","t":"سؤال شائع: هل يلزم فحص كل رقابة داخلية؟ لا. المراجع يفحص ما ينوي الاعتماد عليه أو ما يلزمه المعيار بفحصه، ويوثق الباقي كسبب لعدم الاعتماد."}],
 "en":[{"type":"p","t":"Risk assessment is not a form to fill in but a chain that starts with understanding and ends with a procedure tied to a specific risk."},
 {"type":"table","title":"The chain","head":["Step","Output"],"rows":[
  ["Understanding the entity and its environment","Sector, regulation, ownership, accounting policies"],
  ["Preliminary analytical procedures","Inconsistent indicators that need follow-up"],
  ["Identifying risks","A list of described risks, not just categories"],
  ["Linking risks to assertions","Which assertion is threatened: existence, completeness, valuation"],
  ["Designing procedures","A documented procedure for each significant risk"]]},
 {"type":"p","t":"The understanding must cover internal control across its familiar components: control environment, the entity's risk assessment, information and communication systems, control activities, and monitoring. The auditor understands them to decide where to rely, not to design them."},
 {"type":"note","t":"A common question: must every internal control be tested? No. The auditor tests what it intends to rely on or what the standard requires, and documents the rest as a reason for not relying."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"حدد المراجع خطر المراجعة المقبول بـ ٥٪، وقدّر الخطر المتأصل بـ ٦٠٪ وخطر الرقابة بـ ٥٠٪. المطلوب: خطر الاكتشاف المسموح."},
 {"type":"calc","title":"حساب خطر الاكتشاف","lines":[
  ["خطر المراجعة المقبول","٥٪"],
  ["الخطر المتأصل","٦٠٪"],
  ["خطر الرقابة","٥٠٪"],
  ["خطر الاكتشاف = ٥٪ ÷ (٦٠٪ × ٥٠٪)","٥٪ ÷ ٣٠٪ = ١٦٫٧٪"],
  ["المعنى","المراجع يحتاج إجراءات تكشف التحريف باحتمال ٨٣٪ على الأقل"]]},
 {"type":"p","t":"ولو ارتفع الخطر المتأصل إلى ٨٠٪ وبقي خطر الرقابة ٥٠٪، فإن خطر الاكتشاف المسموح ينخفض إلى ١٢٫٥٪، أي إجراءات أوسع أو أدلة أقوى."},
 {"type":"calc","title":"أثر ارتفاع الخطر المتأصل","lines":[
  ["الخطر المتأصل الجديد","٨٠٪"],
  ["٨٠٪ × ٥٠٪","٤٠٪"],
  ["خطر الاكتشاف = ٥٪ ÷ ٤٠٪","١٢٫٥٪"],
  ["احتمال عدم الكشف المسموح","١٢٫٥٪ بدلًا من ١٦٫٧٪"],
  ["الإجراء","زيادة حجم العينة أو تغيير طبيعتها"]]},
 {"type":"note","t":"والأرقام لا تُستخدم في التقرير، بل في التخطيط. ما يظهر للقارئ هو الأثر: مخاطر أعلى تعني أدلة أكثر أو أفضل، لا رأيًا أشد."}],
 "en":[{"type":"p","t":"The auditor sets acceptable audit risk at 5% and assesses inherent risk at 60% and control risk at 50%. The task is to derive allowable detection risk."},
 {"type":"calc","title":"Computing detection risk","lines":[
  ["Acceptable audit risk","5%"],
  ["Inherent risk","60%"],
  ["Control risk","50%"],
  ["Detection risk = 5% / (60% x 50%)","5% / 30% = 16.7%"],
  ["Meaning","Procedures must detect a misstatement with at least 83% probability"]]},
 {"type":"p","t":"If inherent risk rises to 80% with control risk at 50%, allowable detection risk falls to 12.5%, meaning wider procedures or stronger evidence."},
 {"type":"calc","title":"Effect of higher inherent risk","lines":[
  ["New inherent risk","80%"],
  ["80% x 50%","40%"],
  ["Detection risk = 5% / 40%","12.5%"],
  ["Allowable probability of non-detection","12.5% instead of 16.7%"],
  ["The response","Increase the sample size or change its nature"]]},
 {"type":"note","t":"These numbers are used in planning, not in the report. What surfaces is the effect: higher risk means more or better evidence, not a harsher opinion."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"مؤشرات خطر جاهزة","head":["المؤشر","الخطر"],"rows":[
  ["نمو إيراد ٢٠٪ والقطاع ٣٪","الإيراد والتقييم"],
  ["مدينون زادوا ٤٥٪ والإيراد ٢٠٪","الاكتمال والتحصيل"],
  ["تغير مدير مالي في نهاية السنة","الرقابة والتقديرات"],
  ["عمليات بين أطراف ذات علاقة غير مكشوفة","الوجود والإفصاح"],
  ["ضغط مالي ورهون على الأصول","الاستمرار والتقييم"]]},
 {"type":"p","t":"واحفظ العلاقة كما تُسأل: كلما ارتفع الخطر المتأصل وخطر الرقابة، انخفض خطر الاكتشاف المسموح، وزادت كمية الأدلة أو جودتها. العلاقة عكسية دائمًا."}],
 "en":[{"type":"table","title":"Ready-made risk indicators","head":["Indicator","Risk"],"rows":[
  ["Revenue growth of 20% against 3% in the sector","Revenue and valuation"],
  ["Receivables up 45% while revenue is up 20%","Completeness and collectability"],
  ["Finance director replaced at year end","Controls and estimates"],
  ["Undisclosed related party transactions","Existence and disclosure"],
  ["Financial pressure and pledged assets","Going concern and valuation"]]},
 {"type":"p","t":"Learn the relationship as it is examined: as inherent and control risk rise, allowable detection risk falls and the quantity or quality of evidence rises. The relationship is always inverse."}]})

dump('es1-43',{"crumb_ar":CR,"crumb_en":CE,"chips":CH,"sections":S,
 "ar":{"title":"فهم المنشأة وتقييم المخاطر","sub":"مكونات خطر المراجعة، والمستويان، ومن الفهم إلى إجراء موثق","tree":[{"t":"الخطر","kids":["متأصل","رقابة","اكتشاف"]},{"t":"المستويات","kids":["القوائم","البند والتأكيد"]},{"t":"السلسلة","kids":["فهم","تحليلية","تحديد","ربط","إجراءات"]}],"mcq":[
 {"q":"خطر المراجعة هو:","opts":["احتمال رأي غير مناسب مع تحريف جوهري","احتمال خسارة العميل","احتمال خطأ في الأتعاب","احتمال تأخر التقرير"],"a":0,"why":"تعريف الخطر."},
 {"q":"الجزء الذي يتحكم فيه المراجع:","opts":["خطر الاكتشاف","الخطر المتأصل","خطر الرقابة","خطر الأعمال"],"a":0,"why":"الباقي يقدّره لا يغيّره."},
 {"q":"خطر الاكتشاف = ٥٪ ÷ (٦٠٪ × ٥٠٪) يساوي:","opts":["١٦٫٧٪","٣٠٪","١٠٪","٥٪"],"a":0,"why":"٥ ÷ ٣٠."},
 {"q":"ارتفاع الخطر المتأصل إلى ٨٠٪ يجعل خطر الاكتشاف:","opts":["١٢٫٥٪","١٦٫٧٪","٥٠٪","٤٠٪"],"a":0,"why":"٥ ÷ ٤٠."},
 {"q":"العلاقة بين الخطر المتأصل وكمية الأدلة:","opts":["طردية","عكسية","لا علاقة","دورية"],"a":0,"why":"خطر أعلى يعني أدلة أكثر."},
 {"q":"المخاطر على مستوى القوائم توجه:","opts":["الطابع العام للعمل","عينة بند واحد","الأتعاب","موعد التقرير"],"a":0,"why":"توجيه عام."},
 {"q":"مدينون زادوا ٤٥٪ والإيراد ٢٠٪ مؤشر على خطر:","opts":["الاكتمال والتحصيل","الوجود فقط","الاستمرار","الإفصاح فقط"],"a":0,"why":"تضخم غير مبرر."},
 {"q":"فهم الرقابة الداخلية هدفه:","opts":["تحديد أين يعتمد المراجع","تصميم الرقابة","إدارتها","إلغاء الفحص"],"a":0,"why":"الاعتماد لا التصميم."},
 {"q":"فحص كل رقابة داخلية:","opts":["غير لازم","لازم دائمًا","بديل عن الأدلة","شرط للرأي"],"a":0,"why":"يفحص ما ينوي الاعتماد عليه."},
 {"q":"الإجراءات التحليلية الأولية تكشف:","opts":["مؤشرات غير متسقة","الغش دائمًا","الأتعاب","الاستقلال"],"a":0,"why":"توجيه الانتباه."},
 {"q":"أرقام خطر المراجعة تُستخدم في:","opts":["التخطيط","التقرير","الإفصاح","الفاتورة"],"a":0,"why":"أداة تخطيط."},
 {"q":"تغير المدير المالي في نهاية السنة مؤشر على خطر:","opts":["الرقابة والتقديرات","المخزون فقط","الإيراد فقط","لا خطر"],"a":0,"why":"انقطاع في الرقابة."}]},
 "en":{"title":"Understanding the entity and assessing risk","sub":"The components of audit risk, the two levels, and the path from understanding to a documented procedure","tree":[{"t":"Risk","kids":["Inherent","Control","Detection"]},{"t":"Levels","kids":["Statements","Assertion"]},{"t":"The chain","kids":["Understand","Analytics","Identify","Link","Procedures"]}],"mcq":[
 {"q":"Audit risk is:","opts":["The risk of an inappropriate opinion while a material misstatement exists","The risk of losing the client","The risk of a fee error","The risk of a late report"],"a":0,"why":"The definition."},
 {"q":"The component the auditor controls:","opts":["Detection risk","Inherent risk","Control risk","Business risk"],"a":0,"why":"The others are assessed, not changed."},
 {"q":"Detection risk = 5% / (60% x 50%) equals:","opts":["16.7%","30%","10%","5%"],"a":0,"why":"5 / 30."},
 {"q":"Inherent risk rising to 80% makes detection risk:","opts":["12.5%","16.7%","50%","40%"],"a":0,"why":"5 / 40."},
 {"q":"The relationship between inherent risk and the amount of evidence:","opts":["Direct","Inverse","None","Cyclical"],"a":0,"why":"Higher risk, more evidence."},
 {"q":"Risk at the financial statement level shapes:","opts":["The general character of the work","One item's sample","The fee","The report date"],"a":0,"why":"General direction."},
 {"q":"Receivables up 45% with revenue up 20% indicates risk to:","opts":["Completeness and collectability","Existence only","Going concern","Disclosure only"],"a":0,"why":"Unexplained growth."},
 {"q":"Understanding internal control aims to:","opts":["Decide where the auditor may rely","Design the controls","Operate them","Remove testing"],"a":0,"why":"Reliance, not design."},
 {"q":"Testing every internal control is:","opts":["Not required","Always required","A substitute for evidence","A condition of the opinion"],"a":0,"why":"Test what you rely on."},
 {"q":"Preliminary analytical procedures reveal:","opts":["Inconsistent indicators","Fraud with certainty","Fees","Independence"],"a":0,"why":"They direct attention."},
 {"q":"Audit risk numbers are used in:","opts":["Planning","The report","Disclosure","The invoice"],"a":0,"why":"A planning tool."},
 {"q":"A finance director replaced at year end indicates risk to:","opts":["Controls and estimates","Inventory only","Revenue only","No risk"],"a":0,"why":"A break in control."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ٥: «فهم المنشأة وتقييم المخاطر». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "source_en":"Official ESAA syllabus, intermediate level, auditing, item 5: understanding the entity and assessing risk. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/"})
