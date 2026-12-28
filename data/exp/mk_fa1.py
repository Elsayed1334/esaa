# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page
CR = "المستوى المتوسط · المحاسبة المالية"; CE = "Intermediate level · Financial accounting"

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"عرض القوائم المالية هو الطريقة التي تُقدم بها الأرقام، لا الأرقام نفسها. والخطأ في العرض لا يغيّر الربح، لكنه يمنع القارئ من رؤيته في مكانه الصحيح."},
 {"type":"table","title":"ماذا تعرض المنشأة","head":["القائمة","ما تعرضه"],"rows":[
  ["المركز المالي","الأصول والالتزامات وحقوق الملكية في تاريخ محدد"],
  ["الدخل","الإيراد والمصروف والنتيجة عن فترة"],
  ["الدخل الشامل","بنود لم تُعترف بها في الربح"],
  ["التغيرات في حقوق الملكية","حركة كل مكوّن خلال الفترة"],
  ["التدفقات النقدية","الحركة النقدية موزعة على أنشطة"]]},
 {"type":"p","t":"والقاعدة الحاكمة أن العرض يجب أن يكون متسقًا بين الفترات، فإذا غُيّر تصنيف بند أو طريقة عرضه، وجب إعادة عرض المقارنة وإفصاح يوضح السبب وأثره."},
 {"type":"note","t":"قاعدة: لا يُصحح خطأ عرض ببند «أخرى» يجمع ما لا يجتمع. التجميع المسموح يحتاج تجانسًا، وإلا صار إخفاءً."}],
 "en":[{"type":"p","t":"Presentation is how the numbers are put forward, not the numbers themselves. A presentation error does not change profit, but it stops the reader seeing that profit where it belongs."},
 {"type":"table","title":"What an entity presents","head":["Statement","What it presents"],"rows":[
  ["Financial position","Assets, liabilities and equity at a date"],
  ["Income","Revenue, expense and the result for a period"],
  ["Comprehensive income","Items not recognised in profit"],
  ["Changes in equity","The movement in each component during the period"],
  ["Cash flows","Cash movement across the activities"]]},
 {"type":"p","t":"The governing rule is consistency between periods: where the classification or presentation of an item changes, the comparative must be restated with disclosure of the reason and the effect."},
 {"type":"note","t":"The rule: never fix a presentation error with an \"other\" line that gathers what does not belong together. Permitted aggregation needs homogeneity, otherwise it becomes concealment."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"التصنيف المتداول وغير المتداول هو أكثر ما يُسأل عنه. الأصل متداول إذا كان متوقعًا تحقيقه خلال دورة التشغيل أو خلال ١٢ شهرًا، والالتزام كذلك. وما لا ينطبق عليه يبقى غير متداول."},
 {"type":"table","title":"أخطاء عرض متكررة","head":["الخطأ","الأثر"],"rows":[
  ["قرض قصير الأجل جُدد طويلًا","تصنيفه غير متداول مع إفصاح"],
  ["مخزون بطيء بلا مخصص ظاهر","تضخيم الأصول المتداولة"],
  ["بنود استثنائية مدمجة في التشغيل","تضليل قراءة الربح المتكرر"],
  ["إيراد مؤجل معروض كإيراد","تضخيم النتيجة"],
  ["مقارنة غير معاد عرضها","مقارنة مضللة"]]},
 {"type":"p","t":"ويُضاف إلى العرض الإفصاح المكمل: السياسات الجوهرية، والأحكام والتقديرات، والبنود غير المعترف بها، والأحداث بعد الفترة. فالقوائم بلا إفصاح كافٍ ناقصة ولو كانت أرقامها صحيحة."},
 {"type":"note","t":"ومن أسئلة الامتحان: هل يجوز إغفال قائمة التغيرات في حقوق الملكية؟ لا، لأنها تكشف حركة رأس المال والتوزيعات وإعادة التقييم، وهي معلومات لا تظهر في قائمة الدخل."}],
 "en":[{"type":"p","t":"The current and non-current split is the most examined point. An asset is current where it is expected to be realised within the operating cycle or within twelve months, and the same applies to a liability. Anything else stays non-current."},
 {"type":"table","title":"Frequent presentation errors","head":["Error","Effect"],"rows":[
  ["A short term loan refinanced long term","Classify as non-current with disclosure"],
  ["Slow moving inventory with no visible allowance","Overstated current assets"],
  ["Exceptional items buried in operating lines","A misleading reading of recurring profit"],
  ["Deferred revenue presented as revenue","Overstated result"],
  ["A comparative not restated","A misleading comparison"]]},
 {"type":"p","t":"Presentation also needs the supporting disclosure: significant policies, judgements and estimates, items not recognised, and events after the period. Statements with inadequate disclosure are incomplete even where the figures are right."},
 {"type":"note","t":"An exam question: may the statement of changes in equity be omitted? No, because it reveals capital movements, distributions and revaluation that the income statement does not show."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"شركة لديها أصول متداولة ٤٥٬٠٠٠٬٠٠٠، والتزامات متداولة ٣٠٬٠٠٠٬٠٠٠، ومنها قرض ٦٬٠٠٠٬٠٠٠ استُحق بعد ٤ أشهر وجُدد قبل إصدار القوائم لمدة ٣ سنوات."},
 {"type":"calc","title":"أثر التصنيف","lines":[
  ["الأصول المتداولة","٤٥٬٠٠٠٬٠٠٠"],
  ["الالتزامات المتداولة قبل إعادة التصنيف","٣٠٬٠٠٠٬٠٠٠"],
  ["نسبة التداول = ٤٥ ÷ ٣٠","١٫٥"],
  ["بعد نقل القرض ٦٬٠٠٠٬٠٠٠ إلى غير المتداول","الالتزامات المتداولة ٢٤٬٠٠٠٬٠٠٠"],
  ["نسبة التداول بعد النقل = ٤٥ ÷ ٢٤","١٫٨٧٥"]]},
 {"type":"p","t":"والنقل مسموح فقط إذا كان التجديد قد اكتمل قبل تاريخ إصدار القوائم وللمدة المطلوبة. أما نية التجديد وحدها فلا تكفي، لأن النية لا تُثبت للقارئ."},
 {"type":"calc","title":"ما يجب إفصاحه","lines":[
  ["قيمة القرض","٦٬٠٠٠٬٠٠٠"],
  ["أجل التجديد","٣ سنوات"],
  ["تاريخ اكتمال التجديد","قبل إصدار القوائم"],
  ["ما يُفصح عنه","شروط التجديد وأثره على التصنيف"],
  ["إن لم يكتمل التجديد","يبقى متداولًا"]]},
 {"type":"note","t":"القراءة: ١٫٥ إلى ١٫٨٧٥ فرق في قراءة السيولة ينتج من بند واحد. من يعرض بلا فحص شروط التجديد يغيّر صورة المركز المالي دون أن يغيّر رقمًا."}],
 "en":[{"type":"p","t":"An entity has current assets of 45,000,000 and current liabilities of 30,000,000, including a loan of 6,000,000 due in four months that was refinanced for three years before the statements were issued."},
 {"type":"calc","title":"The effect of classification","lines":[
  ["Current assets","45,000,000"],
  ["Current liabilities before reclassification","30,000,000"],
  ["Current ratio = 45 / 30","1.5"],
  ["After moving the 6,000,000 loan to non-current","Current liabilities 24,000,000"],
  ["Current ratio after the move = 45 / 24","1.875"]]},
 {"type":"p","t":"The move is permitted only where the refinancing was completed before the statements were issued and for the required term. An intention to refinance is not enough, because an intention cannot be demonstrated to the reader."},
 {"type":"calc","title":"What must be disclosed","lines":[
  ["The loan","6,000,000"],
  ["The new term","3 years"],
  ["When refinancing completed","Before the statements were issued"],
  ["What is disclosed","The terms and the effect on classification"],
  ["If refinancing was incomplete","It stays current"]]},
 {"type":"note","t":"The reading: 1.5 against 1.875 is a difference in the reading of liquidity produced by one item. Presenting without testing the refinancing terms changes the picture of the position without changing a single figure."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"قواعد العرض","head":["القاعدة","التفصيل"],"rows":[
  ["الاتساق","تغيير التصنيف يستوجب إعادة عرض المقارنة"],
  ["التجانس في التجميع","لا جمع لبنود غير متشابهة"],
  ["التصنيف","دورة التشغيل أو ١٢ شهرًا"],
  ["الإفصاح","سياسات وأحكام وأحداث لاحقة"],
  ["الحياد","لا إخفاء بنود مزعجة في «أخرى»"]]},
 {"type":"p","t":"واحفظ أن القوائم خمس: مركز مالي، دخل، دخل شامل، تغيرات في حقوق الملكية، تدفقات نقدية، مع الإيضاحات. الإغفال الكامل لأي منها نقص في العرض لا اختيار."}],
 "en":[{"type":"table","title":"Presentation rules","head":["Rule","Detail"],"rows":[
  ["Consistency","A change in classification requires restating the comparative"],
  ["Homogeneity in aggregation","No gathering of unlike items"],
  ["Classification","Operating cycle or twelve months"],
  ["Disclosure","Policies, judgements and subsequent events"],
  ["Neutrality","No hiding awkward items in \"other\""]]},
 {"type":"p","t":"Remember that the set is five statements: position, income, comprehensive income, changes in equity and cash flows, with the notes. Omitting one entirely is a presentation failure, not a choice."}]})

page('es1-53', "عرض القوائم المالية", "مجموعة القوائم، والتصنيف المتداول، وأخطاء العرض",
 "Presentation of financial statements", "The set of statements, the current classification, and presentation errors",
 [{"t":"القوائم","kids":["مركز مالي","دخل","شامل","حقوق ملكية","تدفقات"]},{"t":"التصنيف","kids":["متداول","غير متداول","دورة التشغيل"]},{"t":"العرض","kids":["اتساق","تجانس","إفصاح"]}],
 [{"t":"Statements","kids":["Position","Income","Comprehensive","Equity","Cash flows"]},{"t":"Classification","kids":["Current","Non-current","Operating cycle"]},{"t":"Presentation","kids":["Consistency","Homogeneity","Disclosure"]}],
 [{"q":"عرض القوائم يعني:","opts":["طريقة تقديم الأرقام","قياس الأرقام","إثبات الأرقام","مراجعة الأرقام"],"a":0,"why":"عرض لا قياس."},
  {"q":"عدد القوائم الأساسية:","opts":["خمس","ثلاث","أربع","ست"],"a":0,"why":"خمس مع الإيضاحات."},
  {"q":"الأصل متداول إذا كان:","opts":["سيُحقق خلال دورة التشغيل أو ١٢ شهرًا","عمره أكثر من ٣ سنوات","ملموسًا","مؤجرًا"],"a":0,"why":"معيار التداول."},
  {"q":"نسبة التداول ٤٥ ÷ ٣٠ تساوي:","opts":["١٫٥","١٫٢٥","٢","١٫٨٧٥"],"a":0,"why":"٤٥ ÷ ٣٠."},
  {"q":"بعد نقل قرض ٦٬٠٠٠٬٠٠٠ إلى غير المتداول تصبح النسبة:","opts":["١٫٨٧٥","١٫٥","٢٫٥","١٫٢"],"a":0,"why":"٤٥ ÷ ٢٤."},
  {"q":"نقل القرض إلى غير المتداول يشترط:","opts":["اكتمال التجديد قبل إصدار القوائم","نية الإدارة","موافقة المراجع","لا شرط"],"a":0,"why":"الاكتمال لا النية."},
  {"q":"تغيير تصنيف بند يستوجب:","opts":["إعادة عرض المقارنة وإفصاح","لا شيء","إلغاء البند","تغيير الأرقام"],"a":0,"why":"الاتساق."},
  {"q":"جمع بنود غير متشابهة في «أخرى»:","opts":["إخفاء غير جائز","مقبول","مطلوب","مسألة شكل"],"a":0,"why":"التجانس شرط."},
  {"q":"إغفال قائمة التغيرات في حقوق الملكية:","opts":["نقص في العرض","جائز","مقبول إن كانت الشركة صغيرة","لا أثر"],"a":0,"why":"جزء من المجموعة."},
  {"q":"الإفصاح المكمل يشمل:","opts":["السياسات والأحكام والأحداث اللاحقة","الأرباح فقط","الأتعاب","أسماء الشركاء"],"a":0,"why":"نطاق الإفصاح."},
  {"q":"إيراد مؤجل معروض كإيراد:","opts":["يضخم النتيجة","لا أثر","صحيح","يُعد إفصاحًا"],"a":0,"why":"خطأ عرض وقياس."},
  {"q":"الحياد في العرض يعني:","opts":["عدم إخفاء بنود مزعجة","تقديم الأفضل","تجميل النسب","تأجيل الإفصاح"],"a":0,"why":"الحياد شرط."}],
 [{"q":"Presentation means:","opts":["How the numbers are put forward","How they are measured","How they are recorded","How they are audited"],"a":0,"why":"Presentation, not measurement."},
  {"q":"The number of core statements is:","opts":["Five","Three","Four","Six"],"a":0,"why":"Five with the notes."},
  {"q":"An asset is current where it is:","opts":["Realised within the operating cycle or twelve months","Older than three years","Tangible","Leased"],"a":0,"why":"The current test."},
  {"q":"A current ratio of 45 / 30 is:","opts":["1.5","1.25","2","1.875"],"a":0,"why":"45 / 30."},
  {"q":"After moving a 6,000,000 loan to non-current the ratio becomes:","opts":["1.875","1.5","2.5","1.2"],"a":0,"why":"45 / 24."},
  {"q":"Moving the loan requires:","opts":["Refinancing completed before the statements are issued","An intention of management","The auditor's consent","No condition"],"a":0,"why":"Completion, not intention."},
  {"q":"Changing an item's classification requires:","opts":["Restating the comparative with disclosure","Nothing","Removing the item","Changing the figures"],"a":0,"why":"Consistency."},
  {"q":"Gathering unlike items in \"other\" is:","opts":["Concealment that is not permitted","Acceptable","Required","A matter of form"],"a":0,"why":"Homogeneity is a condition."},
  {"q":"Omitting the statement of changes in equity is:","opts":["A presentation failure","Permitted","Acceptable for small companies","Of no effect"],"a":0,"why":"It is part of the set."},
  {"q":"Supporting disclosure covers:","opts":["Policies, judgements and subsequent events","Profits only","The fee","Partner names"],"a":0,"why":"The scope of disclosure."},
  {"q":"Deferred revenue shown as revenue:","opts":["Overstates the result","Has no effect","Is correct","Is disclosure"],"a":0,"why":"A presentation and measurement error."},
  {"q":"Neutrality in presentation means:","opts":["Not hiding awkward items","Showing the best side","Polishing ratios","Deferring disclosure"],"a":0,"why":"Neutrality is a condition."}],
 S, ("٢","عرض القوائم المالية"), ("2","presentation of financial statements"))
