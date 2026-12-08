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
m.innerHTML=n?('Showing '+n+' estate'+(n>1?'s that match':' that matches')+' your search. <a href="'+location.pathname+'">Show all</a>'):('No estate matches that search yet. <a href="'+location.pathname+'">Show all properties</a> or call 09036573256.');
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
<div class="tg-reveal" style="display:grid;gap:18px"><iframe class="tg-map" title="ThankGod Properties office map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={urllib.parse.quote(MAPQ)}&z=17&output=embed"></iframe>
<div class="tg-feat"><span class="ic">{ic('pin')}</span><h3>Our office</h3><p>{ADDR}</p><p><a class="tg-link" href="https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(MAPQ)}" target="_blank" rel="noopener">Get directions on Google Maps</a></p></div></div>
</div></section>''',
    ]


# ---------- REMAINING PAGES (2026-12 round 2) ----------
def wpimg(i): return f'[[WPIMG:{i}]]'
HALLEL_WA = 'https://wa.me/message/6W3LHOUE5VAWF1'
TEAM = [('Samuel ThankGod Uchena', 'Chief Executive Officer', 'team-samuel-thankgod-uchena', True),
        ('Onyinyechi Wilson', 'Admin', 'team-onyinyechi-wilson', False),
        ('Oluchi Love Ibe', 'Secretary / Accountant', 'team-oluchi-love-ibe', False),
        ('Adebayo Williams', 'Logistics Officer', 'team-adebayo-williams', False),
        ('Dupe Precious Adewusi', 'Marketing Officer', 'team-dupe-precious-adewusi', False)]
def team_grid():
    return ''.join(f'<figure class="tg-person tg-reveal{" tg-person--cut" if cut else ""}"><div class="ph"><img src="{img(f)}" alt="{n}, {r} at ThankGod Properties" loading="lazy" width="600" height="580"></div><figcaption><b>{n}</b><span>{r}</span></figcaption></figure>' for n, r, f, cut in TEAM)

def faq_list(items):
    return ''.join(f'<details class="tg-faq__item"{" open" if i == 0 else ""}><summary><span>{q}</span><i aria-hidden="true"></i></summary><div class="tg-faq__a">{a}</div></details>' for i, (q, a) in enumerate(items))

FAQ_GENERAL = [
 ('Is the site inspection really free?', f'Yes. Inspections are completely free and you don’t pay anything to see the land. Pick any weekday or Saturday and we confirm the time and meeting point by call or WhatsApp. <a href="{SITE}/inspection/">Book an inspection</a>.'),
 ('What documents come with my plot?', 'Every plot comes with genuine, verifiable documents, and you can hold them in your hands at inspection. For Hallel Estate, you get a Deed of Conveyance and a registered Survey Plan.'),
 ('Is the land free from government acquisition?', 'Yes. We only sell land that is free from government acquisition, adverse claims and family disputes.'),
 ('Can I pay in instalments?', 'Yes. Make a deposit and spread the balance on a flexible plan. Many clients have completed payment over three months. Our office confirms the exact plan for each estate.'),
 ('What happens after I make a deposit?', 'You receive your receipt, and our team walks you through allocation of your plot. Once payment is complete, you can start building.'),
 ('Can I resell my plot later?', 'Yes. You can resell your plot. A letter of notice of transfer of ownership is sent to us so we can record the new owner.'),
 ('What is the difference between land banking and buy and build?', f'<b>Land banking</b> means buying high-value land in fast-developing areas to hold as an investment. <b>Buy and build</b> plots are in locations ready for immediate development, so you can start building your home. <a href="{SITE}/properties/">Compare all estates</a>.'),
 ('What is the difference between Classic and Premium plots?', f'Each estate has a Classic and a Premium price on our current price list. Our office explains what each option includes for the estate you choose. See prices on <a href="{SITE}/land-banking/">Land banking</a> and <a href="{SITE}/buy-and-build/">Buy and build</a>.'),
 ('Where are your estates?', 'Our estates are in and around Port Harcourt, Rivers State: Elele and Abara in Etche, Ipo/Abara, Eliozu, Egbelu and Rumuekini, Aluu, Isiokpo and Igwuruta.'),
 ('Where is your office?', f'{ADDR}. You are welcome to visit, or call {PH1} / {PH2}.'),
]

def faq():
    return [
     phero('FAQ', 'Questions, <em style="color:var(--tg-gold-2)">answered</em>', 'Straight answers about inspections, documents, payment plans and owning land with ThankGod Properties.', 'tg-handshake-keys', 'FAQ'),
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap tg-faq">
<div class="tg-faq__side tg-reveal"><span class="tg-eyebrow">Frequently asked</span><h2 class="tg-h2">Everything you need <em>before you buy</em></h2>
<p class="tg-lead">Can’t find your answer? Our team replies quickly on WhatsApp.</p>
<div class="tg-hero__ctas"><a class="tg-btn tg-btn--navy" href="{wa('Hello ThankGod Properties, I have a question.')}" target="_blank" rel="noopener">{ic('chat')} Ask on WhatsApp</a><a class="tg-btn tg-btn--ghost" href="tel:{PH1}">{ic('phone')} Call us</a></div></div>
<div class="tg-faq__list tg-reveal">{faq_list(FAQ_GENERAL)}</div></div></section>''',
     cta('Still deciding? Come and see the land', 'Free inspection, every week. Hold the documents, walk the layout, then decide.', 'tg-blueprint-sunset'),
    ]

def agents():
    return [
     phero('Our team', 'The people <em style="color:var(--tg-gold-2)">behind every plot</em>', 'Meet the ThankGod Properties team. We guide you from your first inspection to your allocation.', 'tg-handshake-keys', 'Our team'),
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap"><div class="tg-head"><div><span class="tg-eyebrow">Meet the team</span><h2 class="tg-h2">Here to help you <em>own with confidence</em></h2></div>
<p class="tg-lead">One team handles your enquiry, your inspection and your documents, so you always know who to call.</p></div><div class="tg-team">{team_grid()}</div></div></section>''',
     f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap tg-grid tg-grid--3">
<a class="tg-feat tg-reveal" href="tel:{PH1}"><span class="ic">{ic('phone')}</span><h3>Call the office</h3><p>{PH1}<br>{PH2}</p></a>
<a class="tg-feat tg-reveal" href="{wa('Hello ThankGod Properties!')}" target="_blank" rel="noopener"><span class="ic">{ic('chat')}</span><h3>WhatsApp our sales team</h3><p>Chat with us on {PH2}</p></a>
<a class="tg-feat tg-reveal" href="{SITE}/contact/"><span class="ic">{ic('pin')}</span><h3>Visit us</h3><p>{ADDR}</p></a>
</div></section>''',
     cta('Walk the land with our team', 'Free inspection, every week. Hold the documents, walk the layout, then decide.', 'tg-estate-roads-green'),
    ]

def story_step(n, title, text, image, alt):
    return f'<article class="tg-story__step tg-reveal"><div class="tg-story__ph"><img src="{wpimg(image)}" alt="{alt}" loading="lazy"></div><div class="tg-story__tx"><span class="tg-story__n">{n}</span><h3>{title}</h3>{text}</div></article>'

def land_sales():
    SC = f'{SITE}/sales-contact/'
    btn = f'<a class="tg-btn tg-btn--gold" href="{SC}">Contact us now {ARROW}</a>'
    return [
     f'''<section class="tg tg-lp"><div class="tg-wrap tg-lp__grid">
<div class="tg-reveal"><span class="tg-pill">{ic('shield')} A true client story</span>
<h1 class="tg-h1 tg-lp__h">How Chukwuemeka lost <em>₦8.5M</em> to a fake land agent</h1>
<p class="tg-lead">The mistake he made, and what you can learn from it before you buy land in Nigeria.</p>
<div class="tg-hero__ctas">{btn}<a class="tg-btn tg-btn--ghost" href="{SITE}/inspection/">{ic('cal')} Book free inspection</a></div></div>
<div class="tg-lp__video tg-reveal"><video controls playsinline preload="metadata" poster="{wpimg(1690)}"><source src="https://thankgodproperties.com/wp-content/uploads/2025/07/ADS-VIDEO.mp4" type="video/mp4"></video></div>
</div></section>''',
     f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap tg-story">
<blockquote class="tg-story__quote tg-reveal">“I almost gave up on buying land in Nigeria… until I found this place.”<cite>Mr. Chukwuemeka, at his inspection</cite></blockquote>
{story_step('01', 'He came in tired and unsure', '<p>He came for the inspection looking tired and uninterested. When we asked what was wrong, he said:</p><p class="q">“I’ve paid for land twice in the past and lost everything. One was government land, the other one had no access. I told myself I’d never buy land again.”</p>', 1691, 'Clients arriving for a land inspection')}
{story_step('02', 'Then he saw the land for himself', '<p>He walked around and saw the layout. He held the documents in his hands. Then he looked up with a smile and said:</p><p class="q">“This is the first time I’m seeing land that actually matches what they posted online.”</p>', 1692, 'ThankGod Properties staff showing the land layout')}
{story_step('03', 'He paid on a plan that suited him', '<p>He made a deposit 7 days later and spread the remaining payment over a 3 month period.</p><p>He has completed his payment, and we’ve successfully allocated his plot to him.</p>', 1695, 'A client receiving a SOLD sign after buying a plot')}
<div class="tg-story__cta tg-reveal">{btn}</div>
</div></section>''',
     f'''<section class="tg tg-sec tg-sec--navy"><div class="tg-wrap tg-split">
<div class="tg-split__copy tg-reveal"><span class="tg-eyebrow">Why I’m sharing this</span><h2 class="tg-h2">You might be where <em>he was</em></h2>
<p class="tg-lead">You might be afraid of investing in real estate because of a past experience. You might have given up on property investment after one bad deal.</p>
<p class="tg-lead">But there is still land with real value, in a location that’s developing fast: dry ground, with all the necessary documents, an access road and no government problems.</p>
<div class="tg-hero__ctas">{btn}</div></div>
<div class="tg-lp__photos tg-reveal"><img src="{wpimg(1698)}" alt="Clients walking an estate access road" loading="lazy"><img src="{wpimg(1694)}" alt="Inspection team on site" loading="lazy"><img src="{wpimg(1699)}" alt="A ThankGod Properties officer on a plot" loading="lazy"></div>
</div></section>''',
     features(),
     f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap"><div class="tg-band tg-reveal">
<div style="display:grid;gap:18px"><span class="tg-eyebrow">Free inspection</span><h2 class="tg-h2">See it before you <em>pay a kobo</em></h2>
<p style="color:#E9E9F5">You don’t pay anything for the inspection. It’s completely free, because we believe every Nigerian deserves a safe and genuine property investment. Slots fill up every week, so book yours early.</p>
<div class="tg-hero__ctas"><a class="tg-btn tg-btn--gold" href="{SC}">Contact us now {ARROW}</a><a class="tg-btn tg-btn--glass" href="{wa('Hello ThankGod Properties, I would like to book a free inspection.')}" target="_blank" rel="noopener">{ic('chat')} WhatsApp us</a></div></div>
<img src="{wpimg(1697)}" alt="Clients inspecting a plot" loading="lazy" style="border-radius:24px;aspect-ratio:4/5;object-fit:cover;filter:none">
</div></div></section>''',
    ]

def training():
    learn = ['Hidden strategies to sell real estate properties over and over again, even if you have no contact of anyone influential.',
             'How to position yourself in the top 10% of realtors to close big deals.',
             'Proven ways to network and build relationships with high-net-worth individuals without begging anyone for an appointment.',
             'Age-long secrets to close deals consistently and improve your conversion rate by up to 20%.']
    li = ''.join(f'<li class="tg-reveal"><span class="ic">{ic("key")}</span><p>{t}</p></li>' for t in learn)
    return [
     f'''<section class="tg tg-lp tg-lp--navy"><div class="tg-wrap tg-lp__grid">
<div class="tg-reveal"><span class="tg-pill tg-pill--dark">{ic('sprout')} Free realtor mentorship</span>
<h1 class="tg-h1 tg-lp__h">Revealed: real estate <em>millionaire secrets</em></h1>
<p class="tg-lead">Master proven, age-long strategies to sell real estate consistently, even if you’re frustrated and about to give up on real estate marketing.</p>
<div class="tg-hero__ctas"><a class="tg-btn tg-btn--gold" href="#tg-register">Register free {ARROW}</a><a class="tg-btn tg-btn--glass" href="{wa('Hello, I would like to join the free real estate mentorship.')}" target="_blank" rel="noopener">{ic('chat')} WhatsApp us</a></div></div>
<div class="tg-lp__video tg-reveal"><iframe src="https://www.youtube-nocookie.com/embed/iqannyJprQU" title="Real estate mentorship by Samuel ThankGod Uchena" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>
</div></section>''',
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap tg-split">
<div class="tg-split__media tg-reveal"><div class="main tg-person--cut" style="display:flex;align-items:flex-end;justify-content:center;background:radial-gradient(120% 80% at 50% 100%,#1A1470 0%,var(--tg-navy) 70%)"><img src="{img('team-samuel-thankgod-uchena')}" alt="Samuel ThankGod Uchena, MD/CEO of ThankGod Properties" loading="lazy" style="object-fit:contain;object-position:center bottom;height:94%"></div></div>
<div class="tg-split__copy tg-reveal"><span class="tg-eyebrow">Your mentor</span><h2 class="tg-h2">Are you tired of <em>struggling financially?</em></h2>
<p style="color:var(--tg-muted)">What if you could start making ₦5M to ₦10M from real estate, right from your home?</p>
<p style="color:var(--tg-muted)">I’m <b style="color:var(--tg-navy)">Samuel ThankGod Uchena</b>, MD/CEO of ThankGod Properties Ltd, and I’m mentoring 30 serious individuals for free.</p>
<p style="color:var(--tg-muted)">No experience? No problem. No capital? Still not a barrier. If you have a phone and a strong desire to succeed, I’ll show you how to turn that into a real estate income.</p></div>
</div></section>''',
     f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap"><div class="tg-head"><div><span class="tg-eyebrow">What you’ll learn</span><h2 class="tg-h2">Four skills that <em>close deals</em></h2></div></div><ul class="tg-learn">{li}</ul></div></section>''',
     f'''<section class="tg tg-sec tg-sec--navy" id="tg-register"><div class="tg-wrap tg-book">
<div class="tg-reveal"><span class="tg-eyebrow">Limited spots</span><h2 class="tg-h2" style="margin-top:14px">Register now <em>for free</em></h2>
<p class="tg-lead" style="margin-top:16px">Fill the form to secure your spot. Spots are limited and they go fast.</p>
<div class="tg-info"><div><small>Questions? Call or WhatsApp</small><p><a href="tel:{PH1}">{PH1}</a> · <a href="tel:{PH2}">{PH2}</a></p></div></div></div>
<div class="tg-formcard tg-reveal"><h3>Secure your spot</h3><p>Fields marked * are required.</p>[[FORM:1644]]</div></div></section>''',
    ]

def sales_contact():
    return [
     phero('Talk to sales', 'Let’s find <em style="color:var(--tg-gold-2)">your plot</em>', 'Leave your details and our sales team will call you back, or reach us right away on WhatsApp.', 'tg-land-pins-dusk', 'Sales contact'),
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap tg-book">
<div class="tg-formcard tg-reveal" style="box-shadow:var(--tg-shadow)"><h3>Request a call back</h3><p>Fields marked * are required.</p>[[FORM:1718]]</div>
<div class="tg-reveal" style="display:grid;gap:18px;align-content:start">
<a class="tg-feat" href="{wa('Hello ThankGod Properties, I would like to know more about your land.')}" target="_blank" rel="noopener"><span class="ic">{ic('chat')}</span><h3>Prefer WhatsApp?</h3><p>Chat with our sales team now on {PH2}.</p></a>
<a class="tg-feat" href="tel:{PH1}"><span class="ic">{ic('phone')}</span><h3>Call us</h3><p>{PH1}<br>{PH2}</p></a>
<a class="tg-feat" href="{SITE}/inspection/"><span class="ic">{ic('cal')}</span><h3>Book a free inspection</h3><p>See the land and hold the documents before you pay.</p></a>
</div></div></section>''',
     features(navy=True),
    ]

HALLEL_FAQ = [
 ('Where is Hallel Estate located?', 'Hallel Estate is in Ipo/Abara, Rivers State. Hallel Estate Phase 2 is in Abara, Etche.'),
 ('What title does Hallel Estate have?', 'Hallel Estate has a Deed of Conveyance and a Survey Plan.'),
 ('Are there any encumbrances on the land?', 'No. It is 100% free from adverse encumbrances.'),
 ('What do I get after my initial deposit?', 'You get your receipt and allocation.'),
 ('When can I start building?', 'After completing payment, you can start construction immediately.'),
 ('Can I resell my plot?', 'Yes. You can resell your plot in Hallel Estate. A letter of notice of transfer of ownership is sent to us to record the new owner.'),
]

def hallel():
    why = [('trend', 'Good return on investment', 'Put your money to work. Imagine what this plot will be worth in 5, 10 or 20 years: a strong investment for your children and grandchildren.'),
           ('pin', 'Exceptional landmarks', 'About 10 minutes from the international terminal of Port Harcourt Airport, close to the new campus of Rivers State University, Stella Maris University and Tecel Polytechnic, and near the ring road project.'),
           ('doc', 'Title documents', 'You get a registered Survey Plan and a Deed of Conveyance after completing payment on your plot.'),
           ('shield', 'Buy with peace of mind', 'Free from every known government acquisition or interest and adverse claims, with no community wahala.'),
           ('home', 'Generous 465 sqm plots', 'Each plot measures 465 square metres, room for a family home with space to grow.'),
           ('wallet', 'Flexible payment', 'Make a deposit and spread the balance. Our office confirms the plan that suits you.')]
    w = ''.join(f'<div class="tg-feat tg-reveal"><span class="ic">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in why)
    tiers = [e for e in LAND if e['id'] in ('hallel-ext', 'hallel-2')]
    prices = ''.join(f'''<article class="tg-price tg-reveal"><span class="tg-eyebrow">{e["loc"]}</span><h3>{e["name"]}</h3>
<div class="tg-price__row"><span>Classic plot</span><b>{naira_full(e["classic"])}</b></div><div class="tg-price__row"><span>Premium plot</span><b>{naira_full(e["premium"])}</b></div>
<a class="tg-btn tg-btn--navy" href="{wa("Hello ThankGod Properties, I am interested in " + e["name"] + ".")}" target="_blank" rel="noopener">{ic('chat')} Enquire on WhatsApp</a></article>''' for e in tiers)
    gal = ''.join(f'<img src="{wpimg(i)}" alt="Clients inspecting Hallel Estate" loading="lazy">' for i in (22, 24, 26, 28))
    return [
     f'''<section class="tg tg-lp"><div class="tg-wrap tg-lp__grid">
<div class="tg-reveal"><span class="tg-pill">{ic('pin')} Ipo/Abara, Rivers State</span>
<h1 class="tg-h1 tg-lp__h">Own a plot in <em>Hallel Estate</em></h1>
<p class="tg-lead">An amazing opportunity to own land in the budding Ipo/Abara community, minutes from Port Harcourt Airport, with title documents and flexible payment.</p>
<div class="tg-hero__ctas"><a class="tg-btn tg-btn--gold" href="{HALLEL_WA}" target="_blank" rel="noopener">Secure your plot now {ARROW}</a><a class="tg-btn tg-btn--ghost" href="tel:{PH1}">{ic('phone')} {PH1}</a></div></div>
<div class="tg-lp__video tg-reveal"><video controls playsinline preload="metadata" poster="{wpimg(24)}"><source src="https://thankgodproperties.com/wp-content/uploads/2024/01/Untitled-video-Made-with-Clipchamp.mp4" type="video/mp4"></video></div>
</div></section>''',
     f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap"><div class="tg-head"><div><span class="tg-eyebrow">Why Hallel Estate</span><h2 class="tg-h2">Why you should take <em>a look</em></h2></div></div><div class="tg-grid tg-grid--3">{w}</div></div></section>''',
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap"><div class="tg-head"><div><span class="tg-eyebrow">Current price list</span><h2 class="tg-h2">Hallel plots <em>and prices</em></h2></div>
<p class="tg-lead">Prices from our current price list. Our office confirms availability and your payment plan before you pay.</p></div><div class="tg-grid tg-grid--2">{prices}</div></div></section>''',
     f'''<section class="tg tg-sec tg-sec--paper"><div class="tg-wrap"><div class="tg-head"><div><span class="tg-eyebrow">On site</span><h2 class="tg-h2">Clients at <em>Hallel Estate</em></h2></div>
<p class="tg-lead">At ThankGod Properties, we do real estate better. Over 200 families can say our word is our bond.</p></div><div class="tg-gal4">{gal}</div></div></section>''',
     f'''<section class="tg tg-sec tg-sec--cream"><div class="tg-wrap tg-faq">
<div class="tg-faq__side tg-reveal"><span class="tg-eyebrow">Hallel Estate FAQ</span><h2 class="tg-h2">Questions <em>buyers ask</em></h2>
<p class="tg-lead">Speak to our dedicated consultants for inspection and payment details.</p>
<div class="tg-hero__ctas"><a class="tg-btn tg-btn--navy" href="{HALLEL_WA}" target="_blank" rel="noopener">{ic('chat')} Chat on WhatsApp</a></div></div>
<div class="tg-faq__list tg-reveal">{faq_list(HALLEL_FAQ)}</div></div></section>''',
     cta('Inspect Hallel Estate for free', 'Walk the layout, see the access road and hold the documents before you pay.', 'tg-palm-estate-roads'),
    ]

MAPQ='2nd Floor Deo-Gratias Plaza, 26 Psychiatric Hospital Road, beside Christ Embassy Church, Rumuigbo, Port Harcourt'
PAGES = {'home': (home, 'home', 432), 'about': (about, 'about', 14), 'properties': (properties, 'properties', 433),
         'land': (land, 'land', 1481), 'build': (build, 'build', 1483), 'inspection': (inspection, 'inspection', 982), 'contact': (contact, 'contact', 435),
         'faq': (faq, '', 434), 'agents': (agents, 'about', 18), 'land-sales': (land_sales, '', 1656), 'training': (training, '', 158),
         'sales-contact': (sales_contact, 'contact', 1725), 'hallel': (hallel, 'properties', 7)}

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
        pv=re.sub(r'\[\[WPIMG:(\d+)\]\]',r'/tmp/claude-0/s/836838305031/scratchpad/thumbs/\1.jpg',pv)
        open(os.path.join(OUT, 'preview', k + '.html'), 'w').write(pv)
        json.dump(v['elementor'], open(os.path.join(OUT, 'elementor', k + '.json'), 'w'))
    json.dump([container([el_html(header('') + GLOBAL_JS)], 'Header')], open(os.path.join(OUT, 'elementor', '_header.json'), 'w'))
    json.dump([container([el_html(footer())], 'Footer')], open(os.path.join(OUT, 'elementor', '_footer.json'), 'w'))
    print('built', list(res))
