# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CR_AR="المستوى المتوسط · المراجعة"; CR_EN="Intermediate level · Auditing"
CH=[["الفكرة ببساطة","The idea"],["التفصيل","The detail"],["مثال رقمي","Worked example"]]
def pg(slug,t_ar,sub_ar,t_en,sub_en,tree_ar,tree_en,secs,mcq_ar,mcq_en,src_ar,src_en):
    data={"crumb_ar":CR_AR,"crumb_en":CR_EN,"chips":CH,"sections":secs,
      "ar":{"title":t_ar,"sub":sub_ar,"tree":tree_ar,"mcq":mcq_ar},
      "en":{"title":t_en,"sub":sub_en,"tree":tree_en,"mcq":mcq_en},
      "source_ar":src_ar,"source_en":src_en,"slug":slug}
    p=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug+'.json')
    json.dump(data,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    print('written',p,os.path.getsize(p))
BASE_AR="منهج ESAA الرسمي — المستوى النهائي، مادة الضرائب، %s، البند %s: «%s». الشرح والأمثلة والأسئلة من تأليفنا. النصوص القانونية والسعر المقرر يُقرآن من مصدرهما الرسمي: https://eta.gov.eg/ar/home — ولا ننقل نصوص القانون هنا."
BASE_EN="Official ESAA syllabus, final level, taxation, %s, item %s: %s. Explanations, examples and questions are ours. The legal text and the applicable rate are read from the official source: https://eta.gov.eg/ar/home - we do not reproduce the law's text here."




S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"التخطيط ليس ورقة تُملأ قبل العمل، بل قرارات: أين الخطر؟ وما الأهمية النسبية؟ وكم وقتًا وأي فريق؟ ومن نستعين بعمله؟ والتخطيط يتغير أثناء المهمة إذا تغيرت المعلومات."},
 {"type":"table","title":"ثلاثة قرارات","head":["القرار","الأثر"],"rows":[
  ["الأهمية النسبية","حجم الاختبار"],
  ["تقييم الخطر","توزيع الجهد"],
  ["الفريق والتوقيت","الجدول والمراجعة"]]},
 {"type":"note","t":"قاعدة: التخطيط يوثَّق قبل التنفيذ ويُحدَّث عند التغير. خطة مكتوبة بعد انتهاء العمل ليست تخطيطًا بل وصفًا."}],
 "en":[{"type":"p","t":"Planning is not a form completed before the work but a set of decisions: where is the risk, what is materiality, how much time and which team, and whose work do we use. The plan changes during the engagement if information changes."},
 {"type":"table","title":"Three decisions","head":["Decision","Effect"],"rows":[
  ["Materiality","The extent of testing"],
  ["Risk assessment","Where the effort goes"],
  ["Team and timing","Schedule and review"]]},
 {"type":"note","t":"The rule: planning is documented before execution and updated on change. A plan written after the work is a description, not planning."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"التخطيط يبدأ بفهم المنشأة وبيئتها، ثم السياسات المحاسبية، ثم تقييم الخطر على مستوى القوائم ومستوى البند. وبناءً عليه تُحدد طبيعة الإجراءات وتوقيتها ومداها."},
 {"type":"table","title":"ما يُحدد في الخطة","head":["العنصر","المعنى"],"rows":[
  ["طبيعة الإجراءات","فحص أم اختبار ضوابط"],
  ["التوقيت","قبل أو بعد نهاية السنة"],
  ["المدى","حجم العينة"],
  ["الإشراف","من يراجع عمل من"]]},
 {"type":"p","t":"وفي المهام الكبيرة يُوزّع العمل على فرق، فتصبح المراجعة والإشراف جزءًا من الخطة. وتوثيق التخطيط يوضح من قرر ماذا ولماذا، وهو ما يُسأل عنه المراجع لاحقًا."},
 {"type":"note","t":"وسؤال متكرر: هل يمكن تغيير الخطة بعد بدء العمل؟ نعم ويجب؛ فالخطة أداة لا عقد. لكن التغيير يُوثّق بسببه."}],
 "en":[{"type":"p","t":"Planning starts with understanding the entity and its environment, then its accounting policies, then assessing risk at the financial statement and assertion level. From that come the nature, timing and extent of procedures."},
 {"type":"table","title":"What the plan fixes","head":["Element","Meaning"],"rows":[
  ["Nature of procedures","Substantive or tests of controls"],
  ["Timing","Before or after year end"],
  ["Extent","Sample size"],
  ["Supervision","Who reviews whose work"]]},
 {"type":"p","t":"On larger engagements work is split across teams, so review and supervision become part of the plan. The documented plan shows who decided what and why, which is what the auditor is later asked about."},
 {"type":"note","t":"A recurring question: may the plan change once work has started? Yes, and it should; the plan is a tool, not a contract. The change is documented with its reason."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: إجمالي الأصول ١٠٠٬٠٠٠٬٠٠٠، والأهمية النسبية ١٪ = ١٬٠٠٠٬٠٠٠، وميزانية المهمة ٥٠٠ ساعة."},
 {"type":"calc","title":"من الخطر إلى الساعات","lines":[
  ["إجمالي الأصول","١٠٠٬٠٠٠٬٠٠٠"],
  ["الأهمية النسبية ١٪","١٬٠٠٠٬٠٠٠"],
  ["الميزانية","٥٠٠ ساعة"],
  ["بنود عالية الخطر ٦٠٪","٣٠٠ ساعة"],
  ["بنود منخفضة الخطر ٤٠٪","٢٠٠ ساعة"]]},
 {"type":"p","t":"ولو ظهر في التنفيذ أن المخزون أعلى خطرًا، تُعاد التوزيع: ٥٠ ساعة تنتقل من البنود المنخفضة إلى المخزون، ويُوثّق سبب التغيير."},
 {"type":"calc","title":"إعادة التوزيع","lines":[
  ["قبل","٣٠٠ / ٢٠٠"],
  ["بعد","٣٥٠ / ١٥٠"],
  ["المجموع","٥٠٠ ساعة"],
  ["الأثر","جهد أكبر حيث الخطر"],
  ["التوثيق","سبب التغيير"]]},
 {"type":"note","t":"القراءة: ١٬٠٠٠٬٠٠٠ حد الجوهري في المثال، و٥٠٠ ساعة موزعة على الخطر لا على حجم البند. وإعادة التوزيع استجابة لا فشل تخطيط."}],
 "en":[{"type":"p","t":"An illustrative example: total assets of 100,000,000, materiality at 1% = 1,000,000, and a budget of 500 hours."},
 {"type":"calc","title":"From risk to hours","lines":[
  ["Total assets","100,000,000"],
  ["Materiality at 1%","1,000,000"],
  ["The budget","500 hours"],
  ["High-risk areas 60%","300 hours"],
  ["Low-risk areas 40%","200 hours"]]},
 {"type":"p","t":"If inventory turns out riskier during execution, hours are reallocated: 50 hours move from low-risk areas to inventory, with the reason documented."},
 {"type":"calc","title":"Reallocation","lines":[
  ["Before","300 / 200"],
  ["After","350 / 150"],
  ["The total","500 hours"],
  ["The effect","More effort where the risk is"],
  ["Documentation","The reason for the change"]]},
 {"type":"note","t":"The reading: 1,000,000 is materiality in the example, and the 500 hours follow risk rather than the size of the caption. Reallocation is a response, not a planning failure."}]})

pg('es1-61',"تخطيط المراجعة","الأهمية النسبية، وتقييم الخطر، وتوزيع الجهد",
 "Planning the audit","Materiality, risk assessment, and allocating effort",
 [{"t":"القرارات","kids":["جوهرية","خطر","فريق"]},{"t":"التوثيق","kids":["خطة","تحديث"]}],
 [{"t":"Decisions","kids":["Materiality","Risk","Team"]},{"t":"Documentation","kids":["Plan","Update"]}],
 S,
 [{"q":"التخطيط يبدأ بـ:","opts":["فهم المنشأة","كتابة التقرير","العينة","الفاتورة"],"a":0,"why":"فهم أولًا."},
  {"q":"١٠٠٬٠٠٠٬٠٠٠ × ١٪ يساوي:","opts":["١٬٠٠٠٬٠٠٠","١٠٠٬٠٠٠","١٠٬٠٠٠٬٠٠٠","١٠٠٬٠٠٠٬٠٠٠"],"a":0,"why":"الجوهرية."},
  {"q":"٦٠٪ من ٥٠٠ ساعة:","opts":["٣٠٠","٢٠٠","٢٥٠","٣٥٠"],"a":0,"why":"توزيع على الخطر."},
  {"q":"بعد إعادة التوزيع:","opts":["٣٥٠ / ١٥٠","٣٠٠ / ٢٠٠","٤٠٠ / ١٠٠","٢٥٠ / ٢٥٠"],"a":0,"why":"نقل ٥٠ ساعة."},
  {"q":"تغيير الخطة أثناء العمل:","opts":["يجوز ويُوثّق","ممنوع","بلا سبب","يعني الفشل"],"a":0,"why":"أداة لا عقد."},
  {"q":"التخطيط يُوثَّق:","opts":["قبل التنفيذ","بعد التقرير","لا يُوثّق","في نهاية السنة"],"a":0,"why":"قبل التنفيذ."},
  {"q":"مدى الإجراءات يعني:","opts":["حجم العينة","نوع التقرير","اسم الفريق","الأجر"],"a":0,"why":"المدى = الحجم."},
  {"q":"الإشراف جزء من:","opts":["الخطة","التقرير","الأجر","لا شيء"],"a":0,"why":"يُخطط له."}],
 [{"q":"Planning starts with:","opts":["Understanding the entity","Writing the report","The sample","The invoice"],"a":0,"why":"Understanding first."},
  {"q":"100,000,000 x 1% equals:","opts":["1,000,000","100,000","10,000,000","100,000,000"],"a":0,"why":"Materiality."},
  {"q":"60% of 500 hours is:","opts":["300","200","250","350"],"a":0,"why":"Allocating by risk."},
  {"q":"After reallocation:","opts":["350 / 150","300 / 200","400 / 100","250 / 250"],"a":0,"why":"50 hours moved."},
  {"q":"Changing the plan mid-engagement:","opts":["Is allowed and documented","Is prohibited","Needs no reason","Means failure"],"a":0,"why":"A tool, not a contract."},
  {"q":"Planning is documented:","opts":["Before execution","After the report","Not at all","At year end"],"a":0,"why":"Before execution."},
  {"q":"The extent of procedures means:","opts":["Sample size","Report type","Team name","Fee"],"a":0,"why":"Extent means size."},
  {"q":"Supervision is part of:","opts":["The plan","The report","The fee","Nothing"],"a":0,"why":"It is planned."}],
 "منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند ٤: «تخطيط المراجعة». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/",
 "Official ESAA syllabus, intermediate level, auditing, item 4: planning the audit. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/")
