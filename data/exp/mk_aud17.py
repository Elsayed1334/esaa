# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الميثاق العام لآداب المهنة ليس قائمة نصائح، بل خمسة مبادئ أساسية تُطبق عبر إطار مفاهيمي: تعرّف التهديد، وتقيسه، وتضع ضمانة أو تمتنع عن العمل."},
 {"type":"table","title":"المبادئ الخمسة","head":["المبدأ","المعنى العملي"],"rows":[
  ["النزاهة","الصدق في كل تقرير واستنتاج"],
  ["الموضوعية","لا تحيّز ولا تضارب مصالح ولا تأثير من غير أهل الاختصاص"],
  ["الكفاية والعناية المهنية","العلم والمهارة اللازمة مع الاجتهاد في التنفيذ"],
  ["السرية","عدم إفشاء معلومات العميل ولا استخدامها لمنفعة شخصية"],
  ["السلوك المهني","الالتزام بالقانون وتجنب ما يسيء إلى سمعة المهنة"]]},
 {"type":"p","t":"وفي مهام التأكيد يضاف الاستقلال شرطًا لا مبدأً عامًّا فقط، لأنه ليس حكمًا على النية بل على العلاقة والمصلحة والخدمات الأخرى، في الواقع وفي المظهر."},
 {"type":"note","t":"قاعدة: الميثاق لا يمنع كل علاقة، بل يمنع العلاقة التي تخلق تهديدًا لا يمكن خفضه إلى مستوى مقبول بضمانة. والامتناع نتيجة مشروعة، لا فشل."}],
 "en":[{"type":"p","t":"The professional code of ethics is not a list of advice but five fundamental principles applied through a conceptual framework: identify the threat, evaluate it, apply a safeguard or decline the work."},
 {"type":"table","title":"The five principles","head":["Principle","What it means in practice"],"rows":[
  ["Integrity","Truthfulness in every report and conclusion"],
  ["Objectivity","No bias, no conflict of interest, no influence from those without competence"],
  ["Professional competence and due care","The knowledge and skill required, applied diligently"],
  ["Confidentiality","Not disclosing client information nor using it for personal benefit"],
  ["Professional behaviour","Complying with the law and avoiding what discredits the profession"]]},
 {"type":"p","t":"In assurance engagements independence is added as a condition, not merely a general principle, because it judges the relationship, the interest and the other services, in fact and in appearance, rather than the intention."},
 {"type":"note","t":"The rule: the code does not forbid every relationship, but it forbids one creating a threat that cannot be reduced to an acceptable level by a safeguard. Declining is a legitimate outcome, not a failure."}]})

S.append({"h_ar":"إطار المفاهيم","h_en":"The conceptual framework","ar":[
 {"type":"p","t":"الإطار يعمل في خمس خطوات: فهم الحقائق، وتحديد التهديدات، وتقييم مستواها، ووضع ضمانة أو إزالة السبب، ثم إعادة التقييم. ومن يقفز من الحقائق إلى القرار بلا توثيق لا يطبق الإطار."},
 {"type":"table","title":"أنواع التهديدات","head":["التهديد","مثاله في المراجعة"],"rows":[
  ["المصلحة الذاتية","مصلحة مالية أو اعتماد على أتعاب عميل كبير"],
  ["المراجعة الذاتية","مراجعة عمل أعدّه المراجع نفسه"],
  ["المناصرة","الدفاع عن موقف العميل أمام الغير"],
  ["الألفة","علاقة طويلة أو قرابة تُضعف الشك"],
  ["الترهيب","ضغط لإسكات ملاحظة أو تعديل رأي"]]},
 {"type":"p","t":"والضمانات نوعان: ضمانات في بيئة العمل (سياسات، رقابة جودة، مراجعة مستقلة، استبعاد الفريق)، وضمانات في المهمة نفسها (إشراف أعلى، مراجعة زميل، إفصاح للجنة المراجعة). وما لا يُخفض بضمانة يُرفض."},
 {"type":"note","t":"التهديد بالترهيب لا يُدار بالصبر عليه: يُوثق ويُبلَّغ للجهة المختصة داخل المكتب، وإن استمر يصبح سببًا للانسحاب من المهمة."}],
 "en":[{"type":"p","t":"The framework works in five steps: understand the facts, identify the threats, evaluate their level, apply a safeguard or remove the cause, then re-evaluate. Jumping from facts to a decision without documentation is not applying the framework."},
 {"type":"table","title":"Types of threat","head":["Threat","An example in audit"],"rows":[
  ["Self-interest","A financial interest, or dependence on a large client's fees"],
  ["Self-review","Auditing work the auditor produced"],
  ["Advocacy","Defending the client's position before others"],
  ["Familiarity","A long relationship or a family tie that weakens scepticism"],
  ["Intimidation","Pressure to suppress a finding or change an opinion"]]},
 {"type":"p","t":"Safeguards come in two kinds: those in the work environment (policies, quality control, independent review, removing the individual) and those in the engagement itself (closer supervision, a peer review, disclosure to the audit committee). What cannot be reduced by a safeguard is declined."},
 {"type":"note","t":"Intimidation is not managed by endurance: it is documented and reported to the appropriate authority in the firm, and if it persists it becomes a reason to withdraw from the engagement."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"مكتب أتعابه الكلية ٢٬٠٠٠٬٠٠٠، ومن عميل واحد ٦٠٠٬٠٠٠، ومنه ٢٠٠٬٠٠٠ خدمات غير مراجعة. والمدير المسؤول عن المهمة يملك أسهمًا في العميل بقيمة ٥٠٬٠٠٠."},
 {"type":"calc","title":"تقييم التهديدات","lines":[
  ["اعتماد اقتصادي = ٦٠٠ ÷ ٢٬٠٠٠","٣٠٪ من دخل المكتب"],
  ["خدمات غير مراجعة = ٢٠٠ ÷ ٦٠٠","٣٣٪ من دخل العميل"],
  ["مصلحة مالية شخصية","٥٠٬٠٠٠"],
  ["الحكم","تهديد مصلحة ذاتية ومراجعة ذاتية"],
  ["الضمانة المطلوبة","استبعاد المدير من المهمة ومراجعة مستقلة للخدمة الأخرى"]]},
 {"type":"p","t":"ولو كانت المصلحة ٥٬٠٠٠ فقط لبقي التهديد قائمًا، لأن التهديد لا يُقاس بالمبلغ وحده بل بالقدرة على التأثير. والاستبعاد هنا أرخص من الجدل."},
 {"type":"calc","title":"ما يُوثق","lines":[
  ["الحقائق","الاعتماد والخدمة والمصلحة"],
  ["التهديدات","مصلحة ذاتية ومراجعة ذاتية"],
  ["الضمانات","استبعاد ومراجعة مستقلة"],
  ["إعادة التقييم","مستوى مقبول"],
  ["القرار النهائي","الاستمرار مع الضمانات موثقًا"]]},
 {"type":"note","t":"القراءة: القرار ليس «ممنوع» أو «مقبول» بل سلسلة موثقة تنتهي بمستوى مقبول. ومن يقبل بلا توثيق فقد خالف الإطار حتى لو كان القرار صحيحًا."}],
 "en":[{"type":"p","t":"A firm's total fees are 2,000,000, with 600,000 from one client, of which 200,000 is for non-audit services. The engagement manager holds shares in the client worth 50,000."},
 {"type":"calc","title":"Evaluating the threats","lines":[
  ["Economic dependence = 600 / 2,000","30% of firm income"],
  ["Non-audit services = 200 / 600","33% of client income"],
  ["A personal financial interest","50,000"],
  ["Judgement","A self-interest and self-review threat"],
  ["Required safeguard","Remove the manager from the engagement and independently review the other service"]]},
 {"type":"p","t":"Had the interest been only 5,000 the threat would still stand, because a threat is measured by the ability to influence, not by the amount alone. Removing the individual here is cheaper than the argument."},
 {"type":"calc","title":"What is documented","lines":[
  ["The facts","The dependence, the service and the interest"],
  ["The threats","Self-interest and self-review"],
  ["The safeguards","Removal and independent review"],
  ["Re-evaluation","An acceptable level"],
  ["The final decision","Continue with documented safeguards"]]},
 {"type":"note","t":"The reading: the decision is neither \"prohibited\" nor \"acceptable\" but a documented chain ending at an acceptable level. Accepting without documentation breaches the framework even where the decision is right."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["الميثاق يمنع كل علاقة بالعميل","يمنع ما لا يُخفض تهديده"],
  ["الاستقلال نية داخلية","حالة موضوعية موثقة"],
  ["الضمانة تُلغي التهديد","تُخفضه إلى مستوى مقبول"],
  ["الإفصاح وحده ضمانة كافية","قد لا يكفي في التهديدات الجوهرية"],
  ["الانسحاب فشل مهني","نتيجة مشروعة عند استمرار التهديد"]]},
 {"type":"p","t":"واحفظ السلسلة الخماسية: حقائق ← تهديدات ← تقييم ← ضمانة ← إعادة تقييم. كل سؤال في الميثاق يُجاب بهذه السلسلة لا بحكم جاهز."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["The code forbids every relationship with a client","It forbids what cannot be reduced to an acceptable level"],
  ["Independence is an inner intention","An objective, documented state"],
  ["A safeguard eliminates the threat","It reduces it to an acceptable level"],
  ["Disclosure alone is always sufficient","It may not be, for significant threats"],
  ["Withdrawal is professional failure","A legitimate outcome where the threat persists"]]},
 {"type":"p","t":"Remember the five-step chain: facts, threats, evaluation, safeguard, re-evaluation. Every question in the code is answered by that chain rather than by a ready verdict."}]})

page('es1-52', "الميثاق العام لآداب المهنة", "المبادئ الخمسة، وإطار المفاهيم، والضمانات",
 "The general code of professional ethics", "The five principles, the conceptual framework, and safeguards",
 [{"t":"المبادئ","kids":["النزاهة","الموضوعية","الكفاية","السرية","السلوك"]},{"t":"التهديدات","kids":["مصلحة ذاتية","مراجعة ذاتية","مناصرة","ألفة","ترهيب"]},{"t":"السلسلة","kids":["حقائق","تقييم","ضمانة","إعادة تقييم"]}],
 [{"t":"Principles","kids":["Integrity","Objectivity","Competence","Confidentiality","Behaviour"]},{"t":"Threats","kids":["Self-interest","Self-review","Advocacy","Familiarity","Intimidation"]},{"t":"The chain","kids":["Facts","Evaluation","Safeguard","Re-evaluation"]}],
 [{"q":"عدد المبادئ الأساسية في الميثاق:","opts":["خمسة","ثلاثة","سبعة","عشرة"],"a":0,"why":"خمسة مبادئ."},
  {"q":"مبدأ يمنع تحيّز المراجع:","opts":["الموضوعية","السرية","النزاهة","الكفاية"],"a":0,"why":"الموضوعية."},
  {"q":"الاستقلال في مهام التأكيد:","opts":["شرط مضاف للمبادئ","بديل عن المبادئ","اختياري","شكلي"],"a":0,"why":"شرط لا مبدأ عام."},
  {"q":"مراجعة عمل أعدّه المراجع نفسه تخلق تهديد:","opts":["المراجعة الذاتية","الترهيب","الألفة","المناصرة"],"a":0,"why":"مراجعة ذاتية."},
  {"q":"ضغط لإسكات ملاحظة هو تهديد:","opts":["الترهيب","المصلحة الذاتية","المناصرة","المراجعة الذاتية"],"a":0,"why":"ترهيب."},
  {"q":"الضمانة وظيفتها:","opts":["خفض التهديد لمستوى مقبول","إلغاء التهديد","إخفاؤه","تأجيله"],"a":0,"why":"خفض لا إلغاء."},
  {"q":"اعتماد ٦٠٠٬٠٠٠ من دخل ٢٬٠٠٠٬٠٠٠ يعني:","opts":["٣٠٪","٣٦٪","٢٠٪","٦٠٪"],"a":0,"why":"٦٠٠ ÷ ٢٠٠٠."},
  {"q":"مصلحة مالية صغيرة للمدير في العميل:","opts":["تهديد يزول باستبعاده","لا تهديد","مسألة إفصاح فقط","تُقبل بلا إجراء"],"a":0,"why":"الاستبعاد ضمانة."},
  {"q":"ما لا يُخفض بضمانة:","opts":["يُرفض العمل","يُقبل","يُفصح عنه فقط","يُؤجل"],"a":0,"why":"الرفض نتيجة مشروعة."},
  {"q":"السلسلة الصحيحة:","opts":["حقائق ← تهديدات ← تقييم ← ضمانة ← إعادة تقييم","قرار ← حقائق ← ضمانة","ضمانة ← تهديد ← قرار","تهديد ← إفصاح"],"a":0,"why":"ترتيب الإطار."},
  {"q":"السرية تمنع:","opts":["إفشاء معلومات العميل واستخدامها لمنفعة شخصية","كل حديث مهني","التوثيق","التدريب"],"a":0,"why":"الإفشاء والاستخدام."},
  {"q":"الانسحاب من المهمة:","opts":["نتيجة مشروعة عند استمرار تهديد جوهري","فشل مهني","ممنوع","بديل عن التوثيق"],"a":0,"why":"قرار مهني."}],
 [{"q":"The number of fundamental principles is:","opts":["Five","Three","Seven","Ten"],"a":0,"why":"Five principles."},
  {"q":"The principle that prevents auditor bias:","opts":["Objectivity","Confidentiality","Integrity","Competence"],"a":0,"why":"Objectivity."},
  {"q":"Independence in assurance engagements is:","opts":["A condition added to the principles","A replacement for them","Optional","Formal"],"a":0,"why":"A condition, not a general principle."},
  {"q":"Auditing work the auditor produced creates a threat of:","opts":["Self-review","Intimidation","Familiarity","Advocacy"],"a":0,"why":"Self-review."},
  {"q":"Pressure to suppress a finding is a threat of:","opts":["Intimidation","Self-interest","Advocacy","Self-review"],"a":0,"why":"Intimidation."},
  {"q":"A safeguard's function is to:","opts":["Reduce the threat to an acceptable level","Eliminate the threat","Conceal it","Defer it"],"a":0,"why":"Reduce, not eliminate."},
  {"q":"Dependence of 600,000 on income of 2,000,000 is:","opts":["30%","36%","20%","60%"],"a":0,"why":"600 / 2,000."},
  {"q":"A small financial interest held by the manager in the client:","opts":["Is a threat removed by removing the individual","Is no threat","Is a disclosure matter only","Is acceptable with no action"],"a":0,"why":"Removal is the safeguard."},
  {"q":"A threat that no safeguard can reduce:","opts":["Decline the work","Accept it","Disclose only","Defer it"],"a":0,"why":"Declining is legitimate."},
  {"q":"The correct chain is:","opts":["Facts, threats, evaluation, safeguard, re-evaluation","Decision, facts, safeguard","Safeguard, threat, decision","Threat, disclosure"],"a":0,"why":"The framework order."},
  {"q":"Confidentiality prohibits:","opts":["Disclosing client information and using it for personal benefit","All professional discussion","Documentation","Training"],"a":0,"why":"Disclosure and personal use."},
  {"q":"Withdrawing from an engagement is:","opts":["A legitimate outcome where a significant threat persists","Professional failure","Prohibited","A substitute for documentation"],"a":0,"why":"A professional decision."}],
 S, ("١٧","الميثاق العام لآداب المهنة"), ("17","the general code of professional ethics"))
