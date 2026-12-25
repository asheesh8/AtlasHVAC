#!/usr/bin/env python3
"""Builds the static pages of the Atlas HVAC site into site/. Plain HTML out, no framework."""
import json, pathlib, html
OUT = pathlib.Path(__file__).parent / "site"
TEL, TELH, MAIL = "(802) 735-7059", "+18027357059", "atlashvacvt@gmail.com"
FB = "https://www.facebook.com/profile.php?id=61595275272015"

SERVICES = [
 ("heat-pumps", "Cold-climate heat pumps", "Systems rated to keep working well below zero, sized for the house rather than the brochure. Heat in winter, cooling in July."),
 ("mini-splits", "Ductless mini-splits", "Room-by-room comfort without ductwork. Ideal for additions, finished basements and the one bedroom that's never the right temperature."),
 ("boilers", "Boilers & hydronic heat", "Replacements, repairs and full system work. Circulators, zone valves, expansion tanks and the controls that tie it all together."),
 ("radiant", "Radiant & baseboard", "In-floor radiant and hydronic baseboard, from a single cold zone to a whole-house loop layout for a build or renovation."),
 ("water-heaters", "Water heaters", "Tank, tankless and heat pump water heaters. Straight replacement when yours quits, or an upgrade that costs less to run."),
 ("furnaces", "Furnaces", "Forced-air furnaces installed, replaced and repaired. Matched to the house and its ductwork, so the heat reaches the far rooms and not just the thermostat."),
 ("central-air", "Central air", "Whole-house cooling through the ducts you already have. A straight AC system, or a heat pump that heats the house in winter too."),
 ("maintenance", "Maintenance & tune-ups", "Annual service that catches the small failures before January does. Filters, flushes, combustion checks and refrigerant levels."),
]
TOWNS = [("Burlington",45.4,115.1),("South Burlington",51.0,116.8),("Colchester",54.1,102.1),("Essex",66.5,108.2),("Essex Junction",59.2,112.4),("Milton",59.3,83.9),("Williston",65.0,122.5),("Middlebury",51.5,202.6),("Barre",142.4,168.1),("Winooski",48.9,112.2),("Montpelier",132.4,156.1),("Shelburne",43.2,133.1),("St. Johnsbury",209.0,125.9),("St. Albans",63.0,51.4),("Swanton",57.4,31.1),("Northfield",121.2,176.8),("Morrisville",129.3,98.7),("Lyndon",210.6,104.0),("Waterbury",107.7,141.3),("Stowe",117.4,117.1)]
VT_PATH = "M27.5 13.4 L279.1 13.0 L273.9 17.4 L261.6 63.0 L271.1 97.2 L254.7 118.1 L249.3 127.6 L223.3 139.0 L206.9 148.5 L202.8 156.1 L205.5 177.0 L202.8 190.3 L194.6 207.4 L191.9 222.6 L168.6 260.6 L167.3 272.0 L157.7 304.3 L152.2 344.2 L150.9 370.8 L139.9 401.2 L134.5 424.0 L148.4 447.4 L38.1 443.8 L34.7 433.5 L36.1 395.5 L38.8 357.5 L40.2 296.7 L38.8 285.3 L29.2 277.7 L16.9 277.7 L16.9 270.1 L23.8 260.6 L22.4 234.0 L16.9 199.8 L19.7 182.7 L25.1 169.4 L29.2 154.2 L29.2 120.0 L25.1 95.3 L22.4 76.3 L25.1 49.7 L26.5 28.8Z"

WENDY = ["I have to give a shout-out to Atlas HVAC/Drew Forcier!",
 "Today was the first morning in 4 years of living in our house that we woke up with our radiant floor heating working 100%! We’ve had multiple people come out over the years to look at it, but no one could ever figure out the problem.",
 "Drew has been here the last two days and finally figured it out and got everything working the way it should! We couldn’t be happier with his work.",
 "If you need someone for heating, cooling, or any HVAC work, definitely give Drew at Atlas HVAC a call. It’s such a relief to finally have this figured out especially with our lovely winter on the way, and we really appreciate his hard work!",
 "Highly recommend!"]
JEREMY = "Best around. Top notch service, communication, and quality work. Highly recommend!"

NAV = [("services.html","Services"),("work.html","Recent work"),("areas.html","Service areas"),("about.html","About"),("careers.html","Careers")]

def img(name, alt, w, h, cls="", eager=False, sizes="(max-width:820px) 92vw, 45vw"):
    return (f'<img src="img/{name}.jpg" srcset="img/{name}-640.jpg 640w, img/{name}.jpg {w}w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{html.escape(alt)}"{" class=%s"%cls if cls else ""}'
            f'{" fetchpriority=high" if eager else " loading=lazy"} decoding="async">')

FBICON = '<svg class="fb" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#1877F2"/><path fill="#fff" d="M13.4 20v-6.6h2.2l.4-2.6h-2.6V9.2c0-.8.3-1.3 1.4-1.3H16V5.6c-.3 0-1-.1-1.9-.1-2 0-3.3 1.200-3.300 3.400v1.900H8.600v2.600h2.200V20z"/></svg>'
FBPOSTS = [
 ("img/cat-stove-640.jpg", "An orange cat on the rug by the new stove", "Our friends seem to be enjoying their new installation..."),
 (None, "", "After 40 years of providing heat, their old boiler was ready to retire. With some reconfiguring, we installed an easy-to-service system that's ready for the next 30+ years."),
 ("img/navien-tankless-640.jpg", "Tankless unit with an Atlas sticker", "Complete combustion is the foundation of a safe heating system."),
 (None, "", "We hope that community members have warm houses and hot water for their guests. Emergency's happen. That's why we will be keeping our phones ON!"),
]
def fbwidget():
    rows = "".join(f'<li><a href="{FB}">' + (f'<img src="{s}" width="64" height="64" alt="{a}" loading="lazy">' if s else '<span class="ph" aria-hidden="true">' + FBICON + '</span>') + f'<span>“{t}”</span></a></li>' for s,a,t in FBPOSTS)
    return f'<aside class="fbw" aria-label="Recent posts from Atlas HVAC on Facebook"><div class="fbw-head">{FBICON}<div><b>Atlas HVAC</b><span>Recent posts on Facebook</span></div><a class="fbw-follow" href="{FB}">Open page</a></div><ul>{rows}</ul></aside>'
def band(n, alt, flip=0):
    return f'<img class="paintband{" flip" if flip else ""}" src="img/paint/{n}.webp" srcset="img/paint/{n}-1000.webp 1000w, img/paint/{n}.webp 2000w" sizes="100vw" width="2000" height="{dict(winter=400,autumn=394,summer=395)[n]}" alt="{alt}" loading="lazy">'

def page(fn, title, desc, body, cur="", ld=None):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h,t in NAV)
    mnav = "".join(f'<a href="{h}">{t}</a>' for h,t in [("index.html","Home")]+NAV+[("quote.html","Request a quote")])
    svc = "".join(f'<li><a href="services.html#{i}">{n}</a></li>' for i,n,_ in SERVICES)
    BANDS = {"services.html":("winter","Painting of the Green Mountains across a snowy valley",1),"work.html":("winter","Painting of the Green Mountains across a snowy valley",0),"areas.html":("winter","Painting of the Green Mountains across a snowy valley",1),"about.html":("winter","Painting of the Green Mountains across a snowy valley",1),"quote.html":("winter","Painting of the Green Mountains across a snowy valley",0)}
    if fn in BANDS:
        bd = band(*BANDS[fn]); i = body.rfind('<section class="sect dark')
        body = body[:i] + bd + body[i:] if i > 0 and body[i:].count('<section') == 1 else body
    ldtag = f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    doc = f'''<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<script>try{{if(localStorage.getItem("atlas-theme")==="dark")document.documentElement.dataset.theme="dark"}}catch(e){{}}</script>
<title>{title}</title>
<meta name="claude:search" content="Preview of the new Atlas HVAC website. Atlas HVAC installs and services heat pumps, boilers and water heaters for homes in central and northern Vermont. Black, barn red and brass pages with job photos, service list, town map and a quote request form. Contractor website draft.">
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="https://www.atlasvt.com/{'' if fn=='index.html' else fn}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="https://www.atlasvt.com/img/share.jpg">
<meta property="og:type" content="website">
<link rel="icon" href="img/favicon.png">
<link rel="preload" href="fonts/besley.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css?v=1798227441">
{ldtag}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/logo-clear.webp" width="520" height="292" alt="Atlas HVAC LLC"></a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <a class="head-tel" href="tel:{TELH}">{TEL}</a>
    <a class="btn main small" href="quote.html">Get a quote</a>
    <button class="theme" type="button" id="theme" aria-pressed="false"><i aria-hidden="true"></i><span>Dark</span></button>
    <details class="menu"><summary>Menu <i></i></summary><nav aria-label="Menu">{mnav}</nav></details>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div><img src="img/logo-clear.webp" width="520" height="292" alt="Atlas HVAC LLC" loading="lazy"><p>Heating, cooling, and hot water for homes across central and northern Vermont.</p></div>
      <div><h2>Services</h2><ul>{svc}</ul></div>
      <div><h2>Company</h2><ul>
        <li><a href="index.html#why">Why Atlas</a></li><li><a href="work.html">Recent work</a></li><li><a href="areas.html">Service areas</a></li>
        <li><a href="about.html">About Drew</a></li><li><a href="quote.html">Request a quote</a></li><li><a href="careers.html">Careers</a></li><li><a href="tel:{TELH}">Call us</a></li></ul></div>
      <div><h2>Contact</h2><ul>
        <li><a href="tel:{TELH}">{TEL}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li>
        <li><span class="nw">Mon–Sat, 7am–7pm</span></li><li>After hours as needed</li><li><a href="{FB}">Atlas HVAC on Facebook</a></li></ul></div>
    </div>
    <div class="emerg">
      <h2>In an emergency, call 911 first</h2>
      <p>If you smell gas, suspect a carbon monoxide leak, hear a CO alarm, see fire, or have water actively flooding the building, get everyone out and call 911 before you call us. This website is not monitored for emergencies and form submissions are not an emergency contact.</p>
    </div>
    <p class="fine"><span>Atlas HVAC LLC, Vermont</span><span>Your details go to us only. We don't sell or share them.</span></p>
  </div>
  <div class="foot-scene" role="img" aria-label="Painting of a snowy Vermont village at dusk: a white church, a red barn, a covered bridge and houses with lit windows and chimney smoke">
    <img class="fs-light" src="img/paint/foot-dusk-2200.webp" srcset="img/paint/foot-dusk-1100.webp 1100w, img/paint/foot-dusk-2200.webp 2200w" sizes="(max-width:820px) 220vw, 130vw" width="2200" height="234" alt="" loading="lazy">
    <img class="fs-dark" src="img/paint/foot-night-2200.webp" srcset="img/paint/foot-night-1100.webp 1100w, img/paint/foot-night-2200.webp 2200w" sizes="(max-width:820px) 220vw, 130vw" width="2200" height="234" alt="" loading="lazy">
  </div>
</footer>
<div class="bar"><a href="tel:{TELH}">Call</a><a class="main" href="quote.html">Request a quote</a></div>
<script src="site.js?v=1798227441" defer></script>
</body>
</html>
'''
    (OUT / fn).write_text(doc, encoding="utf-8")

# ---------------------------------------------------------------- HOME
svc_home = "".join(f'<li><a href="services.html#{i}"><b>{n}</b><span>{d.split(". ")[0].rstrip(".")}.</span></a></li>' for i,n,d in SERVICES)
towns_inline = " <span aria-hidden=\"true\">/</span> ".join(t.replace(" ", "&nbsp;") for t,_,_ in TOWNS)
home = f'''
<section class="hero dark">
  <video class="hero-vid" autoplay muted loop playsinline preload="metadata" aria-hidden="true" tabindex="-1" width="1600" height="534"><source src="img/paint/hero-snow.mp4" type="video/mp4"></video>
  <canvas class="hero-snow" aria-hidden="true"></canvas>
  <button class="vid-pause" type="button" id="vid-pause" aria-pressed="false" hidden>Pause the snow</button>
  <div class="wrap">
    <div class="hero-copy">
      <p class="label">Central &amp; northern Vermont</p>
      <h1>Heating, cooling and hot water for Vermont homes</h1>
      <p class="lede">Heat pumps, boilers and water heaters, specified, installed and serviced by the people who do it every day. You get a written quote before any work starts and a straight answer about what your house needs.</p>
      <div class="btns"><a class="btn main" href="quote.html">Request a quote</a><a class="btn" href="tel:{TELH}">Call {TEL}</a></div>
    </div>
    <figure class="hero-photo">
      {img("drew","Drew, founder of Atlas HVAC, standing in a basement mechanical room in front of copper boiler piping, an indirect water heater and an expansion tank",1129,1502,eager=True,sizes="(max-width:820px) 100vw, 44vw")}
      <figcaption>Drew, founder, in a customer's mechanical room.</figcaption>
    </figure>
  </div>
</section>

<section class="specs" aria-label="At a glance">
  <div class="wrap">
    <dl class="plate">
      <div><dt>Specialty</dt><dd>Heat pumps &amp; hydronics</dd></div>
      <div><dt>Service area</dt><dd>Central &amp; northern VT</dd></div>
      <div><dt>Quotes</dt><dd>Written, before work</dd></div>
      <div><dt>Hours</dt><dd><span class="nw">Mon–Sat, 7am–7pm</span></dd></div>
    </dl>
  </div>
</section>

<section class="said">
  <div class="wrap">
    <div>
    <blockquote>
      <p class="big">“{WENDY[1].split("! ")[0]}!”</p>
      <p class="rest">“{WENDY[2]}”</p>
    </blockquote>
    <p class="cite">Wendy Garrapy <span>on Facebook, about her radiant floor heat.</span> <a class="textlink" href="about.html#reviews">Read her whole post</a></p>
    </div>
    <img class="said-art inv" src="img/art/radiant.webp" width="560" height="420" alt="" loading="lazy">
  </div>
</section>

<section class="sect dark svc-home" id="services">
  <div class="wrap">
    <div class="intro">
      <h2 class="h2">What we work on</h2>
      <p class="lede" style="margin-top:20px">We focus on heat pumps, hydronic systems and water heaters rather than covering everything badly. If what you need isn't listed here, call and ask. We'll either do it or point you to someone who will.</p>
      <a class="textlink" href="services.html">All eight services, in full</a>
      <img class="spot-home inv" src="img/art/heatpump.webp" width="560" height="522" alt="" loading="lazy">
    </div>
    <ul class="svc-list">{svc_home}</ul>
  </div>
</section>

<section class="dark job-feature">
  <div class="wrap">
    <h2 class="h2" style="margin-bottom:12px">A look at the finished job</h2>
    <p class="lede" style="margin-bottom:30px;color:var(--s-soft)">Most of this ends up behind a basement door, so it's worth seeing before you hire anyone.</p>
    <div class="pair">
      <figure>{img("boiler-old-low","The old boiler, black and white photo: dusty jacket, corroded fittings and a bucket under the piping",1129,1504)}<figcaption><span class="tag">Before</span> 26 years old, with multiple parts due for replacement.</figcaption></figure>
      <figure>{img("boiler-new-indirect","New high-efficiency boiler on a concrete pad beside an indirect water heater, with new copper piping, three zone valves and an Atlas HVAC sticker on the tank",1129,1610)}<figcaption><span class="tag red">After</span> New high-efficiency boiler and indirect water heater, in within 48 hours.</figcaption></figure>
    </div>
    <div class="words">
      <p class="h3" style="font-family:var(--slab)">“After 26 years, and with multiple components needing replacement for safe operation, this customer's boiler met its end of life. Within 48 hours of our explanation to the customer, and with the help of Griffiths Family Electrical, we were able to deliver a brand new high efficiency system equipped for the future.”</p>
      <div>{fbwidget()}<a class="btn" href="work.html" style="margin-top:18px">See more recent work</a></div>
    </div>
  </div>
</section>

<section class="sect warm" id="why">
  <div class="wrap">
    <div class="catcol"><figure class="cat">
      {img("cat-stove","An orange cat stretched out on its back on the rug in front of a newly installed black stove with a fire going",887,970)}
      <figcaption>“Our friends seem to be enjoying their new installation...” Atlas HVAC, on Facebook.</figcaption>
    </figure>
    <blockquote class="rec">{FBICON}<p>“{JEREMY}”</p><p class="cite"><b>Jeremy Sibold</b> <span>recommends Atlas HVAC on Facebook</span></p></blockquote></div>
    <div>
      <p class="label">Why Atlas</p>
      <h2 class="h2">What you get</h2>
      <div class="promises">
        <div><h3 class="h3">A written quote before we start</h3><p>You approve a number first, not after. If we open something up and the scope changes, we stop and talk to you before the meter runs.</p></div>
        <div><h3 class="h3">Specialists, not generalists</h3><p>Heat pumps, hydronics and water heaters are what we do every day. You get someone who has seen your system before, not someone learning on it.</p></div>
        <div><h3 class="h3">Sized for your house</h3><p>Most comfort complaints trace back to equipment that was never matched to the building. We do the math before we quote the unit.</p></div>
        <div><h3 class="h3">We service what we install</h3><p>The same people who put the system in are the ones who come back for it. Nothing gets handed off once the invoice clears.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="sect towns-home">
  <div class="wrap">
    <h2 class="h2">Where we work</h2>
    <p class="towns-inline">{towns_inline}</p>
    <p class="lede">We cover central and northern Vermont. These are the towns we're in most often. If you're somewhere else in the region, call and ask. <a class="textlink" href="areas.html">See them on the map</a></p>
  </div>
  <img class="valley" src="img/art/valley.webp" width="1129" height="367" alt="" loading="lazy">

</section>

<section class="sect dark ask">
  <div class="wrap">
    <div>
      <h2 class="h2">Tell us about the job</h2>
      <p class="lede" style="margin-top:18px;color:var(--s-soft)">Tell us what you're working with and we'll come back with a written quote. The more detail you give, like system age, fuel and what the house does, the closer the first number will be.</p>
    </div>
    <div>
      <dl class="plate" style="margin-bottom:24px">
        <div><dt>Call</dt><dd><a href="tel:{TELH}">{TEL}</a></dd></div>
        <div><dt>Hours</dt><dd><span class="nw">Mon–Sat, 7am–7pm</span>. After hours as needed.</dd></div>
        <div><dt>Reply</dt><dd>We get back to you the same day.</dd></div>
      </dl>
      <a class="btn main" href="quote.html">Start my quote request</a>
    </div>
  </div>
</section>
'''
LD = {"@context":"https://schema.org","@type":"HVACBusiness","name":"Atlas HVAC LLC","url":"https://www.atlasvt.com/","telephone":"+1-802-735-7059","email":MAIL,
      "image":"https://www.atlasvt.com/img/share.jpg","areaServed":[{"@type":"City","name":t+", Vermont"} for t,_,_ in TOWNS],
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"07:00","closes":"19:00"}],
      "founder":{"@type":"Person","name":"Drew Forcier"},"sameAs":[FB]}
page("index.html","Atlas HVAC | Heating, cooling and hot water for Vermont homes",
     "Heat pumps, boilers and water heaters for homes in central and northern Vermont. Written quote before any work starts. Call (802) 735-7059.", home, ld=LD)

# ---------------------------------------------------------------- SERVICES
SPOT = {'heat-pumps':'<img class="spot" src="img/art/heatpump.webp" width="560" height="522" alt="" loading="lazy">','mini-splits':'<img class="spot" src="img/art/minisplit.webp" width="560" height="295" alt="" loading="lazy">','boilers':'<img class="spot" src="img/art/boiler.webp" width="235" height="560" alt="" loading="lazy">','radiant':'<img class="spot" src="img/art/radiant.webp" width="539" height="560" alt="" loading="lazy">','water-heaters':'<img class="spot" src="img/art/waterheater.webp" width="196" height="560" alt="" loading="lazy">','furnaces':'<img class="spot" src="img/art/furnace.webp" width="258" height="560" alt="" loading="lazy">','central-air':'<img class="spot" src="img/art/centralair.webp" width="560" height="524" alt="" loading="lazy">','maintenance':'<img class="spot" src="img/art/tools.webp" width="520" height="560" alt="" loading="lazy">'}
SVC = {i:(n,d) for i,n,d in SERVICES}
PROOF = {
 'boilers': f'<figure class="proof">{img("boiler-new-indirect","New boiler and indirect water heater with copper piping and zone valves on a plywood wall",1129,1610,sizes="(max-width:820px) 92vw, 360px")}<figcaption>A new high-efficiency boiler with an indirect water heater, so the hot water comes from the same burner that heats the house. <a class="textlink" href="work.html">See the job</a></figcaption></figure>',
 'radiant': f'<blockquote class="proof say"><p>“{WENDY[1].split("! ")[0]}!”</p><p class="cite"><b>Wendy Garrapy</b> on Facebook. <a class="textlink" href="about.html#reviews">Her whole post</a></p></blockquote>',
 'maintenance': f'<div class="proof two"><figure>{img("navien-tankless","Navien tankless unit on a wall with an Atlas HVAC LLC sticker and a combustion analyzer printout taped to the case",1129,1435,sizes="(max-width:820px) 46vw, 300px")}<figcaption>Our sticker on the case, and the combustion analyzer printout taped beside it.</figcaption></figure><figure>{img("filter-screen","A hand holding an intake screen clogged with debris in front of the unit it came out of",1129,1216,sizes="(max-width:820px) 46vw, 300px")}<figcaption>What came out of one intake screen, the kind of small failure annual service catches.</figcaption></figure></div>',
}
def row(i):
    n,d = SVC[i]
    return f'<article id="{i}" class="crow{" has" if i in PROOF else ""}"><div class="cplate">{SPOT[i]}</div><div class="cbody"><h3>{n}</h3><p>{d}</p><a class="textlink ask-link" href="quote.html#job-{i}">Ask for a quote on this</a></div>{PROOF.get(i,"")}</article>'
GROUPS = [("Heat pumps and cooling",["heat-pumps","mini-splits","central-air"]),("Boilers and hot water",["boilers","radiant","water-heaters"]),("Furnaces and upkeep",["furnaces","maintenance"])]
cat = "".join(f'<section class="cgroup"><h2>{g}</h2><div class="crows{" tri" if not any(i in PROOF for i in ids) else ""}">{"".join(row(i) for i in ids)}</div></section>' for g,ids in GROUPS)
jump = "".join(f'<li><a href="#{i}">{n}</a></li>' for i,n,_ in SERVICES)
services = f"""
<section class="svc-top cat-top light">
  <div class="wrap">
    <div class="ct-words">
      <h1>What we work on</h1>
      <p class="lede">We focus on heat pumps, hydronic systems and water heaters rather than covering everything badly. If what you need isn't listed here, call and ask. We'll either do it or point you to someone who will.</p>
      <div class="btns"><a class="btn main" href="quote.html">Request a quote</a><a class="btn" href="tel:{TELH}">Call {TEL}</a></div>
    </div>
    <nav class="ct-index" aria-label="Services on this page"><p class="label">On this page</p><ol>{jump}</ol></nav>
  </div>
</section>

<section class="catalog light">
  <div class="wrap">
    {cat}
    <div class="else"><p>Something else? If it isn't listed, ask anyway. We'll take it on or point you to someone who will.</p><div class="btns"><a class="btn main" href="quote.html#job-something-else">Request a quote</a><a class="btn" href="tel:{TELH}">Call {TEL}</a></div></div>
  </div>
</section>

<section class="sect dark">
  <div class="wrap">
    <h2 class="h2">How a job goes</h2>
    <ol class="steps">
      <li><b>You tell us what you have</b><span>System age, fuel and what the house does. The more detail, the closer the first number.</span></li>
      <li><b>We do the math</b><span>Equipment gets sized for your house before we quote the unit.</span></li>
      <li><b>You get a written quote</b><span>You approve a number first, not after.</span></li>
      <li><b>We do the work</b><span>If we open something up and the scope changes, we stop and talk to you before the meter runs.</span></li>
      <li><b>We come back for it</b><span>The same people who put the system in are the ones who service it.</span></li>
    </ol>
  </div>
</section>
"""
page("services.html","Services | Heat pumps, boilers, water heaters | Atlas HVAC",
     "Cold-climate heat pumps, ductless mini-splits, boilers, radiant and baseboard, water heaters, furnaces, central air and tune-ups in central and northern Vermont.", services, "services.html")

# ---------------------------------------------------------------- WORK
work = f'''
<section class="work-top dark">
  <div class="wrap">
    <div class="heads">
      <h1>Recent work</h1>
      <p>Most of this ends up behind a basement door, so it's worth seeing before you hire anyone.</p>
    </div>
    <div class="triptych">
      <figure>{img("boiler-old-top","Black and white photo of the old system: a steel expansion tank hung from the joists above galvanized flue pipe",1129,1504,sizes="(max-width:820px) 46vw, 31vw")}<figcaption><span class="tag">Before</span> The old expansion tank and flue.</figcaption></figure>
      <figure>{img("boiler-old-low","Black and white photo of the old boiler: dusty jacket, corroded fittings and a bucket under the piping",1129,1504,eager=True,sizes="(max-width:820px) 46vw, 31vw")}<figcaption><span class="tag">Before</span> The boiler, 26 years in.</figcaption></figure>
      <figure>{img("boiler-new-indirect","New high-efficiency boiler beside an indirect water heater, with new copper piping, three zone valves and an Atlas HVAC sticker on the tank",1129,1610,eager=True,sizes="(max-width:820px) 46vw, 33vw")}<figcaption><span class="tag red">After</span> The replacement, in within 48 hours.</figcaption></figure>
    </div>
    <article class="job" style="border-top:0;padding-top:30px">
      <div><h2>A 26&#8209;year&#8209;old boiler, replaced inside 48 hours</h2><p class="meta">Boiler &amp; indirect water heater. With Griffiths Family Electrical.</p></div>
      <div class="body"><p class="lede">“After 26 years, and with multiple components needing replacement for safe operation, this customer's boiler met its end of life. Within 48 hours of our explanation to the customer, and with the help of Griffiths Family Electrical, we were able to deliver a brand new high efficiency system equipped for the future.”</p><p class="cite">Atlas HVAC <span>on Facebook</span></p></div>
    </article>
  </div>
</section>

<section class="light" style="padding:clamp(20px,3vw,40px) 0 clamp(48px,6vw,80px)">
  <div class="wrap">
    <article class="job" style="border-top:0">
      <div><h2>Radiant floor heat, working for the first time in four years</h2><p class="meta">Radiant &amp; baseboard. A two-day diagnosis.</p></div>
      <div class="body"><p class="lede">“Today was the first morning in 4 years of living in our house that we woke up with our radiant floor heating working 100%! We’ve had multiple people come out over the years to look at it, but no one could ever figure out the problem.”</p><p>“Drew has been here the last two days and finally figured it out and got everything working the way it should!”</p><p class="cite">Wendy Garrapy <span>on Facebook.</span> <a class="textlink" href="about.html#reviews">Her whole post</a></p></div>
    </article>
    <article class="job">
      <div><h2>A combustion check, with the printout to prove it</h2><p class="meta">Maintenance &amp; tune-ups.</p></div>
      <div class="body"><p class="lede">“Complete combustion is the foundation of a safe heating system. Thanks to this homeowner staying on top of their maintenance, we were able to come out, clean the appliance, and confirm safe combustion with our precision combustion analyzer.”</p><p>“One small choice now may prevent much bigger problems in the dead of winter.”</p><p class="cite">Atlas HVAC <span>on Facebook</span></p>
        <div class="shots">
          <figure>{img("navien-tankless","Navien tankless unit with an Atlas HVAC LLC sticker and the combustion analyzer printout taped to the case",1129,1435,sizes="(max-width:820px) 44vw, 300px")}<figcaption>The printout, taped to the unit.</figcaption></figure>
          <figure>{img("filter-screen","A hand holding an intake screen clogged with debris",1129,1216,sizes="(max-width:820px) 44vw, 300px")}<figcaption>What the intake screen had caught.</figcaption></figure>
        </div>
      </div>
    </article>
    <article class="job">
      <div><h2>A 40-year-old boiler, retired</h2><p class="meta">Boilers &amp; hydronic heat.</p></div>
      <div class="body"><p class="lede">“After 40 years of providing heat, their old boiler was ready to retire. With some reconfiguring, we installed an easy-to-service system that's ready for the next 30+ years.”</p><p class="cite">Atlas HVAC <span>on Facebook.</span> <a class="textlink" href="{FB}">Watch the video there</a></p></div>
    </article>
  </div>
</section>

<section class="sect dark catband">
  <div class="wrap">
    <figure>{img("cat-stove","An orange cat stretched out on its back on the rug in front of a newly installed black stove with a fire going",887,970)}</figure>
    <blockquote>
      <p class="label">Customer inspection</p>
      <p class="big">“Our friends seem to be enjoying their new installation...”</p>
      <p class="cite">Atlas HVAC <span>on Facebook.</span></p>
    </blockquote>
  </div>
</section>

<section class="sect light">
  <div class="wrap">
    <h2 class="h2">More finished jobs</h2>
    <ul class="bench">
      <li><b>Hydronics</b><span>Four-zone pump assembly built on the bench before it went in. Isolation valves on every circulator, so a future pump swap is a ten-minute job.</span></li>
      <li><b>Heating</b><span>High-efficiency condensing boiler and multi-zone manifold, sized and piped for the house it heats.</span></li>
      <li><b>Cooling</b><span>Central air heat pump, raised up off the ground to clear the snow. Air conditioning all summer and efficient heat all winter, through the ducts the house already has.</span></li>
      <li><b>Hot water</b><span>Tankless unit on a stone foundation wall. Endless hot water, and the floor space back.</span></li>
      <li><b>Boiler &amp; tank</b><span>Indirect water heater running off the boiler. Hot water from the same burner that heats the house.</span></li>
    </ul>
    <div class="else" style="border-bottom:0"><p>Your job next. Tell us what you're working with and we'll come back with a written quote.</p><a class="btn main" href="quote.html">Request a quote</a></div>
  </div>
</section>
'''
page("work.html","Recent work | Boiler, radiant and hot water jobs | Atlas HVAC",
     "Finished jobs from Atlas HVAC in Vermont: a 26-year-old boiler replaced inside 48 hours, radiant floor heat fixed after four years, combustion checks and more.", work, "work.html")

# ---------------------------------------------------------------- AREAS
MAP = (pathlib.Path(__file__).parent/"docs"/"map.svg").read_text()
MAP2 = (pathlib.Path(__file__).parent/"docs"/"map2.svg").read_text()
tl = "".join(f'<li><button type="button" data-i="{i}">{t}</button></li>' for i,(t,_,_) in enumerate(TOWNS))
areas = f'''
<section class="areas-top at2 light">
  <div class="wrap">
    <div class="at-head">
      <h1>Where we work</h1>
      <p class="lede">We cover central and northern Vermont. These are the towns we're in most often. If you're somewhere else in the region, call and ask.</p>
    </div>
    <div class="at-map"><div class="mapwrap">{MAP}</div><div class="closeup"><p class="label">Around Burlington, close up</p>{MAP2}</div></div>
    <div class="at-list">
      <ul class="townlist" id="townlist">{tl}</ul>
      <div class="btns"><a class="btn main" href="quote.html">Request a quote</a><a class="btn" href="tel:{TELH}">Call {TEL}</a></div>
    </div>
  </div>
</section>

<section class="sect dark">
  <div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:clamp(24px,5vw,72px);align-items:start">
    <div><h2 class="h2">Not on the list?</h2><p class="lede" style="margin-top:16px;color:var(--s-soft)">The list is where we are most often, not a fence. If you're somewhere else in central or northern Vermont, call and ask.</p></div>
    <dl class="plate">
      <div><dt>Call</dt><dd><a href="tel:{TELH}">{TEL}</a></dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
      <div><dt>Hours</dt><dd><span class="nw">Mon–Sat, 7am–7pm</span></dd></div>
      <div><dt>After hours</dt><dd>As needed</dd></div>
    </dl>
  </div>
</section>
'''
page("areas.html","Service areas | Burlington to St. Johnsbury | Atlas HVAC",
     "Atlas HVAC works across central and northern Vermont: Burlington, Essex, Williston, Montpelier, Barre, Stowe, St. Albans, St. Johnsbury, Middlebury and more.", areas, "areas.html")

# ---------------------------------------------------------------- ABOUT
wendy_full = "".join(f"<p>{p}</p>" for p in WENDY)
about = f'''
<section class="about-top light">
  <div class="wrap">
    <h1>About Atlas HVAC, in a customer's words</h1>
    <blockquote>
      <p class="q">“{JEREMY}”</p>
      <p class="cite">Jeremy Sibold <span>recommends Atlas HVAC on Facebook</span></p>
    </blockquote>
  </div>
</section>

<section class="sect dark drew">
  <div class="wrap">
    <figure>
      {img("drew","Drew, founder of Atlas HVAC, standing in a basement mechanical room in front of copper boiler piping, an indirect water heater and an expansion tank",1129,1502,sizes="(max-width:820px) 100vw, 44vw")}
      <figcaption>Drew Forcier, founder. Tool bags on the floor, copper on the wall.</figcaption>
    </figure>
    <div>
      <p class="label">Drew, founder</p>
      <h2 class="h2">We service what we install</h2>
      <p class="lede" style="margin-top:20px;color:var(--s-soft)">Atlas HVAC is Drew Forcier's shop. Heat pumps, hydronics and water heaters are what we do every day, so you get someone who has seen your system before, not someone learning on it.</p>
      <p style="color:var(--s-soft);max-width:38em">The same people who put the system in are the ones who come back for it. Nothing gets handed off once the invoice clears. The 26-year-old boiler on our <a class="textlink" href="work.html">recent work</a> page went in with the help of Griffiths Family Electrical.</p>
      <div class="voice">
        <blockquote>“We hope that we can spend all of thanksgiving with friends and family. We hope that community members have warm houses and hot water for their guests. Emergency's happen. That's why we will be keeping our phones ON!”<p class="cite" style="margin:12px 0 0">Atlas HVAC <span>on Facebook, the week of Thanksgiving</span></p></blockquote>
        <dl class="plate">
          <div><dt>Hours</dt><dd><span class="nw">Mon–Sat, 7am–7pm</span></dd></div>
          <div><dt>After hours</dt><dd>As needed</dd></div>
          <div><dt>Call</dt><dd><a href="tel:{TELH}">{TEL}</a></dd></div>
        </dl>
      </div>
    </div>
  </div>
</section>

<section class="sect light" id="reviews">
  <div class="wrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:clamp(28px,6vw,96px);align-items:start">
    <div><h2 class="h2">Four years, then two days</h2><p class="lede" style="margin-top:18px">In four years of living in her house, Wendy Garrapy had not woken up to her radiant floor heat working 100%. This is her post, word for word.</p>
      <a class="btn main" href="quote.html" style="margin-top:8px">Request a quote</a></div>
    <div class="fullrev">
      <blockquote>{wendy_full}</blockquote>
      <p class="cite">Wendy Garrapy <span>on Facebook</span></p>
    </div>
  </div>
</section>
'''
page("about.html","About Drew and Atlas HVAC | Vermont heating and cooling",
     "Atlas HVAC is Drew Forcier's heating, cooling and hot water shop in Vermont. Read what customers say and how to reach him.", about, "about.html")

# ---------------------------------------------------------------- CAREERS
roles_file = pathlib.Path(__file__).parent / "docs" / "careers-roles.html"
roles = roles_file.read_text(encoding="utf-8") if roles_file.exists() else ""
careers = f'''
<section class="car-top light">
  <div class="wrap">
    <div>
      <h1>Work at Atlas</h1>
      <p class="lede">Heat pumps, hydronics and water heaters are what we do every day. If that is the work you want to be doing in central and northern Vermont, get in touch with Drew.</p>
      <p style="max-width:36em;margin-top:14px">When you write, say what systems you have worked on, any licenses you hold and where you are based.</p>
      <div class="btns" style="margin-top:22px"><a class="btn main" href="mailto:{MAIL}?subject=Working%20at%20Atlas%20HVAC">Email Drew about work</a><a class="btn" href="tel:{TELH}">Call {TEL}</a></div>
    </div>
    <dl class="plate">
      <div><dt>Email</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
      <div><dt>Call</dt><dd><a href="tel:{TELH}">{TEL}</a></dd></div>
      <div><dt>Where</dt><dd>Central &amp; northern Vermont</dd></div>
      <div><dt>The work</dt><dd>Heat pumps, boilers &amp; hydronics, water heaters</dd></div>
    </dl>
  </div>
</section>
{roles}
<section class="sect dark car-posts">
  <div class="wrap">
    <h2 class="h2">What the work looks like, in Atlas's own posts</h2>
    <div class="cp">
      <figure>{img("boiler-new-indirect","New boiler and indirect water heater with copper piping and zone valves on a plywood wall",1129,1610,sizes="(max-width:820px) 60vw, 26vw")}</figure>
      <div class="cp-q">
        <blockquote><p>“Within 48 hours of our explanation to the customer, and with the help of Griffiths Family Electrical, we were able to deliver a brand new high efficiency system equipped for the future.”</p></blockquote>
        <blockquote><p>“Complete combustion is the foundation of a safe heating system.”</p></blockquote>
        <blockquote><p>“Emergency's happen. That's why we will be keeping our phones ON!”</p></blockquote>
        <p class="cite">Atlas HVAC <span>on Facebook</span></p>
        <a class="btn" href="work.html">See the jobs behind these</a>
      </div>
    </div>
  </div>
</section>
'''
page("careers.html","Careers | Work at Atlas HVAC in Vermont",
     "Work on heat pumps, boilers and water heaters with Atlas HVAC in central and northern Vermont. Email or call Drew.", careers, "careers.html")

# ---------------------------------------------------------------- QUOTE
jobs = "".join(f'<label><input type="radio" name="job" id="job-{i}" value="{html.escape(n)}"><span>{n}</span></label>' for i,n,_ in SERVICES) + '<label><input type="radio" name="job" id="job-something-else" value="Something else"><span>Something else</span></label>'
quote = f'''
<section class="quote-top q2 light">
  <div class="wrap">
    <div class="q-intro">
      <h1>Tell us about the job</h1>
      <p class="lede">Tell us what you're working with and we'll come back with a written quote. The more detail you give, like system age, fuel and what the house does, the closer the first number will be.</p>
    </div>
    <div class="q-main">
      <div class="ticket">
        <div class="ticket-head"><span>Atlas HVAC LLC</span><span>Quote request</span></div>
        <div class="t-body"><ol class="q-rail" id="q-rail" aria-hidden="true"><li><b>When</b><span></span></li><li><b>The job</b><span></span></li><li><b>You</b><span></span></li><li><b>Where</b><span></span></li><li><b>Details</b><span></span></li></ol><div class="t-main"><form id="quote-form" novalidate>
          <fieldset class="step" data-step>
            <legend>When would you like this done?</legend>
            <div class="choices"><label><input type="radio" name="when" id="when-week" value="This week"><span>This week</span></label><label><input type="radio" name="when" id="when-ahead" value="Schedule ahead"><span>Schedule ahead</span></label></div>
          </fieldset>
          <fieldset class="step" data-step>
            <legend>What's the job?</legend>
            <div class="choices">{jobs}</div>
          </fieldset>
          <div class="step" data-step>
            <div class="field"><label for="q-name">Your name</label><input id="q-name" name="name" autocomplete="name" required></div>
            <div class="two">
              <div class="field"><label for="q-phone">Phone</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
              <div class="field"><label for="q-email">Email</label><input id="q-email" name="email" type="email" autocomplete="email"></div>
            </div>
          </div>
          <div class="step" data-step>
            <div class="field"><label for="q-address">Service address</label><input id="q-address" name="address" autocomplete="street-address"></div>
            <div class="field"><label for="q-town">Town or ZIP</label><input id="q-town" name="town" autocomplete="address-level2"></div>
          </div>
          <div class="step" data-step>
            <div class="field"><label for="q-details">Details</label><small>System age, fuel, what the house does.</small><textarea id="q-details" name="details"></textarea></div>
          </div>
          <p class="err" id="q-err" role="alert" hidden></p>
          <div class="stepnav">
            <button class="btn" type="button" id="q-back" hidden>Back</button>
            <button class="btn main" type="button" id="q-next" hidden>Next</button>
            <button class="btn main" type="submit" id="q-send">Request a quote</button>
            <span class="count" id="q-count" aria-live="polite"></span>
          </div>
          <p class="form-note">We get back to you the same day, and you'll get a confirmation email right away. Your details go to us only. We don't sell or share them.</p>
        </form>
        <div class="done" id="q-done" hidden tabindex="-1">
          <svg class="tick" viewBox="0 0 48 48" width="48" height="48" aria-hidden="true"><circle cx="24" cy="24" r="21"/><path d="M14 25l7 7 13-15"/></svg>
          <h2>Thanks. That's everything we need.</h2>
          <p class="lede">This is a preview of the new site, so nothing was sent. On the live site this goes straight to Atlas HVAC and we get back to you the same day.</p>
          <p>Need it sooner? Call <a class="textlink" href="tel:{TELH}">{TEL}</a>.</p>
        </div>
      </div></div></div>
    </div>
    <div class="q-call"><aside class="callbox dark">
      <p class="label">Rather talk?</p>
      <a class="num" href="tel:{TELH}">{TEL}</a>
      <dl class="plate">
        <div><dt>Hours</dt><dd><span class="nw">Mon–Sat, 7am–7pm</span></dd></div>
        <div><dt>After hours</dt><dd>As needed</dd></div>
        <div><dt>Email</dt><dd><a href="mailto:{MAIL}" style="word-break:break-word">{MAIL}</a></dd></div>
        <div><dt>Area</dt><dd>Central &amp; northern Vermont</dd></div>
      </dl>
      <p style="margin:20px 0 0;color:var(--s-soft);font-size:15.5px">Gas smell, CO alarm, fire or flooding? Get everyone out and call 911 first. This form is not an emergency contact.</p>
    </aside></div>
    <div class="q-recs"><blockquote class="rec q-rec">{FBICON}<p>“{JEREMY}”</p><p class="cite"><b>Jeremy Sibold</b> <span>recommends Atlas HVAC on Facebook</span></p></blockquote><blockquote class="rec q-rec">{FBICON}<p>“{WENDY[2]}”</p><p class="cite"><b>Wendy Garrapy</b> <span>on Facebook, about her radiant floor heat.</span> <a class="textlink" href="about.html#reviews">Read her whole post</a></p></blockquote></div>
  </div>
</section>
<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={{}},t={{}},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{{t[e.target.id]=1;h?.snapshot(()=>({{_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}}))}},true);h?.ready(async d=>{{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{{bubbles:true}}))}})}})</script>
'''
page("quote.html","Request a quote | Atlas HVAC, Vermont",
     "Tell Atlas HVAC about your heating, cooling or hot water job and get a written quote. Or call (802) 735-7059, Mon to Sat, 7am to 7pm.", quote, "quote.html")

# ---------------------------------------------------------------- 404
nf = f'''
<section class="plain light nf"><div class="wrap">
  <figure>{img("boiler-old-low","Black and white photo of the old boiler: dusty jacket, corroded fittings and a bucket under the piping",1129,1504,sizes="(max-width:820px) 100vw, 440px")}<figcaption>The boiler, 26 years in, before we replaced it.</figcaption></figure>
  <div>
  <p class="label">Page not found</p>
  <h1>This page has been retired</h1>
  <p class="lede">Like the 26-year-old boiler in the photo, it isn't here any more. Everything on the new site is one step away, or call {TEL} and ask.</p>
  <div class="btns" style="margin-top:20px"><a class="btn main" href="index.html">Go to the home page</a><a class="btn" href="quote.html">Request a quote</a></div>
  <ul class="nf-list">
    <li><a href="services.html"><b>Services</b><span>Heat pumps, mini-splits, boilers, radiant, water heaters, furnaces, central air, tune-ups</span></a></li>
    <li><a href="work.html"><b>Recent work</b><span>Jobs from Atlas's own posts, with the photos</span></a></li>
    <li><a href="areas.html"><b>Service areas</b><span>The twenty towns we work in most, on a map</span></a></li>
    <li><a href="about.html"><b>About</b><span>Drew, and what customers have written</span></a></li>
    <li><a href="careers.html"><b>Careers</b><span>Working with us</span></a></li>
  </ul>
  </div>
</div></section>'''
page("404.html","Page not found | Atlas HVAC","This page could not be found on the Atlas HVAC website.", nf)

# sitemap + robots
pages = ["","services.html","work.html","areas.html","about.html","careers.html","quote.html"]
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>https://www.atlasvt.com/{p}</loc></url>\n" for p in pages)+"</urlset>\n")
(OUT/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://www.atlasvt.com/sitemap.xml\n")
print("built", sorted(p.name for p in OUT.glob("*.html")))

# cache-bust: stamp every page with the current time so browsers fetch the new stylesheet and script
import time as _t, re as _re
_v = str(int(_t.time()))
for _f in (pathlib.Path(__file__).parent/"site").glob("*.html"):
    _f.write_text(_re.sub(r'(site\.(?:css|js))\?v=\d+', r'\1?v='+_v, _f.read_text()))
