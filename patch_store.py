import re
s = open('index.html', encoding='utf-8').read()

def strict(pat, new):
    global s
    s, n = re.subn(pat, lambda m: new, s, count=1, flags=re.S)
    assert n == 1, pat[:40]

def soft(old, new):
    global s
    if old in s:
        s = s.replace(old, new)
    else:
        print('skip:', old[:30])

strict(r"const CATEGORIES = \[.*?\];", """const CATEGORIES = [
      { id: 'all', name: 'الكل', icon: '🛍️' },
      { id: 'food', name: 'مطاعم', icon: '🍽️' },
      { id: 'social', name: 'تواصل اجتماعي', icon: '📱' },
      { id: 'plan', name: 'تخطيط', icon: '🗓️' }
    ];""")

strict(r"const DEFAULT_PRODUCTS = \[.*?\n    \];", """const DEFAULT_PRODUCTS = [
      { id: 't1', name: 'قالب منيو المطعم', category: 'food', price: 3000, oldPrice: 0, emoji: '🍽️', bg: 'from-indigo-100 to-slate-100', desc: 'قائمة طعام أنيقة بحجم A4، تعدّل أصنافها وأسعارها في Canva.' },
      { id: 't2', name: 'قالب بطاقة الولاء', category: 'food', price: 1500, oldPrice: 0, emoji: '💳', bg: 'from-rose-100 to-orange-50', desc: 'بطاقة أختام تشجع زبون المقهى أو المطعم على العودة.' },
      { id: 't3', name: 'قالب عرض نهاية الأسبوع', category: 'social', price: 2000, oldPrice: 0, emoji: '🏷️', bg: 'from-amber-100 to-orange-50', desc: 'منشور إنستغرام مربع للخصومات والعروض.' },
      { id: 't4', name: 'قالب «نبحث عن موظف»', category: 'social', price: 1500, oldPrice: 0, emoji: '👥', bg: 'from-violet-100 to-purple-50', desc: 'منشور توظيف واضح للمحلات والمطاعم.' },
      { id: 't5', name: 'قالب ستوري «وصل حديثاً»', category: 'social', price: 2000, oldPrice: 0, emoji: '📱', bg: 'from-teal-100 to-emerald-50', desc: 'ستوري رأسي للمنتجات والأطباق الجديدة.' },
      { id: 't6', name: 'قالب خطة المحتوى الأسبوعية', category: 'plan', price: 2500, oldPrice: 0, emoji: '🗓️', bg: 'from-sky-100 to-cyan-50', desc: 'جدول سبعة أيام لترتيب أفكار منشوراتك ومواعيدها.' },
      { id: 't7', name: 'قالب قائمة أسعار الصالون', category: 'plan', price: 2500, oldPrice: 0, emoji: '💈', bg: 'from-slate-200 to-zinc-100', desc: 'قائمة خدمات وأسعار بسيطة لصالونات التجميل والحلاقة.' }
    ];""")

strict(r"products: Array\.isArray\(parsed\.products\) \? parsed\.products", "products: Array.isArray(parsed.products) && parsed.pv === 3 ? parsed.products")
strict(r"JSON\.stringify\(\{(\s+)products: state\.products,", "JSON.stringify({\n          pv: 3,\n          products: state.products,")

strict(r'<label[^>]*>\s*<input type="radio" name="payment-method" value="cod".*?</label>', "")
strict(r'value="wallet" class="accent-teal-700"', 'value="wallet" checked class="accent-teal-700"')
strict(r'id="wallet-details-box" class="hidden ', 'id="wallet-details-box" class="')

soft('<title>متجر Nexo | تسوق إلكتروني</title>', '<title>متجر Nexo | قوالب رقمية</title>')
soft('شحن سريع لجميع المدن • الدفع عند الاستلام أو عبر المحافظ المحلية •', 'تسليم فوري عبر واتساب • الدفع عبر المحافظ المحلية •')
soft('متجرك اليومي للعناية والمنزل', 'قوالب رقمية جاهزة للمحلات والمطاعم')
soft('كل ما تحتاجه للبشرة، الشعر، الأناقة، والمنزل في مكان واحد', 'قوالب عربية جاهزة لمحلك أو مطعمك')
soft('اختر منتجاتك، طبّق كود الخصم، وأتمم طلبك بسهولة بالدفع عند الاستلام أو عبر المحافظ المحلية.', 'اختر قالبك وادفع عبر محفظتك، ويصلك رابط القالب على واتساب بعد تأكيد الدفع. عدّله من هاتفك في Canva.')
soft('💵 دفع عند الاستلام', '⚡ تسليم عبر واتساب')
soft('<h3 class="font-bold text-sm text-slate-900">الدفع عند الاستلام</h3>', '<h3 class="font-bold text-sm text-slate-900">تسليم سريع</h3>')
soft('اطلب الآن وادفع نقداً عند استلام طلبك والتأكد منه.', 'بعد تأكيد الدفع يصلك رابط القالب على واتساب.')
soft('💵</div>', '⚡</div>')
soft('id="co-city" type="text" required placeholder="المدينة والعنوان التفصيلي"', 'id="co-city" type="text" placeholder="المدينة (اختياري)"')
soft('<div>نوفر طريقتين للدفع:</div><div>• <strong>الدفع عند الاستلام</strong> نقداً عند وصول الطلب.</div>', '<div>طرق الدفع:</div>')

open('index.html', 'w', encoding='utf-8').write(s)
print('OK')
