"""Builds ThankGod Properties redesign: local preview HTML + Elementor JSON per page."""
import json, random, string, os, html, urllib.parse

OUT = os.path.dirname(os.path.abspath(__file__))
U = 'https://thankgodproperties.com/wp-content/uploads/2026/12/'
LOGO = 'https://thankgodproperties.com/wp-content/uploads/2025/01/cropped-new-Logo.png'  # Media Library ID 1386 = Astra site logo
SITE = 'https://thankgodproperties.com'
WA = '2349036573256'
PH1, PH2 = '09151145941', '09036573256'
EMAIL = 'info@thankgodproperties.com'
ADDR = '2nd Floor Deo-Gratias Plaza, 26 Psychiatric Hospital Road, beside Christ Embassy Church, Rumuigbo, Port Harcourt'
def img(n): return U + n + '.webp'
def wa(msg): return f'https://wa.me/{WA}?text=' + urllib.parse.quote(msg)

# ---------- icons (Lucide, MIT) ----------
P = {
 'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 'pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 'doc': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="m9 15 2 2 4-4"/>',
 'road': '<path d="M4 19 8 5"/><path d="m16 5 4 14"/><path d="M12 6v2"/><path d="M12 11v2"/><path d="M12 16v2"/>',
 'wallet': '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
 'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 'trend': '<path d="M22 7 13.5 15.5 8.5 10.5 2 17"/><path d="M16 7h6v6"/>',
 'home': '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .71-1.53l7-6a2 2 0 0 1 2.58 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
 'cal': '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
 'eye': '<path d="M2.06 12.35a1 1 0 0 1 0-.7 10.75 10.75 0 0 1 19.88 0 1 1 0 0 1 0 .7 10.75 10.75 0 0 1-19.88 0"/><circle cx="12" cy="12" r="3"/>',
 'key': '<path d="m15.5 7.5 2.3 2.3a1 1 0 0 0 1.4 0l2.1-2.1a1 1 0 0 0 0-1.4L19 4"/><path d="m21 2-9.6 9.6"/><circle cx="7.5" cy="15.5" r="5.5"/>',
 'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
 'mail': '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
 'chat': '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
 'menu': '<path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/>',
 'sprout': '<path d="M7 20h10"/><path d="M10 20c5.5-2.5.8-6.4 3-10"/><path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8z"/><path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z"/>',
 'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 'heart': '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
}
def ic(n, s=''): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{s}>{P[n]}</svg>'
ARROW = ic('arrow')

# ---------- data (from the live site) ----------
LAND = [
 dict(id='campus', name='Campus Layout', loc='Elele, Etche', img='tg-estate-roads-green', alt='tg-plot-subdivision', classic=750000, premium=1500000),
 dict(id='hallel-ext', name='Hallel Estate Extension', loc='Ipo / Abara', img='tg-palm-estate-roads', alt='tg-green-plots-pins', classic=1500000, premium=3000000),
 dict(id='hallel-2', name='Hallel Estate Phase 2', loc='Abara, Etche', img='tg-estate-roads-hills', alt='tg-plots-golden-hills', classic=1300000, premium=2500000),
]
BUILD = [
 dict(id='uptown', name='Uptown Layout', loc='Eliozu', img='tg-white-villa-evening', classic=15000000, premium=30000000),
 dict(id='bryans', name="Bryan's Court", loc='Egbelu, Rumuekini', img='tg-grey-duplex', classic=8000000, premium=15000000),
 dict(id='aviva', name='Aviva Residence', loc='Off East-West Road, Aluu', img='tg-white-duplex-car', classic=9000000, premium=17000000),
 dict(id='imperial', name='Imperial Haven', loc='Aluu Road, Rumuekini', img='tg-black-white-palms', classic=13000000, premium=25000000),
 dict(id='noblewood', name='Noble Wood Residence', loc='Isiokpo', img='tg-navy-white-duplex', classic=2500000, premium=4000000),
 dict(id='crestview', name='Crestview Residence', loc='Igwuruta', img='tg-grey-stone-duplex', classic=6000000, premium=12000000),
]
def naira(v):
    if v >= 1_000_000:
        m = v / 1_000_000
        return f'₦{m:g}M' if m != int(m) else f'₦{int(m)}M'
    return f'₦{v:,}'
def naira_full(v): return f'₦{v:,}'

# ---------- shared pieces ----------
def header(active=''):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ''
        return f'<li><a href="{SITE}{href}"{cur}>{label}</a></li>'
    return f'''<div class="tg tg-header">
<nav class="tg-nav tg-glass" aria-label="Main">
  <a class="tg-nav__logo" href="{SITE}/" aria-label="ThankGod Properties home"><img src="{LOGO}" alt="ThankGod Properties Limited" width="776" height="163"></a>
  <ul class="tg-nav__menu">
    {a('/', 'Home', 'home')}{a('/about-us/', 'About', 'about')}
    <li class="tg-nav__dd"><a href="{SITE}/properties/"{' aria-current="page"' if active in ('properties','land','build') else ''}>Properties</a>
      <ul class="tg-glass">{a('/properties/', 'All properties', 'x')}{a('/land-banking/', 'Land banking', 'land')}{a('/buy-and-build/', 'Buy and build', 'build')}</ul></li>
    {a('/inspection/', 'Inspection', 'inspection')}{a('/contact/', 'Contact', 'contact')}
  </ul>
  <div class="tg-nav__right">
    <a class="tg-btn tg-btn--ghost" href="tel:{PH2}">{ic('phone','')} {PH2}</a>
    <a class="tg-btn tg-btn--navy" href="{SITE}/inspection/">Book inspection {ARROW}</a>
    <button class="tg-nav__toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="tg-mnav">{ic('menu',' width="22" height="22"')}</button>
  </div>
</nav>
<div class="tg-mnav tg-glass" id="tg-mnav">
  <a href="{SITE}/">Home</a><a href="{SITE}/about-us/">About</a><a href="{SITE}/properties/">Properties</a>
  <a class="sub" href="{SITE}/land-banking/">Land banking</a><a class="sub" href="{SITE}/buy-and-build/">Buy and build</a>
  <a href="{SITE}/inspection/">Inspection</a><a href="{SITE}/contact/">Contact</a>
  <a class="tg-btn tg-btn--navy" style="margin-top:8px;justify-content:center;color:#fff" href="{SITE}/inspection/">Book inspection</a>
</div>
</div>'''

GLOBAL_JS = r'''<script>
(function(){if(window.__tg)return;window.__tg=1;
document.addEventListener('click',function(e){var t=e.target.closest('.tg-nav__toggle');if(t){var m=document.getElementById('tg-mnav');var o=m.classList.toggle('is-open');t.setAttribute('aria-expanded',o);}});
function rev(){var els=document.querySelectorAll('.tg-reveal:not(.is-in)');if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('is-in')});return;}
var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('is-in');io.unobserve(x.target);}})},{rootMargin:'0px 0px -8% 0px'});els.forEach(function(e){io.observe(e)});}
function act(){var p=location.pathname.replace(/\/$/,'')||'/';document.querySelectorAll('.tg-nav__menu a').forEach(function(a){try{var u=new URL(a.href).pathname.replace(/\/$/,'')||'/';if(u===p)a.setAttribute('aria-current','page');}catch(e){}});}
if(document.readyState!=='loading'){rev();act();}else document.addEventListener('DOMContentLoaded',function(){rev();act();});
document.addEventListener('click',function(e){var b=e.target.closest('[data-tg-filter]');if(!b)return;var g=b.closest('[data-tg-filters]');var f=b.getAttribute('data-tg-filter');
g.querySelectorAll('[data-tg-filter]').forEach(function(x){x.setAttribute('aria-selected',x===b)});
document.querySelectorAll('[data-tg-cat]').forEach(function(c){c.style.display=(f==='all'||c.getAttribute('data-tg-cat')===f)?'':'none'});});
var q=new URLSearchParams(location.search);if(q.get('loc')||q.get('type')||q.get('budget')){var go=function(){var L=(q.get('loc')||'').toLowerCase(),T=q.get('type')||'',B=(q.get('budget')||'').split('-'),mn=+B[0]||0,mx=B[1]?+B[1]:Infinity,n=0;
var cs=document.querySelectorAll('article[data-tg-cat][data-min]');if(!cs.length)return;cs.forEach(function(c){var ok=(!T||c.dataset.tgCat===T)&&(!L||c.dataset.loc.indexOf(L)>-1)&&(+c.dataset.min<=mx&&+c.dataset.max>=mn);c.style.display=ok?'':'none';if(ok)n++;});
var g=cs[0].parentNode,m=document.getElementById('tg-res');if(!m){m=document.createElement('p');m.id='tg-res';m.className='tg-res';g.parentNode.insertBefore(m,g);}
m.innerHTML=n?('Showing '+n+' estate'+(n>1?'s':'')+' that match your search. <a href="'+location.pathname+'">Show all</a>'):('No estate matches that search yet. <a href="'+location.pathname+'">Show all properties</a> or call 09036573256.');
g.scrollIntoView({behavior:'smooth',block:'start'});};if(document.readyState!=='loading')go();else document.addEventListener('DOMContentLoaded',go);}
})();
</script>'''

def footer():
    return f'''<footer class="tg tg-footer">
<div class="tg-wrap">
 <div class="tg-footer__top">
  <div class="tg-footer__brand">
   <img src="{LOGO}" alt="ThankGod Properties Limited" width="776" height="163">
   <p>Helping families and organizations create predictable, sustainable wealth through strategic real estate investment in Port Harcourt.</p>
   <div class="tg-social">
    <a href="{wa('Hello ThankGod Properties, I would like to know more about your properties.')}" aria-label="Chat on WhatsApp" target="_blank" rel="noopener">{ic('chat')}</a>
    <a href="tel:{PH1}" aria-label="Call {PH1}">{ic('phone')}</a>
    <a href="mailto:{EMAIL}" aria-label="Email us">{ic('mail')}</a>
   </div>
  </div>
  <div><h4>Company</h4><ul><li><a href="{SITE}/">Home</a></li><li><a href="{SITE}/about-us/">About us</a></li><li><a href="{SITE}/inspection/">Book inspection</a></li><li><a href="{SITE}/contact/">Contact</a></li></ul></div>
  <div><h4>Properties</h4><ul><li><a href="{SITE}/properties/">All properties</a></li><li><a href="{SITE}/land-banking/">Land banking</a></li><li><a href="{SITE}/buy-and-build/">Buy and build</a></li><li><a href="{SITE}/training/">Realtor training</a></li></ul></div>
  <div><h4>Visit the office</h4><ul><li>{ADDR}</li><li><a href="tel:{PH1}">{PH1}</a> · <a href="tel:{PH2}">{PH2}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
 </div>
 <div class="tg-footer__big" aria-hidden="true">ThankGod Properties</div>
 <div class="tg-footer__bot"><span>© <span class="tg-year">2026</span> ThankGod Properties Limited. All rights reserved.</span><span>Port Harcourt, Rivers State, Nigeria</span></div>
</div>
</footer>
<script>document.querySelectorAll('.tg-year').forEach(function(e){{e.textContent=new Date().getFullYear()}});</script>'''

def card(e, cat, kind):
    lo = 'From ' + naira(e['classic'])
    msg = f"Hello ThankGod Properties, I'm interested in {e['name']} ({e['loc']}). Please share availability and payment plan."
    return f'''<article class="tg-card tg-reveal" data-tg-cat="{cat}" data-loc="{e['loc'].lower().replace(' / ','/')}" data-min="{e['classic']}" data-max="{e['premium']}">
 <a href="{wa(msg)}" target="_blank" rel="noopener" style="display:contents">
 <div class="tg-card__img"><img src="{img(e['img'])}" alt="{html.escape(e['name'])}, {html.escape(e['loc'])}" loading="lazy" width="736" height="552"><span class="tg-card__tag tg-glass">{kind}</span></div>
 <div class="tg-card__body">
  <h3 class="tg-h3">{html.escape(e['name'])}</h3>
  <p class="tg-card__loc">{ic('pin')} {html.escape(e['loc'])}</p>
  <p style="font-size:14px;color:var(--tg-muted)">Classic {naira_full(e['classic'])} · Premium {naira_full(e['premium'])}</p>
  <div class="tg-card__foot"><span class="tg-price"><small>Plots</small>{lo}</span><span class="tg-arrow" aria-hidden="true">{ARROW}</span></div>
 </div></a>
</article>'''

def tier_card(e, tier, cat, kind):
    price = e[tier]
    msg = f"Hello ThankGod Properties, I'm interested in a {tier.title()} plot at {e['name']} ({e['loc']}) for {naira_full(price)}."
    im = e['img'] if tier == 'premium' or 'alt' not in e else e['alt']
    return f'''<article class="tg-card tg-reveal" data-tg-cat="{cat}">
 <div class="tg-card__img"><img src="{img(im)}" alt="{html.escape(e['name'])}, {tier} plot" loading="lazy" width="736" height="552"><span class="tg-card__tag tg-glass">{tier.title()}</span></div>
 <div class="tg-card__body">
  <h3 class="tg-h3">{html.escape(e['name'])}</h3>
  <p class="tg-card__loc">{ic('pin')} {html.escape(e['loc'])}</p>
  <div class="tg-card__foot"><span class="tg-price"><small>{kind} · {tier}</small>{naira_full(price)}</span>
  <a class="tg-btn tg-btn--navy" style="min-height:44px;padding:0 18px;font-size:14px" href="{wa(msg)}" target="_blank" rel="noopener">Buy now {ARROW}</a></div>
 </div>
</article>'''

def phero(eyebrow, title, lead, image, crumb):
    return f'''<section class="tg tg-phero"><img src="{img(image)}" alt="" fetchpriority="high">
<div class="tg-wrap"><p class="tg-crumbs"><a href="{SITE}/">Home</a> / {crumb}</p><span class="tg-eyebrow">{eyebrow}</span><h1 class="tg-h1" style="max-width:16ch">{title}</h1><p class="tg-lead">{lead}</p></div></section>'''

def cta(title, text, image):
    return f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap"><div class="tg-cta tg-reveal"><img src="{img(image)}" alt="" loading="lazy">
<div class="tg-cta__in"><span class="tg-eyebrow">Free site inspection</span><h2 class="tg-h2">{title}</h2><p>{text}</p>
<div class="tg-hero__ctas"><a class="tg-btn tg-btn--gold" href="{SITE}/inspection/">Book inspection {ARROW}</a><a class="tg-btn tg-btn--glass" href="{wa('Hello ThankGod Properties, I would like to book a free inspection.')}" target="_blank" rel="noopener">{ic('chat')} WhatsApp us</a></div></div></div></div></section>'''

FEATURES = [
 ('doc', 'Verified documents', 'Every plot comes with genuine, verifiable documents. You hold them in your hands at inspection.'),
 ('road', 'Accessible, dry land', 'Dry ground with access roads, in locations that are developing fast. No swamp, no surprises.'),
 ('shield', 'No government issues', 'We only sell land free from government acquisition and family disputes.'),
 ('wallet', 'Flexible payment', 'Make a deposit and spread the balance. Clients have completed payment over three months.'),
]
def features(navy=False):
    items = ''.join(f'<div class="tg-feat tg-reveal"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in FEATURES)
    cls = 'tg-sec--navy' if navy else 'tg-sec--cream'
    return f'''<section class="tg tg-sec {cls}"><div class="tg-wrap">
<div class="tg-head"><div><span class="tg-eyebrow">Why ThankGod Properties</span><h2 class="tg-h2">What every plot <em>comes with</em></h2></div>
<p class="tg-lead">Four things we settle before you pay a kobo, so the land you see online is the land you get.</p></div>
<div class="tg-grid tg-grid--4">{items}</div></div></section>'''

# ---------- HOME ----------
def home():
    s = []
    locs = ['Etche', 'Ipo / Abara', 'Eliozu', 'Rumuekini', 'Aluu', 'Isiokpo', 'Igwuruta']
    lo_opts = ''.join(f'<option value="{l.lower().replace(" / ","/")}">{l}</option>' for l in locs)
    s.append(f'''<section class="tg tg-hero2">
<div class="tg-hero2__bg" aria-hidden="true"><img src="{img('tg-black-white-palms')}" alt="" fetchpriority="high" width="736" height="736"></div>
<svg class="tg-hero2__arc" viewBox="0 0 200 600" aria-hidden="true"><path d="M180 0 C 20 160, 20 440, 180 600" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>
<div class="tg-wrap tg-hero2__in">
 <div class="tg-hero2__copy">
  <span class="tg-pill">{ic('home',' width="15" height="15"')} Port Harcourt real estate</span>
  <h1 class="tg-h1">Own land you can <em>build a life on</em></h1>
  <p class="tg-lead">Genuine plots and buy-and-build estates, with verified documents and free inspection. Trusted by over 200 families and organizations.</p>
  <div class="tg-hero__ctas">
   <a class="tg-btn tg-btn--navy" href="{SITE}/properties/">Browse properties {ARROW}</a>
   <a class="tg-btn tg-btn--plain" href="{SITE}/inspection/"><span class="tg-circ">{ic('cal',' width="16" height="16"')}</span> Book free inspection</a>
  </div>
 </div>
 <form class="tg-search tg-glass" action="{SITE}/properties/" method="get" role="search" aria-label="Find a property">
  <label class="tg-search__f"><span class="ic">{ic('pin')}</span><span class="tx"><b>Location</b><select name="loc"><option value="">Any location</option>{lo_opts}</select></span></label>
  <label class="tg-search__f"><span class="ic">{ic('home')}</span><span class="tx"><b>Property type</b><select name="type"><option value="">Any type</option><option value="land">Land banking</option><option value="build">Buy and build</option></select></span></label>
  <label class="tg-search__f"><span class="ic">{ic('wallet')}</span><span class="tx"><b>Budget</b><select name="budget"><option value="">Any budget</option><option value="0-1000000">Under ₦1M</option><option value="1000000-5000000">₦1M to ₦5M</option><option value="5000000-15000000">₦5M to ₦15M</option><option value="15000000-">Above ₦15M</option></select></span></label>
  <button class="tg-btn tg-btn--navy tg-search__btn" type="submit"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg> Search</button>
 </form>
</div></section>''')

    data = {e['id']: dict(name=e['name'], loc=e['loc'], img=img(e['img']), alt=img(e.get('alt', e['img'])),
                          opts=[dict(t='Classic', p=e['classic']), dict(t='Premium', p=e['premium'])], kind='Land banking') for e in LAND}
    for e in BUILD[:3]:
        data[e['id']] = dict(name=e['name'], loc=e['loc'], img=img(e['img']), alt=img(e['img']),
                             opts=[dict(t='Classic', p=e['classic']), dict(t='Premium', p=e['premium'])], kind='Buy and build')
    tabs = ''.join(f'<button class="tg-tab" role="tab" type="button" data-id="{k}" aria-selected="{str(i==0).lower()}">{v["name"]}</button>' for i, (k, v) in enumerate(data.items()))
    s.append(f'''<section class="tg tg-sec tg-sec--paper" id="tg-choose"><div class="tg-wrap">
<div class="tg-head"><div><span class="tg-eyebrow">Choose & reserve</span><h2 class="tg-h2">Choose an estate, then <em>your plot</em></h2></div>
<p class="tg-lead">Prices come from our current price list. Our office confirms availability and payment plan before you pay.</p></div>
<div class="tg-sel" data-tg-sel>
 <div><div class="tg-tabs" role="tablist" aria-label="Estates">{tabs}</div>
  <p style="margin-top:22px;font-size:14px;color:var(--tg-muted)" data-loc></p>
  <div class="tg-opts" role="radiogroup" aria-label="Plot type"></div></div>
 <aside class="tg-sum" aria-live="polite">
  <div class="tg-sum__img"><img src="" alt="" data-img width="736" height="506"><span class="tg-chip tg-chip--bl tg-glass--dark" style="padding:8px 14px;border-radius:999px;font-weight:600" data-kind></span></div>
  <div class="tg-sum__body"><div style="font:500 22px/1.2 var(--tg-serif);color:#fff" data-name></div>
   <div><small style="color:#A9AACB">Price</small><div class="tg-sum__price" data-price></div></div>
   <dl><dt>Plot type</dt><dd data-type></dd><dt>Location</dt><dd data-l2></dd><dt>Inspection</dt><dd>Free</dd></dl>
   <a class="tg-btn tg-btn--gold" data-wa target="_blank" rel="noopener">Enquire about this plot {ARROW}</a>
   <small>We reply on WhatsApp with availability and payment plan.</small></div>
 </aside>
</div></div>
<script>(function(){{var D={json.dumps(data)};var r=document.querySelector('[data-tg-sel]');if(!r||r.__i)return;r.__i=1;var cur=Object.keys(D)[0],sel=0;
function f(n){{return '\\u20a6'+n.toLocaleString('en-NG')}}
function draw(){{var d=D[cur],o=d.opts[sel];r.querySelectorAll('.tg-tab').forEach(function(b){{b.setAttribute('aria-selected',b.dataset.id===cur)}});
r.querySelector('[data-loc]').textContent=d.kind+' \\u00b7 '+d.loc;var box=r.querySelector('.tg-opts');box.innerHTML='';
d.opts.forEach(function(x,i){{var b=document.createElement('button');b.type='button';b.className='tg-opt';b.setAttribute('role','radio');b.setAttribute('aria-checked',i===sel);
b.innerHTML='<span class="dot"></span><span class="t"><b>'+x.t+' plot</b><span>'+d.name+'</span></span><span class="p">'+f(x.p)+'</span>';b.onclick=function(){{sel=i;draw()}};box.appendChild(b)}});
var im=r.querySelector('[data-img]');im.src=sel?d.img:d.alt;im.alt=d.name+', '+d.loc;r.querySelector('[data-kind]').textContent=d.kind;r.querySelector('[data-name]').textContent=d.name+': '+o.t;
r.querySelector('[data-price]').textContent=f(o.p);r.querySelector('[data-type]').textContent=o.t;r.querySelector('[data-l2]').textContent=d.loc;
r.querySelector('[data-wa]').href='https://wa.me/{WA}?text='+encodeURIComponent('Hello ThankGod Properties, I am interested in a '+o.t+' plot at '+d.name+' ('+d.loc+') for '+f(o.p)+'. Is it available?');}}
r.addEventListener('click',function(e){{var t=e.target.closest('.tg-tab');if(t){{cur=t.dataset.id;sel=0;draw()}}}});draw();}})();</script>
</section>''')

    gal = [('tg-marble-mansion', 'Luxury finish'), ('tg-night-villa-lights', 'Evening living'), ('tg-framed-white-villa', 'Modern duplex'),
           ('tg-lit-wood-duplex', 'Family home'), ('tg-tall-lit-duplex', 'Compact plots'), ('tg-all-white-mansion', 'Contemporary'), ('tg-navy-bungalow', 'Bungalow'), ('tg-stone-dark-duplex', 'Stone & glass')]
    figs = ''.join(f'<figure class="tg-reveal"><img src="{img(n)}" alt="{c} home design" loading="lazy"><figcaption class="tg-glass--dark" style="-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)">{c}</figcaption></figure>' for n, c in gal)
    s.append(f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap">
<div class="tg-head"><div><span class="tg-eyebrow">Buy and build</span><h2 class="tg-h2">Homes our clients <em>are building</em></h2></div>
<a class="tg-btn tg-btn--navy" href="{SITE}/buy-and-build/">See buy-and-build estates {ARROW}</a></div>
<div class="tg-gal">{figs}</div></div></section>''')

    s.append(f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap">
<div class="tg-head"><div><span class="tg-eyebrow">Our estates</span><h2 class="tg-h2">Featured <em>properties</em></h2></div>
<div class="tg-tabs" data-tg-filters role="tablist"><button class="tg-tab" type="button" data-tg-filter="all" aria-selected="true">All</button><button class="tg-tab" type="button" data-tg-filter="land" aria-selected="false">Land banking</button><button class="tg-tab" type="button" data-tg-filter="build" aria-selected="false">Buy and build</button></div></div>
<div class="tg-grid tg-grid--3">{''.join(card(e,'land','Land banking') for e in LAND)}{''.join(card(e,'build','Buy & build') for e in BUILD[:3])}</div>
<div style="text-align:center;margin-top:40px"><a class="tg-btn tg-btn--ghost" href="{SITE}/properties/">View all properties {ARROW}</a></div></div></section>''')

    s.append(features(navy=True))

    s.append(f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap tg-split">
<div class="tg-split__media tg-reveal"><div class="main"><img src="{img('tg-handshake-keys')}" alt="Handing over keys to a new home owner" loading="lazy"></div><div class="float"><img src="{img('tg-land-pin-plot')}" alt="Marked plot of land" loading="lazy"></div></div>
<div class="tg-split__copy tg-reveal"><span class="tg-eyebrow">Who we are</span><h2 class="tg-h2">We can be <em>trusted.</em></h2>
<p class="tg-quote">“This is the first time I’m seeing land that actually matches what they posted online.”</p>
<p style="color:var(--tg-muted)">ThankGod Properties Limited is a trusted real estate company in the city of Port Harcourt. Our vision is to help families and organizations create predictable and sustainable wealth through real estate investment, and we keep meeting and exceeding the expectations of our clients.</p>
<div class="tg-stats"><div class="tg-stat"><b>200+</b><span>Families satisfied</span></div><div class="tg-stat"><b>9</b><span>Active estates</span></div><div class="tg-stat"><b>3 mo</b><span>Payment spread</span></div></div>
<div><a class="tg-btn tg-btn--navy" href="{SITE}/about-us/">More about us {ARROW}</a></div></div></div></section>''')

    s.append(f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap"><div class="tg-band tg-reveal">
<div style="display:grid;gap:20px"><span class="tg-eyebrow">Land banking</span><h2 class="tg-h2">Secure land today. <em>Watch it grow.</em></h2>
<p style="color:#C9CAE0;font-size:18px">Land in fast-developing Etche and Ipo/Abara starts from ₦750,000. Buy now, hold, and let the city grow toward you.</p>
<div class="tg-hero__ctas"><a class="tg-btn tg-btn--gold" href="{SITE}/land-banking/">Explore land banking {ARROW}</a></div></div>
<img src="{img('tg-land-cube-cutout')}" alt="Plot of fertile land" loading="lazy"></div></div></section>''')

    s.append(book_section())
    return s

def book_section():
    opts = ''.join(f'<option>{e["name"]}, {e["loc"]}</option>' for e in LAND + BUILD)
    return f'''<section class="tg tg-sec tg-sec--navy" id="tg-book"><div class="tg-wrap tg-book">
<div class="tg-reveal"><span class="tg-eyebrow">Book a site visit</span><h2 class="tg-h2" style="margin-top:14px">See the land <em>before you pay.</em></h2>
<p class="tg-lead" style="margin-top:16px">Tell us which estate you’d like to see. We reply on WhatsApp to confirm your inspection day. It’s completely free.</p>
<div class="tg-info"><div><small>Call or WhatsApp</small><p><a href="tel:{PH1}">{PH1}</a> · <a href="tel:{PH2}">{PH2}</a></p></div>
<div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div><div><small>Office</small><p>{ADDR}</p></div></div></div>
<div class="tg-formcard tg-reveal"><h3>Request an inspection</h3><p>Takes 30 seconds. Opens WhatsApp with your details filled in.</p>
<form class="tg-form" onsubmit="event.preventDefault();var f=this;var m='Hello ThankGod Properties, I would like to book an inspection.%0AName: '+encodeURIComponent(f.n.value)+'%0AEstate: '+encodeURIComponent(f.e.value)+'%0APreferred day: '+encodeURIComponent(f.d.value);window.open('https://wa.me/{WA}?text='+m,'_blank');">
<label>Full name<input name="n" required autocomplete="name" placeholder="Your name"></label>
<div class="row"><label>Estate<select name="e">{opts}</select></label>
<label>Preferred day<select name="d"><option>Monday</option><option>Tuesday</option><option>Wednesday</option><option>Thursday</option><option>Friday</option><option selected>Saturday</option></select></label></div>
<button class="tg-btn tg-btn--navy" type="submit" style="width:100%">{ic('chat')} Send on WhatsApp</button></form></div>
</div></section>'''

# ---------- ABOUT ----------
def about():
    TU = 'https://thankgodproperties.com/wp-content/uploads/'
    team = [('Samuel ThankGod Uchena', 'Chief Executive Officer', TU+'2026/12/team-samuel-thankgod-uchena.webp', True),
            ('Onyinyechi Wilson', 'Admin', TU+'2026/12/team-onyinyechi-wilson.webp', False),
            ('Oluchi Love Ibe', 'Secretary / Accountant', TU+'2026/12/team-oluchi-love-ibe.webp', False),
            ('Adebayo Williams', 'Logistics Officer', TU+'2026/12/team-adebayo-williams.webp', False),
            ('Dupe Precious Adewusi', 'Marketing Officer', TU+'2026/12/team-dupe-precious-adewusi.webp', False)]
    people = ''.join(f'<figure class="tg-person tg-reveal{" tg-person--cut" if cut else ""}"><div class="ph"><img src="{u}" alt="{n}, {r} at ThankGod Properties" loading="lazy" width="600" height="580"></div><figcaption><b>{n}</b><span>{r}</span></figcaption></figure>' for n, r, u, cut in team)
    vals = [('target', 'Our mission', 'To be the leading real estate investment company in the world that helps families and organizations create predictable and sustainable wealth through strategic real estate investment globally.'),
            ('eye', 'Our vision', 'To help families and organizations create predictable and sustainable wealth through real estate investment.'),
            ('heart', 'Our promise', 'We strive to impact meaningfully in the real estate sector by meeting and exceeding the expectations of our esteemed clients.')]
    v = ''.join(f'<div class="tg-feat tg-reveal"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in vals)
    return [
     phero('About us', 'Building places where <em style="color:var(--tg-gold-2)">you belong</em>', 'ThankGod Properties Limited is a trusted real estate company in Port Harcourt, helping over 200 families and organizations build wealth through land and homes.', 'tg-dark-white-villa', 'About us'),
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap tg-split">
<div class="tg-split__copy tg-reveal"><span class="tg-eyebrow">Who we are</span><h2 class="tg-h2">We can be <em>trusted.</em></h2>
<p style="color:var(--tg-muted)">ThankGod Properties Limited is a trusted real estate company in the city of Port Harcourt. Our vision is to help families and organizations create predictable and sustainable wealth through real estate investment. So far, we are pleased to say that over 200 families have been successfully satisfied.</p>
<p style="color:var(--tg-muted)">We have and still strive to impact meaningfully in the real estate sector by meeting and exceeding expectations of our esteemed clients. We truly can be trusted.</p>
<div class="tg-stats"><div class="tg-stat"><b>200+</b><span>Satisfied families</span></div><div class="tg-stat"><b>9</b><span>Estates</span></div><div class="tg-stat"><b>100%</b><span>Verified titles</span></div></div></div>
<div class="tg-split__media tg-reveal"><div class="main"><img src="{img('tg-white-curved-villa')}" alt="Contemporary white villa" loading="lazy"></div><div class="float"><img src="{img('tg-plot-aerial-street')}" alt="Aerial view of a fenced plot" loading="lazy"></div></div>
</div></section>''',
     f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap"><div class="tg-head"><div><span class="tg-eyebrow">What drives us</span><h2 class="tg-h2">Mission, vision <em>& promise</em></h2></div></div><div class="tg-grid tg-grid--3">{v}</div></div></section>''',
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap"><div class="tg-head"><div><span class="tg-eyebrow">Our team</span><h2 class="tg-h2">The people <em>behind every plot</em></h2></div></div><div class="tg-team">{people}</div></div></section>''',
     features(navy=True),
     cta('Come and see the land for yourself', 'Free inspection, every week. Hold the documents, walk the layout, then decide.', 'tg-blueprint-sunset'),
    ]

# ---------- PROPERTIES ----------
def properties():
    return [
     phero('Our properties', 'Find the plot that <em style="color:var(--tg-gold-2)">fits your plan</em>', 'Land to hold for growth, or a plot ready to build on today. Every estate is documented, accessible and open for free inspection.', 'tg-land-boundary-aerial', 'Properties'),
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap">
<div class="tg-head"><div><span class="tg-eyebrow">{len(LAND)+len(BUILD)} estates</span><h2 class="tg-h2">All <em>properties</em></h2></div>
<div class="tg-tabs" data-tg-filters role="tablist"><button class="tg-tab" type="button" data-tg-filter="all" aria-selected="true">All</button><button class="tg-tab" type="button" data-tg-filter="land" aria-selected="false">Land banking</button><button class="tg-tab" type="button" data-tg-filter="build" aria-selected="false">Buy and build</button></div></div>
<div class="tg-grid tg-grid--3">{''.join(card(e,'land','Land banking') for e in LAND)}{''.join(card(e,'build','Buy & build') for e in BUILD)}</div>
<p style="margin-top:36px;text-align:center;color:var(--tg-muted)">For more information, call <a style="color:var(--tg-navy);font-weight:700" href="tel:{PH1}">{PH1}</a> or <a style="color:var(--tg-navy);font-weight:700" href="tel:{PH2}">{PH2}</a>.</p></div></section>''',
     f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap tg-grid tg-grid--2">
<a class="tg-cta tg-reveal" style="min-height:380px" href="{SITE}/land-banking/"><img src="{img('tg-green-plots-pins')}" alt="" loading="lazy"><div class="tg-cta__in"><span class="tg-eyebrow">Invest & hold</span><h2 class="tg-h2">Land banking</h2><p>Secure high-value land assets today and watch your investment grow over time.</p><span class="tg-btn tg-btn--glass" style="width:max-content">Explore {ARROW}</span></div></a>
<a class="tg-cta tg-reveal" style="min-height:380px" href="{SITE}/buy-and-build/"><img src="{img('tg-palm-modern-villa')}" alt="" loading="lazy"><div class="tg-cta__in"><span class="tg-eyebrow">Ready to develop</span><h2 class="tg-h2">Buy and build</h2><p>Own a property ready for immediate development and start building your dream home today.</p><span class="tg-btn tg-btn--glass" style="width:max-content">Explore {ARROW}</span></div></a>
</div></section>''',
     features(),
     book_section(),
    ]

def tier_page(kind, title, lead, hero, items, cat, crumb, band_img):
    cards = ''.join(tier_card(e, 'classic', cat, kind) for e in items) + ''.join(tier_card(e, 'premium', cat, kind) for e in items)
    return [
     phero(kind, title, lead, hero, crumb),
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap">
<div class="tg-head"><div><span class="tg-eyebrow">Price list</span><h2 class="tg-h2">{kind} <em>properties</em></h2></div>
<div class="tg-tabs" data-tg-filters role="tablist"><button class="tg-tab" type="button" data-tg-filter="all" aria-selected="true">All</button><button class="tg-tab" type="button" data-tg-filter="classic" aria-selected="false">Classic</button><button class="tg-tab" type="button" data-tg-filter="premium" aria-selected="false">Premium</button></div></div>
<div class="tg-grid tg-grid--3">{cards}</div>
<p style="margin-top:36px;text-align:center;color:var(--tg-muted)">For more information, call <a style="color:var(--tg-navy);font-weight:700" href="tel:{PH1}">{PH1}</a> or <a style="color:var(--tg-navy);font-weight:700" href="tel:{PH2}">{PH2}</a>.</p></div></section>'''.replace(f'data-tg-cat="{cat}"', 'data-tg-cat="X"'),
     f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap"><div class="tg-band tg-reveal">
<div style="display:grid;gap:20px"><span class="tg-eyebrow">How it works</span><h2 class="tg-h2">Inspect, deposit, <em>own.</em></h2>
<p style="color:#C9CAE0;font-size:18px">Visit for free, make a deposit, and spread the balance. Once payment is complete, your plot is allocated with full documents.</p>
<div class="tg-hero__ctas"><a class="tg-btn tg-btn--gold" href="{SITE}/inspection/">Book inspection {ARROW}</a></div></div>
<img src="{img(band_img)}" alt="" loading="lazy"></div></div></section>''',
     features(navy=True),
     cta('Ready to see it in person?', 'Inspections are free. Walk the layout and hold the documents before you decide.', hero == 'tg-plots-golden-hills' and 'tg-city-growth-pin' or 'tg-dark-night-mansion'),
    ]

def fix_tiers(sections):
    # give classic/premium filter categories
    out = []
    for s in sections:
        parts = s.split('data-tg-cat="X"')
        if len(parts) > 1:
            n = len(parts) - 1
            r = parts[0]
            for i in range(1, len(parts)):
                r += ('data-tg-cat="classic"' if i <= n // 2 else 'data-tg-cat="premium"') + parts[i]
            s = r
        out.append(s)
    return out

def land():
    return fix_tiers(tier_page('Land banking', 'Secure land today, <em style="color:var(--tg-gold-2)">watch it grow</em>', 'High-value land in fast-developing Etche and Ipo/Abara, from ₦750,000. Hold it, build later, or resell as the city grows.', 'tg-plots-golden-hills', LAND, 'land', 'Land banking', 'tg-land-cube-cutout'))

def build():
    return fix_tiers(tier_page('Buy and build', 'Plots ready for <em style="color:var(--tg-gold-2)">your dream home</em>', 'Own a property ready for immediate development across Eliozu, Rumuekini, Aluu, Isiokpo and Igwuruta.', 'tg-modern-black-white', BUILD, 'build', 'Buy and build', 'tg-land-for-sale-house-cutout'))

def inspection():
    steps = [('Pick a day', 'Choose any weekday or Saturday that suits you.'), ('We confirm', 'Our team calls or WhatsApps you to confirm the time and meeting point.'),
             ('Walk the land', 'See the layout, the access road and hold the documents. It’s completely free.'), ('Secure your plot', 'Make a deposit and spread the balance on a flexible plan.')]
    st = ''.join(f'<div class="tg-step tg-reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in steps)
    return [
     phero('Free inspection', 'See the land <em style="color:var(--tg-gold-2)">before you pay</em>', 'Every Nigerian deserves a safe and genuine property investment. Book a free site inspection with no payment required.', 'tg-estate-roads-green', 'Inspection'),
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap"><div class="tg-head"><div><span class="tg-eyebrow">How it works</span><h2 class="tg-h2">Four steps to <em>your plot</em></h2></div></div><div class="tg-steps">{st}</div></div></section>''',
     f'''<section class="tg tg-sec tg-sec--navy"><div class="tg-wrap tg-book">
<div class="tg-reveal"><span class="tg-eyebrow">Book for inspection</span><h2 class="tg-h2" style="margin-top:14px">Reserve your <em>inspection slot</em></h2>
<p class="tg-lead" style="margin-top:16px">Fill in the form and we’ll confirm your visit. Prefer to talk? Call or WhatsApp us directly.</p>
<div class="tg-info"><div><small>Call or WhatsApp</small><p><a href="tel:{PH1}">{PH1}</a> · <a href="tel:{PH2}">{PH2}</a></p></div><div><small>Office</small><p>{ADDR}</p></div></div>
<div style="margin-top:28px"><a class="tg-btn tg-btn--glass" href="{wa('Hello ThankGod Properties, I would like to book a free inspection.')}" target="_blank" rel="noopener">{ic('chat')} Book on WhatsApp</a></div></div>
<div class="tg-formcard tg-reveal"><h3>Inspection booking</h3><p>All fields marked * are required.</p>[[FORM:1009]]</div></div></section>''',
     features(),
    ]

def contact():
    return [
     phero('Contact', 'Let’s talk about <em style="color:var(--tg-gold-2)">your next property</em>', 'Visit our office in Rumuigbo, call, WhatsApp or send a message. We respond quickly.', 'tg-city-growth-pin', 'Contact'),
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap tg-grid tg-grid--3">
<a class="tg-feat tg-reveal" href="tel:{PH1}"><span class="ic">{ic('phone')}</span><h3>Call us</h3><p>{PH1}<br>{PH2}</p></a>
<a class="tg-feat tg-reveal" href="{wa('Hello ThankGod Properties!')}" target="_blank" rel="noopener"><span class="ic">{ic('chat')}</span><h3>WhatsApp</h3><p>Chat with our sales team on {PH2}</p></a>
<a class="tg-feat tg-reveal" href="mailto:{EMAIL}"><span class="ic">{ic('mail')}</span><h3>Email</h3><p>{EMAIL}</p></a>
</div></section>''',
     f'''<section class="tg tg-sec tg-sec--paper" style="padding-top:0;background:var(--tg-cream)"><div class="tg-wrap tg-book">
<div class="tg-formcard tg-reveal" style="box-shadow:var(--tg-shadow)"><h3>Send us a message</h3><p>Fill the form below and we’ll get back to you.</p>[[FORM:173]]</div>
<div class="tg-reveal" style="display:grid;gap:18px"><iframe class="tg-map" title="ThankGod Properties office map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={urllib.parse.quote('Deo-Gratias Plaza, 26 Psychiatric Hospital Road, Rumuigbo, Port Harcourt')}&output=embed"></iframe>
<div class="tg-feat"><span class="ic">{ic('pin')}</span><h3>Our office</h3><p>{ADDR}</p></div></div>
</div></section>''',
    ]

PAGES = {'home': (home, 'home', 432), 'about': (about, 'about', 14), 'properties': (properties, 'properties', 433),
         'land': (land, 'land', 1481), 'build': (build, 'build', 1483), 'inspection': (inspection, 'inspection', 982), 'contact': (contact, 'contact', 435)}

# ---------- Elementor ----------
def rid(): return ''.join(random.choice('0123456789abcdef') for _ in range(7))
def el_html(h):
    return {'id': rid(), 'elType': 'widget', 'widgetType': 'html', 'settings': {'html': h}, 'elements': []}
def el_sc(sc):
    return {'id': rid(), 'elType': 'widget', 'widgetType': 'shortcode', 'settings': {'shortcode': sc}, 'elements': []}
def container(children, title=''):
    return {'id': rid(), 'elType': 'container', 'isInner': False, 'settings': {'content_width': 'full', 'flex_gap': {'unit': 'px', 'size': 0, 'column': '0', 'row': '0'},
            'padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True}, 'css_classes': 'e-no-lazyload', '_title': title}, 'elements': children}
def section_to_els(h):
    # split around [[FORM:id]] so the real WPForms shortcode widget is used
    import re
    out = []
    parts = re.split(r'\[\[FORM:(\d+)\]\]', h)
    if len(parts) == 1:
        return [el_html(h)]
    # wrap: html-before + shortcode + html-after inside one html? WPForms needs shortcode processing -> use shortcode widget with full markup
    return [el_sc(parts[0] + f'[wpforms id="{parts[1]}" title="false"]' + parts[2])]

def build_all(preview_header_id=None, preview_footer_id=None):
    random.seed(42)
    res = {}
    for key, (fn, active, pid) in PAGES.items():
        secs = fn()
        els = []
        for i, s in enumerate(secs):
            import re
            m = re.search(r'tg-eyebrow">([^<]+)<', s)
            els.append(container(section_to_els(s), (m.group(1) if m else f'Section {i+1}')))
        res[key] = dict(sections=secs, elementor=els, page_id=pid, active=active)
    return res

if __name__ == '__main__':
    css = open(os.path.join(OUT, 'tg.css')).read()
    os.makedirs(os.path.join(OUT, 'preview'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'elementor'), exist_ok=True)
    res = build_all()
    fake_form = '<form class="tg-form"><label>Name *<input></label><label>Email *<input></label><label>Phone Number *<input></label><button class="tg-btn tg-btn--navy" type="button">Submit</button></form>'
    import re
    for k, v in res.items():
        body = header(v['active']) + ''.join(re.sub(r'\[\[FORM:\d+\]\]', fake_form, s) for s in v['sections']) + footer() + GLOBAL_JS
        pv=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{k}</title><style>body{{margin:0;background:#F6F2EA}}{css}</style></head><body>{body}</body></html>'
        pv=pv.replace(U,'../../wp-assets/').replace('https://thankgodproperties.com/wp-content/uploads/2024/03/DSC_6347-removebg-preview.png','/tmp/claude-0/s/836838305031/scratchpad/team1176.png').replace('https://thankgodproperties.com/wp-content/uploads/2024/04/14-e1712610923867.png','/tmp/claude-0/s/836838305031/scratchpad/team1289.png').replace('https://thankgodproperties.com/wp-content/uploads/2024/04/15-1-e1712611468816.png','/tmp/claude-0/s/836838305031/scratchpad/team1292.png').replace('https://thankgodproperties.com/wp-content/uploads/2024/04/12-e1712611127657.png','/tmp/claude-0/s/836838305031/scratchpad/team1291.png').replace('https://thankgodproperties.com/wp-content/uploads/2024/04/13-e1712611093292.png','/tmp/claude-0/s/836838305031/scratchpad/team1290.png').replace(LOGO,'/tmp/claude-0/s/836838305031/scratchpad/logo1386.png')
        open(os.path.join(OUT, 'preview', k + '.html'), 'w').write(pv)
        json.dump(v['elementor'], open(os.path.join(OUT, 'elementor', k + '.json'), 'w'))
    json.dump([container([el_html(header('') + GLOBAL_JS)], 'Header')], open(os.path.join(OUT, 'elementor', '_header.json'), 'w'))
    json.dump([container([el_html(footer())], 'Footer')], open(os.path.join(OUT, 'elementor', '_footer.json'), 'w'))
    print('built', list(res))
