# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://esaa.itqan-ifrs.com'
P = 'https://esaa.org.eg/wp-content/uploads/'

ROWS = [
 ('المستوى المتوسط', 'Intermediate level', [
   ('المحاسبة المالية', 'Financial accounting', 'es1-01', P+'2023/12/mohasba-maliah.pdf'),
   ('المراجعة', 'Auditing', 'es1-02', P+'2023/12/MORAGA.pdf'),
   ('الضرائب', 'Taxation', 'es1-04', P+'2024/08/Intermediate-Tax.pdf'),
   ('محاسبة التكاليف والمحاسبة الإدارية', 'Cost and management accounting', 'es1-03', P+'2023/12/TAKALIFEDARIAH.pdf'),
   ('قانون وسلوكيات مزاولي مهنة المحاسبة والمراجعة', 'Law and professional conduct of practice', 'es1-05', P+'2023/12/%D9%82%D8%A7%D9%86%D9%88%D9%86-%D9%88%D8%B3%D9%84%D9%88%D9%83%D9%8A%D8%A7%D8%AA-%D9%85%D8%B2%D8%A7%D9%88%D9%84%D9%8A-%D9%85%D9%87%D9%86%D8%A9-%D8%A7%D9%84%D9%85%D8%AD%D8%A7%D8%B3%D8%A8%D8%A9-%D9%88%D8%A7%D9%84%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9.pdf'),
 ]),
 ('المستوى النهائي', 'Final level', [
   ('المحاسبة المالية', 'Financial accounting', 'es2-01', P+'2023/12/%D9%85%D9%86%D9%87%D8%AC-%D8%A7%D9%84%D9%85%D8%AD%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9-%D9%86%D9%87%D8%A7%D8%A6%D9%8A.pdf'),
   ('المراجعة', 'Auditing', 'es2-02', P+'2023/12/%D9%85%D9%86%D9%87%D8%AC-%D8%A7%D9%84%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9-%D9%86%D9%87%D8%A7%D8%A6%D9%8A.pdf'),
   ('الضرائب', 'Taxation', 'es2-04', P+'2024/08/%D9%85%D9%86%D9%87%D8%AC-%D8%A7%D9%84%D8%B6%D8%B1%D8%A7%D8%A6%D8%A8-%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%88%D9%8A-%D8%A7%D9%84%D9%86%D9%87%D8%A7%D8%A6%D9%8A.pdf'),
   ('التمويل والإدارة المالية', 'Finance and financial management', 'es2-03', P+'2024/01/%D9%85%D9%86%D9%87%D8%AC-%D8%A7%D9%84%D8%AA%D9%85%D9%88%D9%8A%D9%84-%D9%88%D8%A7%D9%84%D8%A7%D8%AF%D8%A7%D8%B1%D8%A9-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9-2022.pdf'),
   ('حوكمة الشركات والمخاطر', 'Corporate governance and risk', 'es2-05', P+'2023/12/%D8%AD%D9%88%D9%83%D9%85%D8%A9-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D9%88%D8%A7%D9%84%D9%85%D8%AE%D8%A7%D8%B7%D8%B1.pdf'),
 ]),
]

def ad(n): return str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

body = ['<h1><span class="ar">تغطية المنهج الرسمي</span><span class="en">Official syllabus coverage</span></h1>',
        '<p class="sub"><span class="ar">المنهج الرسمي للجمعية خمس مواد في المستوى المتوسط وخمس في المستوى النهائي. الجدول يعرض المواد الرسمية والموضوعات المنشورة التي تغطيها حتى الآن، وكل موضوع مكتوب على بنود مادته في ملف المنهج الرسمي. والجمعية لا تنشر أوزانًا نسبية للمواد، فعمود الوزن مكتوب «غير معلن رسميًا» بدلًا من رقم من عندنا.</span>'
        '<span class="en">The official syllabus has five subjects at the intermediate level and five at the final level. The table shows the official subjects and the published topics that cover them so far, each written against its subject items in the official syllabus file. The Society publishes no relative weights, so the weight column says not published officially rather than a number of our own.</span></p>',
        '<section class="sec"><h2><span class="ar">الجدول</span><span class="en">The table</span></h2><div class="tw"><table><thead><tr>'
        '<th><span class="ar">المستوى</span><span class="en">Level</span></th>'
        '<th><span class="ar">المادة الرسمية</span><span class="en">Official subject</span></th>'
        '<th><span class="ar">الوزن</span><span class="en">Weight</span></th>'
        '<th><span class="ar">موضوعنا</span><span class="en">Our topic</span></th>'
        '<th><span class="ar">المنهج الرسمي</span><span class="en">Official syllabus</span></th></tr></thead><tbody>']

for lv_ar, lv_en, items in ROWS:
    for i, (ar, en, slug, pdf) in enumerate(items):
        lv_cell = ('<td rowspan="%d"><b>%s</b><br><span class="en">%s</span></td>' % (len(items), lv_ar, lv_en)) if i == 0 else ''
        topic = ('<a href="%s.html">%s<br><span class="en">%s</span></a>' % (slug, ar, en)) if os.path.exists(os.path.join(ROOT, slug + '.html')) else ('%s<br><span class="en">%s</span>' % (ar, en))
        body.append('<tr>%s<td><b>%s</b><br><span class="en">%s</span></td><td>%s</td><td>%s</td><td><a href="%s" target="_blank" rel="noopener">PDF</a></td></tr>'
                    % (lv_cell, ar, en, '<span class="ar">غير معلن رسميًا</span><span class="en">Not published officially</span>', topic, pdf))
body.append('</tbody></table></div></section>')
body.append('<section class="sec"><h2><span class="ar">المصدر</span><span class="en">Source</span></h2>'
            '<p class="fine"><span class="ar">جمعية المحاسبين والمراجعين المصرية — صفحة المناهج العلمية: <a href="https://emdash.esaa.org.eg/qualification/syllabi" target="_blank" rel="noopener">emdash.esaa.org.eg/qualification/syllabi</a>، وملفات المنهج لكل مادة على موقع الجمعية <a href="https://esaa.org.eg/trainees/%d8%a7%d9%84%d9%85%d9%86%d9%87%d8%ac/" target="_blank" rel="noopener">esaa.org.eg</a>.</span>'
            '<span class="en">Egyptian Society of Accountants and Auditors - scientific syllabi page and the per-subject syllabus files on the Society site.</span></p></section>')
body.append('<section class="sec"><h2><span class="ar">قاعدة المحتوى</span><span class="en">The content rule</span></h2>'
            '<div class="ar"><p>كل موضوع مكتوب من الصفر على بنود المادة الرسمية: الشرح والأمثلة والأرقام والأسئلة من تأليفنا، ولا ننسخ نصوصًا من مواد الجمعية أو أي كتاب محمي، ولا نعيد نشر أسئلة امتحانات سابقة. وأي رقم رسمي (رسوم، مواعيد، نسب) لا يُذكر إلا مع رابط مصدره الرسمي.</p></div>'
            '<div class="en"><p>Every topic is written from scratch against the official subject items: explanations, examples, numbers and questions are ours, with no text copied from the Society materials or any copyrighted book, and no past exam questions republished. Any official figure appears only with a link to its official source.</p></div></section>')

open(os.path.join(ROOT, 'coverage.html'), 'w', encoding='utf-8').write(
    B.page('تغطية المنهج الرسمي — إتقان ESAA', 'Official ESAA syllabus coverage: every official subject mapped to the topic that covers it.', SITE + '/coverage.html', ''.join(body)))
print('coverage.html')
