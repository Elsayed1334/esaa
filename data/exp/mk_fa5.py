# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"لما يتغيّر تشريع محاسبي أو معيار، السؤال مش «إيه الرقم الجديد» بس، لكن «إيه اللي يتعمل في الأرقام القديمة». والإجابة بتتحدد بنوع التغيير: تغيير سياسة يُطبّق بأثر رجعي، وتغيير تقدير يُطبّق بأثر مستقبلي، وتصحيح خطأ يُصحّح رجعيًا."},
 {"type":"table","title":"ثلاثة أنواع وثلاث معالجات","head":["النوع","المعالجة"],"rows":[
  ["تغيير سياسة محاسبية","أثر رجعي: تعديل الأرصدة الافتتاحية"],
  ["تغيير تقدير","أثر مستقبلي: من تاريخ التغيير فقط"],
  ["تصحيح خطأ جوهري","أثر رجعي: إعادة عرض المقارنة"],
  ["تغيير في العرض والتصنيف","إعادة تصنيف المقارنة"]]},
 {"type":"note","t":"قاعدة: التغيير في السياسة يُقاس كأنه كان مطبقًا من الأول. والتغيير في التقدير نتيجة معلومة جديدة، فلا يصح تحميله للسنوات السابقة."}],
 "en":[{"type":"p","t":"When an accounting rule or standard changes, the question is not only what the new number is but what happens to the old numbers. The answer follows the type of change: a change in policy is applied retrospectively, a change in estimate prospectively, and the correction of an error retrospectively."},
 {"type":"table","title":"Three types, three treatments","head":["Type","Treatment"],"rows":[
  ["A change in accounting policy","Retrospective: adjust opening balances"],
  ["A change in estimate","Prospective: from the date of change only"],
  ["Correction of a material error","Retrospective: restate the comparative"],
  ["A change in presentation or classification","Reclassify the comparative"]]},
 {"type":"note","t":"The rule: a policy change is measured as if it had always applied. An estimate changes because new information arrived, so it is not charged to earlier years."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"الأثر الرجعي يمر بثلاث خطوات: احسب الفرق التراكمي في بداية أول فترة معروضة، اعدّل الأرصدة الافتتاحية (الأرباح المحتجزة أو بند آخر)، ثم أعد عرض أرقام المقارنة. والفروق اللي بتعدّل بنودًا غير الأرباح المحتجزة تُفصح عنها في قائمة التغير في حقوق الملكية."},
 {"type":"table","title":"الاستثناءات","head":["الحالة","المعالجة"],"rows":[
  ["التطبيق الرجعي غير عملي","أثر مستقبلي مع إفصاح"],
  ["أحكام انتقالية في المعيار","تُتبع كما هي ولو خالفت القاعدة"],
  ["تغيير في تقدير العمر الإنتاجي","أثر مستقبلي"],
  ["تغيير طريقة الإهلاك","سياسة: أثر رجعي"]]},
 {"type":"p","t":"وفي التشريعات الضريبية، تغيير سعر الضريبة يعيد قياس الضريبة المؤجلة في تاريخ سريانه، والفرق يُحمّل أو يُضاف للدخل في تلك الفترة. أما تغيير المعدل بأثر رجعي فيتشريع، فيُعالج بأثر رجعي هو كذلك."},
 {"type":"note","t":"والإفصاح شرط: طبيعة التغيير، وسببه، ومبلغ التعديل في كل بند متأثر، ومبلغ التعديل على ربحية السهم إن كانت معروضة. بلا هذه الأرقام يصبح التغيير غير قابل للتحقق."}],
 "en":[{"type":"p","t":"Retrospective treatment runs in three steps: compute the cumulative difference at the start of the earliest period presented, adjust opening balances (retained earnings or another caption), then restate the comparative figures. Differences that adjust captions other than retained earnings are disclosed in the statement of changes in equity."},
 {"type":"table","title":"The exceptions","head":["Case","Treatment"],"rows":[
  ["Retrospective application is impracticable","Prospective, with disclosure"],
  ["Transitional provisions in the standard","Followed as written, even if they differ from the rule"],
  ["A change in useful life","Prospective"],
  ["A change in depreciation method","A policy change: retrospective"]]},
 {"type":"p","t":"In tax legislation, a change in the tax rate remeasures deferred tax from its effective date, and the difference is charged or credited to income in that period. A change made retrospective by the legislation itself is treated retrospectively too."},
 {"type":"note","t":"Disclosure is not optional: the nature of the change, why it was made, the amount adjusted in each affected caption, and the effect on earnings per share where presented. Without those numbers the change cannot be verified."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: منشأة عندها فرق مؤقت خاضع للضريبة ٤٬٠٠٠٬٠٠٠، وسعر الضريبة تغيّر من ٢٥٪ إلى ٢٠٪ اعتبارًا من السنة الحالية."},
 {"type":"calc","title":"إعادة قياس الضريبة المؤجلة","lines":[
  ["الالتزام الضريبي المؤجل قبل التغيير = ٤٬٠٠٠٬٠٠٠ × ٢٥٪","١٬٠٠٠٬٠٠٠"],
  ["بعد التغيير = ٤٬٠٠٠٬٠٠٠ × ٢٠٪","٨٠٠٬٠٠٠"],
  ["الفرق","٢٠٠٬٠٠٠ تخفيضًا في الالتزام"],
  ["القيد","مدين ضريبة مؤجلة ٢٠٠٬٠٠٠ / دائن إيراد ضريبي ٢٠٠٬٠٠٠"],
  ["أثر على صافي الدخل","+٢٠٠٬٠٠٠ في سنة التغيير"]]},
 {"type":"p","t":"ولو كان التغيير في سياسة الإهلاك: أصل بتكلفة ١٬٠٠٠٬٠٠٠، عمره القديم ١٠ سنوات، ومضى عليه سنتان (قيمة دفترية ٨٠٠٬٠٠٠)، والعمر الجديد ٨ سنوات من بداية السنة."},
 {"type":"calc","title":"تغيير تقدير لا سياسة","lines":[
  ["الإهلاك السنوي القديم = ١٬٠٠٠٬٠٠٠ ÷ ١٠","١٠٠٬٠٠٠"],
  ["القيمة الدفترية بعد سنتين","٨٠٠٬٠٠٠"],
  ["الإهلاك الجديد = ٨٠٠٬٠٠٠ ÷ ٨","١٠٠٬٠٠٠"],
  ["أثر رجعي؟","لا — العمر تقدير"],
  ["المعالجة","من السنة الحالية فقط"]]},
 {"type":"note","t":"القراءة: تغيير سعر الضريبة أعاد قياس الالتزام فورًا، وتغيير العمر الإنتاجي عدّل الإهلاك من تاريخه فقط. لو عُومل الثاني بأثر رجعي لكان تعديل أرباح سابقة بلا سبب."}],
 "en":[{"type":"p","t":"An illustrative example: an entity has a taxable temporary difference of 4,000,000 and the tax rate changes from 25% to 20% from the current year."},
 {"type":"calc","title":"Remeasuring deferred tax","lines":[
  ["The deferred tax liability before = 4,000,000 x 25%","1,000,000"],
  ["After = 4,000,000 x 20%","800,000"],
  ["The difference","200,000 off the liability"],
  ["The entry","Dr deferred tax 200,000 / Cr tax income 200,000"],
  ["Effect on net income","+200,000 in the year of change"]]},
 {"type":"p","t":"A change in depreciation policy would run differently: an asset costing 1,000,000 with an old life of 10 years, two years used (carrying amount 800,000), and a new life of 8 years from the start of the year."},
 {"type":"calc","title":"An estimate change, not a policy change","lines":[
  ["Old annual depreciation = 1,000,000 / 10","100,000"],
  ["Carrying amount after two years","800,000"],
  ["New depreciation = 800,000 / 8","100,000"],
  ["Retrospective?","No - useful life is an estimate"],
  ["Treatment","From the current year only"]]},
 {"type":"note","t":"The reading: the tax rate change remeasured the liability immediately, and the useful life change adjusted depreciation from its own date only. Treating the second retrospectively would adjust earlier profits with no cause."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["الحالة","القرار"],"rows":[
  ["سياسة جديدة","رجعي + تعديل افتتاحي"],
  ["تقدير جديد","مستقبلي"],
  ["خطأ جوهري","رجعي + إعادة عرض"],
  ["غير عملي رجعيًا","مستقبلي + إفصاح"],
  ["تغيير معدل الضريبة","إعادة قياس فورية"]]},
 {"type":"p","t":"واحفظ أن الاختبار يميل لسؤال واحد محدد: «هل التغيير في السياسة أم في التقدير؟» فالإجابة عليه تحدد كل شيء بعده: الرقم، والقيد، والإفصاح، وأثر المقارنة."}],
 "en":[{"type":"table","title":"What is examined","head":["Case","The answer"],"rows":[
  ["A new policy","Retrospective plus an opening adjustment"],
  ["A new estimate","Prospective"],
  ["A material error","Retrospective plus restatement"],
  ["Retrospective application impracticable","Prospective with disclosure"],
  ["A change in the tax rate","Immediate remeasurement"]]},
 {"type":"p","t":"Remember that the exam tends to hinge on one question: is the change a policy change or an estimate? The answer fixes everything after it: the number, the entry, the disclosure and the comparative."}]})

page('es2-51', "أثر تغيير التشريعات المحاسبية", "رجعي أم مستقبلي، والقيود، والإفصاح",
 "The effect of a change in accounting rules", "Retrospective or prospective, the entries, and the disclosure",
 [{"t":"النوع","kids":["سياسة","تقدير","خطأ"]},{"t":"المعالجة","kids":["رجعي","مستقبلي","انتقالي"]},{"t":"الإفصاح","kids":["السبب","المبلغ","الأثر"]}],
 [{"t":"The type","kids":["Policy","Estimate","Error"]},{"t":"Treatment","kids":["Retrospective","Prospective","Transitional"]},{"t":"Disclosure","kids":["Cause","Amount","Effect"]}],
 [{"q":"تغيير السياسة المحاسبية يُطبّق:","opts":["بأثر رجعي","بأثر مستقبلي","بلا أثر","بأثر ضريبي فقط"],"a":0,"why":"كأنه مطبق من الأول."},
  {"q":"تغيير العمر الإنتاجي:","opts":["تقدير بأثر مستقبلي","سياسة بأثر رجعي","خطأ جوهري","تغيير عرض"],"a":0,"why":"معلومة جديدة."},
  {"q":"فرق مؤقت ٤٬٠٠٠٬٠٠٠ بمعدل ٢٥٪ يعني التزامًا:","opts":["١٬٠٠٠٬٠٠٠","٨٠٠٬٠٠٠","٤٬٠٠٠٬٠٠٠","٢٠٠٬٠٠٠"],"a":0,"why":"٤ × ٢٥٪."},
  {"q":"وبمعدل ٢٠٪ يصبح الالتزام:","opts":["٨٠٠٬٠٠٠","١٬٠٠٠٬٠٠٠","٩٠٠٬٠٠٠","٦٠٠٬٠٠٠"],"a":0,"why":"٤ × ٢٠٪."},
  {"q":"الفرق ٢٠٠٬٠٠٠ يُعالج:","opts":["إيرادًا ضريبيًا في سنة التغيير","تعديلًا رجعيًا","خارج القوائم","توزيعًا"],"a":0,"why":"إعادة قياس فورية."},
  {"q":"إهلاك أصل ١٬٠٠٠٬٠٠٠ على ١٠ سنوات سنويًا:","opts":["١٠٠٬٠٠٠","٨٠٠٬٠٠٠","١٢٥٬٠٠٠","٥٠٬٠٠٠"],"a":0,"why":"١٠٠ ألف."},
  {"q":"قيمة دفترية ٨٠٠٬٠٠٠ على ٨ سنوات متبقية تعني إهلاكًا:","opts":["١٠٠٬٠٠٠","٨٠٠٬٠٠٠","٦٤٠٬٠٠٠","٨٠٬٠٠٠"],"a":0,"why":"٨٠٠ ÷ ٨."},
  {"q":"غير عملي رجعيًا:","opts":["مستقبلي مع إفصاح","رجعي إجباري","إلغاء المعيار","بلا معالجة"],"a":0,"why":"الاستثناء."},
  {"q":"تصحيح خطأ جوهري:","opts":["رجعي وإعادة عرض","مستقبلي","إفصاح فقط","لا شيء"],"a":0,"why":"الخطأ يُصحّح."},
  {"q":"أحكام انتقالية في المعيار:","opts":["تُتبع كما هي","تُتجاهل","تُستبدل بالرجعي","اختيارية"],"a":0,"why":"النص الحاكم."}],
 [{"q":"A change in accounting policy is applied:","opts":["Retrospectively","Prospectively","With no effect","For tax only"],"a":0,"why":"As if always applied."},
  {"q":"A change in useful life is:","opts":["An estimate, applied prospectively","A policy, applied retrospectively","A material error","A presentation change"],"a":0,"why":"New information."},
  {"q":"A temporary difference of 4,000,000 at 25% gives a liability of:","opts":["1,000,000","800,000","4,000,000","200,000"],"a":0,"why":"4 x 25%."},
  {"q":"At 20% the liability becomes:","opts":["800,000","1,000,000","900,000","600,000"],"a":0,"why":"4 x 20%."},
  {"q":"The 200,000 difference is treated as:","opts":["Tax income in the year of change","A retrospective adjustment","Off the statements","A distribution"],"a":0,"why":"Immediate remeasurement."},
  {"q":"Depreciation of an asset of 1,000,000 over 10 years is:","opts":["100,000","800,000","125,000","50,000"],"a":0,"why":"100,000."},
  {"q":"A carrying amount of 800,000 over 8 remaining years gives:","opts":["100,000","800,000","640,000","80,000"],"a":0,"why":"800 / 8."},
  {"q":"Where retrospective application is impracticable:","opts":["Prospective, with disclosure","Retrospective anyway","Cancel the standard","No treatment"],"a":0,"why":"The exception."},
  {"q":"Correcting a material error is:","opts":["Retrospective, with restatement","Prospective","Disclosure only","Nothing"],"a":0,"why":"An error is corrected."},
  {"q":"Transitional provisions in a standard are:","opts":["Followed as written","Ignored","Replaced by the retrospective rule","Optional"],"a":0,"why":"They govern."}],
 S, ("٥","أثر تغيير التشريعات المحاسبية"), ("5","the effect of a change in accounting rules"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"التقارير المالية مش واقفة: فيه أربع حركات كبرى بتغيّر شكلها الآن — تقارير الاستدامة، والتقارير الرقمية، والتكامل بين القوائم والشرح، والتوسع في القياس بالقيمة العادلة. والمحاسب اللي مش عارفهم بيتفاجئ بيهم في شغله."},
 {"type":"table","title":"أربع حركات","head":["الحركة","ماذا تعني"],"rows":[
  ["تقارير الاستدامة","معلومات غير مالية جنب المالية"],
  ["التقارير الرقمية","وسم البيانات (XBRL) بدل الورق"],
  ["التقرير المتكامل","ربط الاستراتيجية بالرقم"],
  ["القيمة العادلة","توسع في القياس السوقي"]]},
 {"type":"note","t":"قاعدة: أي معلومة جديدة تبقى بلا قيمة لو مش قابلة للتحقق. فالاتجاه العام مش «معلومات أكتر»، لكن «معلومات موثقة وقابلة للمقارنة»."}],
 "en":[{"type":"p","t":"Financial reporting is not standing still: four movements are reshaping it now - sustainability reporting, digital reporting, integrated reporting, and the widening use of fair value. An accountant who has not met them will meet them at work instead."},
 {"type":"table","title":"Four movements","head":["Movement","What it means"],"rows":[
  ["Sustainability reporting","Non-financial information beside the financial"],
  ["Digital reporting","Tagged data (XBRL) instead of paper"],
  ["Integrated reporting","Connecting strategy to the number"],
  ["Fair value","Wider market-based measurement"]]},
 {"type":"note","t":"The rule: new information is worth nothing unless it can be verified. The direction is not more information but information that is documented and comparable."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"تقارير الاستدامة انتقلت من تقارير تطوعية إلى معايير: مجلس معايير الاستدامة الدولية (ISSB) أصدر معياري الإفصاح العام والمناخ، والاتجاه أن تُقرأ جنب القوائم لا بدلًا عنها. والتقارير الرقمية تعني أن القوائم تُوسم بمفردات معيارية، فيصبح استخراج الأرقام ومقارنتها آليًا."},
 {"type":"table","title":"ما يتغيّر في العمل اليومي","head":["المجال","الأثر"],"rows":[
  ["الإفصاح","بيانات مناخية ومخاطر"],
  ["الأنظمة","ملفات موسمة إلزامية"],
  ["المراجعة","تأكيد على معلومات غير مالية"],
  ["المقارنة","أرقام آلية بين الشركات"]]},
 {"type":"p","t":"وفي المقابل فيه ضغوط معاكسة: إرهاق الإفصاح (طول القوائم بلا فائدة)، وتقديرات القيمة العادلة في أسواق بلا سعر، والأصول الرقمية اللي مش داخلة في معيار قائم. والمحاسب مطالب إنه يفرّق بين «معلومة جديدة» و«معلومة مفيدة»."},
 {"type":"note","t":"والمصدر الرسمي: معايير الإفصاح عن الاستدامة تُقرأ من موقع مؤسسة IFRS: https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ — ولا ننقل نصوصها هنا."}],
 "en":[{"type":"p","t":"Sustainability reporting has moved from voluntary reports to standards: the International Sustainability Standards Board has issued its general disclosure and climate standards, and the direction is that they are read beside the financial statements, not instead of them. Digital reporting means statements are tagged with standardised elements, so numbers can be extracted and compared automatically."},
 {"type":"table","title":"What changes in daily work","head":["Area","The effect"],"rows":[
  ["Disclosure","Climate and risk data"],
  ["Systems","Tagged filings become mandatory"],
  ["Audit","Assurance over non-financial information"],
  ["Comparison","Automated numbers across companies"]]},
 {"type":"p","t":"Counter-pressures exist too: disclosure overload (long statements that inform no one), fair value estimates in markets with no price, and digital assets that no existing standard fits cleanly. The accountant has to separate new information from useful information."},
 {"type":"note","t":"The official source: the sustainability disclosure standards are read from the IFRS Foundation site: https://www.ifrs.org/issued-standards/ifrs-sustainability-standards-navigator/ - we do not reproduce their text here."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي على قيمة المعلومة غير المالية: منشأة عندها انبعاثات ٥٠٬٠٠٠ طن، والتكلفة الحالية للطن ٢٠٠، وسعر الكربون المتوقع ٣٠٠ بعد ثلاث سنوات."},
 {"type":"calc","title":"من المعلومة إلى الالتزام","lines":[
  ["الانبعاثات","٥٠٬٠٠٠ طن"],
  ["التكلفة الحالية = ٥٠٬٠٠٠ × ٢٠٠","١٠٬٠٠٠٬٠٠٠"],
  ["بسعر ٣٠٠","١٥٬٠٠٠٬٠٠٠"],
  ["الفرق","٥٬٠٠٠٬٠٠٠ (٥٠٪)"],
  ["الأثر على الهامش","يُقاس على الربح التشغيلي"]]},
 {"type":"p","t":"الرقم ده مش في القوائم بالضرورة، لكنه بيغيّر تقييم المخاطر والقرار. ولهذا الإفصاح عنه مفيد: المستثمر يقدر يقدّر أثر سعر الكربون بدل ما يخمّنه."},
 {"type":"note","t":"والقاعدة: الإفصاح الجيد يقول المنهج والافتراض وحدود عدم اليقين. رقم بلا منهج هو رأي مكتوب بصيغة رقم."}],
 "en":[{"type":"p","t":"An illustrative example of the value of non-financial information: an entity emits 50,000 tonnes, the current cost per tonne is 200 and the expected carbon price in three years is 300."},
 {"type":"calc","title":"From information to exposure","lines":[
  ["Emissions","50,000 tonnes"],
  ["Current cost = 50,000 x 200","10,000,000"],
  ["At 300","15,000,000"],
  ["The difference","5,000,000 (50%)"],
  ["Effect on margin","Measured against operating profit"]]},
 {"type":"p","t":"That number may not sit in the statements, but it changes the risk assessment and the decision. Disclosing it is useful because the investor can estimate the carbon price effect instead of guessing it."},
 {"type":"note","t":"The rule: good disclosure states the method, the assumption and the limits of uncertainty. A number with no method is an opinion written as a figure."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"ما يُسأل عنه","head":["السؤال","الجواب"],"rows":[
  ["تقارير الاستدامة","معايير ISSB جنب القوائم"],
  ["التقارير الرقمية","وسم البيانات"],
  ["إرهاق الإفصاح","طول بلا فائدة"],
  ["القيمة العادلة","مفيدة حيث يوجد سوق"],
  ["الأصول الرقمية","فجوة معيارية"]]},
 {"type":"p","t":"وللاختبار: أي سؤال عن «التطورات» يُجاب بمبدأ لا بتفصيل — هل المعلومة قابلة للتحقق؟ وهل قابلة للمقارنة؟ وهل تُغيّر قرارًا؟ الإجابة على الثلاثة تحدد قيمتها."}],
 "en":[{"type":"table","title":"What is examined","head":["Question","The answer"],"rows":[
  ["Sustainability reporting","ISSB standards beside the statements"],
  ["Digital reporting","Tagged data"],
  ["Disclosure overload","Length that informs no one"],
  ["Fair value","Useful where a market exists"],
  ["Digital assets","A standards gap"]]},
 {"type":"p","t":"For the exam: a question on current developments is answered by a principle, not a detail. Is the information verifiable? Is it comparable? Does it change a decision? Those three answers settle its value."}]})

page('es2-52', "التطورات الجارية في التقارير المالية", "الاستدامة، والتقارير الرقمية، والقيمة العادلة",
 "Current developments in financial reporting", "Sustainability, digital reporting and fair value",
 [{"t":"الحركات","kids":["استدامة","رقمي","متكامل","قيمة عادلة"]},{"t":"الأثر","kids":["إفصاح","أنظمة","مراجعة"]},{"t":"الحدود","kids":["إرهاق","تقدير","فجوة"]}],
 [{"t":"The movements","kids":["Sustainability","Digital","Integrated","Fair value"]},{"t":"The effect","kids":["Disclosure","Systems","Audit"]},{"t":"The limits","kids":["Overload","Estimation","Gaps"]}],
 [{"q":"معايير الإفصاح عن الاستدامة صادرة من:","opts":["مجلس ISSB","FASB","IASB فقط","SEC"],"a":0,"why":"مجلس الاستدامة الدولي."},
  {"q":"تقارير الاستدامة تُقرأ:","opts":["جنب القوائم المالية","بدلًا منها","في المرفقات فقط","لا تُقرأ"],"a":0,"why":"مكملة لا بديلة."},
  {"q":"التقارير الرقمية تعني:","opts":["وسم البيانات","طباعة أفضل","صورًا","ترجمة"],"a":0,"why":"وسم معياري."},
  {"q":"٥٠٬٠٠٠ طن × ٢٠٠ يساوي:","opts":["١٠٬٠٠٠٬٠٠٠","١٥٬٠٠٠٬٠٠٠","٥٬٠٠٠٬٠٠٠","٢٠٬٠٠٠٬٠٠٠"],"a":0,"why":"التكلفة الحالية."},
  {"q":"وبسعر ٣٠٠ يصبح الأثر:","opts":["١٥٬٠٠٠٬٠٠٠","١٠٬٠٠٠٬٠٠٠","٢٠٬٠٠٠٬٠٠٠","٥٬٠٠٠٬٠٠٠"],"a":0,"why":"السعر الأعلى."},
  {"q":"الفرق بينهما:","opts":["٥٬٠٠٠٬٠٠٠","٢٬٥٠٠٬٠٠٠","١٠٬٠٠٠٬٠٠٠","لا فرق"],"a":0,"why":"٥ مليون."},
  {"q":"إرهاق الإفصاح يعني:","opts":["طولًا بلا فائدة","قصرًا مخلًّا","إلغاء الإفصاح","ترجمة ناقصة"],"a":0,"why":"كم لا قيمة."},
  {"q":"الإفصاح الجيد يذكر:","opts":["المنهج والافتراض","الرقم فقط","الشعار","لا شيء"],"a":0,"why":"قابلية التحقق."},
  {"q":"الأصول الرقمية في المعايير الحالية:","opts":["فجوة تحتاج حكمًا","معيار خاص كامل","ممنوعة","خارج النطاق"],"a":0,"why":"لا معيار مخصص."},
  {"q":"القيمة العادلة مفيدة حين:","opts":["يوجد سوق يمكن الاعتماد عليه","لا يوجد سوق","دائمًا","لا تُستخدم"],"a":0,"why":"وجود سوق."}],
 [{"q":"The sustainability disclosure standards are issued by:","opts":["The ISSB","The FASB","The IASB alone","The SEC"],"a":0,"why":"The sustainability board."},
  {"q":"Sustainability reports are read:","opts":["Beside the financial statements","Instead of them","In an appendix only","Not at all"],"a":0,"why":"Complementary, not a substitute."},
  {"q":"Digital reporting means:","opts":["Tagged data","Better printing","Images","Translation"],"a":0,"why":"Standardised tagging."},
  {"q":"50,000 tonnes x 200 equals:","opts":["10,000,000","15,000,000","5,000,000","20,000,000"],"a":0,"why":"The current cost."},
  {"q":"At 300 the exposure becomes:","opts":["15,000,000","10,000,000","20,000,000","5,000,000"],"a":0,"why":"The higher price."},
  {"q":"The difference is:","opts":["5,000,000","2,500,000","10,000,000","None"],"a":0,"why":"5 million."},
  {"q":"Disclosure overload means:","opts":["Length that informs no one","Being too short","Abolishing disclosure","Poor translation"],"a":0,"why":"Volume without value."},
  {"q":"Good disclosure states:","opts":["The method and the assumption","The number only","The logo","Nothing"],"a":0,"why":"Verifiability."},
  {"q":"Digital assets under current standards are:","opts":["A gap needing judgement","Fully covered","Prohibited","Out of scope"],"a":0,"why":"No dedicated standard."},
  {"q":"Fair value is useful when:","opts":["A reliable market exists","No market exists","Always","Never"],"a":0,"why":"A market is needed."}],
 S, ("٧","التطورات الجارية"), ("7","current developments"))
