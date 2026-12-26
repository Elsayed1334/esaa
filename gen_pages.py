# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from topics import PARTS

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://esaa.itqan-ifrs.com'

def esc(t): return html.escape(str(t), quote=False)
AR_D='٠١٢٣٤٥٦٧٨٩'
def ad(n): return ''.join(AR_D[int(c)] for c in str(n))
def published(slug): return os.path.exists(os.path.join(ROOT, slug + '.html'))

def card(ar, en, href, note_ar='', note_en=''):
    return ('<a class="card" href="%s"><b><span class="ar">%s</span><span class="en">%s</span></b>'
            '<span><span class="ar">%s</span><span class="en">%s</span></span></a>') % (
            href, esc(ar), esc(en), esc(note_ar), esc(note_en))

def gen_index():
    total = sum(len(s['topics']) for p in PARTS for s in p['sections'])
    pub = sum(1 for p in PARTS for s in p['sections'] for t in s['topics'] if published(t[0]))
    body = []
    body.append('<h1><span class="ar">إتقان ESAA — شهادة الجمعية المصرية للمحاسبين والمراجعين بالعربي</span><span class="en">Itqan ESAA — the Egyptian Society of Accountants and Auditors credential, explained properly</span></h1>')
    body.append('<p class="sub"><span class="ar">شرح مفصّل لمواد المستويين المتوسط والنهائي: حالات عملية بالأرقام، أسئلة بإجابات مشروحة، قواعد وملخصات وملف PDF لكل مادة، وصفحة تشرح طريق العضوية خطوة بخطوة. المحتوى من تأليفنا ومبني على المهارات التي تغطيها المواد، وليس منقولًا من كتب الجمعية أو أي مادة محمية الحقوق.</span>'
                '<span class="en">Detailed coverage of the intermediate and final level subjects: numeric practice cases, questions with explained answers, rules, summaries and a PDF per subject, plus a page explaining the membership path step by step. Original content built on the skills the subjects cover; nothing reproduced from the Society books or any copyrighted material.</span></p>')
    body.append('<div class="chips"><a class="chip" href="part1.html"><span class="ar">ابدأ الجزء الأول</span><span class="en">Start Part 1</span></a>'
                '<a class="chip" href="part2.html"><span class="ar">ابدأ الجزء الثاني</span><span class="en">Start Part 2</span></a>'
                '<a class="chip" href="membership.html"><span class="ar">طريق العضوية</span><span class="en">The membership path</span></a>'
                '<a class="chip" href="plan.html"><span class="ar">خطة مذاكرة ١٠ أسابيع</span><span class="en">10-week study plan</span></a>'
                '<a class="chip" href="exams.html"><span class="ar">بنية الامتحان</span><span class="en">Exam structure</span></a></div>')
    body.append('<section class="sec"><h2><span class="ar">الجزءان</span><span class="en">The two parts</span></h2><div class="grid">')
    for p in PARTS:
        body.append(card('الجزء %d' % p['n'], 'Part %d' % p['n'], 'part%d.html' % p['n'],
                         p['ar'].split(': ', 1)[1], p['en'].split(': ', 1)[1]))
    if pub >= total:
        body.append('</div><p class="fine"><span class="ar">%s موضوعًا في المنهج، وكلها منشورة الآن.</span><span class="en">%d topics in the outline, all published now.</span></p></section>' % (ad(total), total))
    else:
        body.append('</div><p class="fine"><span class="ar">%s موضوعًا في المنهج · %s منشور حتى الآن، والباقي بيتنزّل على دفعات.</span><span class="en">%d topics in the outline · %d published so far, the rest arriving in batches.</span></p></section>' % (ad(total), ad(pub), total, pub))
    body.append('<section class="sec"><h2><span class="ar">كل موضوع فيه إيه</span><span class="en">What every topic contains</span></h2><div class="grid">')
    for a, e, d_ar, d_en in [
        ('شجرة الفهم', 'Understanding tree', 'خريطة الموضوع كاملة قبل أي تفصيل', 'The whole topic mapped before the detail'),
        ('الفكرة ببساطة', 'The idea', 'لماذا يهم الموضوع ومن أين يبدأ الحل', 'Why it matters and where the answer starts'),
        ('التفاصيل بند بند', 'Detail by detail', 'كل بند في المنهج مشروح ومربوط بالمعيار', 'Every syllabus item explained against the standards'),
        ('التطبيق المهني', 'Professional application', 'كيف تُطبَّق فعليًا داخل المهمة أو الوظيفة', 'How it is applied inside a real engagement'),
        ('حالة عملية موسّعة', 'Practice case', 'سيناريو كامل بالأرقام والقرارات', 'A full scenario with numbers and decisions'),
        ('نقاط للحفظ وأخطاء', 'Memory and mistakes', 'أهم ما يُحفظ وأكثر ما يُخطئ فيه الدارسون', 'What to memorise and where candidates slip'),
        ('أسئلة بإجابات', 'Questions', 'اختيار من متعدد بإجابات مشروحة', 'Multiple choice with explained answers'),
        ('ملخص وقواعد وPDF', 'Summary, rules, PDF', 'ملخص الفصل وقواعده وملف تحميل', 'Chapter summary, rules and a download')]:
        body.append(card(a, e, '#', d_ar, d_en))
    body.append('</div></section>')
    body.append('<section class="sec"><h2><span class="ar">بنية الامتحانات</span><span class="en">Exam structure</span></h2>'
                '<div class="ar"><ul><li>مستويان: المتوسط بخمس مواد، والنهائي بخمس مواد، أي عشرة امتحانات في المسار الكامل.</li>'
                '<li>المسار المعتاد يستغرق من ثلاث إلى أربع سنوات، ويشمل عقد تدريب لمدة ثلاث سنوات تحت عضو بالجمعية.</li>'
                '<li>الرسوم ومواعيد الامتحانات والنماذج الرسمية تُراجع من موقع الجمعية esaa.org.eg؛ لا ننشر أرقامًا رسمية من عندنا.</li>'
                '<li>صفحة <a href="membership.html">طريق العضوية</a> تشرح الشروط والإعفاءات وميزة العضوية.</li></ul></div>'
                '<div class="en"><ul><li>Two levels: five subjects at intermediate and five at final, ten exams across the full path.</li>'
                '<li>The usual path takes three to four years and includes a three-year training contract under a Society member.</li>'
                '<li>Fees, exam dates and official formats are checked on the Society site esaa.org.eg; we publish no official figures of our own.</li>'
                '<li>The <a href="membership.html">membership path</a> page explains conditions, exemptions and the benefit of membership.</li></ul></div>'
                '<p class="fine"><span class="ar">المصدر: موقع الجمعية المصرية للمحاسبين والمراجعين esaa.org.eg — راجع الأرقام والمواعيد السارية هناك.</span>'
                '<span class="en">Source: the Egyptian Society of Accountants and Auditors site esaa.org.eg; check current figures and dates there.</span></p></section>')
    body.append('<section class="sec"><h2><span class="ar">منهجية المحتوى</span><span class="en">How the content is written</span></h2>'
                '<div class="ar"><p>كل موضوع مكتوب من الصفر: الشرح والحالات والأسئلة من تأليفنا، مبنية على المهارات التي تغطيها مواد الجمعية وعلى المعرفة المهنية المتعارف عليها. لا ننسخ نصوصًا من كتب الجمعية أو أي كتاب محمي، ولا نعيد نشر أسئلة امتحانات سابقة.</p></div>'
                '<div class="en"><p>Every topic is written from scratch: explanations, cases and questions are ours, built on the skills the Society subjects cover and standard professional knowledge. We do not reproduce the Society books or any copyrighted text, and we do not republish past exam questions.</p></div></section>')
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(
        B.page('إتقان ESAA — شهادة الجمعية المصرية للمحاسبين والمراجعين بالعربي', 'شرح مفصّل لمواد المستويين المتوسط والنهائي في شهادة ESAA: حالات عملية، أسئلة مشروحة، ملخصات وPDF، وطريق العضوية. محتوى أصلي بالكامل.', SITE + '/', ''.join(body)))
    print('index.html')

def gen_part(p):
    body = []
    body.append('<div class="crumb"><span class="ar">الجزء %d</span><span class="en">Part %d</span></div>' % (p['n'], p['n']))
    body.append('<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(p['ar'].split(': ',1)[1]), esc(p['en'].split(': ',1)[1])))
    body.append('<p class="sub"><span class="ar">مواد الجزء الخمس، وكل موضوع بصفحة كاملة فيها شجرة الفهم وعشرة أقسام وأسئلة وملف PDF.</span><span class="en">The part’s five subjects, each topic on its own page with the understanding tree, ten sections, questions and a PDF.</span></p>')
    for s in p['sections']:
        _pct = s.get('pct') or ''
        _suffix_ar = (' — ' + _pct + '%') if _pct and _pct != '—' else ''
        body.append('<section class="sec"><h2><span class="ar">%s. %s%s</span><span class="en">%s. %s%s</span></h2>' % (s['k'], esc(s['ar']), _suffix_ar, s['k'], esc(s['en']), _suffix_ar))
        rows = []
        for slug, ta, te in s['topics']:
            if published(slug):
                rows.append('<tr><td><a href="%s.html"><span class="ar">%s</span><span class="en">%s</span></a></td><td style="white-space:nowrap"><a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener">PDF</a></td></tr>' % (slug, esc(ta), esc(te), slug))
            else:
                rows.append('<tr><td><span class="ar">%s</span><span class="en">%s</span></td><td><span class="muted" style="font-size:13px"><span class="ar">قيد الإعداد</span><span class="en">In progress</span></span></td></tr>' % (esc(ta), esc(te)))
        body.append('<div class="tw"><table><thead><tr><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th>PDF</th></tr></thead><tbody>%s</tbody></table></div></section>' % ''.join(rows))
    open(os.path.join(ROOT, 'part%d.html' % p['n']), 'w', encoding='utf-8').write(
        B.page('%s — إتقان ESAA' % p['ar'], p['en'], '%s/part%d.html' % (SITE, p['n']), ''.join(body)))
    print('part%d.html' % p['n'])

def gen_plan():
    weeks = [
        ('١', 'الجزء ١ · أ', 'المحاسبة المالية: القوائم والإطار', 'es1-01'),
        ('٢', 'الجزء ١ · ب', 'المحاسبة الإدارية: التكاليف والقرار', 'es1-02'),
        ('٣', 'الجزء ١ · ج', 'محاسبة التكاليف: الأنظمة والتخصيص', 'es1-03'),
        ('٤', 'الجزء ١ · د', 'الضرائب: الوعاء والالتزام', 'es1-04'),
        ('٥', 'الجزء ١ · هـ', 'القانون التجاري: العقود والشركات', 'es1-05'),
        ('٦', 'الجزء ٢ · أ', 'التقارير المالية المتقدمة: التوحيد والأدوات', 'es2-01'),
        ('٧', 'الجزء ٢ · ب', 'المراجعة: المخاطر والأدلة والتقرير', 'es2-02'),
        ('٨', 'الجزء ٢ · ج', 'قرارات الإدارة والموازنات والأداء', 'es2-03'),
        ('٩', 'الجزء ٢ · د', 'الضرائب المتقدمة: الكيانات والتخطيط', 'es2-04'),
        ('١٠', 'الجزء ٢ · هـ', 'قانون الشركات والأوراق المالية + مراجعة نهائية', 'es2-05'),
    ]
    rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (w[0], w[1], esc(w[2]), ('<a href="%s.html">صفحة الموضوع</a>' % w[3]) if published(w[3]) else '—') for w in weeks)
    body = ['<h1><span class="ar">خطة مذاكرة ١٠ أسابيع</span><span class="en">A 10-week study plan</span></h1>',
            '<p class="sub"><span class="ar">موضوع واحد كل أسبوع: خمسة أسابيع للمستوى المتوسط وخمسة للنهائي. عدّل الإيقاع حسب وقتك، لكن لا تنقل أسبوعًا كاملًا بدون حل أسئلة.</span>'
            '<span class="en">One topic a week: five weeks for the intermediate level and five for the final. Adjust the pace, but never move a week without working questions.</span></p>',
            '<section class="sec"><h2><span class="ar">الجدول</span><span class="en">The schedule</span></h2><div class="tw"><table><thead><tr><th><span class="ar">الأسبوع</span><span class="en">Week</span></th><th><span class="ar">النطاق</span><span class="en">Scope</span></th><th><span class="ar">الموضوع</span><span class="en">Topic</span></th><th><span class="ar">الرابط</span><span class="en">Link</span></th></tr></thead><tbody>%s</tbody></table></div></section>' % rows,
            '<section class="sec"><h2><span class="ar">قواعد تسريع الخطة</span><span class="en">Rules that make the plan work</span></h2><div class="ar"><ul>'
            '<li>كل أسبوع: اقرأ الموضوع ثم حل أسئلته قبل ما تفتح الإجابة.</li>'
            '<li>سجّل كل سؤال غلط في ورقة واحدة، وراجعها قبل الأسبوع الجديد.</li>'
            '<li>حمّل ملف PDF للموضوع وذاكر منه بعيدًا عن الشاشة عند الحاجة.</li>'
            '<li>في الأسبوع العاشر حل امتحانًا كاملًا بالوقت لكل مادة تقدم لها.</li>'
            '<li>الشكل الرسمي لكل مادة (عدد الأسئلة والزمن والدرجة) يُراجع من موقع الجمعية esaa.org.eg.</li></ul></div>'
            '<div class="en"><ul><li>Each week: read the topic, then answer its questions before opening the answers.</li>'
            '<li>Keep one sheet of every question you got wrong and review it before the next week.</li>'
            '<li>Download the topic PDF and study from it away from the screen when that helps.</li>'
            '<li>In week 10 sit a full timed mock for each subject you are sitting.</li>'
            '<li>The official format of each subject (question count, time, pass mark) is checked on the Society site esaa.org.eg.</li></ul></div></section>']
    open(os.path.join(ROOT, 'plan.html'), 'w', encoding='utf-8').write(
        B.page('خطة مذاكرة ESAA — ١٠ أسابيع', 'A 10-week ESAA study plan across the intermediate and final levels.', SITE + '/plan.html', ''.join(body)))
    print('plan.html')

def gen_exams():
    body = ['<h1><span class="ar">بنية امتحان ESAA والاستعداد له</span><span class="en">The ESAA exam: structure and how to prepare</span></h1>',
            '<p class="sub"><span class="ar">مستويان، خمس مواد في كل مستوى، وامتحان مستقل لكل مادة. ما يلي طريقة الاستعداد، والأرقام الرسمية تُراجع من موقع الجمعية.</span>'
            '<span class="en">Two levels, five subjects in each, and a separate exam for every subject. Below is how to prepare; the official figures are checked on the Society site.</span></p>',
            '<section class="sec"><h2><span class="ar">الشكل العام</span><span class="en">The general shape</span></h2><div class="tw"><table><thead><tr><th><span class="ar">المستوى</span><span class="en">Level</span></th><th><span class="ar">المواد</span><span class="en">Subjects</span></th><th><span class="ar">طريقة التقييم</span><span class="en">Assessment</span></th></tr></thead><tbody>'
            '<tr><td><span class="ar">المتوسط</span><span class="en">Intermediate</span></td><td><span class="ar">خمس مواد: محاسبة مالية، محاسبة إدارية، تكاليف، ضرائب، قانون تجاري</span><span class="en">Five subjects: financial accounting, management accounting, cost accounting, taxation, commercial law</span></td><td><span class="ar">امتحان لكل مادة على حدة</span><span class="en">One exam per subject</span></td></tr>'
            '<tr><td><span class="ar">النهائي</span><span class="en">Final</span></td><td><span class="ar">خمس مواد: تقارير متقدمة، مراجعة، قرارات إدارة، ضرائب متقدمة، قانون شركات وأوراق مالية</span><span class="en">Five subjects: advanced reporting, auditing, management decisions, advanced tax, companies and securities law</span></td><td><span class="ar">امتحان لكل مادة على حدة</span><span class="en">One exam per subject</span></td></tr>'
            '</tbody></table></div><p class="fine"><span class="ar">عدد الأسئلة والزمن والدرجة ورسوم كل مادة تُراجع من موقع الجمعية الرسمي esaa.org.eg؛ لا ننشر أرقامًا رسمية من عندنا.</span>'
            '<span class="en">Question count, time, pass mark and fees for each subject are checked on the official Society site esaa.org.eg; we publish no official figures of our own.</span></p></section>',
            '<section class="sec"><h2><span class="ar">كيف تستعد لمادة كاملة</span><span class="en">How to prepare one subject</span></h2><div class="ar"><ul>'
            '<li>ابدأ بشجرة الفهم في أول صفحة الموضوع: تعرف خريطة المادة قبل أي تفصيل.</li>'
            '<li>اقرأ «التفاصيل بند بند» مع المعادلات، ثم حل الحالة العملية بالأرقام بنفسك قبل النظر للحل.</li>'
            '<li>حل أسئلة الموضوع كلها، وسجّل كل خطأ وسببه لا الإجابة فقط.</li>'
            '<li>راجع «نقاط الحفظ وأخطاء شائعة» في الليلة السابقة للامتحان، فهي أسرع مراجعة.</li>'
            '<li>اطبع ملف PDF للموضوع وذاكر منه في مكان بلا مقاطعات.</li></ul></div>'
            '<div class="en"><ul><li>Start from the understanding tree on the topic page: the map before any detail.</li>'
            '<li>Read the detail-by-detail section with the formulas, then work the numeric case yourself before looking at the solution.</li>'
            '<li>Answer every question in the topic, and record each mistake with its cause, not just the right answer.</li>'
            '<li>Review the memory notes and common errors the night before the exam; it is the fastest revision.</li>'
            '<li>Print the topic PDF and study from it somewhere you will not be interrupted.</li></ul></div></section>',
            '<section class="sec"><h2><span class="ar">في يوم الامتحان</span><span class="en">On exam day</span></h2><div class="ar"><ul>'
            '<li>اقرأ المطلوب في السؤال قبل الأرقام، ثم حدد المعطيات الناقصة.</li>'
            '<li>في الأسئلة الحسابية اكتب المعادلة أولًا ثم عوّض؛ هذا يقلل الخطأ ويسرّع المراجعة.</li>'
            '<li>أي سؤال يأخذ وقتًا أطول من المتوقع يُعلَّم ويُرجع له في الآخر.</li>'
            '<li>لا تترك سؤالًا فارغًا؛ الاستبعاد المنطقي يرفع احتمال الإجابة الصحيحة.</li></ul></div>'
            '<div class="en"><ul><li>Read what the question asks before the numbers, then identify the missing data.</li>'
            '<li>For calculations write the formula first, then substitute; it reduces errors and speeds review.</li>'
            '<li>Flag anything taking longer than expected and return to it at the end.</li>'
            '<li>Never leave a blank; elimination raises the chance of a correct answer.</li></ul></div></section>']
    open(os.path.join(ROOT, 'exams.html'), 'w', encoding='utf-8').write(
        B.page('امتحان ESAA: البنية والاستعداد — إتقان ESAA', 'ESAA exam structure across the intermediate and final levels, and how to prepare each subject.', SITE + '/exams.html', ''.join(body)))
    print('exams.html')

def gen_misc():
    logo = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b3b5b"/>'
            '<path d="M32 12l14 6v12c0 10-6 18-14 22-8-4-14-12-14-22V18z" fill="#14b8a6"/>'
            '<path d="M25 33l5 5 10-11" fill="none" stroke="#f6b73c" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    open(os.path.join(ROOT, 'assets', 'logo.svg'), 'w', encoding='utf-8').write(logo)
    open(os.path.join(ROOT, 'CNAME'), 'w').write('esaa.itqan-ifrs.com\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    urls = ['/', '/part1.html', '/part2.html', '/membership.html', '/plan.html', '/exams.html', '/coverage.html']
    for p in PARTS:
        for s in p['sections']:
            for t in s['topics']:
                if published(t[0]): urls.append('/%s.html' % t[0])
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append('  <url><loc>%s%s</loc><changefreq>weekly</changefreq><priority>%s</priority></url>' % (SITE, u, '1.0' if u == '/' else '0.8'))
    sm.append('</urlset>')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(sm))
    b404 = ['<h1><span class="ar">الصفحة غير موجودة</span><span class="en">Page not found</span></h1>',
            '<p><a href="index.html"><span class="ar">ارجع للصفحة الرئيسية</span><span class="en">Back to the home page</span></a></p>']
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(
        B.page('404 — إتقان ESAA', 'Page not found', SITE + '/', ''.join(b404)))
    print('misc ok')

if __name__ == '__main__':
    gen_index()
    for p in PARTS: gen_part(p)
    gen_plan(); gen_exams(); gen_misc()
