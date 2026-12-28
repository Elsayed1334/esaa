# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الطرف ذو العلاقة هو من يستطيع التأثير في المنشأة أو تتأثر به: مساهم مؤثر، أو مدير، أو شركة شقيقة، أو قريب لأحدهم. والخطر أن المعاملة معه لا تُعقد بشروط السوق، أو لا تُفصح، أو تُستخدم لنقل أرباح أو إخفاء التزام."},
 {"type":"table","title":"لماذا الخطر أعلى","head":["السبب","الأثر على القوائم"],"rows":[
  ["شروط غير سوقية","تقييم غير عادل للأصول أو الإيراد"],
  ["إفصاح ناقص","قارئ لا يرى الصورة الحقيقية"],
  ["معاملة بلا مستند تجاري","صعوبة إثبات الوجود"],
  ["توقيت قرب نهاية السنة","تضخيم نتيجة سنة واحدة"]]},
 {"type":"p","t":"ومسؤولية الإفصاح عن العلاقات تقع على الإدارة أولًا، لكن المراجع مسؤول عن تنفيذ إجراءات تكشف العلاقات والمعاملات غير المفصح عنها، لأن غياب الإفصاح نفسه تحريف."},
 {"type":"note","t":"قاعدة: ليس كل ما يظهر في سجل الأطراف ذات العلاقة محرفًا، لكن كل معاملة جوهرية مع طرف ذي علاقة بلا إفصاح تُعد نقصًا في الإفصاح حتى لو كان الرقم صحيحًا."}],
 "en":[{"type":"p","t":"A related party is someone who can influence the entity or be influenced by it: a significant shareholder, a director, a sister company, or their close relative. The risk is that a transaction with them is not on market terms, is undisclosed, or is used to move profit or hide an obligation."},
 {"type":"table","title":"Why the risk is higher","head":["Cause","Effect on the statements"],"rows":[
  ["Non-market terms","Unfair valuation of assets or revenue"],
  ["Incomplete disclosure","A reader who cannot see the real picture"],
  ["No commercial documentation","Difficult to prove existence"],
  ["Timing near the year end","Inflating one year's result"]]},
 {"type":"p","t":"Disclosing relationships is management's responsibility first, but the auditor is responsible for procedures that reveal undisclosed relationships and transactions, because the absence of disclosure is itself a misstatement."},
 {"type":"note","t":"The rule: not everything in the related party register is a misstatement, but every material undisclosed related party transaction is a disclosure failure even where the figure is right."}]})

S.append({"h_ar":"الإجراءات","h_en":"Procedures","ar":[
 {"type":"p","t":"الإجراءات تبدأ من مصادر لا من الأرقام: محاضر مجلس الإدارة، وسجل المساهمين، وإقرارات الإدارة، ومقارنة قائمة الموردين والعملاء بأسماء معروفة."},
 {"type":"table","title":"من المصدر إلى الإجراء","head":["المصدر","ما يكشفه"],"rows":[
  ["محاضر المجلس والجمعية","قرارات وتفويضات ومعاملات"],
  ["سجل المساهمين","الأطراف المؤثرة"],
  ["ملف الموردين والعملاء","تشابه الأسماء والعناوين"],
  ["كشوف البنك","تحويلات لجهات غير تجارية"],
  ["إقرارات الإدارة","علاقات لم تُسجل"]]},
 {"type":"p","t":"وعند وجود معاملة جوهرية، يُسأل: هل الشروط سوقية؟ هل وُثقت؟ هل صُنفت وأُفصح عنها؟ وهل عُرضت بما لا يضلل القارئ؟ ويُقارن السعر بسعر سوق أو بعرض مستقل."},
 {"type":"note","t":"وأضف فحص الأطراف المقنّعة: شركة تُدار من نفس الأشخاص باسم مختلف، أو مورد جديد يظهر فجأة بحجم كبير. المؤشرات ليست دليلًا لكنها توجه الفحص."}],
 "en":[{"type":"p","t":"Procedures start from sources rather than figures: board minutes, the shareholder register, management representations, and comparing the supplier and customer lists against known names."},
 {"type":"table","title":"From source to procedure","head":["Source","What it reveals"],"rows":[
  ["Board and general meeting minutes","Decisions, delegations and transactions"],
  ["The shareholder register","Influential parties"],
  ["The supplier and customer files","Matching names and addresses"],
  ["Bank statements","Transfers to non-commercial parties"],
  ["Management representations","Relationships not recorded"]]},
 {"type":"p","t":"For a material transaction the questions are: are the terms at market? Is it documented? Is it classified and disclosed? And is it presented so as not to mislead? The price is compared with a market price or an independent quote."},
 {"type":"note","t":"Add the search for disguised parties: a company run by the same people under another name, or a new supplier appearing suddenly at a large volume. Indicators are not proof, but they direct the testing."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"قرض لمساهم بقيمة ٥٬٠٠٠٬٠٠٠ بلا فوائد، وسعر السوق المقبول ١٢٪ سنويًا، والأهمية النسبية ٥٠٠٬٠٠٠. ولم يُفصح عن القرض."},
 {"type":"calc","title":"قياس الأثر","lines":[
  ["أصل القرض","٥٬٠٠٠٬٠٠٠"],
  ["الفائدة المحتسبة بسعر السوق ١٢٪","٦٠٠٬٠٠٠ سنويًا"],
  ["الأهمية النسبية","٥٠٠٬٠٠٠"],
  ["الحكم","مبلغ جوهري وغير مفصح عنه"],
  ["الأثر","تحريف في الإيراد والإفصاح معًا"]]},
 {"type":"p","t":"ولو كان القرض ٢٬٠٠٠٬٠٠٠ لكانت الفائدة ٢٤٠٬٠٠٠، وهي تحت الأهمية، لكن الإفصاح يبقى مطلوبًا لأن الأثر النوعي لا يُقاس بالرقم وحده."},
 {"type":"calc","title":"الفرق بين الجوهري والنوعي","lines":[
  ["فائدة على ٢٬٠٠٠٬٠٠٠ بـ ١٢٪","٢٤٠٬٠٠٠"],
  ["مقارنة بالأهمية ٥٠٠٬٠٠٠","تحت الأهمية كمبلغ"],
  ["الأثر النوعي","إفصاح إلزامي عن معاملة مع طرف ذي علاقة"],
  ["القرار","إفصاح لا تجاهل"]]},
 {"type":"note","t":"القراءة: الرقم قد يكون تحت الأهمية ويبقى الإفصاح جوهريًا. من يقيس كل شيء بالأهمية المالية يخطئ في الإفصاح النوعي."}],
 "en":[{"type":"p","t":"A loan to a shareholder of 5,000,000 carries no interest, the acceptable market rate is 12% a year, materiality is 500,000, and the loan is not disclosed."},
 {"type":"calc","title":"Measuring the effect","lines":[
  ["The loan principal","5,000,000"],
  ["Imputed interest at the 12% market rate","600,000 a year"],
  ["Materiality","500,000"],
  ["Judgement","A material amount, undisclosed"],
  ["Effect","A misstatement of revenue and of disclosure together"]]},
 {"type":"p","t":"Had the loan been 2,000,000 the interest would be 240,000, below materiality, yet disclosure is still required because a qualitative effect is not measured by the figure alone."},
 {"type":"calc","title":"Material against qualitative","lines":[
  ["Interest on 2,000,000 at 12%","240,000"],
  ["Against materiality of 500,000","Below materiality as an amount"],
  ["The qualitative effect","Mandatory disclosure of a related party transaction"],
  ["The decision","Disclose, not ignore"]]},
 {"type":"note","t":"The reading: a figure may sit below materiality and the disclosure still be material. Measuring everything by financial materiality gets qualitative disclosure wrong."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["الإدارة وحدها مسؤولة عن كشف العلاقات","المراجع مسؤول عن إجراءات الكشف"],
  ["تحت الأهمية يعني لا إفصاح","الإفصاح النوعي مستقل"],
  ["الطرف ذو العلاقة يعني غشًا","يعني خطرًا أعلى لا حكمًا"],
  ["الاسم المختلف يخفي الطرف","مؤشر يستوجب فحصًا"],
  ["إقرار الإدارة يكفي","يُستكمل بمحاضر وسجلات"]]},
 {"type":"p","t":"واحفظ المعادلة: طرف + معاملة + شروط غير سوقية أو إفصاح ناقص = خطر جوهري. وإن غاب أحد الثلاثة انخفض الخطر ولم يختف."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["Only management must identify relationships","The auditor must run detection procedures"],
  ["Below materiality means no disclosure","Qualitative disclosure is independent"],
  ["A related party means fraud","It means higher risk, not a verdict"],
  ["A different name hides the party","An indicator that requires testing"],
  ["A management representation suffices","Supplement it with minutes and registers"]]},
 {"type":"p","t":"Learn the equation: a party plus a transaction plus non-market terms or incomplete disclosure equals significant risk. Where one element is absent the risk falls but does not vanish."}]})

page('es1-50', "الأطراف ذوو العلاقة", "من هو الطرف، وأين يُكشف، وكيف تُقاس المعاملة",
 "Related parties", "Who the party is, where to find it, and how to measure the transaction",
 [{"t":"الطرف","kids":["مساهم","مدير","شركة شقيقة","قريب"]},{"t":"الكشف","kids":["محاضر","سجل مساهمين","موردون","بنك"]},{"t":"القياس","kids":["شروط سوقية","إفصاح","نوعي"]}],
 [{"t":"Party","kids":["Shareholder","Director","Sister company","Relative"]},{"t":"Detection","kids":["Minutes","Register","Suppliers","Bank"]},{"t":"Measurement","kids":["Market terms","Disclosure","Qualitative"]}],
 [{"q":"الطرف ذو العلاقة هو:","opts":["من يؤثر في المنشأة أو تتأثر به","كل عميل","كل مورد","المراجع"],"a":0,"why":"تعريف التأثير."},
  {"q":"أعلى خطر في معاملة طرف ذي علاقة:","opts":["شروط غير سوقية أو إفصاح ناقص","الرقم كبير","التاريخ قديم","العملة أجنبية"],"a":0,"why":"الشروط والإفصاح."},
  {"q":"قرض ٥٬٠٠٠٬٠٠٠ بسعر ١٢٪ يعني فائدة سنوية:","opts":["٦٠٠٬٠٠٠","٥٠٠٬٠٠٠","١٢٠٬٠٠٠","٦٬٠٠٠٬٠٠٠"],"a":0,"why":"١٢٪ من ٥ ملايين."},
  {"q":"فائدة ٦٠٠٬٠٠٠ مع أهمية ٥٠٠٬٠٠٠ تعني:","opts":["جوهري","تحت الأهمية","لا أثر","يُهمل"],"a":0,"why":"٦٠٠ > ٥٠٠."},
  {"q":"فائدة ٢٤٠٬٠٠٠ مع أهمية ٥٠٠٬٠٠٠:","opts":["الإفصاح يبقى مطلوبًا","لا إفصاح","يُلغى القرض","تحريف جوهري"],"a":0,"why":"الإفصاح النوعي."},
  {"q":"مسؤولية الإفصاح عن العلاقات:","opts":["الإدارة أولًا والمراجع يفحص","المراجع وحده","الجهة الرقابية","لا أحد"],"a":0,"why":"توزيع المسؤولية."},
  {"q":"غياب الإفصاح عن معاملة جوهرية:","opts":["تحريف بحد ذاته","ليس تحريفًا","خطأ شكلي","مسألة رأي"],"a":0,"why":"الإفصاح جزء من العرض."},
  {"q":"مورد جديد يظهر بحجم كبير:","opts":["مؤشر يستوجب فحصًا","دليل غش","لا يهم","أمر طبيعي"],"a":0,"why":"مؤشر لا دليل."},
  {"q":"إقرارات الإدارة وحدها:","opts":["لا تكفي لكشف العلاقات","تكفي","أقوى من المحاضر","بديل عن السجلات"],"a":0,"why":"تُستكمل."},
  {"q":"محاضر مجلس الإدارة تُفحص لأنها:","opts":["تكشف قرارات وتفويضات ومعاملات","تحتوي الأتعاب","تُرسل للجهة","تحدد الرأي"],"a":0,"why":"مصدر كشف."},
  {"q":"معاملة بشروط سوقية وموثقة ومفصح عنها:","opts":["لا تُعد تحريفًا","تحريفًا","غشًا","نقص دليل"],"a":0,"why":"استوفت الشروط."},
  {"q":"الطرف ذو العلاقة يعني غشًا:","opts":["غير صحيح","صحيح","صحيح دائمًا","لا علاقة"],"a":0,"why":"خطر أعلى لا حكم."}],
 [{"q":"A related party is:","opts":["Someone who can influence the entity or be influenced by it","Every customer","Every supplier","The auditor"],"a":0,"why":"The definition turns on influence."},
  {"q":"The highest risk in a related party transaction:","opts":["Non-market terms or incomplete disclosure","A large figure","An old date","A foreign currency"],"a":0,"why":"Terms and disclosure."},
  {"q":"A loan of 5,000,000 at 12% carries annual interest of:","opts":["600,000","500,000","120,000","6,000,000"],"a":0,"why":"12% of 5 million."},
  {"q":"Interest of 600,000 against materiality of 500,000 is:","opts":["Material","Below materiality","No effect","Ignored"],"a":0,"why":"600 exceeds 500."},
  {"q":"Interest of 240,000 against materiality of 500,000:","opts":["Still requires disclosure","Requires no disclosure","Cancels the loan","Is a material misstatement"],"a":0,"why":"Qualitative disclosure."},
  {"q":"Responsibility for disclosing relationships:","opts":["Management first, with the auditor testing","The auditor alone","The regulator","Nobody"],"a":0,"why":"An allocation of responsibility."},
  {"q":"Absence of disclosure of a material transaction is:","opts":["A misstatement in itself","Not a misstatement","A formality","A matter of opinion"],"a":0,"why":"Disclosure is part of presentation."},
  {"q":"A new supplier appearing at large volume is:","opts":["An indicator requiring testing","Proof of fraud","Irrelevant","Normal"],"a":0,"why":"An indicator, not proof."},
  {"q":"Management representations alone:","opts":["Do not suffice to detect relationships","Suffice","Outrank minutes","Replace registers"],"a":0,"why":"They are supplemented."},
  {"q":"Board minutes are examined because they:","opts":["Reveal decisions, delegations and transactions","Contain the fee","Go to the regulator","Determine the opinion"],"a":0,"why":"A detection source."},
  {"q":"A transaction at market terms, documented and disclosed:","opts":["Is not a misstatement","Is a misstatement","Is fraud","Is missing evidence"],"a":0,"why":"The conditions are met."},
  {"q":"A related party means fraud:","opts":["Untrue","True","Always true","Unrelated"],"a":0,"why":"Higher risk, not a verdict."}],
 S, ("١٥","الأطراف ذوو العلاقة"), ("15","related parties"))
