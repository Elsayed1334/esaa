# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"التقرير لأغراض خاصة هو تقرير على معلومات غير قوائم كاملة، أو على قوائم أُعدت على أساس غير المعايير المحاسبية العامة. وله ثلاث صور، وكل صورة لها أساس يُذكر صراحة."},
 {"type":"table","title":"الصور الثلاث","head":["الصورة","المثال","ما يُؤكد"],"rows":[
  ["قوائم على أساس خاص","أساس نقدي أو أساس ضريبي","مطابقة الأساس المعلن"],
  ["عنصر أو حساب أو بند محدد","بند الإيراد أو المخزون وحده","صدق وعدالة البند لا القوائم"],
  ["ملخص قوائم","ملخص من قوائم مُراجعة","الاتساق مع القوائم الأصلية"]]},
 {"type":"p","t":"وكل تقرير من هذه التقارير يحمل قيدين: بيان الأساس الذي أُعدت عليه المعلومات، وقصر التوزيع على الجهة المقصودة. لأن المستخدم الذي لا يعرف الأساس قد يفهم الرقم فهمًا خاطئًا."},
 {"type":"note","t":"قاعدة: تغيير الأساس ليس خطأً إن كان معلنًا ومطبقًا باتساق. الخطأ أن تُقدم قوائم على أساس خاص كأنها قوائم كاملة بلا بيان الأساس."}],
 "en":[{"type":"p","t":"A special purpose report covers information other than a complete set of statements, or statements prepared on a basis other than general accounting standards. It has three forms, and each states its basis explicitly."},
 {"type":"table","title":"The three forms","head":["Form","Example","What is assured"],"rows":[
  ["Statements on a special basis","Cash basis or tax basis","Conformity with the disclosed basis"],
  ["A specific element, account or item","Revenue or inventory alone","Fair presentation of the item, not the statements"],
  ["A summary of statements","A summary drawn from audited statements","Consistency with the underlying statements"]]},
 {"type":"p","t":"Every such report carries two restrictions: a statement of the basis on which the information was prepared, and a restriction of distribution to the intended user. A reader who does not know the basis may misread the figure."},
 {"type":"note","t":"The rule: changing the basis is not an error where it is disclosed and consistently applied. The error is presenting special basis statements as though they were a full set, with no statement of the basis."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"في التقرير على أساس خاص يُسأل: هل الأساس معلن بوضوح؟ هل طُبق باتساق؟ هل التسميات لا تُوحي بأنها قوائم عامة؟ وهل التوزيع مقصور؟"},
 {"type":"table","title":"ما يجب أن يظهر","head":["العنصر","لماذا"],"rows":[
  ["بيان الأساس","يمنع قراءة الرقم في إطار خاطئ"],
  ["تنبيه أن القوائم ليست لكل المستخدمين","يمنع التوزيع العشوائي"],
  ["الرأي على الأساس المعلن","يحدد ما تم التأكيد عليه"],
  ["إشارة إلى القوائم الكاملة إن وجدت","تمنع الالتباس"],
  ["توقيع وتاريخ","مسؤولية وتغطية"]]},
 {"type":"p","t":"وفي التقرير على عنصر محدد، الأهمية النسبية تُقاس على العنصر نفسه لا على القوائم، لأن المستخدم يهتم بذلك البند وحده. أما في الملخص، فالعمل يتركز على الاتساق مع الأصل لا على إعادة المراجعة."},
 {"type":"note","t":"وإذا كانت القوائم على أساس خاص تُستخدم خارج الجهة المقصودة، فالقيد لا يحمي المراجع من المسؤولية تلقائيًا، لكنه يوضح لمن صدر التقرير ولماذا."}],
 "en":[{"type":"p","t":"In a special basis report the questions are: is the basis clearly disclosed? Was it consistently applied? Do the titles avoid implying a general purpose set? And is distribution restricted?"},
 {"type":"table","title":"What must appear","head":["Element","Why"],"rows":[
  ["A statement of the basis","Prevents reading the figure in the wrong frame"],
  ["A warning that the statements are not for all users","Prevents uncontrolled distribution"],
  ["An opinion on the disclosed basis","Defines what was assured"],
  ["A reference to the full statements where they exist","Prevents confusion"],
  ["Signature and date","Responsibility and coverage"]]},
 {"type":"p","t":"In a report on a specific element, materiality is measured on that element rather than on the statements, because the user cares about that item alone. In a summary, the work centres on consistency with the source rather than a re-audit."},
 {"type":"note","t":"Where special basis statements circulate beyond the intended user, the restriction does not automatically protect the auditor from liability, but it makes clear to whom the report was issued and why."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"شركة أعدت قوائم على أساس نقدي. الإيراد النقدي المحصل ٤٨٬٠٠٠٬٠٠٠، والإيراد على أساس الاستحقاق ٦٥٬٠٠٠٬٠٠٠، والمدينون في نهاية السنة ١٧٬٠٠٠٬٠٠٠."},
 {"type":"calc","title":"قياس الفرق","lines":[
  ["الإيراد على أساس الاستحقاق","٦٥٬٠٠٠٬٠٠٠"],
  ["الإيراد النقدي المحصل","٤٨٬٠٠٠٬٠٠٠"],
  ["الفرق = المدينون في نهاية السنة","١٧٬٠٠٠٬٠٠٠"],
  ["نسبته إلى الاستحقاق = ١٧ ÷ ٦٥","٢٦٪"],
  ["الأهمية على الأساس النقدي","تُقاس على الإيراد النقدي المعلن"]]},
 {"type":"p","t":"والخطر هنا ليس في الفرق، بل في القارئ الذي يظن أن ٤٨٬٠٠٠٬٠٠٠ هي إيراد الشركة الفعلي. ولهذا يذكر التقرير الأساس ويقصر التوزيع."},
 {"type":"calc","title":"ما يُفحص","lines":[
  ["هل الأساس معلن؟","شرط للرأي"],
  ["هل طُبق باتساق؟","مقارنة بالسياسة المعلنة"],
  ["هل المدينون ١٧٬٠٠٠٬٠٠٠ متسقة؟","مطابقة الإيراد النقدي بالاستحقاقي"],
  ["هل التسميات محايدة؟","«قوائم على أساس نقدي» لا «القوائم المالية»"],
  ["النتيجة","تقرير على أساس خاص بقيد التوزيع"]]},
 {"type":"note","t":"القراءة: الفرق ١٧٬٠٠٠٬٠٠٠ ليس تحريفًا، بل نتيجة أساس مختلف. والتحريف يظهر لو لم يكن الأساس معلنًا أو لم يكن مطبقًا باتساق."}],
 "en":[{"type":"p","t":"A company prepared cash basis statements. Cash revenue collected is 48,000,000, accrual revenue is 65,000,000, and year end receivables are 17,000,000."},
 {"type":"calc","title":"Measuring the gap","lines":[
  ["Accrual revenue","65,000,000"],
  ["Cash revenue collected","48,000,000"],
  ["The difference = year end receivables","17,000,000"],
  ["As a share of accrual = 17 / 65","26%"],
  ["Materiality on the cash basis","Measured on the reported cash revenue"]]},
 {"type":"p","t":"The risk is not in the difference but in the reader who assumes 48,000,000 is the company's actual revenue. That is why the report states the basis and restricts distribution."},
 {"type":"calc","title":"What is tested","lines":[
  ["Is the basis disclosed?","A condition of the opinion"],
  ["Was it consistently applied?","Compare with the stated policy"],
  ["Are the 17,000,000 receivables consistent?","Reconcile cash and accrual revenue"],
  ["Are the titles neutral?","\"Cash basis statements\", not \"the financial statements\""],
  ["The result","A special purpose report with a distribution restriction"]]},
 {"type":"note","t":"The reading: the 17,000,000 difference is not a misstatement but the product of a different basis. A misstatement appears only where the basis is undisclosed or inconsistently applied."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"أخطاء شائعة","head":["الخطأ","الصواب"],"rows":[
  ["تسمية قوائم الأساس الخاص «القوائم المالية»","تسمية تصف الأساس"],
  ["إغفال قيد التوزيع","قيد إلزامي"],
  ["قياس الأهمية على القوائم في تقرير عن بند","تُقاس على البند"],
  ["إعادة مراجعة كاملة للملخص","التركيز على الاتساق مع الأصل"],
  ["الأساس الخاص يعني جودة أقل","يعني إطارًا مختلفًا معلنًا"]]},
 {"type":"p","t":"واحفظ الثلاثية: أساس معلن، اتساق في التطبيق، توزيع مقصور. أي تقرير لأغراض خاصة يُختبر بهذه الثلاثة."}],
 "en":[{"type":"table","title":"Common errors","head":["Error","Correct position"],"rows":[
  ["Calling special basis statements \"the financial statements\"","Use a title that describes the basis"],
  ["Omitting the distribution restriction","It is mandatory"],
  ["Measuring materiality on the statements for an element report","Measure it on the element"],
  ["Re-auditing a summary in full","Focus on consistency with the source"],
  ["A special basis means lower quality","It means a different disclosed framework"]]},
 {"type":"p","t":"Learn the triad: a disclosed basis, consistency in applying it, a restricted distribution. Every special purpose report is tested against those three."}]})

page('es1-47', "التقارير لأغراض خاصة", "الصور الثلاث، وبيان الأساس، وقصر التوزيع",
 "Special purpose reports", "The three forms, the statement of basis, and restricted distribution",
 [{"t":"الصور","kids":["أساس خاص","عنصر محدد","ملخص"]},{"t":"الشروط","kids":["بيان الأساس","اتساق","توزيع مقصور"]},{"t":"الاختبار","kids":["الأساس","الأهمية","الاتساق"]}],
 [{"t":"Forms","kids":["Special basis","Specific element","Summary"]},{"t":"Conditions","kids":["State the basis","Consistency","Restricted distribution"]},{"t":"Tests","kids":["Basis","Materiality","Consistency"]}],
 [{"q":"التقرير لأغراض خاصة يشمل:","opts":["قوائم على أساس خاص أو عنصرًا محددًا أو ملخصًا","القوائم الكاملة فقط","التقارير الضريبية فقط","تقارير الإدارة"],"a":0,"why":"ثلاث صور."},
  {"q":"شرط أساسي في كل تقرير من هذا النوع:","opts":["بيان الأساس وقصر التوزيع","رأي عكسي","إفصاح عن الأتعاب","توقيع الإدارة"],"a":0,"why":"شرطان."},
  {"q":"إيراد نقدي ٤٨٬٠٠٠٬٠٠٠ واستحقاقي ٦٥٬٠٠٠٬٠٠٠ يعني فرقًا:","opts":["١٧٬٠٠٠٬٠٠٠","١٣٬٠٠٠٬٠٠٠","٢٣٬٠٠٠٬٠٠٠","٦٬٥٠٠٬٠٠٠"],"a":0,"why":"٦٥ − ٤٨."},
  {"q":"الفرق ١٧٬٠٠٠٬٠٠٠ إلى ٦٥٬٠٠٠٬٠٠٠ يساوي:","opts":["٢٦٪","٣٥٪","١٧٪","٢٠٪"],"a":0,"why":"١٧ ÷ ٦٥."},
  {"q":"الفرق بين الأساسين:","opts":["ليس تحريفًا إن كان الأساس معلنًا ومتسقًا","تحريف دائمًا","غش","خطأ في التقدير"],"a":0,"why":"اختلاف إطار."},
  {"q":"الأهمية في تقرير عن بند محدد تُقاس على:","opts":["البند نفسه","القوائم ككل","رأس المال","الإيراد دائمًا"],"a":0,"why":"مستخدم البند."},
  {"q":"تسمية قوائم الأساس النقدي «القوائم المالية»:","opts":["خطأ","صحيح","مطلوب","اختياري"],"a":0,"why":"تضليل القارئ."},
  {"q":"التقرير على ملخص قوائم يركز على:","opts":["الاتساق مع الأصل","إعادة المراجعة كاملة","الرقابة الداخلية","الأتعاب"],"a":0,"why":"اتساق لا إعادة عمل."},
  {"q":"قصر التوزيع يحمي المراجع بأن:","opts":["يوضح لمن صدر التقرير","يمنع كل مسؤولية","يُلغي الرأي","يمنع الفحص"],"a":0,"why":"توضيح لا إعفاء."},
  {"q":"الأساس الخاص يعني:","opts":["إطارًا مختلفًا معلنًا","جودة أقل","رأيًا معدلًا","لا معايير"],"a":0,"why":"إطار لا جودة."},
  {"q":"إن لم يُعلن الأساس فإن الرأي:","opts":["لا يمكن إبداؤه على أساس غير محدد","يكون غير معدل","يكون عكسيًا","يكون امتناعًا دائمًا"],"a":0,"why":"لا تأكيد بلا أساس."},
  {"q":"قوائم على أساس ضريبي هي:","opts":["أساس خاص","أساس عام","ملخص","عنصر محدد"],"a":0,"why":"من صور الأساس الخاص."}],
 [{"q":"A special purpose report covers:","opts":["Special basis statements, a specific element, or a summary","Only a full set of statements","Only tax returns","Management reports"],"a":0,"why":"Three forms."},
  {"q":"A mandatory condition in every such report:","opts":["A statement of the basis and restricted distribution","An adverse opinion","Disclosure of the fee","Management's signature"],"a":0,"why":"Two conditions."},
  {"q":"Cash revenue of 48,000,000 against accrual revenue of 65,000,000 gives a difference of:","opts":["17,000,000","13,000,000","23,000,000","6,500,000"],"a":0,"why":"65 - 48."},
  {"q":"17,000,000 of 65,000,000 is:","opts":["26%","35%","17%","20%"],"a":0,"why":"17 / 65."},
  {"q":"The difference between the two bases is:","opts":["Not a misstatement where the basis is disclosed and consistent","Always a misstatement","Fraud","An estimate error"],"a":0,"why":"A different framework."},
  {"q":"Materiality in a report on a specific element is measured on:","opts":["The element itself","The statements as a whole","Equity","Revenue always"],"a":0,"why":"The element's user."},
  {"q":"Titling cash basis statements \"the financial statements\" is:","opts":["Wrong","Correct","Required","Optional"],"a":0,"why":"It misleads the reader."},
  {"q":"A report on a summary of statements focuses on:","opts":["Consistency with the source","A full re-audit","Internal control","The fee"],"a":0,"why":"Consistency, not redoing the work."},
  {"q":"Restricting distribution protects the auditor by:","opts":["Making clear to whom the report was issued","Removing all liability","Removing the opinion","Preventing testing"],"a":0,"why":"Clarity, not immunity."},
  {"q":"A special basis means:","opts":["A different, disclosed framework","Lower quality","A modified opinion","No standards"],"a":0,"why":"A framework, not a quality level."},
  {"q":"Where the basis is undisclosed, the opinion:","opts":["Cannot be expressed on an unspecified basis","Is unmodified","Is adverse","Is always a disclaimer"],"a":0,"why":"No assurance without a basis."},
  {"q":"Statements on a tax basis are:","opts":["A special basis","A general basis","A summary","A specific element"],"a":0,"why":"One form of special basis."}],
 S, ("١٢","التقارير لأغراض خاصة"), ("12","special purpose reports"))
