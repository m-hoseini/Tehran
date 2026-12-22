'use strict';
let page=1;
function pageGo(p){location.hash='book/'+Math.min(475,Math.max(1,Number(norm(p))||1))}
function book(id){
 page=Math.min(475,Math.max(1,parseInt(id)||1));
 const chapters=[[1,'Cover & title pages','جلد و شناسنامه'],[8,'Contents','فهرست'],[10,'Introduction','درآمد'],[14,'1853 · Buildings','۱۲۳۱ · ابنیه'],[102,'1870 · Population','۱۲۴۸ · جمعیت'],[118,'1884 · Population','۱۲۶۳ · نفوس'],[164,'1899 · Buildings','۱۲۷۸ · عمارات'],[242,'1917 · Shops','۱۲۹۶ · اصناف'],[246,'1918 · Population','۱۲۹۷ · جمعیت تخمینی'],[250,'1918 · Property','۱۲۹۷ · مستغلات'],[256,'1922 · Census','۱۳۰۱ · نفوس'],[290,'1932 · City and suburbs','۱۳۱۱ · نفوس شهر و حومه'],[376,'1932 · Birthplaces','۱۳۱۱ · زادگاه'],[378,'1932 · Economic activity','۱۳۱۱ · فعالیت‌های اقتصادی'],[416,'Appendices','پیوست‌ها'],[462,'Index','نمایه']];
 const current=chapters.filter(c=>c[0]<=page).at(-1);
 const matches=all.filter(d=>covers(d,page)&&group(d)!=='compare');
 return `<div class="wrap reader"><aside><div class="eyebrow">${I('book')}${t('Source book','اصل کتاب')}</div><h2>${t('Number of Buildings and Population','عدد ابنیه، شمار نفوس')}</h2><p>${name()} · ${t('2001','۱۳۸۰')}</p>
 <label class="field">${t('Go to a chapter','رفتن به فصل')}<select onchange="pageGo(this.value)">${chapters.map(c=>`<option value="${c[0]}" ${c===current?'selected':''}>${L(c.slice(1))}</option>`).join('')}</select></label>
 <div class="readerlinks">${link('intro',t('Author’s introduction','درآمد نویسنده'),'textlink','book')}<a href="${encodeURIComponent(window.bookPDF)}#page=${page}" target="_blank" class="textlink">${I('link')} ${t('Open original PDF','باز کردن پی‌دی‌اف')}</a></div>
 ${matches.length?`<div class="refTables"><div class="eyebrow">${t('Tables on this page','جدول‌های این صفحه')}</div>${matches.map(d=>link('explore/'+d.id,L(d.title)+I('arrow'),'textlink')).join('')}</div>`:''}</aside>
 <div class="readerPaper"><div class="readControls"><button class="iconbtn" ${page===1?'disabled':''} onclick="pageGo(page-1)" aria-label="${t('Previous','قبلی')}">${I('left')}</button>
 <form onsubmit="event.preventDefault();pageGo(this.elements.p.value)"><label>${t('PDF page','صفحهٔ پرونده')} <input aria-label="${t('Page number','شمارهٔ صفحه')}" inputmode="numeric" name="p" value="${digits(page)}" onfocus="this.select()" onchange="pageGo(this.value)"> ${t('of','از')} ${digits(475)}</label></form>
 <button class="iconbtn" ${page===475?'disabled':''} onclick="pageGo(page+1)" aria-label="${t('Next','بعدی')}">${I('right')}</button>
 <span class="spacer"></span>${zoomButtons('pageZoom')}</div>
 <div class="paper" dir="ltr"><img onclick="pageZoom(bookzoom>=2?0:1)" style="width:${bookzoom*100}%" src="scans/p-${String(page).padStart(3,'0')}.png" alt="${t('Persian scan, PDF page ','تصویر صفحهٔ ')+digits(page)}"></div></div>
 </div>`
}
function pageZoom(dir){bookzoom=dir?Math.min(3,Math.max(.75,bookzoom+.25*dir)):1;$('.paper img').style.width=bookzoom*100+'%';$('.paper').scrollLeft=($('.paper').scrollWidth-$('.paper').clientWidth)/2}
function zoomButtons(fn){
 return [[-1,'minus',t('Zoom out','کوچک‌تر')],[1,'plus',t('Zoom in','بزرگ‌تر')],[0,'reset',t('Reset zoom','اندازهٔ اولیه')]].map(([i,ic,h])=>`<button class="iconbtn" title="${h}" aria-label="${h}" onclick="${fn}(${i})">${I(ic)}</button>`).join('')
}
function covers(d,p){return String(d.pages).split(/[,،]/).some(s=>{const a=s.match(/\d+/g)?.map(Number);return a&&p>=a[0]&&p<=a.at(-1)})}
const pool=()=>section==='maps'?[...origins.filter(mapType),...sorted.filter(d=>mapType(d)&&!origins.includes(d))]:sorted;
function explorer(){
 const keys=types(),set=pool(),compare=group(active)==='compare',isMap=section==='maps';
 const years=[...new Set(set.filter(d=>group(d)!=='compare').map(d=>d.year))].sort();
 return `<div class="wrap explorer"><aside class="sidebar">
 <button class="mobileToggle btn" onclick="this.parentElement.classList.toggle('open')">${I('filter')} ${t('Choose a ','انتخاب ')}${isMap?t('map','نقشه'):t('table','جدول')} <b>${n(set.length)}</b></button>
 <div class="sidebody"><div class="row"><h2>${isMap?t('Maps','نقشه‌ها'):t('Data explorer','کاوش داده‌ها')}</h2><button class="clear" onclick="clearFilters()">${t('Reset','بازنشانی')}</button></div>
 <label class="search">${I('search')}<input type="search" id="query" value="${esc(filter)}" placeholder="${t('Search tables or PDF page','جست‌وجوی جدول یا صفحه')}" oninput="filter=this.value;catalog()"></label>
 <div class="filterrow"><select aria-label="${t('Topic','موضوع')}" id="topic" onchange="topic=this.value;catalog()">${Object.entries(keys).filter(([k])=>k==='all'||set.some(d=>group(d)===k)).map(([k,v])=>`<option ${topic===k?'selected':''} value="${k}">${v}</option>`).join('')}</select>
 <select aria-label="${t('Year','سال')}" id="period" onchange="period=this.value;catalog()"><option value="">${t('All years','همهٔ سال‌ها')}</option>${years.map(y=>`<option value="${y}" ${period==y?'selected':''}>${fa?digits(({1853:1231,1870:1248,1884:1263,1899:1278})[y]||y-621):y}</option>`).join('')}</select></div>
 <div class="sidecount"></div><div id="catalog"></div></div></aside>
 <div class="detail"><div class="row top"><div class="eyebrow">${star}${keys[group(active)]}</div>${!compare?`<span class="date">${fa?L(active.date)+' · '+digits(active.year)+' م':active.year+' · '+L(active.date)}</span>`:`<span class="date">${L(active.date)}</span>`}</div>
 <h1>${L(active.title)}</h1>
 <div class="figuretools"><div id="views"></div><div class="row">${link('book/'+source(active),t('PDF p. ','صفحهٔ ')+digits(source(active)),'textlink source','book')}
 <button class="btn small" title="${t('Download complete table','دریافت کل جدول')}" onclick="downloadCSV()">${I('download')} CSV</button></div></div>
 <div id="vis"></div>
 <div class="notes"><div>${I('info')}<strong>${t('Reading this table','توضیح جدول')}</strong></div><p>${L(active.note)} </p>
 <div class="sourcepages">${t('Source PDF','صفحه‌های منبع')} ${String(active.pages).split(/[,،]/).map(r=>link('book/'+parseInt(r),digits(r.trim()),'textlink')).join(' · ')}</div></div>
 <div class="row prevnext">${sibling(-1)}${sibling(1)}</div></div></div>`
}
function sibling(step){const list=pool(),d=list[list.indexOf(active)+step];return d?link(section+'/'+d.id,(step<0?I('left'):'')+L(d.title)+(step>0?I('right'):''),'textlink'):'<span></span>'}
function clearFilters(){topic='all';period='';filter='';$('#query').value='';$('#topic').value='all';$('#period').value='';catalog(true)}
function catalog(init=false){
 const q=norm(filter),byPage=/^\d{1,3}$/.test(q),list=pool().filter(d=>(topic==='all'||topic===group(d))&&(!period||(group(d)!=='compare'&&period==d.year))&&(!q||(byPage&&covers(d,+q))||norm([...d.title,d.year,...d.date,...d.cols.flat(),...d.rows.flatMap(a=>a.slice(0,2))].join('|')).includes(q)));
 $('.sidecount').textContent=n(list.length)+t(' results',' نتیجه');
 $('#catalog').innerHTML=list.map(d=>`<a href="#${section}/${d.id}" class="entry ${d.id===active.id?'selected':''}" onclick="$('.sidebar').classList.remove('open')"><div>${I(mapType(d)?'map':d.kind==='matrix'?'table':'bars')}<b>${yr(d)}</b><small>${t('p. ','ص. ')+digits(source(d))}</small></div>${L(d.title)}</a>`).join('')||`<p class="empty">${t('No matching records.','موردی یافت نشد.')} <button class="clear" onclick="clearFilters()">${t('Show all','نمایش همه')}</button></p>`;
 const item=$('#catalog .selected');$('#catalog').scrollTop=init&&item?item.offsetTop:0;
}
function canCompare(d){return d.kind==='tehran'&&group(d)==='compare'}
function showMode(m){
 mode=m;history.replaceState(null,'',location.pathname+location.search+'#'+section+'/'+active.id+(m==='chart'?'':'/'+m));figure()
}
function figure(){
 const d=active;
 $('#views').innerHTML=[['chart',mapType(d)?'map':'bars',mapType(d)?t('Map','نقشه'):t('Chart','نمودار')],...(canCompare(d)?[['compare','bars',t('Compare','مقایسه')]]:[]),['table','table',t('Table','جدول')]].map(([k,ic,a])=>`<button class="${mode===k?'on':''}" onclick="showMode('${k}')">${I(ic)}${a}</button>`).join('');
 $('#vis').innerHTML=(mode==='table'?tableControls():chartControls())+'<div id="drawing"></div>';
 paint();
}
function paint(){
 const d=active;
 $('#drawing').innerHTML=mode==='table'?table(false):mode==='compare'?table(true):mapType(d)?geoChart():d.kind==='line'?lineChart():d.kind==='pyramid'?pyramid():d.kind==='matrix'?table(true):d.kind==='isic'?isicChart():barChart();
}
function selectMetric(v){metric=+v;chosen=null;figure()}
function chartControls(){
 const d=active,comp=group(d)==='compare',sel=mode!=='compare'&&d.cols.length>1&&!['matrix','pyramid'].includes(d.kind);
 return `<div class="metricbar">${sel&&d.cols.length<=3&&d.cols.map(L).join('').length<40?`<div class="chips">${d.cols.map((c,i)=>`<button class="${i===metric?'on':''}" onclick="selectMetric(${i})">${L(c)}</button>`).join('')}</div>`:sel?`<select aria-label="${t('Measure','شاخص')}" onchange="selectMetric(this.value)">${d.cols.map((c,i)=>`<option value="${i}" ${i===metric?'selected':''}>${L(c)}</option>`).join('')}</select>`:`<b>${d.kind==='pyramid'?t('Age group','گروه سنی'):t('Recorded values','مقادیر ثبت‌شده')}</b>`}
 <small>${L(d.unit)} ${d.total?.[metric]!=null&&!['matrix','pyramid'].includes(d.kind)?' · '+t('Reported total ','جمع منبع ')+n(d.total[metric]):''}</small></div>`
}
function tableControls(){
 let d=active;
 return `<div class="metricbar"><label class="search">${I('search')}<input type="search" oninput="rowQuery=this.value;paint()" placeholder="${t('Search rows','جست‌وجوی ردیف')}" value="${esc(rowQuery)}"></label>
 ${d.codes?`<select onchange="sector=this.value;paint()" aria-label="ISIC"><option value="">${t('All ISIC sections','همهٔ بخش‌های آیسیک')}</option>${sections().map(s=>`<option ${s===sector?'selected':''} value="${s}">${s} · ${sectorName(s)}</option>`).join('')}</select>`:''}<small>${L(d.unit)}</small></div>`
}
function sortBy(i){sortDir=sortKey===i?-sortDir:i===0?1:-1;sortKey=i;paint()}
function entries(d=active){return d.rows.map((r,i)=>({r,i,val:r[metric+2],key:d.codes?.[i]?.[0]||'?'}))}
function table(heat){
 const d=active,geo=d.kind==='iran',pg=d.sourcePages;
 let a=entries().filter(({r,i,key})=>heat||(!sector||key===sector)&&norm([r[0],r[1],d.codes?.[i]].join('|')).includes(norm(rowQuery)));
 if(sortKey>=0)a.sort(({r:x},{r:y})=>sortKey===0?sortDir*L(x).localeCompare(L(y),fa?'fa':'en'):x[sortKey]==null?1:y[sortKey]==null?-1:(x[sortKey]-y[sortKey])*sortDir);
 const max=d.cols.map((_,j)=>Math.max(1,...d.rows.map(r=>r[j+2]||0)));
 const matched=heat&&group(d)==='compare';if(matched)max.fill(Math.max(...max));
 const th=(s,i)=>`<th><button onclick="sortBy(${i})">${s} ${sortKey===i?(sortDir===1?'↑':'↓'):'↕'}</button></th>`;
 return `<div class="gridscroll" tabindex="0"><table><thead><tr>${th(mapType(d)?t('Place','مکان'):t('Category','عنوان'),0)}${d.codes?'<th>ISIC</th>':''}${geo?'<th>'+t('Map anchor','نقطهٔ نقشه')+'</th>':''}${d.cols.map((c,i)=>th(L(c),i+2)).join('')}${pg?'<th>PDF</th>':''}</tr></thead>
 <tbody>${a.map(({r,i,key})=>`<tr><th>${L(r)}</th>${d.codes?`<td title="${esc(sectorName(key))}">${d.codes[i]||'—'}</td>`:''}${geo?'<td>'+anchorName(i)+'</td>':''}${r.slice(2).map((v,j)=>`<td ${heat&&v!=null?'style="background:rgba(36,123,110,'+(.04+.44*Math.sqrt(v/max[j]))+')"':''}>${n(v)}</td>`).join('')}${pg?'<td>'+link('book/'+parseInt(pg[i]),digits(pg[i]),'textlink')+'</td>':''}</tr>`).join('')}</tbody>
 ${d.total&&!sector&&!rowQuery?`<tfoot><tr><th colspan="${1+Number(!!d.codes)+Number(geo)}">${t('Source total','جمع منبع')}</th>${d.total.map(v=>'<td>'+n(v)+'</td>').join('')}${pg?'<td></td>':''}</tr></tfoot>`:''}</table></div>
 <div class="minor">${n(a.length)} ${t('rows','ردیف')} · ${t('Dash means unreported or not applicable.','خط تیره یعنی ثبت نشده یا موضوعیت ندارد.')} ${matched?t('Shading uses the same scale across all years.','مقیاس رنگ‌ها در همهٔ سال‌ها یکسان است.'):heat?t('Darker cells indicate larger values within each column.','رنگ تیره‌تر یعنی مقدار بیشتر در هر ستون.'):''}</div>`
}
function serializeCSV(d){
 const rows=[['id','dataset','جدول','date','تاریخ','unit','واحد','PDF pages','record','label','عنوان',...(d.codes?['ISIC Rev. 4','section','بخش']:[]),...(d.geo?['anchor','نقطه','latitude','longitude']:[]),...d.cols.map(c=>c.join(' / ')),'notes','توضیح']];
 for(let [i,r] of [...d.rows,...(d.total?[['Source total','جمع منبع',...d.total]]:[])].entries()){
  const geo=d.geo?anchors[d.geo[i]]:null,cd=d.codes?.[i];
  rows.push([d.id,...d.title,...d.date,...d.unit,d.sourcePages?.[i]||d.pages,i===d.rows.length?'total':'row',...r.slice(0,2),...(d.codes?[cd,...(sectors[cd?.[0]]||['',''])]:[]),...(d.geo?[geo?.[2]|| (geo?r[0]:''),geo?.[3]||(geo?r[1]:''),geo?.[0],geo?.[1]]:[]),...r.slice(2),...d.note])
 }
 const csv='\ufeff'+rows.map(r=>r.map(v=>'"'+String(v??'').replaceAll('"','""')+'"').join(',')).join('\r\n');
 return csv;
}
if(typeof module!=='undefined')module.exports={serializeCSV};
function downloadCSV(){
 const d=active,csv=serializeCSV(d);
 const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8;'}));const a=document.createElement('a');a.href=url;a.download='tehran-'+d.id+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)
}
