# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page
CH = [["الفكرة ببساطة","The idea"],["الطرق","The methods"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]]
S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"سعر التحويل هو السعر الذي يُقيَّم به منتج قسم داخلي عندما يبيعه لقسم آخر في نفس المنشأة. وهو سعر داخلي لا يظهر للغير، لكنه يحدد ربح كل قسم وقراءة أدائه."},
 {"type":"table","title":"ثلاثة أهداف تتعارض","head":["الهدف","ما يطلبه"],"rows":[
  ["تقييم الأداء","سعر يعكس مسؤولية القسم"],
  ["تحفيز الإدارة","سعر لا يظلم القسم البائع"],
  ["اتخاذ القرار","سعر لا يدفع للشراء الخارجي بلا مبرر"]]},
 {"type":"p","t":"والتعارض جوهري: السعر الذي يرضي البائع قد يدفع المشتري للشراء من الخارج، والسعر الذي يرضي المشتري قد يجعل القسم البائع خاسرًا في نظر الإدارة. ولهذا لا يوجد سعر واحد صحيح لكل غرض."},
 {"type":"note","t":"قاعدة: القرار الاقتصادي للمنشأة ككل يُبنى على التكلفة المتغيرة والطاقة المتاحة، أما تقييم الأداء فيُبنى على سعر يعكس السوق أو التكلفة الكاملة. الخلط بين الغرضين هو أصل معظم الأخطاء."}],
 "en":[{"type":"p","t":"A transfer price is the price at which an internal division's output is charged to another division in the same entity. It is internal and never seen by outsiders, yet it fixes each division's profit and the reading of its performance."},
 {"type":"table","title":"Three objectives that conflict","head":["Objective","What it asks for"],"rows":[
  ["Performance measurement","A price reflecting the division's responsibility"],
  ["Motivation","A price that does not penalise the selling division"],
  ["Decision making","A price that does not push the buyer outside without reason"]]},
 {"type":"p","t":"The conflict is inherent: a price that satisfies the seller may push the buyer to buy outside, and a price that satisfies the buyer may make the seller look loss-making. That is why no single price is right for every purpose."},
 {"type":"note","t":"The rule: the economic decision for the entity as a whole rests on variable cost and available capacity, while performance measurement rests on a market or full cost based price. Mixing the two purposes is the source of most errors."}]})

S.append({"h_ar":"الطرق","h_en":"The methods","ar":[
 {"type":"p","t":"خمس طرق شائعة، ولكل واحدة أثر مختلف على ربح القسمين وعلى قرار الشراء الداخلي."},
 {"type":"table","title":"الطرق وأثرها","head":["الطريقة","متى تُستخدم","الخطر"],"rows":[
  ["سعر السوق","وجود سوق منافس للمنتج","قد لا يوجد سعر سوق حقيقي"],
  ["التكلفة الكاملة","لا يوجد سعر سوق","لا يحفز البائع على الكفاءة"],
  ["التكلفة المتغيرة","طاقة غير مستغلة","يحرم البائع من مساهمة التكاليف الثابتة"],
  ["سعر تفاوضي","استقلال الأقسام","قد يستهلك وقتًا ويُحابي طرفًا"],
  ["سعر مزدوج","حل تعارض","يخلق ربحًا داخليًا يجب استبعاده"]]},
 {"type":"p","t":"والسعر المزدوج يعني أن يُسجل البائع بسعر السوق والمشتري بالتكلفة، والفرق يُستبعد على مستوى المنشأة. وهو حل إداري لا محاسبي، ولا يصلح بلا استبعاد صريح."},
 {"type":"note","t":"وسؤال متكرر: هل يشتري القسم من الخارج بسعر أقل من سعر التحويل؟ إن كانت الطاقة متاحة والتكلفة المتغيرة أقل من سعر السوق، فالشراء الخارجي يضر المنشأة ككل، ويجب أن يظهر ذلك في التحليل لا في منع القرار."}],
 "en":[{"type":"p","t":"There are five common methods, each with a different effect on the two divisions' profit and on the internal purchase decision."},
 {"type":"table","title":"The methods and their effect","head":["Method","When used","The risk"],"rows":[
  ["Market price","A competitive market exists for the product","No genuine market price may exist"],
  ["Full cost","No market price exists","Does not drive the seller to efficiency"],
  ["Variable cost","Idle capacity exists","Deprives the seller of a contribution to fixed cost"],
  ["Negotiated price","Divisions are autonomous","May consume time and favour one side"],
  ["Dual pricing","To resolve a conflict","Creates an internal profit that must be eliminated"]]},
 {"type":"p","t":"Dual pricing means the seller records at market and the buyer at cost, with the difference eliminated at entity level. It is an administrative answer rather than an accounting one, and it does not work without explicit elimination."},
 {"type":"note","t":"A frequent question: should a division buy outside at less than the transfer price? Where capacity is idle and variable cost is below market price, buying outside harms the entity as a whole, and the analysis should show that rather than forbid the decision."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"قسم ينتج بتكلفة متغيرة ٤٠ للوحدة وتكلفة ثابتة ٢٠ للوحدة عند طاقة ١٠٠٬٠٠٠ وحدة. سعر السوق ٧٥. طلب القسم المشتري ٦٠٬٠٠٠ وحدة، والطاقة غير مستغلة."},
 {"type":"calc","title":"ثلاثة أسعار لنفس الكمية","lines":[
  ["بسعر السوق ٧٥ × ٦٠٬٠٠٠","٤٬٥٠٠٬٠٠٠"],
  ["بالتكلفة الكاملة ٦٠ × ٦٠٬٠٠٠","٣٬٦٠٠٬٠٠٠"],
  ["بالتكلفة المتغيرة ٤٠ × ٦٠٬٠٠٠","٢٬٤٠٠٬٠٠٠"],
  ["الفرق بين السوق والمتغيرة","٢٬١٠٠٬٠٠٠"],
  ["من يتحمله","ربح القسم البائع لا المنشأة"]]},
 {"type":"p","t":"وعلى مستوى المنشأة، أي سعر تحويل داخلي يُستبعد عند التجميع، فرصيد الربح الكلي لا يتغير بالسعر. الذي يتغير هو توزيعه بين الأقسام وقراءة أدائها."},
 {"type":"calc","title":"أثر على القرار","lines":[
  ["تكلفة الشراء الخارجي المعروضة","٥٥ للوحدة"],
  ["التكلفة المتغيرة الداخلية","٤٠"],
  ["الوفر من الداخلي = ١٥ × ٦٠٬٠٠٠","٩٠٠٬٠٠٠ للمنشأة"],
  ["سعر التحويل ٧٥ أعلى من ٥٥","يدفع المشتري للخارج"],
  ["القرار الصحيح للمنشأة","الشراء الداخلي مع تعديل السعر"]]},
 {"type":"note","t":"القراءة: سعر التحويل ٧٥ خلق قرارًا خاطئًا لأن المشتري قارنه بسعر خارجي ٥٥، والمنشأة تكسب ٩٠٠٬٠٠٠ من الداخلي. المشكلة في السعر لا في القرار."}],
 "en":[{"type":"p","t":"A division produces at a variable cost of 40 a unit and a fixed cost of 20 at a capacity of 100,000 units. The market price is 75. The buying division requests 60,000 units, and capacity is idle."},
 {"type":"calc","title":"Three prices for the same quantity","lines":[
  ["At market price 75 x 60,000","4,500,000"],
  ["At full cost 60 x 60,000","3,600,000"],
  ["At variable cost 40 x 60,000","2,400,000"],
  ["The gap between market and variable","2,100,000"],
  ["Who bears it","The seller's profit, not the entity's"]]},
 {"type":"p","t":"At entity level any internal transfer price is eliminated on consolidation, so total profit does not change with the price. What changes is its distribution between divisions and the reading of their performance."},
 {"type":"calc","title":"The effect on the decision","lines":[
  ["The outside purchase price offered","55 a unit"],
  ["The internal variable cost","40"],
  ["Saving from buying inside = 15 x 60,000","900,000 for the entity"],
  ["A transfer price of 75 above 55","Pushes the buyer outside"],
  ["The right decision for the entity","Buy inside, with the price adjusted"]]},
 {"type":"note","t":"The reading: the 75 transfer price produced a wrong decision because the buyer compared it with an outside price of 55, while the entity gains 900,000 from buying inside. The problem is the price, not the decision."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["سعر التحويل يغيّر ربح المنشأة","يغيّر توزيعه فقط"],
  ["التكلفة المتغيرة تصلح دائمًا","تصلح عند وجود طاقة غير مستغلة"],
  ["السعر المزدوج بلا استبعاد","يخلق ربحًا وهميًا"],
  ["سعر السوق يصلح دائمًا","يحتاج سوقًا حقيقيًا"],
  ["تقييم الأداء والقرار غرض واحد","غرضان مختلفان"]]},
 {"type":"p","t":"واحفظ الحد الفاصل: القرار الاقتصادي على مستوى المنشأة يُبنى على التكلفة المتغيرة والطاقة، وتقييم الأداء على سعر يعكس السوق أو التكلفة الكاملة. من يفصل بينهما يحل معظم أسئلة البند."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["A transfer price changes entity profit","It only changes its distribution"],
  ["Variable cost always works","It works where idle capacity exists"],
  ["Dual pricing without elimination","Creates a fictitious profit"],
  ["Market price always works","It needs a genuine market"],
  ["Performance measurement and decisions are one purpose","They are two different purposes"]]},
 {"type":"p","t":"Remember the dividing line: the economic decision at entity level rests on variable cost and capacity, while performance measurement rests on a market or full cost based price. Separating the two answers most questions in this item."}]})

page('es1-59', "أسعار التحويل", "الطرق، وتعارض الأهداف، وأثر السعر على القرار",
 "Transfer pricing", "The methods, the conflict of objectives, and the effect of price on decisions",
 [{"t":"الأهداف","kids":["تقييم أداء","تحفيز","قرار"]},{"t":"الطرق","kids":["سوق","تكلفة كاملة","متغيرة","تفاوضي","مزدوج"]},{"t":"الطاقة","kids":["مستغلة","غير مستغلة"]}],
 [{"t":"Objectives","kids":["Performance","Motivation","Decision"]},{"t":"Methods","kids":["Market","Full cost","Variable cost","Negotiated","Dual"]},{"t":"Capacity","kids":["Fully used","Idle"]}],
 [{"q":"سعر التحويل هو:","opts":["سعر بيع داخلي بين أقسام المنشأة","سعر السوق","سعر التكلفة","سعر البيع للغير"],"a":0,"why":"سعر داخلي."},
  {"q":"أهداف سعر التحويل:","opts":["تقييم الأداء والتحفيز والقرار","الأتعاب فقط","الضرائب فقط","الإفصاح"],"a":0,"why":"ثلاثة أهداف."},
  {"q":"٧٥ × ٦٠٬٠٠٠ يساوي:","opts":["٤٬٥٠٠٬٠٠٠","٣٬٦٠٠٬٠٠٠","٢٬٤٠٠٬٠٠٠","٦٬٠٠٠٬٠٠٠"],"a":0,"why":"السعر × الكمية."},
  {"q":"التكلفة المتغيرة ٤٠ × ٦٠٬٠٠٠ تساوي:","opts":["٢٬٤٠٠٬٠٠٠","٣٬٦٠٠٬٠٠٠","٤٬٥٠٠٬٠٠٠","١٬٨٠٠٬٠٠٠"],"a":0,"why":"٤٠ × ٦٠ ألف."},
  {"q":"الفرق بين السوق ٧٥ والمتغيرة ٤٠ على ٦٠٬٠٠٠:","opts":["٢٬١٠٠٬٠٠٠","٩٠٠٬٠٠٠","١٬٥٠٠٬٠٠٠","٣٬٠٠٠٬٠٠٠"],"a":0,"why":"٣٥ × ٦٠ ألف."},
  {"q":"سعر التحويل يغيّر ربح المنشأة المجمع:","opts":["لا يغيّره بل يوزعه","يغيّره","يُلغيه","يضاعفه"],"a":0,"why":"يُستبعد عند التجميع."},
  {"q":"التكلفة المتغيرة تصلح حين:","opts":["توجد طاقة غير مستغلة","الطاقة مستغلة كاملة","لا يوجد سوق","الأقسام مستقلة"],"a":0,"why":"شرط الطاقة."},
  {"q":"السعر المزدوج بلا استبعاد:","opts":["يخلق ربحًا داخليًا وهميًا","لا أثر","يزيد الربح الحقيقي","مطلوب"],"a":0,"why":"يحتاج استبعادًا."},
  {"q":"الوفر من الشراء الداخلي ١٥ × ٦٠٬٠٠٠:","opts":["٩٠٠٬٠٠٠","٦٠٠٬٠٠٠","١٬٢٠٠٬٠٠٠","٣٬٠٠٠٬٠٠٠"],"a":0,"why":"١٥ × ٦٠ ألف."},
  {"q":"سعر السوق يصلح كسعر تحويل حين:","opts":["يوجد سوق منافس حقيقي","لا يوجد سوق","الطاقة غير مستغلة","الأقسام صغيرة"],"a":0,"why":"شرط السوق."},
  {"q":"تقييم الأداء يحتاج سعرًا:","opts":["يعكس السوق أو التكلفة الكاملة","يساوي التكلفة المتغيرة","بلا سعر","بلا استبعاد"],"a":0,"why":"غرض مختلف عن القرار."},
  {"q":"القرار الاقتصادي للمنشأة يُبنى على:","opts":["التكلفة المتغيرة والطاقة المتاحة","سعر السوق دائمًا","التكلفة الكاملة","رأي المشتري"],"a":0,"why":"الأساس الاقتصادي."}],
 [{"q":"A transfer price is:","opts":["An internal selling price between divisions","The market price","The cost price","The external selling price"],"a":0,"why":"An internal price."},
  {"q":"The objectives of transfer pricing are:","opts":["Performance, motivation and decisions","Fees only","Taxes only","Disclosure"],"a":0,"why":"Three objectives."},
  {"q":"75 x 60,000 equals:","opts":["4,500,000","3,600,000","2,400,000","6,000,000"],"a":0,"why":"Price x quantity."},
  {"q":"Variable cost of 40 x 60,000 equals:","opts":["2,400,000","3,600,000","4,500,000","1,800,000"],"a":0,"why":"40 x 60 thousand."},
  {"q":"The gap between 75 and 40 on 60,000 is:","opts":["2,100,000","900,000","1,500,000","3,000,000"],"a":0,"why":"35 x 60 thousand."},
  {"q":"A transfer price changes consolidated entity profit:","opts":["It does not, it only distributes it","It does","It cancels it","It doubles it"],"a":0,"why":"It is eliminated on consolidation."},
  {"q":"Variable cost works where:","opts":["Idle capacity exists","Capacity is fully used","No market exists","Divisions are autonomous"],"a":0,"why":"The capacity condition."},
  {"q":"Dual pricing without elimination:","opts":["Creates a fictitious internal profit","Has no effect","Raises real profit","Is required"],"a":0,"why":"It needs elimination."},
  {"q":"The saving from buying inside, 15 x 60,000, is:","opts":["900,000","600,000","1,200,000","3,000,000"],"a":0,"why":"15 x 60 thousand."},
  {"q":"Market price works as a transfer price where:","opts":["A genuine competitive market exists","No market exists","Capacity is idle","Divisions are small"],"a":0,"why":"The market condition."},
  {"q":"Performance measurement needs a price that:","opts":["Reflects market or full cost","Equals variable cost","Does not exist","Is not eliminated"],"a":0,"why":"A different purpose from decisions."},
  {"q":"The entity's economic decision rests on:","opts":["Variable cost and available capacity","Market price always","Full cost","The buyer's view"],"a":0,"why":"The economic basis."}],
 S, ("٦","أسعار التحويل"), ("6","transfer pricing"), chips=CH)
