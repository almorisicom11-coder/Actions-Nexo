import json, re

s = open('index.html', encoding='utf-8').read()
if 'tools/structure.html' in s:
    print('already added')
    raise SystemExit

def p(i, title, cat, label, icon, desc, feats, tech, url):
    return {'id': i, 'featured': False, 'title': title, 'category': cat, 'categoryLabel': label,
            'icon': icon, 'desc': desc, 'features': feats, 'tech': tech, 'demoUrl': url}

NEW = [
    p(117, 'مستكشف هيكل المشاريع', 'tools', 'أدوات ذكية', '📂',
      'اختر مجلد مشروعك لتعرض شجرة ملفاته ومجلداته مع الأحجام، وانسخ الهيكل كنص. لا تُقرأ محتويات الملفات ولا تُرفع.',
      ['شجرة قابلة للطي', 'إحصائيات الملفات والمجلدات والحجم', 'نسخ الهيكل كنص'],
      ['File API', 'JavaScript'], 'tools/structure.html'),
    p(118, 'خمّن الرقم', 'web', 'تطبيقات ويب', '🎯',
      'لعبة تخمين رقم من 1 إلى 100 بسبع محاولات مع تلميحات وتسجيل أفضل نتيجة.',
      ['تلميحات أكبر وأصغر', 'سجل التخمينات', 'أفضل نتيجة محفوظة في متصفحك'],
      ['JavaScript', 'localStorage'], 'tools/guess.html'),
    p(119, 'مولّد كلمات المرور', 'tools', 'أدوات ذكية', '🔐',
      'ولّد كلمات مرور قوية بمولّد عشوائي آمن داخل متصفحك، مع تحكم بالطول ونوع المحارف وتقدير للقوة.',
      ['طول من 8 إلى 64', 'أنواع محارف قابلة للاختيار', 'لا تُحفظ ولا تُرسل'],
      ['Web Crypto API', 'JavaScript'], 'tools/password.html'),
    p(120, 'مؤقّت التركيز', 'tools', 'أدوات ذكية', '⏱️',
      'مؤقّت بومودورو: جلسات تركيز مدتها 25 دقيقة مع استراحات قصيرة وطويلة وتنبيه صوتي.',
      ['ثلاثة أوضاع', 'يظهر الوقت في عنوان التبويب', 'تنبيه عند انتهاء الوقت'],
      ['JavaScript', 'Web Audio'], 'tools/pomodoro.html'),
]

m = re.search(r'const DEFAULT_PROJECTS = \[.*?\n\];', s, re.S)
assert m, 'DEFAULT_PROJECTS not found'
block = m.group(0)
add = ',\n'.join('    ' + json.dumps(x, ensure_ascii=False) for x in NEW)
s = s[:m.start()] + block[:-3] + ',\n' + add + '\n];' + s[m.end():]
open('index.html', 'w', encoding='utf-8').write(s)
print('OK')
