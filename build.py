# EduTech site generator. Run: python build.py  (optional - the generated files are already included)
import json, html
DOMAIN = "https://eqsedii.github.io"   # change if you attach a custom domain
WA = "254790279391"
PHONE1, PHONE2 = "0790 279391", "0790 902213"
EMAIL = "edutechaqua@gmail.com"
FB = "https://www.facebook.com/share/1EASdMwWGu/"
MAP_SHORT = "https://maps.app.goo.gl/kMAxKdYCXJrP4BzM8"
NAME = "EDUTECH AQUA TECHNICAL SERVICES"

CATS = ["RO Plants","Vending & ATMs","Refill Stations","Filters & Membranes","Pumps & Dosing","UV & Sterilizers","Valves & Vessels","Chemicals & Accessories"]
P = [
 ("p09","Compact RO Water Purification Plant","RO Plants","Blue FRP pre-treatment vessels, stainless control panel and storage tank in one neat system.",1),
 ("p29","Skid-Mounted RO Plant with Booster Pump","RO Plants","Frame-mounted reverse osmosis unit with flow meters, gauges and a multistage pump.",1),
 ("p34","Stainless Steel RO System","RO Plants","Twin-panel stainless system with vertical multistage pump and filter housings.",0),
 ("p13","Industrial RO Plant, Blue Membrane Housings","RO Plants","High-capacity reverse osmosis train for factories, schools and estates.",1),
 ("p00","Multi-Membrane Industrial RO Unit","RO Plants","Multiple membrane vessels for large daily output and low running cost.",0),
 ("p08","Commercial RO Treatment Line","RO Plants","Complete treatment line with pressure gauges and PVC process piping.",0),
 ("p02","Stainless Panel RO System","RO Plants","Robust RO skid with clear flow indicators, built for daily commercial use.",0),
 ("p33","Softener + RO Combination System","RO Plants","Twin softener tanks feeding a stainless RO skid for hard-water areas.",0),
 ("p01","Twin FRP Softener RO Plant","RO Plants","Installed twin-vessel plant with RO stage and plumbing finished on site.",0),
 ("p05","Large-Scale Water Treatment Installation","RO Plants","Complete plant room install: vessels, RO skid and stainless storage tank.",0),
 ("p04","Outdoor Treatment Skid","RO Plants","Weather-ready filtration skid suited to borehole and municipal water.",0),
 ("p12","Packaged Borehole Treatment Plant","RO Plants","Compact green-vessel plant with pump and filtration for borehole water.",0),
 ("p03","Milk / Water ATM Dispenser","Vending & ATMs","Self-service vending ATM with a bright, branded cabinet. Ideal for fresh milk or water.",1),
 ("p18","Fresh Milk ATM, Front View","Vending & ATMs","Standalone fresh milk vending unit ready for dairy cooperatives and shops.",0),
 ("p19","Fresh Milk ATM, Side View","Vending & ATMs","Weather-tough cabinet designed for outdoor roadside and market sites.",0),
 ("p20","Purified Drinking Water Station","Refill Stations","Branded purified water station with dispensing taps and a clean tiled counter.",1),
 ("p31","Water Refill Station Sink Unit","Refill Stations","Stainless sink-top refill station with branded signage and drainage.",0),
 ("p35","Water Refill Station Counter","Refill Stations","Full counter-style refill outlet for 20L bottles, ready to trade.",0),
 ("p28","Refill Rack with Filtration","Refill Stations","Mini refill system with blue filter housings and a bottle rack.",0),
 ("p10","PP Sediment Filter Cartridges","Filters & Membranes","Spun polypropylene cartridges that trap sand, rust and suspended particles.",0),
 ("p14","Cartridge Filters (Box)","Filters & Membranes","Boxed replacement cartridges for fast, clean servicing.",0),
 ("p22","Vontron RO Membranes","Filters & Membranes","High-rejection 4040 reverse osmosis membranes for industrial plants.",1),
 ("p15","Filter Housing Heads","Filters & Membranes","Replacement caps and heads for cartridge housings.",0),
 ("p17","Filter Housing Cap","Filters & Membranes","Spare white housing cap for standard big-blue filter housings.",0),
 ("p11","Electromagnetic Dosing Pump","Pumps & Dosing","Accurate metering pump for chlorine, antiscalant and other chemical dosing.",0),
 ("p16","Dosing Pump with Control Head","Pumps & Dosing","Adjustable stroke dosing pump for continuous water treatment.",0),
 ("p23","Stainless UV Sterilizer","UV & Sterilizers","Stainless steel UV unit that destroys bacteria and viruses without chemicals.",1),
 ("p30","UV Sterilizer with Power Supply","UV & Sterilizers","Long-life UV lamp assembly with ballast, ready for plug-in installation.",0),
 ("p25","FRP Pressure Vessels","Valves & Vessels","Fibreglass softener and filter tanks in a range of sizes.",0),
 ("p24","Manual Control Valve","Valves & Vessels","Heavy-duty multiport manual valve for backwash and service cycles.",0),
 ("p26","Softener Control Valves","Valves & Vessels","Pair of control valves with levers for softeners and sand filters.",0),
 ("p27","Multiport Valve","Valves & Vessels","Industrial multiport valve with hand wheel for filter vessels.",0),
 ("p36","Valves, Fittings & Hose Set","Valves & Vessels","Assorted valves, fittings and flexible hose for plant installation.",0),
 ("p06","Antiscalant Chemical","Chemicals & Accessories","Antiscalant that protects RO membranes from scale and extends their life.",0),
 ("p21","Pressure Gauge","Chemicals & Accessories","Glycerine-ready pressure gauge for inlet and outlet monitoring.",0),
 ("p32","Handheld Inkjet Coding Printer","Chemicals & Accessories","Portable printer for batch codes and dates on bottles and packaging.",0),
]
products=[{"id":i+1,"name":n,"category":c,"caption":cap,"price":None,"image":f"media/{im}.jpg","featured":bool(f),"inStock":True} for i,(im,n,c,cap,f) in enumerate(P)]
json.dump({"categories":CATS,"products":products},open("products.json","w"),indent=1)

# ---------- icons ----------
WA_SVG='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'
FB_SVG='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#1877F2" d="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"/></svg>'
def ic(d): return f'<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I={"phone":ic('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>'),
"mail":ic('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>'),
"pin":ic('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>'),
"clock":ic('<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'),
"drop":ic('<path d="M12 2.7S5 10 5 15a7 7 0 0 0 14 0c0-5-7-12.3-7-12.3z"/>'),
"wrench":ic('<path d="M14.7 6.3a4 4 0 0 0 5 5L22 9.6a6 6 0 0 1-8.4 7.6L6 21a2.1 2.1 0 0 1-3-3l7.8-7.6A6 6 0 0 1 17.5 2z"/>'),
"shield":ic('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>'),
"cart":ic('<circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.7 13.4a2 2 0 0 0 2 1.6h9.7a2 2 0 0 0 2-1.6L23 6H6"/>'),
"cog":ic('<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>'),
"truck":ic('<path d="M1 3h15v13H1zM16 8h4l3 3v5h-7z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>'),
"flask":ic('<path d="M9 2h6M10 2v6L4 19a2 2 0 0 0 1.8 3h12.4A2 2 0 0 0 20 19l-6-11V2"/>'),
"store":ic('<path d="M3 9l2-6h14l2 6M3 9v12h18V9M3 9a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0"/>'),
}

def wa(msg): 
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(msg)}"

NAV=[("./","Home","home"),("about","About","about"),("services","Services","services"),("shop","Shop","shop"),("contact","Contact","contact")]

def head(title,desc,page,extra=""):
    slug = "" if page=="home" else page
    url=f"{DOMAIN}/{slug}"
    return f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#0a2540">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME.title()}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}/media/hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="media/icon.png"><link rel="apple-touch-icon" href="media/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<noscript><style>#loader{{display:none!important}}.rv{{opacity:1!important;transform:none!important}}</style></noscript>
{extra}</head>'''

BUBS=''.join(f'<i class="bb" style="left:{x}%;width:{s}px;height:{s}px;animation-delay:{d}s"></i>' for x,s,d in [(8,14,0),(22,22,.8),(38,10,1.6),(55,18,.4),(70,12,1.2),(84,24,.2),(94,10,1.9)])
def header(page):
    links="".join(f'<a href="{h}" class="{"on" if k==page else ""}">{t}</a>' for h,t,k in NAV)
    return f'''<body class="pg-{page}">
<div id="loader" class="show" aria-hidden="true">{BUBS}<div class="lwrap"><div class="lcard"><video muted playsinline preload="auto" src="media/loader.mp4"></video></div></div><div class="lbar"><i></i></div><p class="ltxt">Loading<span>.</span><span>.</span><span>.</span></p></div>
<header id="hd"><div class="wrap hd-in">
<a href="./" class="brand"><img src="media/icon.png" alt="" width="40" height="40"><span><b>EDUTECH AQUA</b><small>Technical Services</small></span></a>
<div class="hd-r"><nav id="nav">{links}<a href="{wa("Hello Edutech Aqua, I would like a quote.")}" class="btn btn-wa nav-cta">{WA_SVG}Get a Quote</a></nav>
<button id="cartbtn" aria-label="Open cart">{I["cart"]}<b id="cc">0</b></button>
<button id="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i><i></i></button></div>
</div></header>
<main>'''

def footer():
    fl="".join(f'<a href="{h}">{t}</a>' for h,t,k in NAV)
    return f'''</main>
<footer><div class="wrap fgrid">
<div><img class="flogo" src="media/logo.png" alt="Edutech Aqua Technical Services logo" loading="lazy"><p>Your trusted partner for water purification plants, vending machines, refill stations and spare parts across Kenya.</p>
<a class="fb btn-plain" href="{FB}" rel="noopener" aria-label="Follow Edutech Aqua on Facebook">{FB_SVG}<span>Follow us</span></a></div>
<div><h4>Explore</h4>{fl}<a href="shop">Spare Parts &amp; Machines</a></div>
<div><h4>Services</h4><a href="services">RO Plant Installation</a><a href="services">Water Vending Machines</a><a href="services">Refill Stations</a><a href="services">Servicing &amp; Repairs</a></div>
<div><h4>Contact</h4>
<a href="tel:+254790279391">{I["phone"]}{PHONE1}</a><a href="tel:+254790902213">{I["phone"]}{PHONE2}</a>
<a href="mailto:{EMAIL}">{I["mail"]}{EMAIL}</a>
<a href="{MAP_SHORT}" rel="noopener">{I["pin"]}Ruiru, Kihunguro Shell Petrol Station</a>
<span class="fl">{I["clock"]}Open 24 hours</span></div>
</div><div class="copy wrap">&copy; <span id="yr">2026</span> {NAME.title()}. All rights reserved.</div></footer>
<a id="top" href="#" aria-label="Back to top" class="btn-plain">&#8593;</a>
<div id="wa-float"><div id="wa-pop"><button id="wa-x" aria-label="Close">&times;</button><b>Chat with us</b><p>Need help? We reply fast.</p><a href="{wa("Hello Edutech Aqua, I need help with water treatment.")}" class="btn btn-wa sm">{WA_SVG}Start chat</a></div>
<a id="wa-btn" href="{wa("Hello Edutech Aqua, I need help with water treatment.")}" aria-label="Chat on WhatsApp">{WA_SVG}</a></div>
<div id="cov"></div>
<aside id="cart" aria-label="Shopping cart"><div class="ch"><h3>🛒 Your cart</h3><button id="cx" aria-label="Close cart">&times;</button></div>
<div id="citems"></div>
<form id="cform"><div id="ctot"></div><input name="n" placeholder="Your name" required autocomplete="name"><input name="p" type="tel" placeholder="Phone number e.g. 0712345678" required autocomplete="tel" inputmode="tel"><input name="l" placeholder="Location / notes (optional)"><button class="btn btn-wa" type="submit">{WA_SVG}Order on WhatsApp</button><small>You will be taken to WhatsApp with your order ready to send.</small></form></aside>
<div id="pm" role="dialog" aria-modal="true"><div class="pm-box"><button id="pm-x" aria-label="Close">&times;</button><div class="pm-img"><img id="pm-i" alt=""></div><div class="pm-b"><span class="tag2" id="pm-c"></span><h3 id="pm-n"></h3><p id="pm-d"></p><div class="pm-price" id="pm-p"></div><div class="qty"><button type="button" data-q="-1">&minus;</button><b id="pm-q">1</b><button type="button" data-q="1">+</button></div><div class="pm-btns"><button class="btn btn-primary" id="pm-add" type="button">🛒 Add to cart</button><a class="btn btn-wa" id="pm-wa" href="#">{WA_SVG}Enquire</a></div></div></div></div>
<div id="toast"></div>
<canvas id="fx" aria-hidden="true"></canvas>
<script src="app.js" defer></script></body></html>'''

def local_ld():
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"LocalBusiness","name":NAME.title(),"description":"Water purification plants, reverse osmosis systems, water and milk vending machines, refill stations and spare parts.","url":DOMAIN+"/","telephone":"+254790279391","email":EMAIL,"image":DOMAIN+"/media/hero.jpg","logo":DOMAIN+"/media/logo.png","openingHours":"Mo-Su 00:00-23:59","address":{"@type":"PostalAddress","streetAddress":"Kihunguro Shell Petrol Station","addressLocality":"Ruiru","addressCountry":"KE"},"sameAs":[FB]})+'</script>'

def card(p):
    price = f'KES {p["price"]:,}' if p["price"] else "Call for price"
    e=html.escape
    return f'''<article class="card pr" data-id="{p["id"]}" data-nm="{e(p["name"])}" data-price="{p["price"] or ""}" data-img="{p["image"]}" data-cat="{e(p["category"])}" data-cap="{e(p["caption"])}" data-name="{e((p["name"]+" "+p["caption"]).lower())}">
<button class="pimg" data-open aria-label="View {e(p["name"])}"><img src="{p["image"]}" alt="{e(p["name"])} - Edutech Aqua" loading="lazy" width="640" height="480"><span class="tag">{e(p["category"])}</span></button>
<div class="pb"><h3 data-open>{e(p["name"])}</h3><p>{e(p["caption"])}</p>
<div class="price">{price}</div><button class="btn btn-primary add" type="button">🛒 Add to cart</button></div></article>'''

def cta():
    return f'''<section class="cta"><div class="wrap rv"><h2>Ready for clean, safe water?</h2><p>Talk to our technicians today. Quotes are free and we are open 24 hours.</p>
<div class="btns"><a class="btn btn-wa" href="{wa("Hello Edutech Aqua, I would like a free quote.")}">{WA_SVG}WhatsApp us</a><a class="btn btn-light" href="tel:+254790279391">{I["phone"]}Call {PHONE1}</a></div></div></section>'''

def hero_small(h,sub):
    return f'<section class="phero"><div class="wrap"><h1>{h}</h1><p>{sub}</p></div><svg class="wave" viewBox="0 0 1440 60" preserveAspectRatio="none"><path d="M0 30C240 70 480 -10 720 30s480 40 720 0V60H0z"/></svg></section>'

SERV=[("drop","Reverse Osmosis Plants","Design, supply and installation of RO plants for homes, schools, hospitals, factories and bottling businesses, sized to your daily demand."),
("cog","Water Softening & Filtration","Sand, carbon and softener vessels with automatic or manual valves to remove hardness, iron, chlorine, taste and odour."),
("store","Water & Milk Vending Machines","Self-service ATMs for purified water and fresh milk. Low labour, hygienic and profitable for a growing neighbourhood business."),
("flask","Refill Stations","Turnkey refill outlets complete with counter, sinks, branding, purification and dispensing, ready to open for business."),
("shield","UV Sterilisation & Dosing","Chemical-free UV disinfection plus accurate dosing pumps for chlorine and antiscalant."),
("wrench","Servicing & Repairs","Membrane and cartridge replacement, backwashing, pump repair and routine maintenance so your plant never goes down."),
("cart","Spare Parts Supply","Membranes, cartridges, valves, gauges, dosing pumps, UV lamps and chemicals available over the counter or delivered."),
("truck","Delivery & Site Support","We move equipment to your site, commission it and train your staff to operate it with confidence.")]

def svc_cards(n=None):
    return "".join(f'<div class="card sv rv tilt"><div class="ico">{I[i]}</div><h3>{t}</h3><p>{d}</p></div>' for i,t,d in (SERV[:n] if n else SERV))

FAQ=[("Do you install water purification plants outside Ruiru?","Yes. We are based in Ruiru but supply, deliver and install plants across Kenya. Call or WhatsApp us with your location for a quote."),
("How do I know which RO plant size I need?","Tell us your daily water use, source (borehole, tank or municipal) and budget. We will recommend the right capacity and pre-treatment."),
("Do you sell spare parts only?","Yes, you can buy membranes, cartridges, valves, UV lamps, dosing pumps and chemicals without buying a full plant. Browse our shop."),
("Can you convert my existing plant or service it?","Absolutely. We service, repair and upgrade plants, including membrane and cartridge replacement."),
("What are your opening hours?","We are open 24 hours, so you can call or WhatsApp us any time.")]

def faq_html():
    items="".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
    ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]})+'</script>'
    return items+ld

pages={}
# ---------- HOME ----------
feat="".join(card(p) for p in products if p["featured"])
pages["index"]=head("Edutech Aqua Technical Services | Water Purification Plants & Vending Machines, Ruiru Kenya","Water purification plants, RO systems, water and milk vending machines, refill stations and spare parts in Ruiru, Kenya. Open 24 hours. Call 0790 279391.","home",local_ld())+header("home")+f'''
<section class="hero"><video autoplay muted loop playsinline poster="media/hero.jpg" preload="auto"><source src="media/hero.mp4" type="video/mp4"></video><div class="veil"></div><canvas id="bub" aria-hidden="true"></canvas>
<div class="hero-in wrap"><img class="hlogo" src="media/logo.png" alt="Edutech Aqua Technical Services - Water Treatment Solutions" width="700" height="505">
<p class="lead">Pure water, engineered for Kenya.<span class="hm"> Purification plants, vending machines and spare parts.</span></p>
<div class="btns"><a class="btn btn-primary" href="shop">{I["cart"]}Shop Products</a><a class="btn btn-wa" href="{wa("Hello Edutech Aqua, I would like a quote.")}">{WA_SVG}WhatsApp</a></div></div>
<a class="scroll" href="#start" aria-label="Scroll down"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 6 6 6 6-6"/><path d="m6 13 6 6 6-6"/></svg></a>
<svg class="wave" viewBox="0 0 1440 60" preserveAspectRatio="none"><path d="M0 30C240 70 480 -10 720 30s480 40 720 0V60H0z"/></svg></section>
<div class="marq" id="start"><div>{"".join(f"<span>{I['drop']}{t}</span>" for t in ["Reverse Osmosis Plants","Water ATMs","Milk Vending","Refill Stations","UV Sterilisers","Dosing Pumps","Membranes & Filters","24/7 Support"]*2)}</div></div>
<section class="sec"><div class="wrap"><div class="shead rv"><span class="eyebrow">What we do</span><h2>Complete water treatment solutions</h2><p>From the first water test to the last bolt, we design, supply, install and maintain systems that deliver clean, safe water every day.</p></div>
<div class="grid g4">{svc_cards(4)}</div><p class="center rv"><a class="btn btn-outline" href="services">View all services</a></p></div></section>
<section class="sec alt"><div class="wrap stats">
<div class="stat rv"><b data-n="24">0</b><span>Hours open, every day</span></div><div class="stat rv"><b data-n="{len(products)}" data-s="+">0</b><span>Products in our shop</span></div><div class="stat rv"><b data-n="8">0</b><span>Product categories</span></div><div class="stat rv"><b data-n="100" data-s="%">0</b><span>Focus on clean water</span></div></div></section>
<section class="sec"><div class="wrap"><div class="shead rv"><span class="eyebrow">Featured</span><h2>Popular machines &amp; parts</h2><p>A taste of what is in stock. Visit the shop for the full range.</p></div>
<div class="grid gp">{feat}</div><p class="center rv"><a class="btn btn-primary" href="shop">Browse the full shop</a></p></div></section>
<section class="sec alt"><div class="wrap two"><div class="rv"><span class="eyebrow">Why Edutech Aqua</span><h2>Built on skill, backed by service</h2>
<ul class="ticks"><li>Hands-on technicians who build and install plants themselves</li><li>Genuine parts such as Vontron RO membranes and quality valves</li><li>Plants sized to your real daily demand, not guesswork</li><li>After-sales servicing and fast spare parts supply</li><li>Open 24 hours with quick replies on WhatsApp</li></ul><a class="btn btn-primary" href="about">About us</a></div>
<div class="steps rv"><div><b>1</b><h4>Tell us your need</h4><p>Call or WhatsApp with your water source and daily use.</p></div><div><b>2</b><h4>Get a tailored quote</h4><p>We recommend the right plant and give a clear price.</p></div><div><b>3</b><h4>Install &amp; commission</h4><p>We deliver, set up, test and train your team.</p></div><div><b>4</b><h4>Ongoing support</h4><p>Servicing, repairs and spares whenever you need them.</p></div></div></div></section>
<section class="sec"><div class="wrap narrow"><div class="shead rv"><span class="eyebrow">FAQ</span><h2>Common questions</h2></div>{faq_html()}</div></section>
'''+cta()+footer()

# ---------- ABOUT ----------
pages["about"]=head("About Us | Edutech Aqua Technical Services, Ruiru","Learn about Edutech Aqua Technical Services, a Ruiru based team specialising in water purification machines, vending machines and servicing.","about")+header("about")+hero_small("About Edutech Aqua","Water treatment specialists based in Ruiru, serving all of Kenya")+f'''
<section class="sec"><div class="wrap two"><div class="rv"><span class="eyebrow">Our story</span><h2>Clean water is our craft</h2>
<p>Edutech Aqua Technical Services deals in water purification machines, water vending machines and everything that keeps them running. From a compact refill station to a full industrial RO plant, we build solutions that match your space, source water and budget.</p>
<p>We also supply milk and water vending ATMs, so entrepreneurs can serve their community with a modern, hygienic self-service outlet. Our shop stocks the membranes, cartridges, valves, UV sterilisers and dosing pumps that plant owners need.</p>
<p>Based at Kihunguro Shell Petrol Station in Ruiru, we are open 24 hours because water problems do not keep office hours.</p></div>
<div class="rv imgs"><img src="media/p09.jpg" alt="RO plant built by Edutech Aqua" loading="lazy"><img src="media/p20.jpg" alt="Purified water refill station" loading="lazy"></div></div></section>
<section class="sec alt"><div class="wrap"><div class="shead rv"><span class="eyebrow">Our values</span><h2>What we stand for</h2></div><div class="grid g3">
<div class="card sv rv tilt"><div class="ico">{I["shield"]}</div><h3>Quality first</h3><p>We use proven components so your plant delivers consistent water quality for years.</p></div>
<div class="card sv rv tilt"><div class="ico">{I["wrench"]}</div><h3>Honest service</h3><p>Clear advice and fair pricing. We recommend only what your water actually needs.</p></div>
<div class="card sv rv tilt"><div class="ico">{I["clock"]}</div><h3>Always available</h3><p>Open round the clock, with technicians ready to support you when it matters.</p></div></div></div></section>
<section class="sec"><div class="wrap"><div class="shead rv"><span class="eyebrow">Our work</span><h2>Installations &amp; machines</h2></div>
<div class="gal">{"".join(f'<button class="rv" data-zoom="media/{i}.jpg"><img src="media/{i}.jpg" alt="Edutech Aqua water treatment project" loading="lazy"></button>' for i in ["p01","p05","p13","p29","p03","p35","p31","p25"])}</div></div></section>
'''+cta()+footer()

# ---------- SERVICES ----------
pages["services"]=head("Services | RO Plants, Water ATMs, Refill Stations & Servicing | Edutech Aqua","Reverse osmosis plant installation, water softening, water and milk vending machines, refill stations, UV sterilisation, servicing and spare parts in Ruiru, Kenya.","services")+header("services")+hero_small("Our Services","Everything you need for safe, reliable water")+f'''
<section class="sec"><div class="wrap"><div class="grid g4">{svc_cards()}</div></div></section>
<section class="sec alt"><div class="wrap two"><div class="rv imgs"><img src="media/p13.jpg" alt="Industrial RO plant" loading="lazy"><img src="media/p03.jpg" alt="Vending ATM" loading="lazy"></div>
<div class="rv"><span class="eyebrow">Who we serve</span><h2>Solutions for every setting</h2><ul class="ticks"><li>Homes and apartments</li><li>Schools, colleges and hospitals</li><li>Bottled water and juice producers</li><li>Dairy cooperatives and milk sellers</li><li>Hotels, restaurants and offices</li><li>Entrepreneurs opening a refill station</li></ul><a class="btn btn-wa" href="{wa("Hello Edutech Aqua, I would like to discuss a water project.")}">{WA_SVG}Discuss your project</a></div></div></section>
'''+cta()+footer()

# ---------- SHOP ----------
chips='<button class="chip on" data-c="all">All</button>'+"".join(f'<button class="chip" data-c="{html.escape(c)}">{html.escape(c)}</button>' for c in CATS)
ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":p["id"],"item":{"@type":"Product","name":p["name"],"description":p["caption"],"image":DOMAIN+"/"+p["image"],"brand":{"@type":"Brand","name":"Edutech Aqua"}}} for p in products]})+'</script>'
pages["shop"]=head("Shop Water Treatment Machines & Spare Parts | Edutech Aqua","Shop RO plants, milk and water vending machines, refill stations, membranes, filters, UV sterilisers, dosing pumps and valves. Order on WhatsApp.","shop",ld)+header("shop")+hero_small("Shop","Machines, parts and accessories. Tap Enquire to order on WhatsApp")+f'''
<section class="sec"><div class="wrap"><div class="tools rv"><input id="q" type="search" placeholder="Search products..." aria-label="Search products"><div class="chips">{chips}</div></div>
<p id="cnt" class="muted"></p><div class="grid gp" id="pgrid">{"".join(card(p) for p in products)}</div><p id="none" class="center muted" hidden>No products match. <a href="{wa("Hello Edutech Aqua, I am looking for a product that is not listed.")}">Ask us on WhatsApp</a>.</p></div></section>
'''+cta()+footer()

# ---------- CONTACT ----------
pages["contact"]=head("Contact Us | Edutech Aqua Technical Services, Ruiru","Call 0790 279391, WhatsApp or visit Kihunguro Shell Petrol Station, Ruiru. Open 24 hours. Email edutechaqua@gmail.com.","contact")+header("contact")+hero_small("Contact Us","We are open 24 hours. Reach us any way you like")+f'''
<section class="sec"><div class="wrap two top"><div class="rv"><h2>Get in touch</h2>
<div class="cl"><a href="tel:+254790279391" class="card ci tilt">{I["phone"]}<span><b>Call</b>{PHONE1}</span></a><a href="tel:+254790902213" class="card ci tilt">{I["phone"]}<span><b>Call</b>{PHONE2}</span></a>
<a href="{wa("Hello Edutech Aqua!")}" class="card ci tilt">{WA_SVG}<span><b>WhatsApp</b>+254 790 279391</span></a>
<a href="mailto:{EMAIL}" class="card ci tilt">{I["mail"]}<span><b>Email</b>{EMAIL}</span></a>
<a href="{MAP_SHORT}" class="card ci tilt">{I["pin"]}<span><b>Visit us</b>Ruiru, Kihunguro Shell Petrol Station</span></a>
<div class="card ci">{I["clock"]}<span><b>Hours</b>Open 24 hours, every day</span></div></div></div>
<form id="cf" class="card form rv"><h3>Send a quick message</h3><label>Your name<input name="n" required autocomplete="name"></label><label>Phone<input name="p" type="tel" autocomplete="tel"></label>
<label>I am interested in<select name="s"><option>RO / Purification Plant</option><option>Water or Milk Vending Machine</option><option>Refill Station</option><option>Spare Parts</option><option>Servicing &amp; Repairs</option><option>Other</option></select></label>
<label>Message<textarea name="m" rows="4" required></textarea></label><button class="btn btn-wa" type="submit">{WA_SVG}Send via WhatsApp</button><small>Your message opens in WhatsApp so we can reply quickly.</small></form></div></section>
<section class="sec alt"><div class="wrap"><div class="shead rv"><span class="eyebrow">Find us</span><h2>Ruiru, Kihunguro Shell Petrol Station</h2></div>
<div class="map rv"><iframe title="Edutech Aqua location map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=Kihunguro+Shell+Petrol+Station,+Ruiru,+Kenya&amp;z=16&amp;output=embed"></iframe></div>
<p class="center rv"><a class="btn btn-primary" href="{MAP_SHORT}">{I["pin"]}Open in Google Maps</a></p></div></section>
'''+footer()

pages["404"]=head("Page not found | Edutech Aqua","Page not found","404")+header("404")+f'<section class="sec"><div class="wrap center"><h1 class="big">404</h1><h2>This page ran dry</h2><p>The page you are looking for does not exist.</p><a class="btn btn-primary" href="./">Back home</a></div></section>'+footer()

for k,v in pages.items(): open(f"{k}.html","w").write(v)
urls=["","about","services","shop","contact"]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{DOMAIN}/{u}</loc></url>\n" for u in urls)+"</urlset>")
open("robots.txt","w").write(f"User-agent: *\nAllow: /\nDisallow: /admin\nSitemap: {DOMAIN}/sitemap.xml\n")
open("vercel.json","w").write('{"cleanUrls":true,"trailingSlash":false}')
open("_redirects","w").write("/index.html / 301\n/home / 301\n")
print("ok")
