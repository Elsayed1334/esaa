# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الاضمحلال هو انخفاض القيمة الدفترية للأصل فوق ما يمكن استرداده. والقيمة القابلة للاسترداد هي الأكبر من قيمتين: القيمة العادلة ناقص تكاليف البيع، أو القيمة الاستخدامية (القيمة الحالية للتدفقات المتوقعة)."},
 {"type":"table","title":"المؤشرات","head":["المصدر","أمثلة"],"rows":[
  ["خارجي","هبوط سوقي، تغير تقنية، أسعار فائدة"],
  ["داخلي","تلف، خطط إيقاف، أداء أسوأ من المخطط"],
  ["سوقي","القيمة السوقية أقل من الدفترية"],
  ["محاسبي","تكلفة إعادة الهيكلة أو الالتزامات الجديدة"]]},
 {"type":"p","t":"ووجود المؤشر لا يعني اضمحلالًا تلقائيًا، بل يوجب حساب القيمة القابلة للاسترداد. أما الشهرة والأصول بعمر غير محدد فتُختبر سنويًا بلا انتظار مؤشر."},
 {"type":"note","t":"قاعدة: لا يُسجل اضمحلال بمبلغ أكبر من الفرق بين الدفترية والقابلة للاسترداد، ولا يُعكس اضمحلال الشهرة أبدًا. وما عدا الشهرة يجوز عكسه إذا تغيرت الظروف."}],
 "en":[{"type":"p","t":"Impairment is the fall of an asset's carrying amount below what can be recovered. The recoverable amount is the higher of two figures: fair value less costs of disposal, or value in use (the present value of expected cash flows)."},
 {"type":"table","title":"Indicators","head":["Source","Examples"],"rows":[
  ["External","A market decline, a technology change, interest rates"],
  ["Internal","Damage, a plan to discontinue, performance below plan"],
  ["Market","Market value below carrying amount"],
  ["Accounting","The cost of restructuring or of new obligations"]]},
 {"type":"p","t":"An indicator does not mean automatic impairment; it requires computing the recoverable amount. Goodwill and indefinite life intangibles are tested annually without waiting for an indicator."},
 {"type":"note","t":"The rule: never record impairment above the gap between carrying amount and recoverable amount, and never reverse goodwill impairment. Other assets may be reversed where circumstances change."}]})

S.append({"h_ar":"وحدات توليد النقد","h_en":"Cash generating units","ar":[
 {"type":"p","t":"الأصل لا يُختبر وحده إن كان لا يولّد تدفقات مستقلة، فيُختبر داخل وحدة توليد النقد: أصغر مجموعة أصول تولّد تدفقات مستقلة عن غيرها."},
 {"type":"table","title":"ترتيب التوزيع","head":["الخطوة","المعالجة"],"rows":[
  ["١","توزيع الشهرة على الوحدات المستفيدة"],
  ["٢","توزيع أصول الشركة على الوحدات إن أمكن"],
  ["٣","اختبار الوحدة ككل"],
  ["٤","توزيع الاضمحلال: الشهرة أولًا"],
  ["٥","ثم الأصول الأخرى بالتناسب"]]},
 {"type":"p","t":"ولا يُختبر الأصل مرتين في نفس السنة بمنطق مختلف، ولا يُخفف الاضمحلال بتوزيع الشهرة على وحدات لا تستفيد منها. الاختبار يحتاج اتساقًا مع طريقة إدارة النشاط."},
 {"type":"note","t":"والقيمة الاستخدامية تُبنى على تدفقات معقولة ومدعومة، ومعدل خصم يعكس مخاطر الأصل. ومن يستخدم تدفقات مثالية ومعدلًا منخفضًا يصل إلى نتيجة لا تُختبر."}],
 "en":[{"type":"p","t":"An asset that does not generate independent cash flows is not tested alone but within a cash generating unit: the smallest group of assets generating cash flows independent of others."},
 {"type":"table","title":"The order of allocation","head":["Step","Treatment"],"rows":[
  ["1","Allocate goodwill to the units that benefit"],
  ["2","Allocate corporate assets to units where possible"],
  ["3","Test the unit as a whole"],
  ["4","Allocate impairment: goodwill first"],
  ["5","Then other assets pro rata"]]},
 {"type":"p","t":"An asset is not tested twice in the same year on a different logic, and impairment is not softened by allocating goodwill to units that do not benefit. The test must be consistent with how the business is managed."},
 {"type":"note","t":"Value in use rests on reasonable, supported cash flows and a discount rate reflecting the asset's risk. Ideal cash flows with a low rate produce a result that cannot be defended."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"وحدة توليد نقد دفترتها ٤٠٬٠٠٠٬٠٠٠، منها شهرة ٦٬٠٠٠٬٠٠٠. القيمة العادلة ناقص تكاليف البيع ٣٤٬٠٠٠٬٠٠٠، والقيمة الاستخدامية ٣٦٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"اختبار الوحدة","lines":[
  ["القيمة القابلة للاسترداد = الأكبر من ٣٤ و٣٦","٣٦٬٠٠٠٬٠٠٠"],
  ["القيمة الدفترية","٤٠٬٠٠٠٬٠٠٠"],
  ["الاضمحلال = ٤٠ − ٣٦","٤٬٠٠٠٬٠٠٠"],
  ["يُوزع على الشهرة أولًا","٤٬٠٠٠٬٠٠٠"],
  ["الباقي على الأصول الأخرى","لا شيء"]]},
 {"type":"p","t":"وفي حالة ثانية: الدفترية ٤٠٬٠٠٠٬٠٠٠ منها شهرة ٢٬٠٠٠٬٠٠٠ فقط، والقابلة للاسترداد ٣٥٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"توزيع مختلف","lines":[
  ["الاضمحلال = ٤٠ − ٣٥","٥٬٠٠٠٬٠٠٠"],
  ["للشهرة","٢٬٠٠٠٬٠٠٠ (كاملها)"],
  ["الباقي للأصول الأخرى = ٥ − ٢","٣٬٠٠٠٬٠٠٠ بالتناسب"],
  ["الأصول الأخرى قبل التوزيع","٣٨٬٠٠٠٬٠٠٠"],
  ["نسبة التوزيع = ٣ ÷ ٣٨","٧٫٩٪"]]},
 {"type":"note","t":"القراءة: الشهرة امتصت الاضمحلال كله في الحالة الأولى، ولم تكفِ في الثانية فوزّع الباقي تناسبيًا. الترتيب هو ما يحدد أي أصل يحمل الخسارة."}],
 "en":[{"type":"p","t":"A cash generating unit has a carrying amount of 40,000,000, including goodwill of 6,000,000. Fair value less costs of disposal is 34,000,000 and value in use is 36,000,000."},
 {"type":"calc","title":"Testing the unit","lines":[
  ["Recoverable amount = higher of 34 and 36","36,000,000"],
  ["Carrying amount","40,000,000"],
  ["Impairment = 40 - 36","4,000,000"],
  ["Allocated to goodwill first","4,000,000"],
  ["Remaining to other assets","Nothing"]]},
 {"type":"p","t":"In a second case: carrying amount 40,000,000 with goodwill of only 2,000,000, and a recoverable amount of 35,000,000."},
 {"type":"calc","title":"A different allocation","lines":[
  ["Impairment = 40 - 35","5,000,000"],
  ["To goodwill","2,000,000 (all of it)"],
  ["Remaining to other assets = 5 - 2","3,000,000 pro rata"],
  ["Other assets before allocation","38,000,000"],
  ["Allocation rate = 3 / 38","7.9%"]]},
 {"type":"note","t":"The reading: goodwill absorbed the whole impairment in the first case and could not in the second, so the rest went pro rata. The order decides which asset carries the loss."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["القيمة القابلة للاسترداد = الأقل","الأكبر من قيمتين"],
  ["المؤشر يعني اضمحلالًا","يعني حساب القيمة القابلة للاسترداد"],
  ["اضمحلال الشهرة يُعكس","لا يُعكس"],
  ["كل أصل يُختبر وحده","غير المستقل يُختبر داخل وحدته"],
  ["التوزيع على كل الأصول بالتساوي","الشهرة أولًا"]]},
 {"type":"p","t":"واحفظ المعادلة: اضمحلال = الدفترية − القابلة للاسترداد، بشرط ألا يكون سالبًا. ثم الترتيب: شهرة، فأصول أخرى بالتناسب."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["Recoverable amount is the lower","The higher of two amounts"],
  ["An indicator means impairment","It means computing the recoverable amount"],
  ["Goodwill impairment is reversed","It is not reversed"],
  ["Every asset is tested alone","Non-independent assets are tested in their unit"],
  ["Allocate across all assets equally","Goodwill first"]]},
 {"type":"p","t":"Remember the formula: impairment equals carrying amount minus recoverable amount, never below zero. Then the order: goodwill, then other assets pro rata."}]})

page('es1-55', "الاضمحلال ووحدات توليد النقد", "المؤشرات، والقيمة القابلة للاسترداد، وترتيب توزيع الخسارة",
 "Impairment and cash generating units", "Indicators, the recoverable amount, and the order of allocating the loss",
 [{"t":"المؤشرات","kids":["خارجي","داخلي","سوقي"]},{"t":"القياس","kids":["قيمة عادلة ناقص بيع","قيمة استخدامية","الأكبر"]},{"t":"التوزيع","kids":["شهرة أولًا","أصول بالتناسب"]}],
 [{"t":"Indicators","kids":["External","Internal","Market"]},{"t":"Measurement","kids":["Fair value less costs","Value in use","The higher"]},{"t":"Allocation","kids":["Goodwill first","Other assets pro rata"]}],
 [{"q":"القيمة القابلة للاسترداد هي:","opts":["الأكبر من القيمة العادلة ناقص البيع والقيمة الاستخدامية","الأصغر منهما","القيمة الدفترية","القيمة السوقية"],"a":0,"why":"الأكبر."},
  {"q":"وجود مؤشر اضمحلال يعني:","opts":["حساب القيمة القابلة للاسترداد","تسجيل اضمحلال فورًا","لا شيء","بيع الأصل"],"a":0,"why":"حساب لا تسجيل."},
  {"q":"دفترية ٤٠٬٠٠٠٬٠٠٠ وقابلة للاسترداد ٣٦٬٠٠٠٬٠٠٠ تعني اضمحلالًا:","opts":["٤٬٠٠٠٬٠٠٠","٣٦٬٠٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠","لا اضمحلال"],"a":0,"why":"الفرق."},
  {"q":"الاضمحلال ٤٬٠٠٠٬٠٠٠ وشهرة ٦٬٠٠٠٬٠٠٠:","opts":["يُحمّل كله على الشهرة","يُوزع على الأصول","يُؤجل","لا يُسجل"],"a":0,"why":"الشهرة أولًا."},
  {"q":"اضمحلال ٥٬٠٠٠٬٠٠٠ وشهرة ٢٬٠٠٠٬٠٠٠:","opts":["٢ للشهرة و٣ للأصول الأخرى","٥ للشهرة","٥ للأصول","لا توزيع"],"a":0,"why":"الباقي تناسبي."},
  {"q":"اضمحلال الشهرة:","opts":["لا يُعكس","يُعكس","يُؤجل","يُوزع"],"a":0,"why":"منع العكس."},
  {"q":"الأصل الذي لا يولّد تدفقات مستقلة:","opts":["يُختبر داخل وحدة توليد النقد","لا يُختبر","يُباع","يُهمل"],"a":0,"why":"الوحدة."},
  {"q":"القيمة الاستخدامية تعتمد على:","opts":["تدفقات معقولة ومعدل خصم يعكس المخاطر","سعر السوق فقط","الدفترية","رأي الإدارة بلا سند"],"a":0,"why":"تدفقات وخصم."},
  {"q":"الشهرة تُختبر:","opts":["سنويًا بلا انتظار مؤشر","عند مؤشر فقط","لا تُختبر","عند البيع"],"a":0,"why":"اختبار سنوي."},
  {"q":"توزيع الشهرة على وحدات لا تستفيد:","opts":["يخفف الاضمحلال بلا مبرر","مطلوب","محايد","يزيد الدقة"],"a":0,"why":"لا تستفيد فلا تُحمّل."},
  {"q":"أصل بعمر غير محدد:","opts":["يُختبر سنويًا","يُطفأ","يُصرف","يُهمل"],"a":0,"why":"اختبار سنوي."},
  {"q":"الأكبر من ٣٤ و٣٦:","opts":["٣٦","٣٤","٣٥","٧٠"],"a":0,"why":"الأكبر."}],
 [{"q":"The recoverable amount is:","opts":["The higher of fair value less costs of disposal and value in use","The lower of the two","The carrying amount","The market price"],"a":0,"why":"The higher."},
  {"q":"An impairment indicator means:","opts":["Compute the recoverable amount","Record impairment immediately","Do nothing","Sell the asset"],"a":0,"why":"Computation, not entry."},
  {"q":"Carrying amount 40,000,000 and recoverable amount 36,000,000 give impairment of:","opts":["4,000,000","36,000,000","6,000,000","None"],"a":0,"why":"The difference."},
  {"q":"Impairment of 4,000,000 with goodwill of 6,000,000:","opts":["Is charged entirely to goodwill","Is allocated across assets","Is deferred","Is not recorded"],"a":0,"why":"Goodwill first."},
  {"q":"Impairment of 5,000,000 with goodwill of 2,000,000:","opts":["2 to goodwill and 3 to other assets","5 to goodwill","5 to other assets","No allocation"],"a":0,"why":"The rest pro rata."},
  {"q":"Goodwill impairment is:","opts":["Not reversed","Reversed","Deferred","Allocated"],"a":0,"why":"Reversal is prohibited."},
  {"q":"An asset not generating independent cash flows:","opts":["Is tested within its cash generating unit","Is not tested","Is sold","Is ignored"],"a":0,"why":"The unit."},
  {"q":"Value in use rests on:","opts":["Reasonable cash flows and a risk-reflecting discount rate","The market price only","The carrying amount","Management's opinion unsupported"],"a":0,"why":"Flows and rate."},
  {"q":"Goodwill is tested:","opts":["Annually without waiting for an indicator","Only on an indicator","Never","On disposal"],"a":0,"why":"An annual test."},
  {"q":"Allocating goodwill to units that do not benefit:","opts":["Softens impairment with no basis","Is required","Is neutral","Improves accuracy"],"a":0,"why":"No benefit, no charge."},
  {"q":"An intangible with an indefinite life:","opts":["Is tested annually","Is amortised","Is expensed","Is ignored"],"a":0,"why":"An annual test."},
  {"q":"The higher of 34 and 36 is:","opts":["36","34","35","70"],"a":0,"why":"The higher."}],
 S, ("٥","الاضمحلال ووحدات توليد النقد"), ("5","impairment and cash generating units"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الميزانية المجمعة تعرض الشركة الأم وشركاتها التابعة كمنشأة واحدة. والسبب أن المستخدم يريد رؤية ما تسيطر عليه المجموعة، لا ما تملكه كل شركة على حدة."},
 {"type":"table","title":"شروط التجميع","head":["الشرط","المعنى"],"rows":[
  ["السيطرة","قدرة على توجيه الأنشطة ذات الصلة"],
  ["أغلبية حقوق التصويت","مؤشر قوي على السيطرة"],
  ["حقوق أخرى","اتفاقيات أو مجلس إدارة فعلي"],
  ["استبعاد","إن انتفت السيطرة لا تجميع"]]},
 {"type":"p","t":"والتجميع يجمع البنود المتشابهة، ويستبعد المعاملات الداخلية والأرباح غير المحققة، ويعرض حصة الأقلية (حقوق غير مسيطرة) داخل حقوق الملكية منفصلة عن حصة الأم."},
 {"type":"note","t":"قاعدة: لا يُعترف بربح من بيع داخل المجموعة. البيع بين شركتين تابعتين لا يغيّر شيئًا من موقع المجموعة تجاه الغير، فإثبات الربح يعني إثبات ما لم يحدث."}],
 "en":[{"type":"p","t":"The consolidated statement presents the parent and its subsidiaries as one entity. The reason is that the reader wants to see what the group controls, not what each company owns separately."},
 {"type":"table","title":"Conditions for consolidation","head":["Condition","Meaning"],"rows":[
  ["Control","The ability to direct the relevant activities"],
  ["A majority of voting rights","A strong indicator of control"],
  ["Other rights","Agreements or an effective board"],
  ["Exclusion","No control means no consolidation"]]},
 {"type":"p","t":"Consolidation adds like items, eliminates intra-group transactions and unrealised profits, and presents the non-controlling interest within equity, separate from the parent's share."},
 {"type":"note","t":"The rule: no profit is recognised on a sale within the group. A sale between two subsidiaries changes nothing in the group's position towards outsiders, so recognising profit recognises what did not happen."}]})

S.append({"h_ar":"خطوات التجميع","h_en":"The consolidation steps","ar":[
 {"type":"p","t":"الخطوات خمس: تحديد تاريخ الاستحواذ، وقياس صافي الأصول العادلة، وحساب الشهرة، وتحديد حقوق غير المسيطرة، ثم الاستبعادات. وأي خطأ في واحدة يظهر في الشهرة أو في حقوق الملكية."},
 {"type":"table","title":"الحسابات","head":["البند","كيف يُحسب"],"rows":[
  ["الشهرة","المقابل + حقوق غير مسيطرة − صافي أصول عادلة"],
  ["حقوق غير مسيطرة","نسبتها من صافي الأصول العادلة"],
  ["الاستبعاد الداخلي","إلغاء المديونية والمبيعات والربح غير المحقق"],
  ["المخزون","يُخفض بمقدار الربح غير المحقق"],
  ["الأرباح المحتجزة","حصة الأم من أرباح التابعة بعد الاستحواذ"]]},
 {"type":"p","t":"ولا تُجمع التابعة إذا كانت السيطرة مؤقتة أو كانت الأموال محجوزة بقيود تمنع تحويلها، وإنما تُعامل وفق معيار الاستثمارات. والاستثناء يُفصح عنه بأساسه."},
 {"type":"note","t":"وسؤال متكرر: هل تُجمع التابعة التي تُحقق خسائر؟ نعم، الخسائر لا تُلغي السيطرة. أما حقوق غير المسيطرة فقد تصبح سالبة إذا استوعبت الخسائر حصتها."}],
 "en":[{"type":"p","t":"There are five steps: fix the acquisition date, measure the fair value of net assets, compute goodwill, determine the non-controlling interest, then eliminate. An error in any one shows up in goodwill or in equity."},
 {"type":"table","title":"The computations","head":["Item","How it is computed"],"rows":[
  ["Goodwill","Consideration plus NCI less fair value of net assets"],
  ["Non-controlling interest","Its share of the fair value of net assets"],
  ["Intra-group elimination","Cancel the balances, sales and unrealised profit"],
  ["Inventory","Reduced by the unrealised profit"],
  ["Retained earnings","The parent's share of post-acquisition profits"]]},
 {"type":"p","t":"A subsidiary is not consolidated where control is temporary or where restrictions block the transfer of funds; it is treated under the investments standard instead, with the basis disclosed."},
 {"type":"note","t":"A frequent question: is a loss-making subsidiary consolidated? Yes, losses do not remove control. The non-controlling interest may become negative where losses absorb its share."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"استحوذت الأم على ٨٠٪ من التابعة مقابل ٨٬٠٠٠٬٠٠٠، وصافي أصول التابعة بالقيمة العادلة ٩٬٠٠٠٬٠٠٠. وبعد التجميع ظهر بيع داخلي ١٬٠٠٠٬٠٠٠ بربح ٢٠٠٬٠٠٠ ما زال المخزون كله في المجموعة."},
 {"type":"calc","title":"الشهرة وحقوق غير المسيطرة","lines":[
  ["المقابل المدفوع","٨٬٠٠٠٬٠٠٠"],
  ["حصة الأم من صافي الأصول = ٩٬٠٠٠٬٠٠٠ × ٨٠٪","٧٬٢٠٠٬٠٠٠"],
  ["الشهرة = ٨٬٠٠٠٬٠٠٠ − ٧٬٢٠٠٬٠٠٠","٨٠٠٬٠٠٠"],
  ["حقوق غير مسيطرة = ٩٬٠٠٠٬٠٠٠ × ٢٠٪","١٬٨٠٠٬٠٠٠"],
  ["مجموع حقوق الملكية المجمعة","حصة الأم + ١٬٨٠٠٬٠٠٠"]]},
 {"type":"p","t":"والربح غير المحقق ٢٠٠٬٠٠٠ يُستبعد كاملًا من المخزون ومن الربح، لا بنسبة ٨٠٪، لأنه ربح لم يخرج من المجموعة."},
 {"type":"calc","title":"أثر الاستبعاد","lines":[
  ["المبيعات الداخلية","١٬٠٠٠٬٠٠٠ تُلغى"],
  ["الربح غير المحقق","٢٠٠٬٠٠٠"],
  ["المخزون بعد الاستبعاد","يُخفض ٢٠٠٬٠٠٠"],
  ["الربح المجمع","يُخفض ٢٠٠٬٠٠٠"],
  ["نصيب غير المسيطر من الأثر","لا يُحمّل به لأن الربح لم يُحقق"]]},
 {"type":"note","t":"القراءة: الشهرة ٨٠٠٬٠٠٠ وحقوق غير مسيطرة ١٬٨٠٠٬٠٠٠ نتيجتان لنفس الأرقام بترتيب مختلف. والربح الداخلي يُلغى كاملًا لا بنسبة الملكية."}],
 "en":[{"type":"p","t":"The parent acquired 80% of a subsidiary for 8,000,000, with the subsidiary's net assets at fair value of 9,000,000. After consolidation an intra-group sale of 1,000,000 appears with a profit of 200,000, and all the inventory is still inside the group."},
 {"type":"calc","title":"Goodwill and the non-controlling interest","lines":[
  ["Consideration paid","8,000,000"],
  ["Parent's share of net assets = 9,000,000 x 80%","7,200,000"],
  ["Goodwill = 8,000,000 - 7,200,000","800,000"],
  ["Non-controlling interest = 9,000,000 x 20%","1,800,000"],
  ["Total consolidated equity","The parent's share plus 1,800,000"]]},
 {"type":"p","t":"The unrealised profit of 200,000 is eliminated in full from inventory and from profit, not at 80%, because the profit never left the group."},
 {"type":"calc","title":"The effect of elimination","lines":[
  ["Intra-group sales","1,000,000 eliminated"],
  ["Unrealised profit","200,000"],
  ["Inventory after elimination","Reduced by 200,000"],
  ["Consolidated profit","Reduced by 200,000"],
  ["The NCI share of the effect","Not charged, because the profit was not realised"]]},
 {"type":"note","t":"The reading: goodwill of 800,000 and NCI of 1,800,000 are two results from the same figures in a different order. And intra-group profit is eliminated in full, not in proportion to ownership."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["التجميع يعني الملكية الكاملة","التجميع يعني السيطرة"],
  ["الربح الداخلي يُلغى بنسبة الملكية","يُلغى كاملًا"],
  ["حقوق غير مسيطرة ضمن الالتزامات","ضمن حقوق الملكية"],
  ["التابعة الخاسرة لا تُجمع","تُجمع"],
  ["الشهرة = المقابل − حصة الأم","نعم عند قياس حقوق غير مسيطرة بالحصة"]]},
 {"type":"p","t":"واحفظ الثلاثية: سيطرة، صافي أصول عادلة، استبعاد كامل. أي سؤال في الميزانية المجمعة يعود إلى واحدة منها."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["Consolidation means full ownership","Consolidation means control"],
  ["Intra-group profit is eliminated pro rata","Eliminated in full"],
  ["NCI sits within liabilities","Within equity"],
  ["A loss-making subsidiary is not consolidated","It is consolidated"],
  ["Goodwill = consideration less the parent's share","Yes where NCI is measured at its share"]]},
 {"type":"p","t":"Remember the triad: control, fair value of net assets, full elimination. Every question in the consolidated position comes back to one of the three."}]})

page('es1-56', "الميزانية المجمعة", "السيطرة، والشهرة، وحقوق غير المسيطرة، والاستبعادات",
 "The consolidated statement of financial position", "Control, goodwill, the non-controlling interest, and eliminations",
 [{"t":"السيطرة","kids":["تصويت","اتفاقيات","مجلس"]},{"t":"الحسابات","kids":["شهرة","حقوق غير مسيطرة","أرباح محتجزة"]},{"t":"الاستبعاد","kids":["مبيعات","أرصدة","ربح غير محقق"]}],
 [{"t":"Control","kids":["Voting","Agreements","Board"]},{"t":"Computations","kids":["Goodwill","NCI","Retained earnings"]},{"t":"Elimination","kids":["Sales","Balances","Unrealised profit"]}],
 [{"q":"شرط التجميع الأساسي:","opts":["السيطرة","الملكية الكاملة","نفس النشاط","نفس البلد"],"a":0,"why":"السيطرة."},
  {"q":"حقوق غير المسيطرة تُعرض:","opts":["ضمن حقوق الملكية","ضمن الالتزامات","ضمن الأصول","خارج القوائم"],"a":0,"why":"جزء من الحقوق."},
  {"q":"المقابل ٨٬٠٠٠٬٠٠٠ وحصة الأم ٧٬٢٠٠٬٠٠٠ تعني شهرة:","opts":["٨٠٠٬٠٠٠","٧٬٢٠٠٬٠٠٠","١٬٨٠٠٬٠٠٠","لا شهرة"],"a":0,"why":"الفرق."},
  {"q":"صافي أصول ٩٬٠٠٠٬٠٠٠ و٢٠٪ تعني حقوقًا غير مسيطرة:","opts":["١٬٨٠٠٬٠٠٠","٨٠٠٬٠٠٠","٧٬٢٠٠٬٠٠٠","٩٠٠٬٠٠٠"],"a":0,"why":"٢٠٪ من ٩ ملايين."},
  {"q":"الربح غير المحقق ٢٠٠٬٠٠٠ يُستبعد:","opts":["كاملًا","بنسبة ٨٠٪","بنسبة ٢٠٪","لا يُستبعد"],"a":0,"why":"لم يخرج من المجموعة."},
  {"q":"المبيعات الداخلية في التجميع:","opts":["تُلغى","تُجمع","تُفصح فقط","تُؤجل"],"a":0,"why":"استبعاد كامل."},
  {"q":"تابعة تُحقق خسائر:","opts":["تُجمع","لا تُجمع","تُستبعد","تُصفى"],"a":0,"why":"الخسارة لا تُلغي السيطرة."},
  {"q":"الأرباح المحتجزة المجمعة تشمل:","opts":["حصة الأم من أرباح ما بعد الاستحواذ","كل أرباح التابعة","لا شيء","الأرباح قبل الاستحواذ"],"a":0,"why":"بعد الاستحواذ فقط."},
  {"q":"السؤال الذي يحدد الشهرة:","opts":["صافي الأصول بالقيمة العادلة","القيمة الدفترية","القيمة السوقية للتابعة","رأي الإدارة"],"a":0,"why":"العادلة."},
  {"q":"استبعاد التابعة يجوز عند:","opts":["انتفاء السيطرة","صغر حجمها","خسارتها","رغبة الإدارة"],"a":0,"why":"السيطرة هي المعيار."},
  {"q":"المخزون بعد استبعاد ربح داخلي:","opts":["يُخفض بمقدار الربح","يرتفع","لا يتغير","يُلغى"],"a":0,"why":"تكلفة المجموعة."},
  {"q":"الشهرة في الميزانية المجمعة:","opts":["أصل غير ملموس يُختبر","يُطفأ سنويًا","مصروف","التزام"],"a":0,"why":"أصل يُختبر."}],
 [{"q":"The core condition for consolidation is:","opts":["Control","Full ownership","The same activity","The same country"],"a":0,"why":"Control."},
  {"q":"The non-controlling interest is presented:","opts":["Within equity","Within liabilities","Within assets","Off the statements"],"a":0,"why":"Part of equity."},
  {"q":"Consideration of 8,000,000 with a parent share of 7,200,000 gives goodwill of:","opts":["800,000","7,200,000","1,800,000","None"],"a":0,"why":"The difference."},
  {"q":"Net assets of 9,000,000 at 20% gives NCI of:","opts":["1,800,000","800,000","7,200,000","900,000"],"a":0,"why":"20% of 9 million."},
  {"q":"An unrealised profit of 200,000 is eliminated:","opts":["In full","At 80%","At 20%","Not at all"],"a":0,"why":"It never left the group."},
  {"q":"Intra-group sales in consolidation are:","opts":["Eliminated","Added","Disclosed only","Deferred"],"a":0,"why":"Full elimination."},
  {"q":"A loss-making subsidiary:","opts":["Is consolidated","Is not consolidated","Is excluded","Is liquidated"],"a":0,"why":"Losses do not remove control."},
  {"q":"Consolidated retained earnings include:","opts":["The parent's share of post-acquisition profits","All subsidiary profits","Nothing","Pre-acquisition profits"],"a":0,"why":"Post-acquisition only."},
  {"q":"The figure that drives goodwill is:","opts":["Net assets at fair value","Carrying amount","The subsidiary's market value","Management's view"],"a":0,"why":"Fair value."},
  {"q":"Excluding a subsidiary is permitted where:","opts":["Control is absent","It is small","It makes losses","Management wishes"],"a":0,"why":"Control is the test."},
  {"q":"Inventory after eliminating an intra-group profit:","opts":["Is reduced by the profit","Rises","Is unchanged","Is written off"],"a":0,"why":"Group cost."},
  {"q":"Goodwill in the consolidated position is:","opts":["An intangible asset that is tested","Amortised annually","An expense","A liability"],"a":0,"why":"An asset tested for impairment."}],
 S, ("٨","الميزانية المجمعة"), ("8","the consolidated statement of financial position"))
