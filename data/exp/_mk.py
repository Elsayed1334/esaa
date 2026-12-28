# -*- coding: utf-8 -*-
import json, os
CR = "المستوى المتوسط · المراجعة"; CE = "Intermediate level · Auditing"
CH = [["الفكرة ببساطة","The idea"],["التفصيل","The detail"],["مثال رقمي","Worked example"],["نقاط للحفظ","Memory points"]]
SRC = "منهج ESAA الرسمي — المستوى المتوسط، مادة المراجعة، البند %s: «%s». الشرح والأمثلة والأسئلة من تأليفنا. نصوص معايير المراجعة تُقرأ من مصدرها الرسمي: https://www.iaasb.org/"
SRCE = "Official ESAA syllabus, intermediate level, auditing, item %s: %s. Explanations, examples and questions are ours. Auditing standard texts are read from their official source: https://www.iaasb.org/"
def page(slug, t_ar, sub_ar, t_en, sub_en, tree_ar, tree_en, mcq_ar, mcq_en, sections, item_ar, item_en, chips=None):
    data = {"crumb_ar":CR,"crumb_en":CE,"chips":chips or CH,"sections":sections,
            "ar":{"title":t_ar,"sub":sub_ar,"tree":tree_ar,"mcq":mcq_ar},
            "en":{"title":t_en,"sub":sub_en,"tree":tree_en,"mcq":mcq_en},
            "source_ar":SRC % (item_ar[0], item_ar[1]), "source_en":SRCE % (item_en[0], item_en[1]), "slug":slug}
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), slug + '.json')
    json.dump(data, open(p,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
    print('written', p, os.path.getsize(p), 'mcq', len(mcq_ar), len(mcq_en), 'secs', len(sections))
