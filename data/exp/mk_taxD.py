# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CR_AR="المستوى النهائي · الضرائب"; CR_EN="Final level · Taxation"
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
 {"type":"p","t":"قياس القيمة المضافة يبدأ من سؤال: ما قيمة التوريد التي تُحسب عليها الضريبة؟ السعر المعلن قد يكون شاملًا الضريبة، وقد يكون غير سوقي، وقد لا يوجد سعر أصلًا (مقايضة أو توريد مجاني). البند ده عن اختيار القيمة."},
 {"type":"table","title":"ثلاث حالات","head":["الحالة","القيمة"],"rows":[
  ["سعر غير شامل","القيمة + الضريبة"],
  ["سعر شامل","القيمة = الشامل ÷ (١ + السعر)"],
  ["بلا سعر سوقي","القيمة السوقية للتوريد المماثل"]]},
 {"type":"note","t":"قاعدة: استخراج الضريبة من مبلغ شامل يحتاج قسمة، لا ضربًا. ضرب الشامل في النسبة ينتج ضريبة أكبر من الصحيح."}],
 "en":[{"type":"p","t":"Measuring VAT starts with a question: what is the value of the supply on which tax is charged? The stated price may include the tax, may not be a market price, or there may be no price at all (barter or a free supply). This item is about choosing the value."},
 {"type":"table","title":"Three cases","head":["Case","The value"],"rows":[
  ["A price excluding tax","The value plus the tax"],
  ["A price including tax","The value = the gross / (1 + the rate)"],
  ["No market price","The market value of a comparable supply"]]},
 {"type":"note","t":"The rule: extracting tax from a gross amount needs division, not multiplication. Multiplying the gross by the rate gives a tax larger than the correct one."}]})

S.append({"h_ar":"التفصيل","h_en":"The detail","ar":[
 {"type":"p","t":"القانون ٦٧ لسنة ٢٠١٦ حدد قواعد القياس، ومنها القيمة السوقية عند غياب سعر محدد، ومعالجة التوريدات غير المدفوعة أو المخفضة. والتفاصيل تُقرأ من نصه وتعديلاته."},
 {"type":"table","title":"أسئلة قبل الحساب","head":["السؤال","الأثر"],"rows":[
  ["هل السعر شامل؟","قسمة أو ضرب"],
  ["هل السعر سوقي؟","تعديل للقيمة السوقية"],
  ["هل يوجد مقابل؟","قيمة سوقية"],
  ["هل هناك خصم؟","يُعالج بحسب النص"]]},
 {"type":"p","t":"وفي العمل، تُوثّق الفاتورة بوضوح: هل المبلغ شامل أم غير شامل؟ لأن الالتباس هنا ينتج فرقًا في كل فاتورة، ويتراكم إلى رقم كبير في الإقرار الشهري."},
 {"type":"note","t":"وسؤال متكرر: هل الخصم التجاري يخفض الوعاء؟ بحسب النص وطبيعة الخصم؛ وليس كل خصم يخفض القيمة الخاضعة."}],
 "en":[{"type":"p","t":"Law 67 of 2016 set the measurement rules, including market value where no stated price exists, and the treatment of free or discounted supplies. The detail is read from its text and amendments."},
 {"type":"table","title":"Questions before computing","head":["Question","Effect"],"rows":[
  ["Does the price include tax?","Divide or multiply"],
  ["Is the price a market price?","Adjust to market value"],
  ["Is there consideration?","Market value"],
  ["Is there a discount?","Treated per the text"]]},
 {"type":"p","t":"In practice the invoice is documented clearly: is the amount inclusive or exclusive? Ambiguity here produces a difference on every invoice and accumulates into a large figure in the monthly return."},
 {"type":"note","t":"A recurring question: does a trade discount reduce the base? Per the text and the nature of the discount; not every discount reduces the taxable value."}]})

S.append({"h_ar":"مثال رقمي","h_en":"Worked example","ar":[
 {"type":"p","t":"مثال توضيحي: فاتورة بمبلغ شامل ١١٤٬٠٠٠ والسعر العام ١٤٪ للتوضيح."},
 {"type":"calc","title":"الاستخراج الصحيح","lines":[
  ["المبلغ الشامل","١١٤٬٠٠٠"],
  ["القيمة = ١١٤٬٠٠٠ ÷ ١٫١٤","١٠٠٬٠٠٠"],
  ["الضريبة","١٤٬٠٠٠"],
  ["تحقق: ١٠٠٬٠٠٠ × ١٫١٤","١١٤٬٠٠٠"]]},
 {"type":"calc","title":"الخطأ الشائع","lines":[
  ["ضرب الشامل في ١٤٪","١١٤٬٠٠٠ × ١٤٪ = ١٥٬٩٦٠"],
  ["القيمة المستنتجة خطأً","٩٨٬٠٤٠"],
  ["الضريبة الصحيحة","١٤٬٠٠٠"],
  ["الفرق","١٬٩٦٠ زيادة"]]},
 {"type":"note","t":"القراءة: ١٤٬٠٠٠ هي الضريبة الصحيحة، والطريقة الخاطئة تعطي ١٥٬٩٦٠ أي زيادة ١٬٩٦٠ في فاتورة واحدة. والسعر الحقيقي يُقرأ من القانون."}],
 "en":[{"type":"p","t":"An illustrative example: an invoice of 114,000 inclusive, with the general rate of 14% used for illustration."},
 {"type":"calc","title":"The correct extraction","lines":[
  ["The gross amount","114,000"],
  ["The value = 114,000 / 1.14","100,000"],
  ["The tax","14,000"],
  ["Check: 100,000 x 1.14","114,000"]]},
 {"type":"calc","title":"The common error","lines":[
  ["Multiplying the gross by 14%","114,000 x 14% = 15,960"],
  ["The value inferred wrongly","98,040"],
  ["The correct tax","14,000"],
  ["The difference","1,960 too much"]]},
 {"type":"note","t":"The reading: 14,000 is the correct tax, and the wrong method gives 15,960 - 1,960 too much on a single invoice. The real rate is read from the law."}]})

pg('es2-74',"مشكلات قياس القيمة في القيمة المضافة","الشامل وغير الشامل، والقيمة السوقية، والاستخراج",
 "Problems in measuring value for VAT","Inclusive and exclusive amounts, market value, and extraction",
 [{"t":"القيمة","kids":["شامل","غير شامل","سوقية"]},{"t":"الحساب","kids":["ضرب","قسمة"]}],
 [{"t":"The value","kids":["Inclusive","Exclusive","Market"]},{"t":"The arithmetic","kids":["Multiply","Divide"]}],
 S,
 [{"q":"السعر الشامل يتطلب:","opts":["قسمة","ضربًا","جمعًا","لا شيء"],"a":0,"why":"١ ÷ (١+السعر)."},
  {"q":"١١٤٬٠٠٠ ÷ ١٫١٤ يساوي:","opts":["١٠٠٬٠٠٠","١١٤٬٠٠٠","٩٨٬٠٤٠","١٢٨٬٠٠٠"],"a":0,"why":"القيمة."},
  {"q":"١٠٠٬٠٠٠ × ١٤٪ يساوي:","opts":["١٤٬٠٠٠","١٥٬٩٦٠","١٬٩٦٠","١١٤٬٠٠٠"],"a":0,"why":"الضريبة."},
  {"q":"١١٤٬٠٠٠ × ١٤٪ يساوي:","opts":["١٥٬٩٦٠","١٤٬٠٠٠","١٠٬٠٠٠","١١٤٬٠٠٠"],"a":0,"why":"الطريقة الخاطئة."},
  {"q":"الفرق بين الطريقتين:","opts":["١٬٩٦٠","٩٨٠","١٤٬٠٠٠","٣٬٩٢٠"],"a":0,"why":"١٥٬٩٦٠ − ١٤٬٠٠٠."},
  {"q":"بلا سعر سوقي:","opts":["القيمة السوقية للمماثل","صفر","الإيراد الكلي","رأس المال"],"a":0,"why":"قياس بديل."},
  {"q":"توثيق الفاتورة يجب أن يوضح:","opts":["شامل أم غير شامل","لا شيء","اسم العميل فقط","التاريخ فقط"],"a":0,"why":"يمنع الالتباس."},
  {"q":"كل خصم:","opts":["يُعالج بحسب النص","يخفض الوعاء دائمًا","لا أثر له","يُضاف"],"a":0,"why":"ليس كل خصم."}],
 [{"q":"An inclusive price requires:","opts":["Division","Multiplication","Addition","Nothing"],"a":0,"why":"1 / (1 + rate)."},
  {"q":"114,000 / 1.14 equals:","opts":["100,000","114,000","98,040","128,000"],"a":0,"why":"The value."},
  {"q":"100,000 x 14% equals:","opts":["14,000","15,960","1,960","114,000"],"a":0,"why":"The tax."},
  {"q":"114,000 x 14% equals:","opts":["15,960","14,000","10,000","114,000"],"a":0,"why":"The wrong method."},
  {"q":"The difference between the methods is:","opts":["1,960","980","14,000","3,920"],"a":0,"why":"15,960 - 14,000."},
  {"q":"With no market price:","opts":["The market value of a comparable","Zero","Total revenue","Capital"],"a":0,"why":"An alternative measure."},
  {"q":"The invoice must state:","opts":["Whether the amount includes tax","Nothing","The customer only","The date only"],"a":0,"why":"It prevents ambiguity."},
  {"q":"Every discount:","opts":["Is treated per the text","Always reduces the base","Has no effect","Is added"],"a":0,"why":"Not every discount."}],
 BASE_AR%("الجزء الرابع (القيمة المضافة)","١","مشكلات قياس القيمة وفق قانون ٦٧ لسنة ٢٠١٦ وتعديلاته"),
 BASE_EN%("part four (VAT)","1","problems in measuring value under Law 67 of 2016 and its amendments"))
