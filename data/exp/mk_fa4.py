# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"قائمة الدخل المجمعة تجمع إيراد ومصروف الأم والتابعة كأنهما منشأة واحدة، بعد استبعاد ما حدث بينهما. والنتيجة تُقسم بين حصة الأم وحصة غير المسيطرة."},
 {"type":"table","title":"ما يتغير عند التجميع","head":["البند","المعالجة"],"rows":[
  ["المبيعات الداخلية","تُلغى بالكامل"],
  ["الربح غير المحقق","يُستبعد من المخزون والربح"],
  ["فروق القيمة العادلة","تُستهلك كمصروف إضافي"],
  ["الشهرة","لا تُطفأ"],
  ["حصة غير المسيطرة","توزيع للربح لا مصروف"]]},
 {"type":"note","t":"قاعدة: حصة غير المسيطرة تُعرض توزيعًا للربح المجمع بعد الوصول إليه، لا مصروفًا في حساب الربح. من يضعها في المصروفات يخفض الربح المجمع خطأً."}],
 "en":[{"type":"p","t":"The consolidated income statement adds the parent's and subsidiary's revenue and expense as one entity, after eliminating what happened between them. The result is split between the parent's share and the non-controlling interest."},
 {"type":"table","title":"What changes on consolidation","head":["Item","Treatment"],"rows":[
  ["Intra-group sales","Eliminated in full"],
  ["Unrealised profit","Removed from inventory and from profit"],
  ["Fair value differences","Consumed as an additional expense"],
  ["Goodwill","Not amortised"],
  ["The non-controlling interest","An allocation of profit, not an expense"]]},
 {"type":"note","t":"The rule: the non-controlling interest is presented as an allocation of consolidated profit once reached, not as an expense in arriving at profit. Putting it among expenses understates consolidated profit."}]})

S.append({"h_ar":"الخطوات","h_en":"The steps","ar":[
 {"type":"p","t":"ابدأ بجمع الإيراد والمصروف، ثم استبعد المبيعات والأرصدة الداخلية، ثم استبعد الربح غير المحقق في المخزون، ثم أضف استهلاك فروق القيمة العادلة، وأخيرًا وزّع النتيجة."},
 {"type":"table","title":"ترتيب لا يُخلط","head":["الخطوة","أثر الخطأ فيها"],"rows":[
  ["الجمع","تضخيم الإيراد والمصروف معًا"],
  ["استبعاد الداخلي","تضخيم الإيراد والربح"],
  ["الربح غير المحقق","تضخيم المخزون والربح"],
  ["استهلاك الفروق","تضخيم الربح"],
  ["التوزيع","خطأ في نصيب كل طرف"]]},
 {"type":"p","t":"وإذا بيعت التابعة خلال السنة، تُجمع نتائجها حتى تاريخ البيع، ويُعترف بالربح أو الخسارة من التخلص. أما الاستحواذ خلال السنة فتُجمع نتائج التابعة من تاريخ الاستحواذ فقط."},
 {"type":"note","t":"سؤال شائع: هل يُجمع إيراد التابعة كاملًا عند ملكية ٨٠٪؟ نعم، التجميع يجمع ١٠٠٪ من الإيراد والمصروف ثم يوزع الربح، لأن السيطرة على النشاط كله لا على ٨٠٪ منه."}],
 "en":[{"type":"p","t":"Start by adding revenue and expense, then eliminate intra-group sales and balances, then remove unrealised profit in inventory, then add the consumption of fair value differences, and finally allocate the result."},
 {"type":"table","title":"An order not to be mixed","head":["Step","Effect of an error there"],"rows":[
  ["Adding","Overstates revenue and expense together"],
  ["Eliminating the intra-group","Overstates revenue and profit"],
  ["Unrealised profit","Overstates inventory and profit"],
  ["Consuming the differences","Overstates profit"],
  ["Allocating","A wrong share for each party"]]},
 {"type":"p","t":"Where a subsidiary is sold during the year, its results are consolidated to the date of disposal and the gain or loss on disposal is recognised. Where a subsidiary is acquired during the year, its results are consolidated from the acquisition date only."},
 {"type":"note","t":"A frequent question: is a subsidiary's revenue consolidated in full at 80% ownership? Yes, consolidation adds 100% of revenue and expense and then allocates profit, because control is over the whole activity and not over 80% of it."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"ربح الأم ١٠٬٠٠٠٬٠٠٠، وربح التابعة ٣٬٠٠٠٬٠٠٠، وملكية الأم ٨٠٪. يوجد بيع داخلي بربح غير محقق ٢٠٠٬٠٠٠، واستهلاك فروق قيمة عادلة ٤٠٠٬٠٠٠ سنويًا."},
 {"type":"calc","title":"الربح المجمع","lines":[
  ["ربح الأم","١٠٬٠٠٠٬٠٠٠"],
  ["ربح التابعة","٣٬٠٠٠٬٠٠٠"],
  ["استبعاد الربح غير المحقق","(٢٠٠٬٠٠٠)"],
  ["استهلاك فروق القيمة العادلة","(٤٠٠٬٠٠٠)"],
  ["الربح المجمع","١٢٬٤٠٠٬٠٠٠"]]},
 {"type":"calc","title":"التوزيع","lines":[
  ["ربح التابعة المعدل = ٣٬٠٠٠٬٠٠٠ − ٤٠٠٬٠٠٠","٢٬٦٠٠٬٠٠٠"],
  ["حصة غير المسيطرة ٢٠٪","٥٢٠٬٠٠٠"],
  ["حصة الأم = ١٢٬٤٠٠٬٠٠٠ − ٥٢٠٬٠٠٠","١١٬٨٨٠٬٠٠٠"],
  ["مجموع التوزيع","١٢٬٤٠٠٬٠٠٠"],
  ["تحقق","حصة الأم + حصة غير المسيطرة = الربح المجمع"]]},
 {"type":"note","t":"القراءة: الربح غير المحقق استُبعد كاملًا من الربح المجمع، لكنه لم يُحمّل على غير المسيطر في التوزيع لأنه خُصم قبل التوزيع. والحساب يتوازن: ١١٬٨٨٠٬٠٠٠ + ٥٢٠٬٠٠٠ = ١٢٬٤٠٠٬٠٠٠."}],
 "en":[{"type":"p","t":"The parent's profit is 10,000,000 and the subsidiary's 3,000,000, with 80% ownership. There is an intra-group sale with an unrealised profit of 200,000 and annual consumption of fair value differences of 400,000."},
 {"type":"calc","title":"Consolidated profit","lines":[
  ["Parent profit","10,000,000"],
  ["Subsidiary profit","3,000,000"],
  ["Eliminate unrealised profit","(200,000)"],
  ["Consume fair value differences","(400,000)"],
  ["Consolidated profit","12,400,000"]]},
 {"type":"calc","title":"The allocation","lines":[
  ["Adjusted subsidiary profit = 3,000,000 - 400,000","2,600,000"],
  ["NCI at 20%","520,000"],
  ["Parent share = 12,400,000 - 520,000","11,880,000"],
  ["Total allocated","12,400,000"],
  ["Check","Parent share plus NCI equals consolidated profit"]]},
 {"type":"note","t":"The reading: the unrealised profit was removed from consolidated profit in full but not charged to the NCI in the allocation, because it was deducted before the split. The arithmetic balances: 11,880,000 plus 520,000 equals 12,400,000."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["حصة غير المسيطرة مصروف","توزيع للربح"],
  ["إيراد التابعة يُجمع بنسبة الملكية","يُجمع كاملًا"],
  ["الشهرة تُطفأ","لا تُطفأ"],
  ["الربح غير المحقق يُستبعد بنسبة الملكية","يُستبعد كاملًا"],
  ["الاستحواذ يُجمع لسنة كاملة","من تاريخ الاستحواذ"]]},
 {"type":"p","t":"واحفظ التوازن: الربح المجمع = حصة الأم + حصة غير المسيطرة. أي إجابة لا تتوازن بهذه المعادلة فيها خطأ في خطوة سابقة."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["The NCI is an expense","It is an allocation of profit"],
  ["Subsidiary revenue is added at the ownership percentage","Added in full"],
  ["Goodwill is amortised","It is not amortised"],
  ["Unrealised profit is eliminated pro rata","Eliminated in full"],
  ["An acquisition is consolidated for a full year","From the acquisition date"]]},
 {"type":"p","t":"Remember the balance: consolidated profit equals the parent's share plus the non-controlling interest. Any answer that does not balance has an error in an earlier step."}]})

page('es1-57', "قائمة الدخل المجمعة", "الاستبعادات، وفروق القيمة العادلة، وتوزيع الربح",
 "The consolidated income statement", "Eliminations, fair value differences, and the allocation of profit",
 [{"t":"الجمع","kids":["إيراد","مصروف","نتيجة"]},{"t":"الاستبعاد","kids":["مبيعات داخلية","ربح غير محقق"]},{"t":"التوزيع","kids":["حصة الأم","حصة غير المسيطرة"]}],
 [{"t":"Adding","kids":["Revenue","Expense","Result"]},{"t":"Elimination","kids":["Intra-group sales","Unrealised profit"]},{"t":"Allocation","kids":["Parent share","NCI"]}],
 [{"q":"المبيعات الداخلية في الدخل المجمع:","opts":["تُلغى بالكامل","تُجمع","تُفصح فقط","تُؤجل"],"a":0,"why":"استبعاد كامل."},
  {"q":"حصة غير المسيطرة تُعرض:","opts":["توزيعًا للربح","مصروفًا","ضمن الالتزامات","خارج القوائم"],"a":0,"why":"توزيع لا مصروف."},
  {"q":"ربح الأم ١٠٬٠٠٠٬٠٠٠ والتابعة ٣٬٠٠٠٬٠٠٠ مع استبعاد ٢٠٠٬٠٠٠ واستهلاك ٤٠٠٬٠٠٠ يعني ربحًا مجمعًا:","opts":["١٢٬٤٠٠٬٠٠٠","١٣٬٠٠٠٬٠٠٠","١٢٬٢٠٠٬٠٠٠","١٣٬٦٠٠٬٠٠٠"],"a":0,"why":"١٠+٣−٠٫٢−٠٫٤."},
  {"q":"حصة غير المسيطرة ٢٠٪ من ٢٬٦٠٠٬٠٠٠ تساوي:","opts":["٥٢٠٬٠٠٠","٦٠٠٬٠٠٠","٢٦٠٬٠٠٠","٤٠٠٬٠٠٠"],"a":0,"why":"٢٠٪ من ٢٫٦ مليون."},
  {"q":"حصة الأم في المثال:","opts":["١١٬٨٨٠٬٠٠٠","١٢٬٤٠٠٬٠٠٠","١٠٬٨٨٠٬٠٠٠","١١٬٢٠٠٬٠٠٠"],"a":0,"why":"١٢٫٤ − ٠٫٥٢."},
  {"q":"إيراد التابعة عند ملكية ٨٠٪ يُجمع:","opts":["كاملًا","بنسبة ٨٠٪","بنسبة ٢٠٪","لا يُجمع"],"a":0,"why":"السيطرة على النشاط كله."},
  {"q":"استهلاك فروق القيمة العادلة:","opts":["مصروف إضافي","إيراد","لا أثر","إفصاح فقط"],"a":0,"why":"يخفض الربح."},
  {"q":"الاستحواذ خلال السنة يُجمع:","opts":["من تاريخ الاستحواذ","لسنة كاملة","من بداية السنة","لا يُجمع"],"a":0,"why":"تاريخ الاستحواذ."},
  {"q":"بيع التابعة خلال السنة:","opts":["تُجمع حتى تاريخ البيع","لسنة كاملة","لا تُجمع","تُؤجل"],"a":0,"why":"حتى التخلص."},
  {"q":"الربح غير المحقق يُستبعد:","opts":["كاملًا","بنسبة ٨٠٪","بنسبة ٢٠٪","لا يُستبعد"],"a":0,"why":"لم يخرج من المجموعة."},
  {"q":"الشهرة في الدخل المجمع:","opts":["لا تُطفأ","تُطفأ سنويًا","مصروف","إيراد"],"a":0,"why":"لا إطفاء."},
  {"q":"التحقق الصحيح بعد التوزيع:","opts":["حصة الأم + حصة غير المسيطرة = الربح المجمع","حصة الأم = الربح المجمع","حصة غير المسيطرة = المصروف","لا تحقق"],"a":0,"why":"توازن إلزامي."}],
 [{"q":"Intra-group sales in the consolidated income statement are:","opts":["Eliminated in full","Added","Disclosed only","Deferred"],"a":0,"why":"Full elimination."},
  {"q":"The non-controlling interest is presented:","opts":["As an allocation of profit","As an expense","Within liabilities","Off the statements"],"a":0,"why":"An allocation, not an expense."},
  {"q":"Parent profit 10,000,000, subsidiary 3,000,000, with 200,000 eliminated and 400,000 consumed, gives consolidated profit of:","opts":["12,400,000","13,000,000","12,200,000","13,600,000"],"a":0,"why":"10+3-0.2-0.4."},
  {"q":"An NCI at 20% of 2,600,000 is:","opts":["520,000","600,000","260,000","400,000"],"a":0,"why":"20% of 2.6 million."},
  {"q":"The parent's share in the example is:","opts":["11,880,000","12,400,000","10,880,000","11,200,000"],"a":0,"why":"12.4 - 0.52."},
  {"q":"At 80% ownership, subsidiary revenue is added:","opts":["In full","At 80%","At 20%","Not at all"],"a":0,"why":"Control over the whole activity."},
  {"q":"Consumption of fair value differences is:","opts":["An additional expense","Revenue","No effect","Disclosure only"],"a":0,"why":"It reduces profit."},
  {"q":"An acquisition during the year is consolidated:","opts":["From the acquisition date","For a full year","From the year start","Not at all"],"a":0,"why":"The acquisition date."},
  {"q":"A subsidiary sold during the year:","opts":["Is consolidated to the disposal date","For a full year","Is not consolidated","Is deferred"],"a":0,"why":"Up to disposal."},
  {"q":"Unrealised profit is eliminated:","opts":["In full","At 80%","At 20%","Not at all"],"a":0,"why":"It never left the group."},
  {"q":"Goodwill in the consolidated income statement:","opts":["Is not amortised","Is amortised annually","Is an expense","Is revenue"],"a":0,"why":"No amortisation."},
  {"q":"The correct check after allocation is:","opts":["Parent share plus NCI equals consolidated profit","Parent share equals consolidated profit","NCI equals the expense","No check"],"a":0,"why":"A required balance."}],
 S, ("٩","قائمة الدخل المجمعة"), ("9","the consolidated income statement"))

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الشركة الشقيقة شركة يملك المستثمر فيها تأثيرًا كبيرًا بلا سيطرة، وعادة بين ٢٠٪ و٥٠٪ من حقوق التصويت. تُعرض بطريقة حقوق الملكية لا بالتجميع، لأن المستخدم يرى حصته من صافي أصولها وأرباحها لا نشاطها الكامل."},
 {"type":"table","title":"ثلاث حالات مختلفة","head":["الحالة","المعالجة"],"rows":[
  ["سيطرة","تجميع كامل"],
  ["تأثير كبير","طريقة حقوق الملكية"],
  ["استثمار صغير","القيمة العادلة أو التكلفة"]]},
 {"type":"p","t":"والتأثير الكبير لا يُقاس بالنسبة وحدها: تمثيل في مجلس الإدارة، أو مشاركة في القرارات المالية والتشغيلية، أو معاملات جوهرية، كلها مؤشرات قد ترفع الحكم فوق النسبة أو تخفضه."},
 {"type":"note","t":"قاعدة: طريقة حقوق الملكية تعني أن القيمة الدفترية تتحرك مع حصة المنشأة من ربح الشقيقة، لا مع القيمة السوقية للاستثمار. ومن يقيّمها بسعر السوق كل سنة يطبق طريقة أخرى."}],
 "en":[{"type":"p","t":"An associate is an entity in which the investor has significant influence without control, usually between 20% and 50% of voting rights. It is presented under the equity method rather than consolidated, because the user sees the share of net assets and profit rather than the full activity."},
 {"type":"table","title":"Three different situations","head":["Situation","Treatment"],"rows":[
  ["Control","Full consolidation"],
  ["Significant influence","The equity method"],
  ["A small investment","Fair value or cost"]]},
 {"type":"p","t":"Significant influence is not measured by the percentage alone: board representation, participation in financial and operating decisions, or material transactions are all indicators that may raise the judgement above the percentage or lower it."},
 {"type":"note","t":"The rule: under the equity method the carrying amount moves with the share of the associate's profit, not with the investment's market price. Valuing it at market each year applies a different method."}]})

S.append({"h_ar":"التطبيق","h_en":"Applying the method","ar":[
 {"type":"p","t":"الحركة في القيمة الدفترية أربع: التكلفة عند الشراء، ثم حصة الربح أو الخسارة، ثم حصة التوزيعات تُخصم، ثم الاضمحلال عند وجود مؤشر."},
 {"type":"table","title":"الحركة","head":["الحدث","الأثر على القيمة الدفترية"],"rows":[
  ["الشراء","التكلفة"],
  ["ربح الشقيقة","تزيد بحصة المنشأة"],
  ["خسارة الشقيقة","تنقص بحصة المنشأة"],
  ["توزيعات مستلمة","تنقص بالحصة"],
  ["اضمحلال","تنقص بالفرق"]]},
 {"type":"p","t":"والشهرة الناتجة عن الشراء لا تُعرض منفصلة، بل تُضمَّن في القيمة الدفترية للاستثمار وتُختبر ضمنه. ولهذا لا تظهر الشهرة كأصل مستقل في هذه الحالة."},
 {"type":"note","t":"وإن أصبحت الشقيقة تابعة بعد زيادة الملكية، تتحول المعالجة إلى تجميع من تاريخ السيطرة. التحول في المعالجة يتبع التحول في الحقيقة لا العكس."}],
 "en":[{"type":"p","t":"The carrying amount moves in four ways: cost on acquisition, then the share of profit or loss, then the share of distributions deducted, then impairment where an indicator exists."},
 {"type":"table","title":"The movement","head":["Event","Effect on carrying amount"],"rows":[
  ["Acquisition","Cost"],
  ["Associate profit","Increases by the investor's share"],
  ["Associate loss","Decreases by the investor's share"],
  ["Distributions received","Decreases by the share"],
  ["Impairment","Decreases by the difference"]]},
 {"type":"p","t":"Goodwill arising on acquisition is not shown separately but included in the carrying amount of the investment and tested within it. That is why goodwill does not appear as a separate asset in this case."},
 {"type":"note","t":"Where increased ownership turns an associate into a subsidiary, the treatment changes to consolidation from the date of control. A change in accounting follows a change in substance, not the reverse."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"اشترت المنشأة ٣٠٪ من شركة بـ ٦٬٠٠٠٬٠٠٠، وصافي أصولها بالقيمة العادلة ١٨٬٠٠٠٬٠٠٠. وحققت الشقيقة ربحًا ٢٬٠٠٠٬٠٠٠ ووزعت ٤٠٠٬٠٠٠."},
 {"type":"calc","title":"عند الشراء","lines":[
  ["التكلفة","٦٬٠٠٠٬٠٠٠"],
  ["حصة ٣٠٪ من ١٨٬٠٠٠٬٠٠٠","٥٬٤٠٠٬٠٠٠"],
  ["الشهرة المضمنة = ٦٬٠٠٠٬٠٠٠ − ٥٬٤٠٠٬٠٠٠","٦٠٠٬٠٠٠"],
  ["العرض","قيمة دفترية واحدة لا أصل شهرة منفصل"],
  ["الاختبار","اضمحلال داخل القيمة الدفترية"]]},
 {"type":"calc","title":"الحركة خلال السنة","lines":[
  ["القيمة الدفترية الافتتاحية","٦٬٠٠٠٬٠٠٠"],
  ["حصة الربح = ٣٠٪ × ٢٬٠٠٠٬٠٠٠","+٦٠٠٬٠٠٠"],
  ["حصة التوزيعات = ٣٠٪ × ٤٠٠٬٠٠٠","−١٢٠٬٠٠٠"],
  ["القيمة الدفترية الختامية","٦٬٤٨٠٬٠٠٠"],
  ["ما يظهر في الدخل","٦٠٠٬٠٠٠ ربح من استثمار"]]},
 {"type":"note","t":"القراءة: التوزيعات ٤٠٠٬٠٠٠ لم تُعد إيرادًا، بل خفضت القيمة الدفترية بحصة ١٢٠٬٠٠٠. من يعتبر التوزيعات إيرادًا يحسب الربح مرتين: مرة كحصة ربح ومرة كتوزيع."}],
 "en":[{"type":"p","t":"The entity bought 30% of a company for 6,000,000, with net assets at fair value of 18,000,000. The associate earned 2,000,000 and distributed 400,000."},
 {"type":"calc","title":"On acquisition","lines":[
  ["Cost","6,000,000"],
  ["30% of 18,000,000","5,400,000"],
  ["Embedded goodwill = 6,000,000 - 5,400,000","600,000"],
  ["Presentation","One carrying amount, not a separate goodwill asset"],
  ["Testing","Impairment within the carrying amount"]]},
 {"type":"calc","title":"The movement in the year","lines":[
  ["Opening carrying amount","6,000,000"],
  ["Share of profit = 30% x 2,000,000","+600,000"],
  ["Share of distributions = 30% x 400,000","-120,000"],
  ["Closing carrying amount","6,480,000"],
  ["What appears in income","600,000 as income from an investment"]]},
 {"type":"note","t":"The reading: the 400,000 distribution was not income but reduced the carrying amount by a share of 120,000. Treating distributions as income counts the profit twice, once as the share of profit and once as a distribution."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["الشقيقة تُجمع","تُعرض بطريقة حقوق الملكية"],
  ["النسبة وحدها تحدد التأثير الكبير","النسبة مؤشر مع قرائن أخرى"],
  ["التوزيعات إيراد","تُخفض القيمة الدفترية"],
  ["الشهرة تظهر كأصل منفصل","مضمنة في القيمة الدفترية"],
  ["القيمة الدفترية تتبع سعر السوق","تتبع حصة الربح"]]},
 {"type":"p","t":"واحفظ الحدود: أقل من ٢٠٪ قد تكون تأثيرًا كبيرًا بقرائن، وأكثر من ٥٠٪ قد لا تكون سيطرة بوجود حقوق أخرى. النسبة بداية التحليل لا نهايته."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["An associate is consolidated","Presented under the equity method"],
  ["The percentage alone defines significant influence","It is an indicator read with other evidence"],
  ["Distributions are income","They reduce the carrying amount"],
  ["Goodwill appears as a separate asset","Included in the carrying amount"],
  ["The carrying amount follows market price","It follows the share of profit"]]},
 {"type":"p","t":"Remember the boundaries: below 20% may still be significant influence through evidence, and above 50% may not be control where other rights exist. The percentage starts the analysis rather than ending it."}]})

page('es1-58', "الاستثمارات في شركات شقيقة", "التأثير الكبير، وطريقة حقوق الملكية، والشهرة المضمنة",
 "Investments in associates", "Significant influence, the equity method, and embedded goodwill",
 [{"t":"الحالات","kids":["سيطرة","تأثير كبير","استثمار صغير"]},{"t":"الحركة","kids":["تكلفة","حصة ربح","توزيعات","اضمحلال"]},{"t":"القرائن","kids":["مجلس إدارة","قرارات","معاملات"]}],
 [{"t":"Situations","kids":["Control","Significant influence","Small investment"]},{"t":"Movement","kids":["Cost","Share of profit","Distributions","Impairment"]},{"t":"Indicators","kids":["Board seat","Decisions","Transactions"]}],
 [{"q":"الشقيقة تُعرض بـ:","opts":["طريقة حقوق الملكية","التجميع","التكلفة دائمًا","القيمة السوقية دائمًا"],"a":0,"why":"حقوق الملكية."},
  {"q":"التأثير الكبير عادة بين:","opts":["٢٠٪ و٥٠٪","٥٪ و١٥٪","٥٠٪ و١٠٠٪","لا نسبة"],"a":0,"why":"النطاق المعتاد."},
  {"q":"تكلفة ٦٬٠٠٠٬٠٠٠ وحصة ٣٠٪ من ١٨٬٠٠٠٬٠٠٠ تعني شهرة مضمنة:","opts":["٦٠٠٬٠٠٠","٥٬٤٠٠٬٠٠٠","١٬٢٠٠٬٠٠٠","لا شهرة"],"a":0,"why":"الفرق."},
  {"q":"حصة الربح ٣٠٪ من ٢٬٠٠٠٬٠٠٠:","opts":["٦٠٠٬٠٠٠ تزيد القيمة الدفترية","٦٠٠٬٠٠٠ مصروف","٢٠٠٬٠٠٠","لا أثر"],"a":0,"why":"تزيد الدفترية."},
  {"q":"توزيعات ٤٠٠٬٠٠٠ وحصة ٣٠٪:","opts":["تخفض القيمة الدفترية ١٢٠٬٠٠٠","إيراد ٤٠٠٬٠٠٠","لا أثر","تزيد ١٢٠٬٠٠٠"],"a":0,"why":"خفض لا إيراد."},
  {"q":"القيمة الدفترية الختامية في المثال:","opts":["٦٬٤٨٠٬٠٠٠","٦٬٦٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠","٥٬٨٨٠٬٠٠٠"],"a":0,"why":"٦ + ٠٫٦ − ٠٫١٢."},
  {"q":"الشهرة في استثمار الشقيقة:","opts":["مضمنة في القيمة الدفترية","أصل منفصل","مصروف","لا تُعترف"],"a":0,"why":"مضمنة."},
  {"q":"تحول الشقيقة إلى تابعة:","opts":["تجميع من تاريخ السيطرة","لا تغيير","حقوق ملكية دائمًا","إلغاء الاستثمار"],"a":0,"why":"تغير المعالجة بتغير الحقيقة."},
  {"q":"النسبة وحدها:","opts":["مؤشر لا حكم نهائي","حكم نهائي","لا قيمة لها","تكفي للسيطرة"],"a":0,"why":"مع قرائن."},
  {"q":"الاستثمار الصغير يُعرض:","opts":["بالقيمة العادلة أو التكلفة","بالتجميع","بحقوق الملكية","لا يُعرض"],"a":0,"why":"معالجة مختلفة."},
  {"q":"اضمحلال استثمار الشقيقة:","opts":["يخفض القيمة الدفترية","لا يُعترف","يُعكس دائمًا","يُؤجل"],"a":0,"why":"عند مؤشر."},
  {"q":"قرينة على تأثير كبير:","opts":["تمثيل في مجلس الإدارة","الملكية ١٠٠٪","السيطرة الكاملة","لا شيء"],"a":0,"why":"من القرائن."}],
 [{"q":"An associate is presented:","opts":["Under the equity method","By consolidation","Always at cost","Always at market value"],"a":0,"why":"The equity method."},
  {"q":"Significant influence is usually between:","opts":["20% and 50%","5% and 15%","50% and 100%","No percentage"],"a":0,"why":"The usual range."},
  {"q":"Cost of 6,000,000 with a 30% share of 18,000,000 gives embedded goodwill of:","opts":["600,000","5,400,000","1,200,000","None"],"a":0,"why":"The difference."},
  {"q":"A 30% share of profit of 2,000,000:","opts":["600,000 increasing the carrying amount","600,000 as an expense","200,000","No effect"],"a":0,"why":"It increases the amount."},
  {"q":"Distributions of 400,000 at a 30% share:","opts":["Reduce the carrying amount by 120,000","Are income of 400,000","Have no effect","Increase it by 120,000"],"a":0,"why":"A reduction, not income."},
  {"q":"The closing carrying amount in the example is:","opts":["6,480,000","6,600,000","6,000,000","5,880,000"],"a":0,"why":"6 plus 0.6 minus 0.12."},
  {"q":"Goodwill in an associate investment is:","opts":["Included in the carrying amount","A separate asset","An expense","Not recognised"],"a":0,"why":"Included."},
  {"q":"An associate becoming a subsidiary:","opts":["Consolidate from the date of control","No change","Always the equity method","Cancel the investment"],"a":0,"why":"Treatment follows substance."},
  {"q":"The percentage alone is:","opts":["An indicator, not a final judgement","A final judgement","Worthless","Enough for control"],"a":0,"why":"Read with other evidence."},
  {"q":"A small investment is presented:","opts":["At fair value or cost","By consolidation","Under the equity method","Not at all"],"a":0,"why":"A different treatment."},
  {"q":"Impairment of an associate investment:","opts":["Reduces the carrying amount","Is not recognised","Is always reversed","Is deferred"],"a":0,"why":"Where an indicator exists."},
  {"q":"Evidence of significant influence:","opts":["Board representation","100% ownership","Full control","Nothing"],"a":0,"why":"One of the indicators."}],
 S, ("١٠","الاستثمارات في شركات شقيقة"), ("10","investments in associates"))
