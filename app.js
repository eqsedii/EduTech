(function(){
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
var L=$('#loader'),LV=$('video',L),seen=false;try{seen=sessionStorage.getItem('eq')}catch(e){}
function showL(ms,cb){L.style.setProperty('--d',ms+'ms');L.classList.remove('show');void L.offsetWidth;L.classList.add('show');try{LV.currentTime=0;LV.play()}catch(e){}setTimeout(cb,ms)}
function hideL(){L.classList.remove('show');try{LV.pause()}catch(e){}}
// first load: play full logo reveal once per session, quick fade afterwards
try{LV.play()}catch(e){}
var minT=seen?500:2700;L.style.setProperty('--d',minT+'ms');try{sessionStorage.setItem('eq','1')}catch(e){}
var t0=Date.now();window.addEventListener('load',function(){setTimeout(hideL,Math.max(0,minT-(Date.now()-t0)))});setTimeout(hideL,4500);
window.addEventListener('pageshow',function(e){if(e.persisted)hideL()});
// loader on every button / link
document.addEventListener('click',function(e){
 var el=e.target.closest('a[href],.btn,.chip,button.pimg,#wa-btn');if(!el)return;
 // ripple
 if(el.classList.contains('btn')){var r=document.createElement('span'),b=el.getBoundingClientRect(),s=Math.max(b.width,b.height);r.className='rp';r.style.cssText='width:'+s+'px;height:'+s+'px;left:'+(e.clientX-b.left-s/2)+'px;top:'+(e.clientY-b.top-s/2)+'px';el.appendChild(r);setTimeout(function(){r.remove()},650)}
 if(el.tagName!=='A')return;
 var h=el.getAttribute('href');if(!h||h.charAt(0)==='#'||e.ctrlKey||e.metaKey||el.hasAttribute('download'))return;
 e.preventDefault();showL(1500,function(){location.href=h})},true);
// header
var hd=$('#hd'),tp=$('#top');function sc(){hd.classList.toggle('sc',scrollY>30);tp.classList.toggle('on',scrollY>500)}sc();addEventListener('scroll',sc,{passive:true});
tp.addEventListener('click',function(e){e.preventDefault();e.stopImmediatePropagation();scrollTo({top:0,behavior:'smooth'})},true);
var bg=$('#burger'),nv=$('#nav');bg.onclick=function(){var o=nv.classList.toggle('on');bg.classList.toggle('x',o);bg.setAttribute('aria-expanded',o)};
// reveal + counters
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);var n=$('[data-n]',x.target);if(x.target.classList.contains('stat')&&n)cnt(n)}})},{threshold:.12});
$$('.rv').forEach(function(e,i){e.style.transitionDelay=(i%4)*90+'ms';io.observe(e)});
function cnt(n){var to=+n.dataset.n,s=n.dataset.s||'',st=null;(function f(t){st=st||t;var p=Math.min((t-st)/1500,1);n.textContent=Math.round(to*(1-Math.pow(1-p,3)))+(p>=1?s:'');if(p<1)requestAnimationFrame(f)})(performance.now())}
// tilt
$$('.tilt').forEach(function(c){c.addEventListener('pointermove',function(e){if(e.pointerType==='touch')return;var b=c.getBoundingClientRect(),x=(e.clientX-b.left)/b.width-.5,y=(e.clientY-b.top)/b.height-.5;c.style.transform='perspective(700px) rotateY('+x*8+'deg) rotateX('+-y*8+'deg) translateY(-4px)'});c.addEventListener('pointerleave',function(){c.style.transform=''})});
// hero bubbles
var bc=$('#bub');if(bc){var x=bc.getContext('2d'),W,H,bs=[];function rs(){W=bc.width=bc.offsetWidth;H=bc.height=bc.offsetHeight}rs();addEventListener('resize',rs);
 for(var i=0;i<26;i++)bs.push({x:Math.random()*2000,y:Math.random()*900,r:3+Math.random()*12,v:.3+Math.random()*.9,p:Math.random()*6});
 (function dr(){x.clearRect(0,0,W,H);bs.forEach(function(b){b.y-=b.v;b.p+=.02;if(b.y<-20){b.y=H+20;b.x=Math.random()*W}var bx=b.x%W+Math.sin(b.p)*14;x.beginPath();x.arc(bx,b.y,b.r,0,7);x.fillStyle='rgba(255,255,255,.28)';x.fill();x.strokeStyle='rgba(0,150,214,.5)';x.lineWidth=1.2;x.stroke();x.beginPath();x.arc(bx-b.r*.3,b.y-b.r*.3,b.r*.25,0,7);x.fillStyle='rgba(255,255,255,.8)';x.fill()});requestAnimationFrame(dr)})()}
// tap/click water ripples
var fx=$('#fx'),fc=fx.getContext('2d'),rps=[];function fr(){fx.width=innerWidth;fx.height=innerHeight}fr();addEventListener('resize',fr);
addEventListener('pointerdown',function(e){rps.push({x:e.clientX,y:e.clientY,r:4,a:.6})});
(function f(){fc.clearRect(0,0,fx.width,fx.height);rps=rps.filter(function(p){return p.a>0.02});rps.forEach(function(p){p.r+=3;p.a*=.94;fc.beginPath();fc.arc(p.x,p.y,p.r,0,7);fc.strokeStyle='rgba(0,180,230,'+p.a+')';fc.lineWidth=2;fc.stroke();fc.beginPath();fc.arc(p.x,p.y,p.r*.6,0,7);fc.stroke()});requestAnimationFrame(f)})();
// shop filter
var g=$('#pgrid');if(g){var cards=$$('.pr',g),q=$('#q'),cat='all',cn=$('#cnt'),no=$('#none');
 function ap(){var s=q.value.trim().toLowerCase(),n=0;cards.forEach(function(c){var ok=(cat==='all'||c.dataset.cat===cat)&&(!s||c.dataset.name.indexOf(s)>-1);c.classList.toggle('hide',!ok);if(ok){n++;c.classList.remove('pop');void c.offsetWidth;c.classList.add('pop')}});cn.textContent='Showing '+n+' of '+cards.length+' products';no.hidden=n>0}
 q.addEventListener('input',ap);$$('.chip').forEach(function(c){c.addEventListener('click',function(){$$('.chip').forEach(function(z){z.classList.remove('on')});c.classList.add('on');cat=c.dataset.c;ap()})});
 var h=decodeURIComponent((location.hash||'').slice(1));if(h){var m=$$('.chip').filter(function(z){return z.dataset.c===h})[0];if(m)m.click();else ap()}else ap()}
// lightbox
var lb=document.createElement('div');lb.id='lb';lb.innerHTML='<button aria-label="Close">&times;</button><img alt="">';document.body.appendChild(lb);
document.addEventListener('click',function(e){var z=e.target.closest('[data-zoom]');if(z){$('img',lb).src=z.dataset.zoom;lb.classList.add('on')}else if(lb.classList.contains('on')&&(e.target===lb||e.target.tagName==='BUTTON'))lb.classList.remove('on')});
addEventListener('keydown',function(e){if(e.key==='Escape')lb.classList.remove('on')});
// whatsapp popup
var wp=$('#wa-pop'),wd=false;try{wd=sessionStorage.getItem('eqwa')}catch(e){}
if(!wd)setTimeout(function(){wp.classList.add('on');try{sessionStorage.setItem('eqwa','1')}catch(e){}setTimeout(function(){wp.classList.remove('on')},7000)},25000);$('#wa-x').onclick=function(){wp.classList.remove('on')};
$('#wa-btn').addEventListener('click',function(){wp.classList.remove('on')});
// contact form -> whatsapp
var f=$('#cf');if(f)f.addEventListener('submit',function(e){e.preventDefault();var d=new FormData(f),m='Hello Edutech Aqua,\nName: '+d.get('n')+'\nPhone: '+d.get('p')+'\nInterested in: '+d.get('s')+'\n'+d.get('m');showL(1500,function(){location.href='https://wa.me/254790279391?text='+encodeURIComponent(m)})});

// ===== cart =====
var CK='eqcart',cart=[];try{cart=JSON.parse(localStorage.getItem(CK)||'[]')}catch(e){}
function fm(n){return 'KES '+Number(n).toLocaleString('en-KE')}
function sv(){try{localStorage.setItem(CK,JSON.stringify(cart))}catch(e){}ui()}
function esc(t){var d=document.createElement('div');d.textContent=t;return d.innerHTML}
var cc=$('#cc'),ci=$('#citems'),cf=$('#cform'),ct=$('#ctot'),cartEl=$('#cart'),cov=$('#cov'),tst=$('#toast');
function toast(m){tst.textContent=m;tst.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(function(){tst.classList.remove('on')},1800)}
function pdata(c){return{id:c.dataset.id,name:c.dataset.nm,price:c.dataset.price?+c.dataset.price:0,img:c.dataset.img,cat:c.dataset.cat,cap:c.dataset.cap}}
function add(p,q){q=q||1;var f=cart.filter(function(x){return x.id===p.id})[0];if(f)f.qty+=q;else cart.push({id:p.id,name:p.name,price:p.price,img:p.img,qty:q});sv();toast('\u2713 Added to cart');cc.classList.remove('bump');void cc.offsetWidth;cc.classList.add('bump')}
function totals(){var t=0,u=0,n=0;cart.forEach(function(x){n+=x.qty;if(x.price)t+=x.price*x.qty;else u++});return{t:t,u:u,n:n}}
function ui(){var T=totals();cc.textContent=T.n;cc.classList.toggle('on',T.n>0);
 if(!cart.length){ci.innerHTML='<div class="empty"><b>\uD83D\uDED2</b>Your cart is empty.<br>Add a product to get started.</div>';cf.classList.add('off');return}
 cf.classList.remove('off');
 ci.innerHTML=cart.map(function(x){return '<div class="ci2" data-id="'+x.id+'"><img src="'+x.img+'" alt=""><div><h4>'+esc(x.name)+'</h4><small>'+(x.price?fm(x.price)+' each':'Price on request')+'</small><br><div class="qty"><button type="button" data-a="-">&minus;</button><b>'+x.qty+'</b><button type="button" data-a="+">+</button></div></div><button class="rm" data-a="x" aria-label="Remove">&times;</button></div>'}).join('');
 ct.innerHTML='<span>'+(T.t?'Total: '+fm(T.t):'Total: to be confirmed')+'</span>'+(T.u&&T.t?'<small>+ '+T.u+' item'+(T.u>1?'s':'')+' priced on request</small>':(T.t?'':'<small>We will confirm prices on WhatsApp.</small>'))}
function openC(){cartEl.classList.add('on');cov.classList.add('on');document.body.style.overflow='hidden'}
function closeC(){cartEl.classList.remove('on');cov.classList.remove('on');document.body.style.overflow=''}
$('#cartbtn').onclick=openC;$('#cx').onclick=closeC;cov.onclick=closeC;
ci.addEventListener('click',function(e){var b=e.target.closest('[data-a]');if(!b)return;var id=b.closest('.ci2').dataset.id,i=cart.findIndex(function(x){return x.id===id}),a=b.dataset.a;if(a==='+')cart[i].qty++;else if(a==='-'){cart[i].qty--;if(cart[i].qty<1)cart.splice(i,1)}else cart.splice(i,1);sv()});
cf.addEventListener('submit',function(e){e.preventDefault();var d=new FormData(cf),ph=String(d.get('p')).replace(/[^\d+]/g,'');if(ph.replace(/\D/g,'').length<9){toast('Enter a valid phone number');return}
 var T=totals(),m='*NEW ORDER - Edutech Aqua*\n\n*Customer*\nName: '+d.get('n')+'\nPhone: '+ph+(d.get('l')?'\nLocation/Notes: '+d.get('l'):'')+'\n\n*Items*\n';
 cart.forEach(function(x,i){m+=(i+1)+'. '+x.name+'\n   Qty: '+x.qty+(x.price?' x '+fm(x.price)+' = '+fm(x.price*x.qty):' - price to be confirmed')+'\n'});
 m+='\n*Total:* '+(T.t?fm(T.t):'To be confirmed')+(T.u&&T.t?' (+ '+T.u+' item(s) priced on request)':'')+'\n\nPlease confirm availability and delivery.';
 closeC();showL(1700,function(){cart=[];sv();location.href='https://wa.me/254790279391?text='+encodeURIComponent(m)})});
// add buttons on cards
document.addEventListener('click',function(e){var a=e.target.closest('.pr .add');if(a){add(pdata(a.closest('.pr')),1)}});
// product modal
var pm=$('#pm'),cur=null,pq=1;
function openP(c){cur=pdata(c);pq=1;$('#pm-i').src=cur.img;$('#pm-i').alt=cur.name;$('#pm-c').textContent=cur.cat;$('#pm-n').textContent=cur.name;
 $('#pm-d').textContent=cur.cap+' Available from our Ruiru shop, with delivery, installation and servicing across Kenya. Message us for sizing advice.';
 $('#pm-p').textContent=cur.price?fm(cur.price):'Call for price';$('#pm-q').textContent=1;
 $('#pm-wa').href='https://wa.me/254790279391?text='+encodeURIComponent('Hello Edutech Aqua, I am interested in: '+cur.name+'. Please share price and availability.');pm.classList.add('on');document.body.style.overflow='hidden'}
function closeP(){pm.classList.remove('on');document.body.style.overflow=''}
document.addEventListener('click',function(e){var o=e.target.closest('[data-open]');if(o){openP(o.closest('.pr'));return}
 if(pm.classList.contains('on')){if(e.target===pm||e.target.id==='pm-x')closeP();var q=e.target.closest('[data-q]');if(q){pq=Math.max(1,pq+ +q.dataset.q);$('#pm-q').textContent=pq}}});
$('#pm-add').onclick=function(){add(cur,pq);closeP();setTimeout(openC,350)};
addEventListener('keydown',function(e){if(e.key==='Escape'){closeP();closeC()}});
ui();
var y=$('#yr');if(y)y.textContent=new Date().getFullYear();
})();
