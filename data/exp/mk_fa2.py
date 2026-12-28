# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _mk import page

S=[]
S.append({"h_ar":"الفكرة ببساطة","h_en":"The idea","ar":[
 {"type":"p","t":"الأصل غير الملموس أصل قابل للتحديد بلا جوهر مادي، مثل برنامج أو علامة تجارية أو ترخيص. والشهرة استثناء: لا تُحدد بذاتها ولا تُفصل عن المنشأة، ولا تُعترف بها إلا عند تجميع أعمال."},
 {"type":"table","title":"ثلاثة معالجات مختلفة","head":["البند","المعالجة"],"rows":[
  ["مرحلة البحث","تُصرف فورًا كمصروف"],
  ["مرحلة التطوير","تُرسمل إذا توافرت شروط محددة"],
  ["الشهرة","لا تُطفأ، تُختبر للاضمحلال سنويًا"],
  ["أصل غير ملموس بعمر محدد","يُطفأ على عمره الإنتاجي"],
  ["أصل بعمر غير محدد","لا يُطفأ، يُختبر للاضمحلال"]]},
 {"type":"note","t":"قاعدة: لا يُرسمل ما لا يمكن قياس تكلفته بمصداقية، ولا يُرسمل ما لا يُتوقع له منفعة اقتصادية مستقبلية. الرسملة اختيار مقيد لا حرية تقدير."}],
 "en":[{"type":"p","t":"An intangible asset is an identifiable asset without physical substance, such as software, a brand or a licence. Goodwill is the exception: it is not separable, and it is recognised only in a business combination."},
 {"type":"table","title":"Three different treatments","head":["Item","Treatment"],"rows":[
  ["The research phase","Expensed immediately"],
  ["The development phase","Capitalised where specific conditions are met"],
  ["Goodwill","Not amortised, tested for impairment annually"],
  ["An intangible with a finite life","Amortised over its useful life"],
  ["An intangible with an indefinite life","Not amortised, tested for impairment"]]},
 {"type":"note","t":"The rule: nothing is capitalised whose cost cannot be measured reliably, and nothing is capitalised without expected future economic benefit. Capitalisation is a constrained choice, not a free judgement."}]})

S.append({"h_ar":"شروط رسملة التطوير","h_en":"Conditions for capitalising development","ar":[
 {"type":"p","t":"تُرسمل تكلفة التطوير فقط إذا تحققت الشروط مجتمعة. وغياب شرط واحد يعني المصروف الكامل، لا الرسملة الجزئية."},
 {"type":"table","title":"الشروط الستة","head":["الشرط","معناه العملي"],"rows":[
  ["الجدوى الفنية","إمكان إكمال الأصل للاستخدام أو البيع"],
  ["نية الإكمال","قرار موثق بالاستخدام أو البيع"],
  ["القدرة على الاستخدام أو البيع","سوق أو استخدام داخلي متاح"],
  ["منافع اقتصادية مستقبلية","تدفق أو وفر متوقع"],
  ["توافر الموارد","مالية وفنية وكفاءة بشرية"],
  ["قياس موثوق للتكلفة","سجلات تفصل تكلفة التطوير عن غيرها"]]},
 {"type":"p","t":"وبعد الرسملة، يُطفأ الأصل على عمره الإنتاجي، ويُختبر للاضمحلال عند وجود مؤشر. والشهرة تُختبر سنويًا بلا انتظار مؤشر، لأنها لا تُطفأ ولا تُستهلك بالكامل بمرور الزمن."},
 {"type":"note","t":"والخطأ الشائع: رسملة تكاليف بحث وإطارات عامة بوصفها «تطويرًا». الفاصل هو وجود مشروع محدد قابل للقياس، لا وجود قسم يسمى البحث والتطوير."}],
 "en":[{"type":"p","t":"Development cost is capitalised only where the conditions are met together. One missing condition means full expensing, not partial capitalisation."},
 {"type":"table","title":"The six conditions","head":["Condition","What it means in practice"],"rows":[
  ["Technical feasibility","The asset can be completed for use or sale"],
  ["Intention to complete","A documented decision to use or sell"],
  ["Ability to use or sell","A market or an internal use is available"],
  ["Future economic benefits","An expected inflow or saving"],
  ["Available resources","Financial, technical and people resources"],
  ["Reliable measurement of cost","Records separating development cost from the rest"]]},
 {"type":"p","t":"Once capitalised, the asset is amortised over its useful life and tested for impairment when an indicator exists. Goodwill is tested annually without waiting for an indicator, because it is neither amortised nor consumed in full by the passage of time."},
 {"type":"note","t":"The common error: capitalising research cost and general frameworks as \"development\". The dividing line is a specific measurable project, not the existence of a department called research and development."}]})

S.append({"h_ar":"مثال رقمي","h_en":"A worked example","ar":[
 {"type":"p","t":"شركة صرفت ٢٬٠٠٠٬٠٠٠ على البحث، و٦٬٠٠٠٬٠٠٠ على تطوير منتج تحققت شروطه، وعمره الإنتاجي ٥ سنوات. ولديها شهرة ١٥٬٠٠٠٬٠٠٠ وقيمتها القابلة للاسترداد ١٣٬٥٠٠٬٠٠٠."},
 {"type":"calc","title":"المعالجة المحاسبية","lines":[
  ["البحث ٢٬٠٠٠٬٠٠٠","مصروف كامل"],
  ["التطوير ٦٬٠٠٠٬٠٠٠","يُرسمل كأصل"],
  ["الإطفاء السنوي = ٦٬٠٠٠٬٠٠٠ ÷ ٥","١٬٢٠٠٬٠٠٠"],
  ["أثر السنة الأولى على النتيجة","مصروف ٢٬٠٠٠٬٠٠٠ + إطفاء ١٬٢٠٠٬٠٠٠"],
  ["الإجمالي في السنة الأولى","٣٬٢٠٠٬٠٠٠"]]},
 {"type":"p","t":"والشهرة لا تُطفأ، وتُختبر سنويًا. القيمة الدفترية ١٥٬٠٠٠٬٠٠٠ والقيمة القابلة للاسترداد ١٣٬٥٠٠٬٠٠٠."},
 {"type":"calc","title":"اختبار الاضمحلال","lines":[
  ["القيمة الدفترية للشهرة","١٥٬٠٠٠٬٠٠٠"],
  ["القيمة القابلة للاسترداد","١٣٬٥٠٠٬٠٠٠"],
  ["الاضمحلال = الفرق","١٬٥٠٠٬٠٠٠"],
  ["هل يُعكس لاحقًا؟","لا، اضمحلال الشهرة لا يُعكس"],
  ["الأثر","خسارة في قائمة الدخل"]]},
 {"type":"note","t":"القراءة: ٦٬٠٠٠٬٠٠٠ لم تُصرف مرة واحدة بل على ٥ سنوات، والشهرة لم تُطفأ لكنها انخفضت ١٬٥٠٠٬٠٠٠. من يخلط بين الإطفاء والاضمحلال يخطئ في السنة وفي المبلغ."}],
 "en":[{"type":"p","t":"A company spent 2,000,000 on research and 6,000,000 on development that met the conditions, with a useful life of five years. It also carries goodwill of 15,000,000 with a recoverable amount of 13,500,000."},
 {"type":"calc","title":"The accounting treatment","lines":[
  ["Research of 2,000,000","Fully expensed"],
  ["Development of 6,000,000","Capitalised as an asset"],
  ["Annual amortisation = 6,000,000 / 5","1,200,000"],
  ["Effect on year one profit","Expense of 2,000,000 plus amortisation of 1,200,000"],
  ["Total in year one","3,200,000"]]},
 {"type":"p","t":"Goodwill is not amortised and is tested annually. Carrying amount 15,000,000, recoverable amount 13,500,000."},
 {"type":"calc","title":"The impairment test","lines":[
  ["Goodwill carrying amount","15,000,000"],
  ["Recoverable amount","13,500,000"],
  ["Impairment = the difference","1,500,000"],
  ["May it be reversed later?","No, goodwill impairment is not reversed"],
  ["Effect","A loss in the income statement"]]},
 {"type":"note","t":"The reading: the 6,000,000 was not spent at once but over five years, and goodwill was not amortised yet fell by 1,500,000. Confusing amortisation with impairment gets both the year and the amount wrong."}]})

S.append({"h_ar":"نقاط للحفظ","h_en":"Memory points","ar":[
 {"type":"table","title":"خلطات","head":["الخلط","التصحيح"],"rows":[
  ["الشهرة تُطفأ","تُختبر ولا تُطفأ"],
  ["البحث يُرسمل","يُصرف دائمًا"],
  ["التطوير يُرسمل تلقائيًا","بشروط مجتمعة"],
  ["الاضمحلال يُعكس للشهرة","لا يُعكس"],
  ["كل أصل غير ملموس له عمر محدد","بعضه غير محدد فلا يُطفأ"]]},
 {"type":"p","t":"واحفظ الفاصل: الأصل غير الملموس قابل للتحديد ويُقاس منفصلًا، والشهرة غير قابلة للتحديد ولا تُعترف بها إلا في تجميع أعمال. هذا الفاصل يحل معظم أسئلة البند."}],
 "en":[{"type":"table","title":"Confusions","head":["Confusion","Correction"],"rows":[
  ["Goodwill is amortised","Tested, never amortised"],
  ["Research is capitalised","Always expensed"],
  ["Development is automatically capitalised","Only where conditions are met together"],
  ["Goodwill impairment is reversed","It is not reversed"],
  ["Every intangible has a finite life","Some are indefinite and not amortised"]]},
 {"type":"p","t":"Remember the dividing line: an intangible is identifiable and measured separately, while goodwill is not identifiable and is recognised only in a business combination. That line settles most questions in this item."}]})

page('es1-54', "الأصول غير الملموسة والأبحاث والتطوير والشهرة", "شروط الرسملة، والإطفاء، واختبار الشهرة",
 "Intangible assets, research and development, and goodwill", "Capitalisation conditions, amortisation, and the goodwill test",
 [{"t":"الأنواع","kids":["قابل للتحديد","شهرة","عمر محدد","عمر غير محدد"]},{"t":"المعالجة","kids":["بحث مصروف","تطوير مرسمل","إطفاء","اضمحلال"]},{"t":"الشروط","kids":["جدوى","نية","منافع","قياس"]}],
 [{"t":"Types","kids":["Identifiable","Goodwill","Finite life","Indefinite life"]},{"t":"Treatment","kids":["Research expensed","Development capitalised","Amortisation","Impairment"]},{"t":"Conditions","kids":["Feasibility","Intention","Benefits","Measurement"]}],
 [{"q":"تكاليف مرحلة البحث:","opts":["تُصرف فورًا","تُرسمل","تُؤجل","تُوزع على ٥ سنوات"],"a":0,"why":"لا رسملة للبحث."},
  {"q":"الشهرة:","opts":["لا تُطفأ وتُختبر سنويًا","تُطفأ على ٥ سنوات","تُطفأ على ١٠","لا تُختبر"],"a":0,"why":"اختبار لا إطفاء."},
  {"q":"شروط رسملة التطوير:","opts":["مجتمعة","يكفي شرط واحد","اختيارية","لا شروط"],"a":0,"why":"لا رسملة جزئية."},
  {"q":"تطوير ٦٬٠٠٠٬٠٠٠ على ٥ سنوات يعني إطفاء سنويًا:","opts":["١٬٢٠٠٬٠٠٠","٦٠٠٬٠٠٠","١٬٥٠٠٬٠٠٠","٢٬٠٠٠٬٠٠٠"],"a":0,"why":"٦ ÷ ٥."},
  {"q":"بحث ٢٬٠٠٠٬٠٠٠ وتطوير ٦٬٠٠٠٬٠٠٠ يعني مصروف السنة الأولى:","opts":["٣٬٢٠٠٬٠٠٠","٢٬٠٠٠٬٠٠٠","٨٬٠٠٠٬٠٠٠","١٬٢٠٠٬٠٠٠"],"a":0,"why":"٢ + ١٫٢."},
  {"q":"شهرة ١٥٬٠٠٠٬٠٠٠ وقيمة قابلة للاسترداد ١٣٬٥٠٠٬٠٠٠ تعني اضمحلالًا:","opts":["١٬٥٠٠٬٠٠٠","١٣٬٥٠٠٬٠٠٠","لا اضمحلال","٥٠٠٬٠٠٠"],"a":0,"why":"الفرق."},
  {"q":"اضمحلال الشهرة:","opts":["لا يُعكس","يُعكس","يُؤجل","يُوزع"],"a":0,"why":"منع العكس."},
  {"q":"أصل غير ملموس بعمر غير محدد:","opts":["لا يُطفأ ويُختبر","يُطفأ على ١٠","يُصرف","يُلغى"],"a":0,"why":"عمر غير محدد."},
  {"q":"رسملة تكاليف بحث باسم التطوير:","opts":["خطأ","جائز","مطلوب","مسألة شكل"],"a":0,"why":"الفاصل مشروع محدد."},
  {"q":"الشهرة تُعترف:","opts":["في تجميع أعمال فقط","دائمًا","بالتقدير الداخلي","عند التسويق"],"a":0,"why":"لا تُحدد بذاتها."},
  {"q":"غياب قياس موثوق للتكلفة يعني:","opts":["لا رسملة","رسملة جزئية","تأجيل القرار","تقديرًا"],"a":0,"why":"شرط القياس."},
  {"q":"الإطفاء والاضمحلال:","opts":["مفهومان مختلفان","مترادفان","بديلان","لا علاقة لهما بالقوائم"],"a":0,"why":"توزيع مقابل انخفاض."}],
 [{"q":"Research phase costs are:","opts":["Expensed immediately","Capitalised","Deferred","Spread over five years"],"a":0,"why":"No capitalisation of research."},
  {"q":"Goodwill is:","opts":["Not amortised and tested annually","Amortised over five years","Amortised over ten","Never tested"],"a":0,"why":"Testing, not amortisation."},
  {"q":"The conditions for capitalising development are:","opts":["Met together","One is enough","Optional","None exist"],"a":0,"why":"No partial capitalisation."},
  {"q":"Development of 6,000,000 over five years gives annual amortisation of:","opts":["1,200,000","600,000","1,500,000","2,000,000"],"a":0,"why":"6 / 5."},
  {"q":"Research of 2,000,000 and development of 6,000,000 give year one expense of:","opts":["3,200,000","2,000,000","8,000,000","1,200,000"],"a":0,"why":"2 plus 1.2."},
  {"q":"Goodwill of 15,000,000 with a recoverable amount of 13,500,000 means impairment of:","opts":["1,500,000","13,500,000","No impairment","500,000"],"a":0,"why":"The difference."},
  {"q":"Goodwill impairment is:","opts":["Not reversed","Reversed","Deferred","Spread"],"a":0,"why":"Reversal is prohibited."},
  {"q":"An intangible with an indefinite life:","opts":["Is not amortised and is tested","Is amortised over ten years","Is expensed","Is written off"],"a":0,"why":"Indefinite life."},
  {"q":"Capitalising research cost as development is:","opts":["Wrong","Acceptable","Required","A matter of form"],"a":0,"why":"The line is a specific project."},
  {"q":"Goodwill is recognised:","opts":["Only in a business combination","Always","By internal estimate","On marketing"],"a":0,"why":"It is not separable."},
  {"q":"No reliable measurement of cost means:","opts":["No capitalisation","Partial capitalisation","Deferral","An estimate"],"a":0,"why":"Measurement is a condition."},
  {"q":"Amortisation and impairment are:","opts":["Different concepts","Synonyms","Alternatives","Irrelevant to the statements"],"a":0,"why":"Allocation versus a fall in value."}],
 S, ("٤","الأصول غير الملموسة والأبحاث والتطوير والشهرة"), ("4","intangible assets, research and development, and goodwill"))
