const {chromium}=require('playwright');
const {pathToFileURL}=require('url'),fs=require('fs'),assert=require('assert/strict');
(async()=>{
fs.mkdirSync('tmp',{recursive:true});
const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||undefined,headless:true});
const p=await browser.newPage({viewport:{width:1280,height:850}}),errs=[];
p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
p.on('pageerror',e=>errs.push(e.message));
p.setDefaultTimeout(7000);const url=pathToFileURL(process.cwd()+'/index.html').href;
await p.goto(url+'#maps/birthplaces');await p.evaluate(()=>document.fonts.ready);
assert.equal(await p.locator('.pin').count(),20);await p.locator('.pin[data-i="1"] circle:first-child').click();assert((await p.locator('#place').textContent()).includes('Tabriz'));
await p.locator('.chips button').nth(1).click();await p.locator('.rank[data-i="0"]').click();assert((await p.locator('#place').textContent()).includes('101,783'));
await p.locator('.maptools button').nth(1).click();assert.equal(await p.locator('.mapsvg').evaluate(e=>e.style.width),'150%');
await p.locator('.maptools button').nth(2).click();
await p.locator('#views button').last().click();await p.locator('.metricbar input').fill('Isfahan');assert.equal(await p.locator('tbody tr').count(),1);
let d= p.waitForEvent('download');await p.locator('.figuretools button.small').click();let dl=await d;const text=fs.readFileSync(await dl.path(),'utf8');assert(text.includes('209742')&&text.includes('طهرانی')&&text.includes('Tehran')&&text.includes('latitu'));
await p.locator('.languages button[lang="fa"]').click();assert.equal(await p.locator('html').getAttribute('dir'),'rtl');assert.equal(await p.locator('tbody tr').count(),1);
await p.locator('.source').click();await p.locator('.paper img').waitFor();assert.equal(await p.locator('.paper img').getAttribute('src'),'scans/p-376.png');
await p.keyboard.press('ArrowLeft');await p.waitForSelector('[src="scans/p-377.png"]');await p.locator('.readControls input').fill('۳۸۶');await p.keyboard.press('Enter');await p.waitForSelector('[src="scans/p-386.png"]');
await p.goto(url+'?lang=en#explore/occupations-1932');
await p.locator('.industries summary').first().click();assert((await p.locator('details[open] .jobs').textContent()).includes('Farmers'));
await p.locator('#views button').last().click();await p.selectOption('.metricbar select','A');assert.equal(await p.locator('tbody tr').count(),15);
await p.locator('#query').fill('۳۷۶');await p.locator('#catalog a[href="#explore/birthplaces"]').click();await p.locator('.pin').first().waitFor();
await p.goto(url+'#explore/compare-population');await p.locator('#views button').nth(1).click();assert.equal(await p.locator('thead th').count(),7);
await p.screenshot({path:'tmp/compare.png'});await p.goto(url+'#explore/districts-1311');await p.screenshot({path:'tmp/tehran.png'});
const check=await p.evaluate(()=>{
 let bad=[],views=0;const ids=new Set();
 for(const d of all){
   if(ids.has(d.id))bad.push(['duplicate',d.id]);ids.add(d.id);
   if(d.rows.some(r=>r.length!==d.cols.length+2||r.slice(2).some(v=>v!==null&&!Number.isFinite(v)))||d.cols.some(c=>!c[0]||!c[1])||d.rows.some(r=>!r[0]||!r[1]))bad.push(['schema',d.id]);
   if((d.codes&&d.codes.length!==d.rows.length)||(d.sourcePages&&(d.sourcePages.length!==d.rows.length||d.sourcePages.some(p=>!(+p>0&&+p<=475)))))bad.push(['meta',d.id]);
   if(!source(d)||!(+source(d)<=475))bad.push(['pages',d.id]);
   if(!d.note?.[0]||!d.note[1])bad.push(['note',d.id]);
   active=d;sortKey=-1;sector='';rowQuery='';
   for(let lang of [true,false]){
     fa=lang;
     for(let method of ['table','chart',...(canCompare(d)?['compare']:[])]){
       mode=method;chosen=null;metric=0;figure();views++;
       if(!document.querySelector('#drawing').children.length||/undefined|NaN/.test(document.querySelector('#drawing').innerHTML))bad.push(['view',d.id,method]);
       if(mode==='table'&&document.querySelectorAll('tbody tr').length!==d.rows.length)bad.push(['table count',d.id]);
       if(mode==='chart'&&mapType(d)){
         for(let i=0;i<d.cols.length;i++){
           metric=i;chosen=null;figure();
           if(!document.querySelector('.pin'))bad.push(['no pins',d.id,i]);
         }
       }
     }
   }
 }
 return {bad,views,rows:all.flatMap(d=>d.rows).length,numbers:all.flatMap(d=>d.rows).flatMap(r=>r.slice(2)).filter(v=>v!==null).length,tables:ids.size,maps:all.filter(mapType).length,compare:all.filter(d=>group(d)==='compare').length}
});console.log(check);
for(let w of [320,390,760,1000,1280]){
 await p.setViewportSize({width:w,height:800});
 for(let lang of ['en','fa']){
  await p.goto(url+'?lang='+lang+'#home');await p.evaluate(()=>document.fonts.ready);
  const checks=await p.evaluate(()=>{
    const b=[];for(let dest of ['home','book/376','about','intro','maps/birthplaces','explore/occupations-1932/table','explore/compare-housing/compare','explore/compare-population','explore/age-1311','explore/vital-events-1311','explore/lanes-1899-s']){
      history.replaceState(null,'','#'+dest);render();
      if(document.body.scrollWidth>window.innerWidth+1)b.push([dest,document.body.scrollWidth]);
      if(document.querySelector('.mapscroll')&&document.querySelector('.mapscroll').scrollHeight>document.querySelector('.mapscroll').clientHeight+2)b.push(['clipped',dest]);
    }return b
  });assert.deepEqual(checks,[],[w,lang,JSON.stringify(checks)].join(' '));
 }
}
console.log('browser errors',errs.slice(0,12),errs.length);assert.deepEqual(errs,[]);assert.deepEqual(check.bad,[]);
await browser.close();
})().catch(e=>{console.error(e);process.exit(1)})
