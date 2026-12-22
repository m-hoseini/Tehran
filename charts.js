'use strict';
const placePos={
 'ارک':[308,258],'ارگ':[308,258],'عودلاجان':[402,286],'بازار':[310,343],'سنگلج':[210,313],'چالمیدان':[411,391],
 'دولت':[346,109],'حسنآباد':[183,167],'شاهآباد':[464,175],'قاجاریه':[507,337],'شرق':[507,337],'قاجاریه/شرق':[507,337],
 'شهرنو':[100,354],'قناتآباد':[199,424],'محمدیه':[315,450],'بیرونمیدانتوپخانه':[325,188]
};
function anchorName(i){
 const key=active.geo?.[i];if(!key)return '—';
 const a=anchors[key];return a?.[2]?L(a.slice(2)):L(active.rows[i])
}
const svgStart=(label,w=620,h=544)=>`<svg viewBox="0 0 ${w} ${h}" role="group" aria-label="${esc(label)}" xmlns="http://www.w3.org/2000/svg">`;
const coords=(lat,lng)=>[(lng-43.2)*29,(40.1-lat)*34];
function locationOf(i){
 if(active.geo){const key=active.geo[i];return key?coords(...anchors[key]):null}
 return placePos[norm(active.rows[i][1])];
}
function land(){
 const outlines=iran.map(p=>'M'+p.map(([x,y])=>coords(y,x).map(a=>a.toFixed(1)).join(' ')).join('L')+'Z').join('');
 return `<path d="${outlines}" fill="#f7f0de" stroke="#a89673" stroke-width="1.35"/>
 <g class="sea"><text x="280" y="42">${t('Caspian Sea','دریای خزر')}</text><text x="198" y="435" transform="rotate(36 198 435)">${t('Persian Gulf','خلیج فارس')}</text><text x="472" y="533">${t('Gulf of Oman','دریای عمان')}</text></g>
 <text x="412" y="233" class="country">${t('IRAN','ایران')}</text>`
}
function oldTown(){
 const wall='M93 51L477 51 559 132 559 429 498 494 134 494 56 412 56 89Z';
 const city='M159 221L235 218 256 197 351 195 384 224 452 234 471 291 466 374 445 415 395 439 248 430 193 396 154 363 142 294Z';
 // The two outlines and principal axes are schematic guides only. District polygons are deliberately omitted.
 return `<defs><pattern id="garden" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M0 8L8 0" stroke="#acb699" stroke-width="2" opacity=".46"/></pattern></defs>
 <g stroke="#af9e7e" fill="none"><path d="${wall}" stroke-width="7" opacity=".22" fill="#fbf6e6" fill-opacity=".84"/>
 <path d="${wall}" stroke-width="1.8" stroke-dasharray="14 3" fill="#faf3e2" fill-opacity=".77"/>
 <path d="${city}" fill="#eae0cb" stroke-dasharray="5 4" stroke-width="1.5"/>
 <g stroke="none" fill="url(#garden)"><path d="M72 106h110v87H72zM127 62h50v29h-50zM199 67h72v42h-72zM98 248h30v84H98zM124 359h22v67h-22zM151 441h77v36h-77zM426 68h38v77h-38zM370 68h33v56h-33zM388 158h35v39h-35zM487 214h46v69h-46zM481 388h35v45h-35zM479 150h37v40h-37z"/></g>
 <g stroke-width="5" opacity=".55" stroke="#fffdf4"><path id="axis" d="M217 51L217 165 220 216 202 286 142 301 56 300M220 216L345 217 437 213 514 142 560 142M56 220L220 216 267 216 263 311 244 372 247 494M354 50L352 219 354 301 363 352 373 494M559 239L460 240 436 213M315 51L320 215M56 399L135 365 247 373 358 366 463 377 559 379M146 494L197 400 230 323 268 307 355 301 453 333 465 377 488 494M292 494L299 420 310 355 312 307M460 239L455 335 411 391 420 493"/></g>
 <use href="#axis" stroke-width="1.35" opacity=".68"/><path d="M266 222H351V300H266Z" fill="#e1ceac"/><rect x="293" y="208" width="59" height="14" fill="#d3c2a4"/>
 <g fill="#f6f0df" stroke-width="1.8">${[[217,51],[354,51],[559,142],[559,239],[559,379],[488,494],[373,494],[292,494],[146,494],[56,399],[56,220],[56,300]].map(([x,y])=>`<path d="M${x-5} ${y-5}h10v10h-10Z"/>`).join('')}</g></g>
 <g fill="#857761" text-anchor="middle" font-size="14"><text x="310" y="27">${t('Towards Shemiran','به سوی شمیران')}</text><text x="320" y="527">${t('Towards Rey','به سوی ری')}</text></g>`
}
function chartBackground(){
 return `<defs><pattern id="crosses" width="37" height="37" patternUnits="userSpaceOnUse"><path d="M17 18h4M19 16v4" fill="none" stroke="#948362" stroke-width=".8" opacity=".42"/></pattern></defs>
 <rect width="620" height="544" fill="url(#crosses)"/>
 <g transform="translate(584 29)" text-anchor="middle" fill="#35635d"><text font-size="13" y="-6">${t('N','ش')}</text><path d="M0 0 8 27 0 21-8 27Z" stroke="#35635d" fill="none"/><path d="M0 0V21L-8 27Z"/></g>`
}
function geoChart(){
 const d=active,isIran=!!d.geo;
 const a=entries().sort((a,b)=>(b.val??-1)-(a.val??-1)),max=a[0].val||1;
 if(chosen===null)chosen=a.find(e=>e.val!=null&&locationOf(e.i))?.i??a[0].i;
 const points=a.filter(e=>locationOf(e.i)&&e.val!=null);
 const scale=canCompare(d)?Math.max(1,...d.rows.flatMap(r=>r.slice(2)).map(x=>x??0)):max;
 const nodes=points.map(({r,i,val},index)=>{
  const [x,y]=locationOf(i),rad=Math.sqrt(val/scale)*(isIran?27:29);
  const name=L(r),region=isIran&&anchors[d.geo[i]].length>2;
  const label=(!isIran&&name.length<21)||(isIran&&['tehran','azer','isfahan','khor','kerman','yazd','baluch','sistan','khuz'].includes(d.geo[i]));
  const off=isIran&&d.geo[i]==='tehran'?-rad-7:isIran&&d.geo[i]==='isfahan'?rad+17:isIran&&d.geo[i]==='yazd'?rad+18:isIran&&d.geo[i]==='sistan'?-rad-9:Math.max(rad,6)+16;
  return `<g class="pin ${region?'regional':''} ${chosen===i?'picked':''}" data-i="${i}" role="button" aria-label="${esc(name)} ${n(val)}" tabindex="0" onfocus="pick(${i})" onkeydown="if(event.key==='Enter')pick(${i},true)" onclick="pick(${i},true)" onpointerenter="pick(${i})" transform="translate(${x} ${y})">
   <circle r="${Math.max(10,rad+3)}" fill="transparent"/>
   <circle class="bubble" r="${rad}"/><circle class="dot" r="${Math.max(2,Math.min(3.5,rad))}"/>
   ${label?`<text x="${isIran&&d.geo[i]==='tehran'?12:isIran&&d.geo[i]==='azer'?10:0}" y="${off}" text-anchor="middle">${name}</text>`:''}</g>`
 }).join('');
 return `<div class="geowork"><div class="mapbox ${isIran?'ir':'tr'}"><div class="mapscroll" dir="ltr"><div class="mapsvg" style="width:${zoom*100}%">${svgStart(L(d.title))}${chartBackground()}${isIran?land():oldTown()}${nodes}</svg><div id="tip"></div></div></div>
 <div class="maptools">${zoomButtons('mapZoom')}</div>
 <div class="mapkey"><span><i></i>${isIran?t('City','شهر'):t('Quarter','محله')}</span>${isIran?`<span><i></i>${t('Region','منطقه')}</span>`:''}</div></div>
 <div class="maplist"><div class="focusrow" id="place">${placeText(chosen)}</div>
 <div class="ranks">${a.map(({r,i,val})=>`<button data-i="${i}" class="rank ${i===chosen?'picked':''}" onclick="pick(${i},true)" onpointerenter="pick(${i})" onfocus="pick(${i})"><span>${L(r)}</span><b>${n(val)}</b><i style="width:${(val||0)/max*100}%"></i></button>`).join('')}</div></div></div>
 <div class="minor">${canCompare(d)?t('Circle size uses one scale across all years. ','مقیاس دایره‌ها در همهٔ سال‌ها یکسان است. '):''}${isIran?t('Circle area represents the count. Regions are placed at representative towns on today’s map of Iran. Select a marker or a row to see details.','مساحت دایره متناسب با تعداد است. هر منطقه با یک شهر نمونه روی نقشهٔ امروز ایران نمایش داده می‌شود. برای دیدن جزئیات، نقطه یا ردیف را انتخاب کنید.'):t('Schematic of old Tehran. Circles show counts at approximate quarter locations. Combined or outlying areas without a single location appear only in the list.','نقشهٔ شماتیک تهران قدیم. دایره‌ها آمار محله‌ها را در موقعیت تقریبی نشان می‌دهند. محدوده‌های ترکیبی یا بیرون شهر که جای مشخصی ندارند تنها در فهرست آمده‌اند.')}</div>`
}
function placeText(i){
 const d=active,row=d.rows[i];let extra=locationOf(i)?(d.geo?((anchors[d.geo[i]]?.[2]?t('Region shown at ','نقطهٔ نماینده '):t('City · ','شهر · '))+anchorName(i)):L(d.cols[metric])):t('No single location','بدون مکان واحد');
 return `<small>${extra}</small><div><strong>${L(row)}</strong><b>${n(row[metric+2])}</b></div>`
}
function pick(i,scroll=false){
 chosen=i;
 $$('.pin,.rank').forEach(e=>e.classList.toggle('picked',+e.dataset.i===i));
 $('#place').innerHTML=placeText(i);
 const tip=$('#tip'),xy=locationOf(i),v=active.rows[i][metric+2];
 if(!xy||v===null){tip.hidden=true;return}
 tip.hidden=false;tip.dir=fa?'rtl':'ltr';tip.innerHTML=L(active.rows[i])+' · '+n(v);
 tip.style.left=Math.max(19,Math.min(81,xy[0]/6.2))+'%';tip.style.top=(xy[1]/5.44+(xy[1]<100?8:-8))+'%';
 if(scroll&&zoom>1)centerMap(xy);
}
function centerMap(xy){let el=$('.mapscroll');el.scrollLeft=el.scrollWidth*xy[0]/620-el.clientWidth/2;el.scrollTop=el.scrollHeight*xy[1]/544-el.clientHeight/2}
function mapZoom(dir){zoom=dir?Math.min(3,Math.max(1,zoom+dir*.5)):1;$('.mapsvg').style.width=zoom*100+'%';centerMap(locationOf(chosen)||[310,272])}
function bars(items,limit=Infinity){
 const max=Math.max(1,...items.map(x=>x.val||0));
 return items.slice(0,limit).map(({r,val})=>`<div class="bar"><span>${L(r)}</span><i><b style="width:${(val||0)*100/max}%"></b></i><strong>${n(val)}</strong></div>`).join('')
}
function barChart(){
 let a=entries();if(!/age|household-size|children|wives|compare-city/.test(active.id))a.sort((a,b)=>(b.val??-1)-(a.val??-1));
 return `<div class="barview" tabindex="0">${bars(a)}</div>`
}
function lineChart(){
 const a=entries(),max=Math.max(1,...a.map(e=>e.val||0));
 const pt=(v,i)=>[70+646*i/(a.length-1),312-v*253/max];
 return `<div class="lines" dir="ltr">${svgStart(L(active.title),760,402)}
 ${[0,.25,.5,.75,1].map(r=>`<path d="M65 ${312-r*253}H735" stroke="#d8d4c7"/><text x="60" y="${316-r*253}" text-anchor="end">${n(Math.round(max*r))}</text>`).join('')}
 <path d="${a.map(({val},i)=>val==null?'':((a[i-1]?.val==null)?'M':'L')+pt(val,i).join(' ')).join(' ')}" fill="none" stroke="#185b54" stroke-width="3"/>
 ${a.map(({r,val},i)=>{const [x,y]=pt(val,i);return `<g transform="translate(${x} 0)">${val==null?'':`<circle cx="0" cy="${y}" r="5" fill="#ae512c" stroke="#fff" stroke-width="2"/><text y="${y-15}" text-anchor="middle">${n(val)}</text>`}<text text-anchor="end" transform="translate(8 342) rotate(-40)">${L(r)}</text></g>`}).join('')}</svg></div>`
}
function pyramid(){
 const a=active.rows,max=Math.max(...a.flatMap(r=>r.slice(2)));
 return `<div class="pyramid" dir="ltr"><div><b>${L(active.cols[0])}</b><span>${t('Age','سن')}</span><b>${L(active.cols[1])}</b></div>${[...a].reverse().map(r=>`<div><strong>${n(r[2])}</strong><i><b style="width:${100*r[2]/max}%"></b></i><span>${L(r)}</span><i><b style="width:${100*r[3]/max}%"></b></i><strong>${n(r[3])}</strong></div>`).join('')}</div>`
}
const sections=()=>[...new Set(active.codes.map(c=>c?.[0]||'?'))].sort((a,b)=>a==='?'?1:b==='?'?-1:a.localeCompare(b));
const sectorName=s=>s==='?'?t('Unclassified or mixed','بدون کد یا ترکیبی'):L(sectors[s]);
function isicChart(){
 const rows=entries(),a=sections().map(key=>{
  const parts=rows.filter(e=>e.key===key),nums=parts.filter(e=>e.val!=null);
  return {key,parts,val:nums.length?nums.reduce((s,e)=>s+e.val,0):null}
 });
 const max=Math.max(1,...a.map(e=>e.val||0));
 return `<div class="minor isicTitle">${t('ISIC Rev. 4 · Select a section to see its historical entries. Sums use only listed figures.','آیسیک، ویرایش چهارم · برای دیدن ردیف‌های تاریخی، یک بخش را باز کنید. جمع‌ها فقط شامل اعداد درج‌شده‌اند.')}</div><div class="industries">${a.map(({key,val,parts})=>`<details><summary><b class="code">${key==='?'?'—':key}</b><div>${sectorName(key)} <small> (${n(parts.length)})</small><i style="width:${(val||0)/max*100}%"></i></div><strong>${n(val)}</strong>${I('right')}</summary>
 <div class="jobs">${parts.sort((x,y)=>(y.val??-1)-(x.val??-1)).map(({r,val,i})=>`<div><b>${active.codes[i]||'—'}</b><span>${L(r)}</span><strong>${n(val)}</strong>${active.sourcePages?link('book/'+active.sourcePages[i],digits(active.sourcePages[i]),'textlink'):''}</div>`).join('')}</div></details>`).join('')}</div>`
}
