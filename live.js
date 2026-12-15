// Loads data/site.json (edited from admin.html) and applies it to the page.
(function(){
var DEF={wa:'254790279391',p1:'0790 279391',p2:'0790 902213',email:'edutechaqua@gmail.com',addr:'Ruiru, Kihunguro Shell Petrol Station',hours:'Open 24 hours',fb:'https://www.facebook.com/share/1EASdMwWGu/',map:'https://maps.app.goo.gl/kMAxKdYCXJrP4BzM8'};
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
function E(s){var d=document.createElement('div');d.textContent=s==null?'':String(s);return d.innerHTML}
function A(s){return E(s).replace(/"/g,'&quot;')}
function intl(p){var d=String(p||'').replace(/\D/g,'');if(d.charAt(0)==='0')d='254'+d.slice(1);return d}
function fmtIntl(n){n=intl(n);return n.length>=12?'+'+n.slice(0,3)+' '+n.slice(3,6)+' '+n.slice(6):'+'+n}
var D=null,ST=null;
function wa(m){return 'https://wa.me/'+ST.wa+'?text='+encodeURIComponent(m)}
function plink(p){return p.custom?'product?s='+encodeURIComponent(p.slug):'product-'+p.slug}
function fm(n){return 'KES '+Number(n).toLocaleString('en-KE')}
function ul(a,cls){return '<ul class="ticks'+(cls||' cols')+'">'+a.map(function(x){return '<li>'+E(x)+'</li>'}).join('')+'</ul>'}

function card(p){var h=plink(p),pr=p.price?'<div class="price">'+fm(p.price)+'</div>':'',oos=p.inStock===false;
 return '<article class="card pr" data-id="'+A(p.id)+'" data-nm="'+A(p.name)+'" data-price="'+A(p.price||'')+'" data-img="'+A(p.image)+'" data-cat="'+A(p.category)+'" data-cap="'+A(p.caption)+'" data-name="'+A((p.name+' '+p.caption+' '+p.category).toLowerCase())+'">'
 +'<a class="pimg" href="'+A(h)+'" aria-label="View '+A(p.name)+'"><img src="'+A(p.image)+'" alt="'+A(p.name)+' - Edutech Aqua" loading="lazy" width="640" height="480"><span class="tag">'+E(p.category)+'</span>'+(oos?'<span class="oos">Out of stock</span>':'')+'</a>'
 +'<div class="pb"><h3><a href="'+A(h)+'">'+E(p.name)+'</a></h3><p>'+E(p.caption)+'</p>'+pr+'<div class="pbtns"><a class="btn btn-outline view" href="'+A(h)+'">View details</a>'+(oos?'':'<button class="btn btn-primary add" type="button">\uD83D\uDED2 Add</button>')+'</div></div></article>'}

function svcCard(s){return '<a class="card sv rv tilt svl" href="services#'+A(s.slug)+'"><div class="ico">'+(D.icons[s.icon]||'')+'</div><h3>'+E(s.title)+'</h3><p>'+E(s.desc)+'</p><span class="more">Learn more &rarr;</span></a>'}
function svcDet(s){var link=s.category?'<a class="btn btn-outline" href="shop#'+A(s.category)+'">Browse related products</a>':'';
 return '<article class="sdet rv" id="'+A(s.slug)+'"><div class="sd-ico"><div class="ico">'+(D.icons[s.icon]||'')+'</div></div><div class="sd-b"><h3>'+E(s.title)+'</h3><p>'+E(s.desc)+'</p>'+ul(s.bullets||[],'')+'<div class="btns">'+link+'<a class="btn btn-wa" href="'+A(wa('Hello Edutech Aqua, I would like to enquire about: '+s.title))+'">'+waSvg()+'Enquire</a></div></div></article>'}
function waSvg(){var a=$('#wa-btn svg');return a?a.outerHTML:''}

function sec(t,b){return '<section class="dsec rv"><h2>'+t+'</h2>'+b+'</section>'}
function productMain(p){
 var secs='',price=p.price?'<div class="dprice">'+fm(p.price)+'</div>':'',oos=p.inStock===false;
 var desc=(p.description||[]).map(function(x){return '<p>'+E(x)+'</p>'}).join('');
 if(p.features&&p.features.length)secs+=sec('Key features',ul(p.features));
 if(p.stages&&p.stages.length)secs+=sec('Treatment stages','<p class="muted">Stages depend on your water source and configuration.</p>'+ul(p.stages));
 if(p.variants&&p.variants.length)secs+=sec('Available capacities','<div class="vtab">'+p.variants.map(function(v){return '<div><b>'+E(v[0])+'</b><span>'+E(v[1])+'</span></div>'}).join('')+'</div><p class="muted">Final specification depends on capacity and configuration. Contact us to confirm.</p>');
 if(p.included&&p.included.length)secs+=sec('What is included',ul(p.included));
 if(p.specs&&p.specs.length)secs+=sec('Specifications','<table class="stab">'+p.specs.map(function(r){return '<tr><th>'+E(r[0])+'</th><td>'+E(r[1])+'</td></tr>'}).join('')+'</table>');
 if(p.applications&&p.applications.length)secs+=sec('Ideal for',ul(p.applications));
 secs+=sec('Delivery, installation &amp; support','<div class="grid g4 sup">'+D.common.support.map(function(x){return '<div class="card sv"><h3>'+E(x[0])+'</h3><p>'+E(x[1])+'</p></div>'}).join('')+'</div>');
 secs+=sec('Before you order',ul(D.common.before));
 var rel=D.products.filter(function(q){return q.category===p.category&&q.id!==p.id}).slice(0,4);
 var relh=rel.length?'<section class="sec alt"><div class="wrap"><div class="shead rv"><span class="eyebrow">Related</span><h2>You may also like</h2></div><div class="grid gp">'+rel.map(card).join('')+'</div></div></section>':'';
 var note=/placeholder/.test(p.image)?'<div class="phnote">Product photo coming soon</div>':'';
 var msg='Hello Edutech Aqua, I am interested in: '+p.name+'. Please share price and availability.';
 return '<section class="phero sm"><div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="./">Home</a> / <a href="shop">Shop</a> / <a href="shop#'+A(p.category)+'">'+E(p.category)+'</a></nav><h1>'+E(p.name)+'</h1></div><svg class="wave" viewBox="0 0 1440 60" preserveAspectRatio="none"><path d="M0 30C240 70 480 -10 720 30s480 40 720 0V60H0z"/></svg></section>'
 +'<section class="sec dtop"><div class="wrap two top pdt"><div class="dimg rv"><button class="zoom" data-zoom="'+A(p.image)+'" aria-label="Enlarge image"><img src="'+A(p.image)+'" alt="'+A(p.name)+' - Edutech Aqua" width="640" height="480"></button>'+note+'</div>'
 +'<div class="rv"><span class="tag2">'+E(p.category)+'</span><h2 class="dname">'+E(p.name)+'</h2><p class="dcap">'+E(p.caption)+'</p>'+price+(oos?'<p class="oosn">Currently out of stock. Message us for availability.</p>':'')+'<div class="dsum">'+desc+'</div>'
 +(oos?'':'<div class="qrow"><div class="qty"><button type="button" id="d-m">&minus;</button><b id="d-q">1</b><button type="button" id="d-p">+</button></div></div>')
 +'<div class="pm-btns">'+(oos?'':'<button class="btn btn-primary" id="d-add" type="button">\uD83D\uDED2 Add to cart</button>')+'<a class="btn btn-wa" href="'+A(wa(msg))+'">'+waSvg()+'Enquire on WhatsApp</a></div></div></div></section>'
 +'<section class="sec"><div class="wrap narrow2">'+secs+'</div></section>'+relh}

function bindProduct(p){var dq=1,qe=$('#d-q');if(!qe)return;
 $('#d-m').onclick=function(){dq=Math.max(1,dq-1);qe.textContent=dq};$('#d-p').onclick=function(){dq++;qe.textContent=dq};
 $('#d-add').onclick=function(){EQ.add({id:String(p.id),name:p.name,price:p.price?+p.price:0,img:p.image},dq);setTimeout(EQ.openC,350)}}

function applySettings(){
 var map=[[DEF.wa,ST.wa],[DEF.p1,ST.p1],[DEF.p2,ST.p2],[DEF.email,ST.email],[DEF.addr,ST.addr],[DEF.hours,ST.hours],['+254 790 279391',fmtIntl(ST.wa)]];
 var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,null),n,nodes=[];while(n=w.nextNode()){if(n.parentNode&&!/^(SCRIPT|STYLE)$/.test(n.parentNode.tagName))nodes.push(n)}
 nodes.forEach(function(t){var v=t.nodeValue,o=v;map.forEach(function(m){if(m[1]&&m[0]!==m[1]&&v.indexOf(m[0])>-1)v=v.split(m[0]).join(m[1])});if(v!==o)t.nodeValue=v});
 $$('a[href]').forEach(function(a){var h=a.getAttribute('href'),o=h;
  if(h==='tel:+'+DEF.wa)h='tel:+'+intl(ST.p1);
  else if(h==='tel:+254790902213'){if(ST.p2)h='tel:+'+intl(ST.p2);else{a.remove();return}}
  else if(h.indexOf('wa.me/'+DEF.wa)>-1)h=h.replace('wa.me/'+DEF.wa,'wa.me/'+ST.wa);
  else if(h==='mailto:'+DEF.email)h='mailto:'+ST.email;
  else if(h===DEF.fb)h=ST.fb;
  else if(h===DEF.map)h=ST.map;
  if(h!==o)a.setAttribute('href',h)});
 if(/^https:\/\/(www\.google\.com\/maps\/embed\?|maps\.google\.com\/maps\?)/.test(ST.mapEmbed))$$('iframe[title*="location map"]').forEach(function(f){if(f.src!==ST.mapEmbed)f.src=ST.mapEmbed});
 if(EQ.setWA)EQ.setWA(ST.wa)}

function init(d){
 D=d;var s=d.settings||{};
 ST={wa:intl(s.whatsapp||DEF.wa),p1:s.phone1||DEF.p1,p2:s.phone2===undefined?DEF.p2:s.phone2,email:s.email||DEF.email,addr:s.address||DEF.addr,hours:s.hours||DEF.hours,fb:s.facebook||DEF.fb,map:s.mapLink||DEF.map,mapEmbed:s.mapEmbed||''};
 var path=location.pathname.split('/').pop().replace(/\.html$/,'');
 // home
 var fg=$('#feat-grid');if(fg){fg.innerHTML=d.products.filter(function(p){return p.featured}).map(card).join('')}
 var sg=$('#svc-grid');if(sg){sg.innerHTML=d.services.slice(0,8).map(svcCard).join('')}
 $$('.stat').forEach(function(x){var b=$('b',x),t=$('span',x).textContent;if(/Products/.test(t))b.dataset.n=d.products.length;if(/categories/.test(t))b.dataset.n=d.categories.length});
 // services
 var so=$('#svc-ov');if(so){so.innerHTML=d.services.map(svcCard).join('');$('.sdets').innerHTML=d.services.map(svcDet).join('');
  if(location.hash){var t=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(t)setTimeout(function(){t.scrollIntoView()},300)}}
 // shop
 var pg=$('#pgrid');if(pg){pg.innerHTML=d.products.map(card).join('');
  $('.chips').innerHTML='<button class="chip on" data-c="all">All</button>'+d.categories.map(function(c){return '<button class="chip" data-c="'+A(c)+'">'+E(c)+'</button>'}).join('');EQ.shop&&EQ.shop()}
 // product page
 var slug=null;if(path==='product')slug=new URLSearchParams(location.search).get('s');else if(path.indexOf('product-')===0)slug=path.slice(8);
 if(slug!==null){var p=d.products.filter(function(x){return x.slug===slug})[0],m=$('main'),c=$('.cta');
  m.innerHTML=p?productMain(p):'<section class="sec"><div class="wrap center"><h2>This product is no longer available</h2><p class="muted">Browse our other machines and parts.</p><a class="btn btn-primary" href="shop">Back to the shop</a></div></section>';
  if(c)m.appendChild(c);if(p){document.title=p.name+' | Edutech Aqua Technical Services';bindProduct(p)}}
 EQ.obs&&EQ.obs(document);
 $$('.tilt').forEach(function(c){if(c.dataset.t)return;c.dataset.t=1;c.addEventListener('pointermove',function(e){if(e.pointerType==='touch')return;var b=c.getBoundingClientRect(),x=(e.clientX-b.left)/b.width-.5,y=(e.clientY-b.top)/b.height-.5;c.style.transform='perspective(700px) rotateY('+x*8+'deg) rotateX('+-y*8+'deg) translateY(-4px)'});c.addEventListener('pointerleave',function(){c.style.transform=''})});
 applySettings()}

var API='https://edutech-admin.edutech-aqua-technical-services.workers.dev';
function viaFile(){return fetch('data/site.json?v='+Date.now(),{cache:'no-store'}).then(function(r){return r.json()})}
function viaLive(){if(!/^https:\/\//.test(API))return Promise.reject();return fetch(API.replace(/\/$/,'')+'/site',{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json()})}
viaLive().catch(viaFile).then(init).catch(function(){});
})();
