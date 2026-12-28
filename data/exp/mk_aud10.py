# -*- coding: utf-8 -*-
import json, os
def dump(slug, data):
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    data['slug'] = slug
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p))
CH = [["الفكرة ببساطة","The idea"],["الاستجابات","The responses"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]]
CR = "المستوى المتوسط · المراجعة"; CE = "Intermediate level · Auditing"

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"بعد تقييم المخاطر يأتي السؤال العملي: ماذا أفعل بها؟ والاستجابة نوعان: استجابة عامة على مستوى القوائم، واستجابة محددة على مستوى البند والتأكيد."},
 {"type":"table","title":"استجابتان لا واحدة","head":["المستوى","مثال الاستجابة"],"rows":[
  ["القوائم ككل","تعيين فريق أكثر خبرة، إشراف أقرب، عناصر عدم توقع في التوقيت"],
  ["البند والتأكيد","توسيع العينة، تغيير طبيعتها، إجراء في تاريخ أقرب لنهاية السنة"],
  ["المخاطر الجوهرية","إجراءات موضوعية إلزامية مهما كانت قوة الرقابة"],
  ["مخاطر تقنية","فحص إعدادات الوصول وسجل التغيير قبل الاعتماد على تقرير نظام"]]},
 {"type":"p","t":"والاستجابة تُقاس بثلاثة أبعاد: الطبيعة (نوع الإجراء)، والتوقيت (متى)، والمدى (كم). وتغيير أي بُعد استجابة صحيحة، أما تغيير عدد العينات وحده فليس استجابة لخطر نوعي."},
 {"type":"note","t":"قاعدة لا تُنسى: المخاطر الجوهرية تُستجاب بإجراءات موضوعية دائمًا. لا تُغطى بخطر رقابة منخفض، ولا باعتماد كامل على الرقابة، لأن المعيار يطلب فحصًا مباشرًا للبند الجوهري."}],
 "en":[{"type":"p","t":"After assessing risk comes the practical question: what do I do about it? The response has two levels: a general response at the financial statement level, and a specific response at the assertion level."},
 {"type":"table","title":"Two responses, not one","head":["Level","Example response"],"rows":[
  ["The statements as a whole","A more experienced team, closer supervision, elements of unpredictability in timing"],
  ["The assertion","A wider sample, a different nature, testing nearer the year end"],
  ["Significant risks","Substantive procedures are mandatory whatever the strength of controls"],
  ["Technology risk","Testing access settings and the change log before relying on a system report"]]},
 {"type":"p","t":"A response has three dimensions: nature (the kind of procedure), timing (when), and extent (how much). Changing any dimension is a valid response; changing only the sample size is not a response to a qualitative risk."},
 {"type":"note","t":"A rule not to forget: significant risks always draw substantive procedures. They are not covered by low control risk or by full reliance on controls, because the standard requires direct testing of the significant item."}]})

S.append({"h_ar":"الاستجابات","h_en":"The responses","ar":[
 {"type":"p","t":"اختر بين مسارين: الاعتماد على الرقابة (فحص رقابة ثم تقليل الإجراءات الموضوعية)، أو المسار الموضوعي المباشر (فحص البند نفسه بلا اعتماد). والاختيار قرار كفاءة لا قرار تفضيل."},
 {"type":"table","title":"فحص الرقابة أم الإجراء الموضوعي","head":["المعيار","فحص الرقابة","إجراء موضوعي"],"rows":[
  ["ما يثبته","أن الرقابة تعمل","أن الرصيد صحيح"],
  ["يناسب","حجم معاملات كبير ورقابة قوية","مخاطر عالية أو رقابة ضعيفة"],
  ["تكلفته","أقل على المدى الطويل إن اعتمدت","أعلى لكل بند لكنها مباشرة"],
  ["الخطر","الاعتماد على رقابة لا تعمل","تكلفة زائدة أو تغطية ناقصة"]]},
 {"type":"p","t":"وعند الاعتماد على رقابة لا يكفي فحصها مرة: يلزم فحص تشغيلها في الفترة، وتحديث الفهم إذا تغيرت، وفحصها في كل فترة لاحقة يعتمد فيها المراجع عليها. أما الرقابة على المخاطر الجوهرية فلا يكفيها فحص الرقابة."},
 {"type":"note","t":"وتذكّر عنصر عدم التوقع: لا تنفذ نفس الإجراءات بنفس الترتيب على نفس البنود كل سنة. تغيير التوقيت أو اختيار بنود لم تُفحص سابقًا يكشف ما يخفيه النمط المتوقع."}],
 "en":[{"type":"p","t":"Choose between two routes: reliance on controls (test the control, then reduce substantive work), or a direct substantive route (test the item with no reliance). The choice is about efficiency, not preference."},
 {"type":"table","title":"Test of controls or substantive procedure","head":["Criterion","Test of controls","Substantive procedure"],"rows":[
  ["What it establishes","That the control operates","That the balance is right"],
  ["Suited to","High transaction volume with strong control","High risk or weak control"],
  ["Cost","Lower over time if reliance holds","Higher per item but direct"],
  ["The risk","Relying on a control that does not operate","Wasted cost or incomplete coverage"]]},
 {"type":"p","t":"Reliance on a control is never a one-off test: its operation must be tested during the period, the understanding updated when it changes, and it must be tested in each later period in which the auditor relies on it. Control over a significant risk is never enough on its own."},
 {"type":"note","t":"And remember unpredictability: do not run the same procedures in the same order on the same items every year. Changing the timing, or selecting items never tested before, reveals what a predictable pattern conceals."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"شركة تسجل ١٢٬٠٠٠ معاملة بيع سنويًا، وفيها رقابة على مطابقة أمر البيع بفاتورة الشحن. فحص المراجع ٢٥ حالة فوجد انحرافين، والحد المسموح للانحراف ٥٪."},
 {"type":"calc","title":"هل يعتمد على الرقابة؟","lines":[
  ["العينة","٢٥ حالة"],
  ["الانحرافات","٢"],
  ["معدل الانحراف = ٢ ÷ ٢٥","٨٪"],
  ["الحد المسموح","٥٪"],
  ["الحكم","لا اعتماد على الرقابة — المعدل أعلى من المسموح"],
  ["الأثر","الانتقال إلى إجراءات موضوعية على البنود"]]},
 {"type":"p","t":"وبدلًا من الاعتماد على الرقابة، سحب ٦٠ معاملة بقيمة ٩٬٠٠٠٬٠٠٠ من مجتمع ٧٢٬٠٠٠٬٠٠٠، فوجد تحريفًا بقيمة ٢٧٠٬٠٠٠."},
 {"type":"calc","title":"تقدير التحريف والإجراء","lines":[
  ["قيمة العينة","٩٬٠٠٠٬٠٠٠ من ٧٢٬٠٠٠٬٠٠٠ = ١٢٫٥٪"],
  ["التحريف في العينة","٢٧٠٬٠٠٠ = ٣٪ من قيمة العينة"],
  ["التقدير على المجتمع = ٣٪ × ٧٢٬٠٠٠٬٠٠٠","٢٬١٦٠٬٠٠٠"],
  ["الأهمية النسبية","٣٬٠٠٠٬٠٠٠"],
  ["الحكم","تحت الأهمية، لكن يُوثق ويُجمع مع باقي التحريفات"]]},
 {"type":"note","t":"القراءة: الانحرافان في الرقابة أنقذا المراجع من اعتماد خاطئ، والتقدير ٢٬١٦٠٬٠٠٠ قريب من الأهمية ٣٬٠٠٠٬٠٠٠ فالمساحة ضيقة. الجمع بين التحريفات غير المصححة هو ما يحدد القرار النهائي، لا كل بند وحده."}],
 "en":[{"type":"p","t":"A company records 12,000 sales transactions a year and has a control matching the sales order to the shipping invoice. The auditor tested 25 items and found two deviations; the tolerable deviation rate is 5%."},
 {"type":"calc","title":"May the auditor rely on the control?","lines":[
  ["Sample","25 items"],
  ["Deviations","2"],
  ["Deviation rate = 2 / 25","8%"],
  ["Tolerable rate","5%"],
  ["Judgement","No reliance - the rate exceeds the tolerable level"],
  ["Effect","Move to substantive procedures on the items"]]},
 {"type":"p","t":"Instead of relying on the control, the auditor selected 60 transactions worth 9,000,000 from a population of 72,000,000 and found a misstatement of 270,000."},
 {"type":"calc","title":"Projecting and responding","lines":[
  ["Sample value","9,000,000 of 72,000,000 = 12.5%"],
  ["Misstatement in the sample","270,000 = 3% of sample value"],
  ["Projection = 3% x 72,000,000","2,160,000"],
  ["Materiality","3,000,000"],
  ["Judgement","Below materiality, but documented and aggregated with other misstatements"]]},
 {"type":"note","t":"The reading: the two deviations saved the auditor from a wrong reliance, and the 2,160,000 projection sits close to materiality at 3,000,000, so the headroom is thin. It is the aggregate of uncorrected misstatements that decides, not any single item."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"أخطاء الاستجابة","head":["الخطأ","الصواب"],"rows":[
  ["زيادة العينة وحدها استجابة لخطر نوعي","غيّر الطبيعة أو التوقيت أيضًا"],
  ["الاعتماد على الرقابة يغني عن الموضوعي في خطر جوهري","الموضوعي إلزامي"],
  ["فحص الرقابة مرة يكفي للأعوام التالية","يُفحص في كل فترة اعتماد"],
  ["عدم التوقع يعني اختيار عينة أكبر","يعني تغيير التوقيت والبنود"],
  ["التحريف تحت الأهمية يُهمل","يُجمع مع غيره ويُوثق"]]},
 {"type":"p","t":"واحفظ المعادلة العملية: خطر أعلى ← إجراء أقوى وأقرب لنهاية الفترة وأوسع. أما خطر أقل ← إجراء أخف مع الحفاظ على الحد الأدنى الذي يطلبه المعيار."}],
 "en":[{"type":"table","title":"Response errors","head":["Error","Correct position"],"rows":[
  ["A bigger sample is a response to a qualitative risk","Change the nature or the timing too"],
  ["Reliance on controls replaces substantive work for a significant risk","Substantive work is mandatory"],
  ["One test of a control covers later years","Test in each period of reliance"],
  ["Unpredictability means a larger sample","It means different timing and different items"],
  ["A misstatement below materiality is ignored","It is aggregated and documented"]]},
 {"type":"p","t":"Learn the working equation: higher risk means a stronger procedure, closer to the period end and wider. Lower risk means a lighter procedure while keeping the minimum the standard requires."}]})

dump('es1-44',{"crumb_ar":CR,"crumb_en":CE,"chips":CH,"sections":S,
 "ar":{"title":"إجراءات مواجهة المخاطر المقدرة","sub":"الاستجابة على مستويين، والاختيار بين فحص الرقابة والإجراء الموضوعي","tree":[{"t":"المستويات","kids":["القوائم","البند والتأكيد"]},{"t":"الأبعاد","kids":["الطبيعة","التوقيت","المدى"]},{"t":"المساران","kids":["فحص رقابة","إجراء موضوعي","عدم توقع"]}],"mcq":[
 {"q":"الاستجابة للمخاطر تكون على:","opts":["مستوى القوائم ومستوى التأكيد","مستوى واحد","مستوى الأتعاب","مستوى العميل فقط"],"a":0,"why":"مستويان."},
 {"q":"أبعاد الاستجابة ثلاثة:","opts":["الطبيعة والتوقيت والمدى","السعر والوقت والفريق","العينة والحجم واللغة","العميل والسنة والتقرير"],"a":0,"why":"الأبعاد المعروفة."},
 {"q":"المخاطر الجوهرية تُستجاب بـ:","opts":["إجراءات موضوعية إلزامية","فحص رقابة فقط","إقرار الإدارة","تحليلية فقط"],"a":0,"why":"لا يكفيها الاعتماد على الرقابة."},
 {"q":"٢ انحرافان في ٢٥ حالة يعني معدلًا قدره:","opts":["٨٪","٥٪","٢٪","١٠٪"],"a":0,"why":"٢ ÷ ٢٥."},
 {"q":"معدل انحراف ٨٪ وحد مسموح ٥٪ يعني:","opts":["عدم الاعتماد على الرقابة","الاعتماد مع تحفظ","الاعتماد كاملًا","إلغاء الإجراءات"],"a":0,"why":"تجاوز الحد."},
 {"q":"تحريف ٣٪ في عينة تمثل ١٢٫٥٪ من ٧٢٬٠٠٠٬٠٠٠ يُقدر بـ:","opts":["٢٬١٦٠٬٠٠٠","٢٧٠٬٠٠٠","٩٠٠٬٠٠٠","٦٬٤٨٠٬٠٠٠"],"a":0,"why":"٣٪ × ٧٢ مليون."},
 {"q":"التحريفات تحت الأهمية:","opts":["تُجمع وتُوثق","تُهمل","تُلغى","تُبلغ الجهة"],"a":0,"why":"الجمع يحدد القرار."},
 {"q":"عدم التوقع في المراجعة يعني:","opts":["تغيير التوقيت والبنود المختارة","زيادة العينة فقط","إبلاغ العميل","تغيير الأتعاب"],"a":0,"why":"كسر النمط المتوقع."},
 {"q":"الاعتماد على رقابة في فترة لاحقة يستلزم:","opts":["فحصها في تلك الفترة","الاعتماد على الفحص القديم","إقرار الإدارة","لا شيء"],"a":0,"why":"الاعتماد يتجدد."},
 {"q":"زيادة عدد العينات وحدها استجابة:","opts":["غير كافية لخطر نوعي","دائمًا كافية","بديل عن تغيير الطبيعة","ممنوعة"],"a":0,"why":"المدى بُعد واحد."},
 {"q":"الإجراء الموضوعي يثبت:","opts":["أن الرصيد صحيح","أن الرقابة تعمل","أن الإدارة كفؤة","أن النظام آمن"],"a":0,"why":"مباشر على البند."},
 {"q":"استجابة مخاطر تقنية قبل الاعتماد على تقرير نظام:","opts":["فحص إعدادات الوصول وسجل التغيير","سؤال الإدارة","قراءة العقد","لا استجابة"],"a":0,"why":"فحص الرقابة العامة."}]},
 "en":{"title":"Responses to assessed risks","sub":"The two levels of response, and choosing between tests of controls and substantive procedures","tree":[{"t":"Levels","kids":["Statements","Assertion"]},{"t":"Dimensions","kids":["Nature","Timing","Extent"]},{"t":"Routes","kids":["Test of controls","Substantive","Unpredictability"]}],"mcq":[
 {"q":"Responses to risk operate at:","opts":["The financial statement level and the assertion level","One level only","The fee level","The client level only"],"a":0,"why":"Two levels."},
 {"q":"A response has three dimensions:","opts":["Nature, timing and extent","Price, time and team","Sample, size and language","Client, year and report"],"a":0,"why":"The familiar dimensions."},
 {"q":"Significant risks are answered by:","opts":["Mandatory substantive procedures","A test of controls only","A management representation","Analytics only"],"a":0,"why":"Reliance alone is not enough."},
 {"q":"Two deviations in 25 items give a rate of:","opts":["8%","5%","2%","10%"],"a":0,"why":"2 / 25."},
 {"q":"An 8% deviation rate against a 5% tolerable rate means:","opts":["No reliance on the control","Reliance with a caveat","Full reliance","Cancel all procedures"],"a":0,"why":"The rate exceeds the limit."},
 {"q":"A 3% misstatement in a sample covering 12.5% of 72,000,000 projects to:","opts":["2,160,000","270,000","900,000","6,480,000"],"a":0,"why":"3% x 72 million."},
 {"q":"Misstatements below materiality:","opts":["Are aggregated and documented","Are ignored","Are cancelled","Are reported to the regulator"],"a":0,"why":"Aggregation drives the decision."},
 {"q":"Unpredictability in an audit means:","opts":["Changing the timing and the items selected","Only enlarging the sample","Informing the client","Changing the fee"],"a":0,"why":"Breaking the expected pattern."},
 {"q":"Reliance on a control in a later period requires:","opts":["Testing it in that period","Using the old test","A management representation","Nothing"],"a":0,"why":"Reliance is renewed."},
 {"q":"Increasing sample size alone is:","opts":["Insufficient for a qualitative risk","Always sufficient","A substitute for changing nature","Prohibited"],"a":0,"why":"Extent is one dimension."},
 {"q":"A substantive procedure establishes:","opts":["That the balance is right","That the control operates","That management is competent","That the system is secure"],"a":0,"why":"Direct on the item."},
 {"q":"Responding to technology risk before relying on a system report:","opts":["Test access settings and the change log","Ask management","Read the contract","No response is needed"],"a":0,"why":"General IT controls are tested."}]},
 "source_ar":"منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ٦: «إجراءات مواجهة المخاطر المقدرة». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "source_en":"Official ESAA syllabus, intermediate level, auditing, item 6: responses to assessed risks. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/"})
