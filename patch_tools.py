import json, re

s = open('index.html', encoding='utf-8').read()
if 'tools/age.html' in s:
    print('already added')
    raise SystemExit

def p(i, title, cat, label, icon, desc, feats, tech, url):
    return {'id': i, 'featured': False, 'title': title, 'category': cat, 'categoryLabel': label,
            'icon': icon, 'desc': desc, 'features': feats, 'tech': tech, 'demoUrl': url}

NEW = [
    p(107, 'حاسبة العمر', 'tools', 'أدوات ذكية', '🎂',
      'أداة تحسب عمرك بالسنة والشهر واليوم، وتعرض إجمالي الأيام والأسابيع وموعد ميلادك القادم.',
      ['عمرك بالتفصيل', 'إجمالي الأيام والأسابيع', 'الأيام المتبقية على ميلادك'],
      ['JavaScript', 'Date API', 'Responsive UI'], 'tools/age.html'),
    p(108, 'مولّد الألوان', 'tools', 'أدوات ذكية', '🎨',
      'ولّد لوحات ألوان متناسقة بنقرة، ثبّت ما يعجبك، وانسخ أكواد HEX مباشرة.',
      ['لوحة من خمسة ألوان', 'تثبيت الألوان المفضلة', 'نسخ الكود بنقرة'],
      ['JavaScript', 'HSL', 'Clipboard API'], 'tools/colors.html'),
    p(109, 'إدارة الروابط', 'tools', 'أدوات ذكية', '🔖',
      'احفظ روابطك المهمة وابحث فيها بسرعة. تُخزَّن في متصفحك فقط دون رفعها لأي خادم.',
      ['حفظ وحذف وبحث فوري', 'قبول روابط http وhttps فقط', 'خصوصية كاملة على جهازك'],
      ['JavaScript', 'localStorage'], 'tools/links.html'),
    p(110, 'لعبة الذاكرة', 'web', 'تطبيقات ويب', '🧠',
      'لعبة بطاقات ممتعة: اكشف الأزواج المتطابقة بأقل عدد من المحاولات.',
      ['ستة عشر بطاقة', 'عدّاد المحاولات', 'تعمل على الهاتف'],
      ['HTML5', 'JavaScript', 'CSS Grid'], 'tools/memory.html'),
    p(111, 'اختبار سريع', 'web', 'تطبيقات ويب', '📝',
      'ستة أسئلة في التقنية والمعلومات العامة مع تصحيح فوري ونتيجة نهائية.',
      ['تصحيح فوري للإجابات', 'نتيجة نهائية', 'إعادة الاختبار'],
      ['HTML5', 'JavaScript'], 'tools/quiz.html'),
]

m = re.search(r'const DEFAULT_PROJECTS = \[.*?\n\];', s, re.S)
assert m, 'DEFAULT_PROJECTS not found'
block = m.group(0)
add = ',\n'.join('    ' + json.dumps(x, ensure_ascii=False) for x in NEW)
s = s[:m.start()] + block[:-3] + ',\n' + add + '\n];' + s[m.end():]
open('index.html', 'w', encoding='utf-8').write(s)
print('OK')
