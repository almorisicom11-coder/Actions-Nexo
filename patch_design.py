s = open('index.html', encoding='utf-8').read()

def rep(old, new):
    global s
    assert s.count(old) >= 1, old[:40]
    s = s.replace(old, new)

for i in range(1, 8):
    rep("{ id: 't%d'," % i, "{ id: 't%d', image: 'img/t%d.png'," % (i, i))
rep('parsed.pv === 3', 'parsed.pv === 4')
rep('pv: 3,', 'pv: 4,')
rep('class="w-full h-36 sm:h-44 object-cover" />', 'class="w-full h-52 sm:h-60 object-contain p-3 tpl-img" />')

css = r'''<style id="apple-look">
body{background:#f5f5f7!important;color:#1d1d1f}
header.sticky{background:rgba(245,245,247,.8)!important;backdrop-filter:saturate(180%) blur(20px)}
main>section:first-child{background:#fff!important;background-image:none!important;text-align:center;align-items:center!important;justify-content:center!important;padding:56px 20px!important;border-radius:18px!important;box-shadow:none!important}
main>section:first-child *{color:#1d1d1f!important}
main>section:first-child h2{font-weight:600!important;font-size:clamp(30px,6vw,48px)!important;line-height:1.25!important}
main>section:first-child .bg-white\/10,main>section:first-child .bg-white\/15{background:#f5f5f7!important;border-color:#e0e0e0!important}
#products-grid article{border:0!important;border-radius:18px!important;perspective:900px;transition:transform .35s,box-shadow .35s}
#products-grid article:hover{transform:translateY(-6px);box-shadow:3px 5px 30px rgba(0,0,0,.22)}
.tpl-img{background:#f5f5f7;transition:transform .5s;transform-style:preserve-3d;box-shadow:0 8px 24px rgba(0,0,0,.14);border-radius:10px}
#products-grid article:hover .tpl-img{transform:rotateY(-14deg) rotateX(4deg) scale(1.04)}
[data-add],#open-cart-btn,#checkout-form button[type=submit]{background:#0066cc!important;border-radius:999px!important}
[data-add]:hover,#open-cart-btn:hover{background:#0071e3!important}
#category-tabs button{border-radius:999px!important}
:focus-visible{outline:2px solid #0071e3;outline-offset:2px}
@media (prefers-reduced-motion:reduce){#products-grid article,.tpl-img{transition:none!important;transform:none!important}}
</style>
</head>'''
rep('</head>', css)

open('index.html', 'w', encoding='utf-8').write(s)
print('OK')
