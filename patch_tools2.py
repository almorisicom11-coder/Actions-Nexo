import json, re

s = open('index.html', encoding='utf-8').read()
if 'tools/image-editor.html' in s:
    print('already added')
    raise SystemExit

def p(i, title, cat, label, icon, desc, feats, tech, url):
    return {'id': i, 'featured': False, 'title': title, 'category': cat, 'categoryLabel': label,
            'icon': icon, 'desc': desc, 'features': feats, 'tech': tech, 'demoUrl': url}

NEW = [
    p(112, 'محرر الصور', 'tools', 'أدوات ذكية', '🖼️',
      'عدّل صورك داخل المتصفح: سطوع وتباين وتشبع وتدرج رمادي، مع تدوير وقلب وتنزيل النتيجة PNG.',
      ['أربعة مرشحات بمنزلقات', 'تدوير وقلب', 'تنزيل PNG', 'خصوصية كاملة: لا يُرفع أي ملف'],
      ['HTML5 Canvas', 'JavaScript'], 'tools/image-editor.html'),
    p(113, 'Code Lab', 'tools', 'أدوات ذكية', '💻',
      'مختبر أكواد صغير: اكتب HTML وCSS وJavaScript وشاهد النتيجة فورًا في إطار معزول مع حفظ في المتصفح.',
      ['معاينة فورية', 'تشغيل معزول (sandbox)', 'حفظ المحتوى في المتصفح'],
      ['HTML', 'CSS', 'JavaScript'], 'tools/code-lab.html'),
    p(114, 'رافع الملفات', 'tools', 'أدوات ذكية', '📤',
      'اسحب ملفاتك أو اخترها لفحص النوع والحجم ومعاينة الصور، كل ذلك داخل المتصفح دون رفع لأي خادم.',
      ['سحب وإفلات', 'فحص النوع والحجم', 'معاينة الصور'],
      ['File API', 'Drag & Drop', 'JavaScript'], 'tools/uploader.html'),
    p(115, 'مدير التخزين المحلي', 'tools', 'أدوات ذكية', '🗄️',
      'أضف وعدّل واحذف بيانات المفتاح والقيمة في متصفحك، مع تصدير واستيراد بصيغة JSON.',
      ['إضافة وتعديل وحذف', 'تصدير JSON', 'استيراد JSON آمن'],
      ['localStorage', 'JSON', 'JavaScript'], 'tools/storage.html'),
    p(116, 'أعياد الميلاد والمناسبات', 'web', 'تطبيقات ويب', '🎁',
      'سجّل أعياد الميلاد والمناسبات وشاهد كم يوم يتبقى على كل منها بترتيب الأقرب أولًا.',
      ['ترتيب حسب الأقرب', 'عمر الشخص القادم', 'حفظ محلي في المتصفح'],
      ['JavaScript', 'Date API', 'localStorage'], 'tools/birthdays.html'),
]

m = re.search(r'const DEFAULT_PROJECTS = \[.*?\n\];', s, re.S)
assert m, 'DEFAULT_PROJECTS not found'
block = m.group(0)
add = ',\n'.join('    ' + json.dumps(x, ensure_ascii=False) for x in NEW)
s = s[:m.start()] + block[:-3] + ',\n' + add + '\n];' + s[m.end():]
open('index.html', 'w', encoding='utf-8').write(s)
print('OK')
