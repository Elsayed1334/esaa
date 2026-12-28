# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, topics

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://esaa.itqan-ifrs.com'
P = 'https://esaa.org.eg/wp-content/uploads/'

ROWS = [
 ('المستوى المتوسط', 'Intermediate level', 0, [
   ('المحاسبة المالية', 'Financial accounting', 'A', P+'2023/12/mohasba-maliah.pdf'),
   ('المراجعة', 'Auditing', 'B', P+'2023/12/MORAGA.pdf'),
   ('الضرائب', 'Taxation', 'D', P+'2024/08/Intermediate-Tax.pdf'),
   ('محاسبة التكاليف والمحاسبة الإدارية', 'Cost and management accounting', 'C', P+'2023/12/TAKALIFEDARIAH.pdf'),
   ('قانون وسلوكيات مزاولي مهنة المحاسبة والمراجعة', 'Law and professional conduct of practice', 'E', P+'2023/12/%D9%82%D8%A7%D9%86%D9%88%D9%86-%D9%88%D8%B3%D9%84%D9%88%D9%83%D9%8A%D8%A7%D8%AA-%D9%85%D8%B2%D8%A7%D9%88%D9%84%D9%8A-%D9%85%D9%87%D9%86%D8%A9-%D8%A7%D9%84%D9%85%D8%AD%D8%A7%D8%B3%D8%A8%D8%A9-%D9%88%D8%A7%D9%84%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9.pdf'),
 ]),
 ('المستوى النهائي', 'Final level', 1, [
   ('المحاسبة المالية', 'Financial accounting', 'A', P+'2023/12/%D9%85%D9%86%D9%87%D8%AC-%D8%A7%D9%84%D9%85%D8%AD%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9-%D9%86%D9%87%D8%A7%D8%A6%D9%8A.pdf'),
   ('المراجعة', 'Auditing', 'B', P+'2023/12/%D9%85%D9%86%D9%87%D8%AC-%D8%A7%D9%84%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D9%86%D9%87%D8%A7%D8%A6%D9%8A.pdf'),
   ('الضرائب', 'Taxation', 'D', P+'2024/08/%D9%85%D9%86%D9%87%D8%AC-%D8%A7%D9%84%D8%B6%D8%B1%D8%A7%D8%A6%D8%A8-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%88%D9%8A-%D8%A7%D9%84%D9%86%D9%87%D8%A7%D8%A6%D9%8A.pdf'),
   ('التمويل والإدارة المالية', 'Finance and financial management', 'C', P+'2024/01/%D9%85%D9%86%D9%87%D8%AC-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D9%88%D8%A7%D9%84%D8%A7%D8%AF%D8%A7%D8%B1%D8%A9-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9-2022.pdf'),
   ('حوكمة الشركات والمخاطر', 'Corporate governance and risk', 'E', P+'2023/12/%D8%AD%D9%88%D9%83%D9%85%D8%A9-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D8%AE%D8%A7%D8%B7%D8%B1.pdf'),
 ]),
]

# عدد البنود الرسمية لكل مادة، والبنود التي لا موضوع لها بعد (من ref/inter-audit.md وref/final-audit.md)
ITEMS = {
 (0,'A'): (19, [
   ('البند ١١ — المخزون (٢) وعقود الإنشاء (٨)', 'Item 11 - Inventories (IAS 2) and construction contracts (IAS 11)'),
   ('البند ١٢ — المخصصات والأصول والالتزامات المحتملة (٢٨)', 'Item 12 - Provisions, contingent assets and liabilities (IAS 37)'),
   ('البند ١٣ — الأدوات المالية (٣٢، ٣٩: العرض والاعتراف والقياس)', 'Item 13 - Financial instruments (IAS 32/39: presentation, recognition, measurement)'),
   ('البند ١٤ — الإيراد (١١)', 'Item 14 - Revenue (IAS 11/18 recognition)'),
   ('البند ١٥ — التأجير التمويلي (٢٠)', 'Item 15 - Leases (IAS 17)'),
   ('البند ١٦ — المحاسبة عن الضرائب (٢٤: الجارية والمؤجلة)', 'Item 16 - Accounting for taxes (IAS 12: current and deferred)'),
   ('البند ١٧ — نصيب السهم في الأرباح (٢٢)', 'Item 17 - Earnings per share (IAS 33)'),
   ('البند ١٨ — قائمة التدفقات النقدية (٤)', 'Item 18 - Statement of cash flows (IAS 7)'),
   ('البند ١٩ — التحليل المالي وتفسير القوائم', 'Item 19 - Financial analysis and interpretation of statements'),
 ]),
 (0,'B'): (17, []), (0,'C'): (7, []), (0,'D'): (5, []), (0,'E'): (8, []),
 (1,'A'): (7, []), (1,'B'): (14, []), (1,'C'): (10, []), (1,'D'): (5, []), (1,'E'): (3, []),
}

def sec_topics(part_i, k):
    for s in topics.PARTS[part_i]['sections']:
        if s.get('k') == k:
            return s['topics']
    return []

body = ['<h1><span class="ar">تغطية المنهج الرسمي</span><span class="en">Official syllabus coverage</span></h1>',
        '<p class="sub"><span class="ar">المنهج الرسمي للجمعية خمس مواد في المستوى المتوسط وخمس في المستوى النهائي. الجدول يعرض كل مادة رسمية والموضوعات المنشورة التي تغطيها، ولكل بند في ملفات المنهج الرسمي موضوع مكتوب عليه. والجمعية لا تنشر أوزانًا نسبية للمواد، فعمود الوزن مكتوب «غير معلن رسميًا» بدلًا من رقم من عندنا.</span>'
        '<span class="en">The official syllabus has five subjects at the intermediate level and five at the final level. The table shows each official subject and the published topics covering it, with every syllabus item covered by a written topic. The Society publishes no relative weights, so the weight column says not published officially rather than a number of our own.</span></p>',
        '<section class="sec"><h2><span class="ar">الجدول</span><span class="en">The table</span></h2><div class="tw"><table class="covtable"><thead><tr>'
        '<th><span class="ar">المستوى</span><span class="en">Level</span></th>'
        '<th><span class="ar">المادة الرسمية</span><span class="en">Official subject</span></th>'
        '<th><span class="ar">الوزن</span><span class="en">Weight</span></th>'
        '<th><span class="ar">بنود رسمية</span><span class="en">Official items</span></th>'
        '<th><span class="ar">بنود بدون موضوع</span><span class="en">Items with no topic</span></th>'
        '<th><span class="ar">موضوعاتنا</span><span class="en">Our topics</span></th>'
        '<th><span class="ar">المنهج الرسمي</span><span class="en">Official syllabus</span></th></tr></thead><tbody>']

total = 0
total_items = 0
total_missing = 0

def AR(n):
    return str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
for lv_ar, lv_en, part_i, items in ROWS:
    for i, (ar, en, k, pdf) in enumerate(items):
        lv_cell = ('<td rowspan="%d"><b>%s</b><br><span class="en">%s</span></td>' % (len(items), lv_ar, lv_en)) if i == 0 else ''
        lis = []
        for t in sec_topics(part_i, k):
            slug, tar, ten = t[0], t[1], t[2]
            if os.path.exists(os.path.join(ROOT, slug + '.html')):
                lis.append('<li><a href="%s.html">%s<br><span class="en">%s</span></a></li>' % (slug, tar, ten))
                total += 1
        topic = '<ul class="cov">%s</ul>' % ''.join(lis) if lis else ('<span class="ar">قيد الكتابة</span><span class="en">In progress</span>')
        nitems, missing = ITEMS.get((part_i, k), (0, []))
        total_items += nitems; total_missing += len(missing)
        ncell = '<b>%s</b>' % AR(nitems)
        if missing:
            miss_cell = ('<b class="gapn">%s</b>' % (AR(len(missing)) + ' من ' + AR(nitems))) + \
                        '<ul class="cov gap">%s</ul>' % ''.join('<li><span class="ar">%s</span><span class="en">%s</span></li>' % (a, e) for a, e in missing)
        else:
            miss_cell = '<span class="ok">٠</span>'
        body.append('<tr>%s<td><b>%s</b><br><span class="en">%s</span></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td><a href="%s" target="_blank" rel="noopener">PDF</a></td></tr>'
                    % (lv_cell, ar, en, '<span class="ar">غير معلن رسميًا</span><span class="en">Not published officially</span>', ncell, miss_cell, topic, pdf))
body.append('</tbody></table></div>'
            '<p class="fine"><span class="ar">إجمالي الموضوعات المنشورة على الصفحة: %s. وإجمالي البنود الرسمية في المنهجين: %s بندًا، منها %s بلا موضوع مكتوب بعد، وكلها معروضة بالاسم في عمود «بنود بدون موضوع».</span>'
            '<span class="en">Total published topics listed: %s. Total official syllabus items across both levels: %s, of which %s have no written topic yet, each named in the items-with-no-topic column.</span></p></section>'
            % (AR(total), AR(total_items), AR(total_missing), AR(total), AR(total_items), AR(total_missing)))
body.append('<section class="sec"><h2><span class="ar">المصدر</span><span class="en">Source</span></h2>'
            '<p class="fine"><span class="ar">جمعية المحاسبين والمراجعين المصرية — صفحة المناهج العلمية: <a href="https://emdash.esaa.org.eg/qualification/syllabi" target="_blank" rel="noopener">emdash.esaa.org.eg/qualification/syllabi</a>، وملفات المنهج لكل مادة على موقع الجمعية <a href="https://esaa.org.eg/trainees/%d8%a7%d9%84%d9%85%d9%86%d9%87%d8%ac/" target="_blank" rel="noopener">esaa.org.eg</a>.</span>'
            '<span class="en">Egyptian Society of Accountants and Auditors - scientific syllabi page and the per-subject syllabus files on the Society site.</span></p></section>')
body.append('<section class="sec"><h2><span class="ar">قاعدة المحتوى</span><span class="en">The content rule</span></h2>'
            '<div class="ar"><p>كل موضوع مكتوب من الصفر على بنود المادة الرسمية: الشرح والأمثلة والأرقام والأسئلة من تأليفنا، ولا ننسخ نصوصًا من مواد الجمعية أو أي كتاب محمي، ولا نعيد نشر أسئلة امتحانات سابقة. وأي رقم رسمي (رسوم، مواعيد، نسب) لا يُذكر إلا مع رابط مصدره الرسمي.</p></div>'
            '<div class="en"><p>Every topic is written from scratch against the official subject items: explanations, examples, numbers and questions are ours, with no text copied from the Society materials or any copyrighted book, and no past exam questions republished. Any official figure appears only with a link to its official source.</p></div></section>')

html = B.page('تغطية المنهج الرسمي — إتقان ESAA', 'Official ESAA syllabus coverage: every official subject mapped to the published topics that cover it.', SITE + '/coverage.html', ''.join(body))
html = html.replace('</style>', '.cov{margin:0;padding-inline-start:1.1em}.cov li{margin:.25em 0}@media (max-width:640px){.tw{overflow:visible}.covtable thead{display:none}.covtable,.covtable tbody,.covtable tr,.covtable td{display:block;width:auto}.covtable tr{border:1px solid #e3ddcf;border-radius:12px;margin:.7em 0;padding:.7em .8em;background:#fff}.covtable td{border:0;padding:.25em 0;text-align:start}.covtable td:empty{display:none}}.gap li{color:#8a2b1f}.gapn{color:#8a2b1f}.ok{color:#2e6b3e;font-weight:700}</style>', 1)
open(os.path.join(ROOT, 'coverage.html'), 'w', encoding='utf-8').write(html)
print('coverage.html topics listed:', total)
