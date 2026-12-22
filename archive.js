'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
function storedLang(){try{return localStorage.getItem('tehran.lang')}catch{return null}}
let fa=location.search.includes('lang=fa')||(!location.search.includes('lang=en')&&storedLang()==='fa');
const t=(en,pr)=>fa?pr:en, L=a=>a?.[fa?1:0]??'', n=v=>v==null?'—':Number(v).toLocaleString(fa?'fa-IR':'en-US',{maximumFractionDigits:4}), digits=v=>fa?String(v).replace(/[0-9]/g,x=>'۰۱۲۳۴۵۶۷۸۹'[x]):String(v), norm=s=>String(s).replace(/[۰-۹]/g,x=>'۰۱۲۳۴۵۶۷۸۹'.indexOf(x)).replaceAll('ي','ی').replaceAll('ك','ک').replace(/[\s‌]/g,'').toLowerCase();
const esc=s=>String(s??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;');
const paths={
 arrow:'M4 12h16m-7-7 7 7-7 7',book:'M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14',download:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',map:'M2 6l7-3 6 3 7-3v15l-7 3-6-3-7 3zm7-3v15m6-12v15',bars:'M4 19V9h3v10zm7 0V4h3v15zm7 0v-6h3v6z',table:'M3 4h18v16H3zm0 5h18M3 14h18M10 9v11',search:'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0zm-2 5 6 6',left:'M15 5l-7 7 7 7',right:'M9 5l7 7-7 7',close:'M5 5l14 14M5 19 19 5',plus:'M5 12h14M12 5v14',minus:'M5 12h14',reset:'M3 11a9 9 0 1 1 3 8M3 4v7h7',globe:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0zM2 12h20M12 2a16 16 0 0 0 0 20 16 16 0 0 0 0-20Z',info:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0zM12 11v6m0-10v.5',link:'M10 5H4v15h15v-6M14 3h7v7M10 14 21 3',check:'M4 12l5 5L20 6',menu:'M3 6h18M3 12h18M3 18h18',filter:'M2 6h5m4 0h11M2 17h11m4 0h5M7 4h4v4H7zM13 15h4v4h-4z'};
const I=k=>`<svg class="ico ${k}" viewBox="0 0 24 24" aria-hidden="true"><path d="${paths[k]}"/></svg>`;
const star='<svg class="star" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 0 26 14 40 20 26 26 20 40 14 26 0 20 14 14Z M6 6 20 11 34 6 29 20 34 34 20 29 6 34 11 20Z" fill="currentColor"/><path d="M20 10 24 16 30 20 24 24 20 30 16 24 10 20 16 16Z" fill="var(--paper)"/><circle cx="20" cy="20" r="4" fill="currentColor"/></svg>';
const name=()=>t('Sirous Sa’dvandian','سیروس سعدوندیان'),brand=()=>t('Tehran Archive','بایگانی تهران'),span=()=>t('1852–1932','۱۲۳۱–۱۳۱۱');
const tabs=()=>[['home',t('Overview','معرفی')],['explore',t('Data explorer','کاوش داده‌ها')],['maps',t('Maps','نقشه‌ها')],['book',t('Source book','اصل کتاب')],['about',t('Methodology','روش کار')]];
const all=[...(window.early||[]),...census,...origins,...series,...detail,...work,...owners,...localwork,...provisions,...(window.appendices||[]),...(window.comparison||[])];
const byId=id=>all.find(d=>d.id===id);
const types=()=>({all:t('All topics','همهٔ موضوعات'),compare:t('Across censuses','مقایسهٔ دوره‌ها'),people:t('People & households','جمعیت و خانوار'),places:t('Buildings & streets','بناها و گذرها'),origins:t('Origins & citizenship','زادگاه و تابعیت'),work:t('Occupations & trades','مشاغل و اصناف'),life:t('City life & services','زندگی شهری و خدمات')});
function group(d){
 if(d.id.startsWith('compare-'))return 'compare';
 if(origins.includes(d)||series.includes(d)||d.id.includes('affiliations'))return 'origins';
 if(work.includes(d)||localwork.includes(d))return 'work';
 if(provisions.includes(d)||window.appendices?.includes(d))return 'life';
 if(/^(owners|alleys|houses|housing|ownership|arg|courtyards|shop-status|market-status|market-facilities|caravanserai|patrols|forts|inventory|amenities|facilities|market-lanes|shops|lanes|gates|property|roads|homes|lodging|schools|markets|shopfronts|industry|transport|recreation|baths|public-facilities|land|occupancy)/.test(d.id))return 'places';
 return 'people';
}
const mapType=d=>['iran','tehran'].includes(d.kind), source=d=>String(d.pages).match(/\d+/)?.[0],yr=d=>group(d)==='compare'?L(d.date):fa?L(d.date):d.year+'';
const first=['compare-population','compare-city','compare-housing','compare-trades','birthplaces','occupations-1932','age-1311'];
const priority=d=>first.includes(d.id)?first.indexOf(d.id):first.length;
const sorted=[...all].sort((a,b)=>priority(a)-priority(b)||(group(b)==='compare')-(group(a)==='compare')||source(a)-source(b));
function link(route,title,cls='',icon=''){return `<a href="#${route}" class="${cls}">${icon?I(icon):''}${title}</a>`}
function header(){
 $('html').lang=fa?'fa':'en';$('html').dir=fa?'rtl':'ltr';
 $('#header').innerHTML=`<div class="wrap head"><a class="logo" href="#home"><img src="assets/gate.svg" alt="">${brand()}</a><nav>${tabs().map(([k,v])=>link(k,`<span class="wideName">${v}</span><span class="shortName">${fa?v:({home:'Home',explore:'Data',maps:'Maps',book:'Book',about:'Methods'})[k]}</span>`,k===section?'current':'')).join('')}</nav><div class="languages">${I('globe')}<button lang="en" aria-pressed="${!fa}" onclick="language(false)">EN</button><span></span><button lang="fa" aria-pressed="${fa}" onclick="language(true)">فارسی</button></div></div>`;
 $('#foot').innerHTML=`<div class="wrap"><span>${brand()} · ${span()}</span><span>${t('Based on the research of','بر پایهٔ پژوهش')} ${name()}</span><a class="textlink" download href="Tehran-data.zip">${I('download')} ${t('All data','همهٔ داده‌ها')} (ZIP)</a>${link('about',t('Sources & methodology','منابع و روش کار')+I('arrow'),'textlink')}</div>`;
}
function language(v){
 if(v===fa)return;
 fa=v;try{localStorage.setItem('tehran.lang',fa?'fa':'en')}catch{}history.replaceState(null,'',location.pathname+'?lang='+(v?'fa':'en')+location.hash);
 const y=window.scrollY;render(true);window.scrollTo(0,y);
}
function populationStory(){
 const report=byId('compare-city'),dest=['population-1870','population-1884-a','population-1884-b','estimate-1918','districts-1301','districts-1311'];
 return `<section class="story wrap"><div><div class="eyebrow">${star} ${t('Population','جمعیت')}</div>
 <h2>${t('One year, two counts','یک سال، دو شمارش')}</h2><p>${t('Two records for 1884 put Tehran’s population more than 250,000 people apart. Sa’dvandian included both accounts in the book. Select a bar to see how each count was made.','اختلاف دو آمار جمعیت تهران در سال ۱۲۶۳ بیش از ۲۵۰ هزار نفر است. سعدوندیان هر دو گزارش را در کتاب آورد. برای دیدن جزئیات، نوار هر گزارش را انتخاب کنید.')}</p>${link('explore/compare-city',t('See all six records','مشاهدهٔ شش گزارش')+I('arrow'),'textlink')}</div>
 <div class="overviewbars">${report.rows.map((r,i)=>link('explore/'+dest[i],`<span>${L(r)}</span><i><b style="width:${r[2]/361131*100}%"></b></i><strong>${n(r[2])}</strong>`,'bar')).join('')}<small>${t('Reported population, including separate counts where available. Coverage varies by year.','جمعیت گزارش‌شده با احتساب موارد جداگانه‌شماری‌شده. محدودهٔ آمار در سال‌های مختلف یکسان نیست.')}</small></div></section>`
}
function home(){
 return `<section class="hero"><div class="engraving"></div><div class="wrap"><div class="herotext">
 <div class="eyebrow">${star}${t('Historical data atlas','اطلس داده‌های تاریخی')}<i></i></div>
 <h1>${t('Tehran','تهران')}<em dir="ltr">${span()}</em></h1>
 <p>${t('Explore eighty years of Tehran’s population, buildings and trades through the city’s earliest censuses.','هشتاد سال از تاریخ جمعیت، بناها و پیشه‌های تهران را در نخستین سرشماری‌های شهر کاوش کنید.')}</p>
 <div class="actions">${link('explore/compare-population',t('Explore the data','کاوش داده‌ها')+I('arrow'),'btn primary')}${link('maps/birthplaces',t('View maps','دیدن نقشه‌ها'),'btn','map')}</div>
 </div></div></section>
 <section class="tribute wrap"><div class="bookimg"><a href="#book/1"><img src="assets/cover.png" alt="${t('Original book cover','جلد اصلی کتاب')}"></a></div>
 <div class="mem"><div class="eyebrow">${t('In memory of','به یاد')}<i></i><b class="also" lang="${fa?'en':'fa'}">${t('سیروس سعدوندیان','Sirous Sa’dvandian')}</b></div><h2>${name()}</h2>
 <p>${t('Historian and author of <em>Number of Buildings and Population from Dar al-Khelāfeh to Tehran (1852–1932)</em>. Sa’dvandian returned to surviving manuscripts, checked earlier editions and brought scattered municipal records together in one volume. Every table here draws on his work.','تاریخ‌پژوه و نویسندهٔ کتاب <em>عدد ابنیه، شمار نفوس از دارالخلافه تا تهران (۱۲۳۱–۱۳۱۱ خورشیدی)</em>. سعدوندیان با بازگشت به نسخه‌های خطی، بازخوانی چاپ‌های پیشین و گردآوری آمارهای پراکندهٔ بلدی، این اثر را پدید آورد. همهٔ جدول‌های این اطلس وامدار پژوهش اوست.')}</p>
 <small>${t('First edition, Tehran, spring 1380 SH (2001) · Ministry of Culture and Islamic Guidance, Printing and Publishing Organization · Cover by Masoud Sepehr · ISBN 964-422-340-3','چاپ اول، تهران، بهار ۱۳۸۰ · سازمان چاپ و انتشارات وزارت فرهنگ و ارشاد اسلامی · طرح جلد مسعود سپهر · شابک ۹۶۴-۴۲۲-۳۴۰-۳')}</small>
 </div><blockquote><span>“</span>${t('I hope this digest will prove useful to researchers of Tehran’s social history and help, even in some small way, to trace its growth from Dar al-Khelāfeh to the metropolis of today.','امید که این ملخّص پژوهندگان تاریخ اجتماعی تهران را به کار آید و در ترسیم سیمای رشد دارالخلافه تا به کلان‌شهر حالیه مفید افتد، ولو به قدر ذرّه‌ای.')}<div>${link('intro',t('Read the author’s introduction','خواندن درآمد نویسنده')+I('arrow'),'textlink')}</div></blockquote></section>
 <section class="featured"><div class="wrap"><div class="row"><h2>${t('Inside the archive','درون بایگانی')}</h2>${link('explore',t('Browse all ','مرور هر ')+n(all.length)+t(' tables',' جدول')+I('arrow'),'textlink')}</div>
 <div class="features">${[['maps/birthplaces','map',t('Where people came from','زادگاه تهرانیان'),t('Locate the 20 Iranian origins recorded in the 1932 census.','۲۰ زادگاه ایرانی ثبت‌شده در سرشماری ۱۳۱۱ را روی نقشه ببینید.')],['explore/compare-housing','table',t('Houses by quarter','خانه‌های محله‌ها'),t('Compare housing records from the first inventory to 1932.','آمار خانه‌ها را از نخستین شمارش تا ۱۳۱۱ مقایسه کنید.')],['explore/occupations-1932','bars',t('A city at work','پیشه‌های شهر'),t('Find historical occupations grouped by economic activity.','شغل‌های تاریخی را بر پایهٔ گروه فعالیت اقتصادی پیدا کنید.')]].map(([path,ic,title,info])=>link(path,`<div class="row">${I(ic)}${I('arrow')}</div><h3>${title}</h3><p>${info}</p>`,'feature')).join('')}</div></div></section>${populationStory()}`
}
function intro(){return `<article class="wrap reading"><div class="eyebrow">${star} ${name()}</div><h1>${t('The author’s introduction','درآمد نویسنده')}</h1><div class="row">${link('book/10',t('Original pages 7–9','اصل صفحه‌های ۷ تا ۹')+I('arrow'),'textlink')}<small>${t('English translation for this edition','بازنویسی متن با رسم‌الخط یکدست')}</small></div>${preface.map(a=>'<p>'+L(a)+'</p>').join('')}<h3>${name()}</h3>${link('home',t('Return to the tribute','بازگشت به یادبود')+I('arrow'),'textlink')}</article>`}
function about(){
 const items=[
 [t('The source','مأخذ'),t('The author, Sirous Sa’dvandian, drew on manuscripts, municipal publications and contemporary reports. The charts are a new digital edition of selected statistical records. The complete Persian scan is available here, including the narrative, detailed registers, notes and index. The interactive transcription is selective. It includes street and patrol summaries and the Bazaar ownership register. Some details about individual properties and alleys remain in the scan.','سیروس سعدوندیان برای تدوین اثر خود از نسخه‌های خطی، انتشارات بلدی و گزارش‌های زمانه بهره برد. نمودارها بر پایهٔ گزیده‌ای از آمارهای کتاب تهیه شده‌اند. تصویر همهٔ صفحه‌های فارسی، از جمله متن، دفاتر تفصیلی، توضیحات و نمایه در دسترس است. جدول‌های تعاملی شامل خلاصهٔ گذرها، پاتوق‌ها و فهرست مالکان بازارند. برخی جزئیات املاک و کوچه‌ها تنها در تصویر صفحه‌ها هستند.'),link('book/5',t('Publication details','شناسنامهٔ کتاب')+I('arrow'),'textlink')],
 [t('Dates and page numbers','تاریخ‌ها و شمارهٔ صفحه‌ها'),t('Years in the English headings refer to the Gregorian calendar. SH denotes the Solar Hijri calendar and AH the lunar Hijri calendar. The cover begins in 1852. The first chapter labels 1231 SH as 1853. We retain both conventions. Source links use PDF page numbers, generally three ahead of the printed page.','در عنوان‌های انگلیسی سال میلادی به کار رفته است. ش نشان‌دهندهٔ هجری شمسی و ق هجری قمری است. روی جلد انگلیسی مبدأ ۱۸۵۲ است و فصل اول سال ۱۲۳۱ شمسی را برابر با ۱۸۵۳ می‌داند. هر دو ثبت حفظ شده‌اند. شمارهٔ صفحهٔ پرونده معمولاً سه شماره جلوتر از صفحهٔ چاپی است.')],
 [t('How to compare a count','مقایسهٔ شمارش‌ها'),t('For 1870 the civilian count was 147,256, with 8,480 military personnel counted separately. Two sources for 1884 give 106,482 and 361,131. In 1918 a house-based estimate yielded 280,250. The municipal totals were 196,255 in 1922 and 265,139 in 1932. Adding separate enumerations gives 210,000 and 310,139 respectively. These counts cover different populations.','در ۱۲۴۸ تعداد ۱۴۷٬۲۵۶ غیرنظامی و ۸٬۴۸۰ نظامی جداگانه ثبت شده‌اند. دو گزارش ۱۲۶۳ جمعیت را ۱۰۶٬۴۸۲ و ۳۶۱٬۱۳۱ نوشته‌اند. در ۱۲۹۷ برآورد بر پایهٔ خانه‌ها ۲۸۰٬۲۵۰ بود. جمعیت بلدی در ۱۳۰۱ و ۱۳۱۱ به ترتیب ۱۹۶٬۲۵۵ و ۲۶۵٬۱۳۹ بود و با احتساب شمارش‌های جداگانه به ۲۱۰٬۰۰۰ و ۳۱۰٬۱۳۹ می‌رسید. دامنهٔ این آمارها یکسان نیست.'),link('explore/compare-population',t('Compare districts','مقایسهٔ محله‌ها')+I('arrow'),'textlink')],
 [t('Reading the tables','خواندن جدول‌ها'),t('Numbers have been transcribed from the scans. Spelling and spacing are standardized for matching. A dash marks an unreported or inapplicable value. A printed zero stays zero. No missing counts were estimated. Reported totals are shown separately from component sums. The notes identify cases where another reading or a subtraction was used to resolve an inconsistency. Read the table notes and check the linked pages before reusing figures. The two languages share one dataset. Some columns use different units. Read the column label before comparing values. CSV files include both labels, original units and page references.','اعداد از تصویر صفحه‌ها خوانده شده و املا و فاصله‌ها برای تطبیق یکدست شده‌اند. خط تیره به معنی گزارش‌نشدن یا موضوعیت نداشتن و صفر همان صفر چاپی است. برای اعداد مفقود برآوردی انجام نشده است. جمع منبع جدا از اجزا آمده و موارد رفع ناسازگاری با تفریق یا رجوع به گزارش دیگر در یادداشت‌ها مشخص شده‌اند. پیش از استفاده، توضیح جدول و صفحهٔ منبع را ببینید. واحد بعضی ستون‌ها با هم متفاوت است. داده‌های دو زبان یکسان هستند و در خروجی CSV هر دو عنوان، واحدها و ارجاع‌ها درج می‌شوند.')],
 [t('Locations and boundaries','مکان‌ها و مرزها'),t('Tehran’s schematic plan places quarters approximately. The walls and main streets are guides to orientation only. Boundaries and names changed between surveys. A point represents a whole quarter. Combined and outlying groups stay in the list where no single place fits. Iran uses a modern outline. Regional origins use representative towns. Select a point to see its anchor.','در نقشهٔ شماتیک تهران جای محله‌ها تقریبی است. خطوط حصار و گذرها تنها برای جهت‌یابی هستند. مرزها و نام‌ها تغییر کرده‌اند. هر نقطه نمایندهٔ تمام محله است. گروه‌های ترکیبی و بیرون شهر که محل واحد ندارند در فهرست باقی مانده‌اند. مرز ایران امروزی است. برای زادگاه منطقه‌ای یک شهر نمونه در نظر گرفته شده است. برای دیدن نام شهر نقطه را انتخاب کنید.')],
 [t('Work and trade','پیشه و بازرگانی'),t('The ISIC Rev. 4 codes are editorial matches to economic activities. The letter indicates a section and optional digits a division. Where a status, occupation or combined entry cannot be reliably assigned, it remains unclassified. Counts of establishments, household heads and people associated with a trade have different denominators.','کدهای ویرایش چهارم آیسیک تطبیقی پیشنهادی با فعالیت‌های اقتصادی‌اند. حرف لاتین نشان‌دهندهٔ بخش و ارقام بعدی نشان‌دهندهٔ رشتهٔ فعالیت هستند. وضعیت، شغل یا ردیف چندگانه‌ای که تطبیق مطمئن نداشته باشد بدون کد مانده است. تعداد بنگاه‌ها، سرپرست‌ها و جمعیت منتسب به یک پیشه مبناهای متفاوتی دارند.')],
 [t('Credits','پدیدآورندگان'),t('The original cover is by Masoud Sepehr. The panorama on the opening page is a contemporary AI-generated illustration inspired by Qajar Tehran. The maps and translations are editorial additions. The source book retains its original rights notice.','طرح جلد اصلی از مسعود سپهر است. تصویر چشم‌انداز آغازین برداشتی امروزی از تهران قاجاری است که با هوش مصنوعی تهیه شده است. نقشه‌ها و ترجمه‌ها از افزوده‌های این نسخه‌اند. حقوق کتاب مطابق شناسنامهٔ اثر محفوظ است.')]
 ];
 const refs=[['https://ci.nii.ac.jp/ncid/BA76062938',t('Author’s name in English','نام نویسنده به انگلیسی')],['https://www.naturalearthdata.com/','Natural Earth · 1:50m'],['https://www.geonames.org/','GeoNames · CC BY 4.0'],['https://www.iranicaonline.org/articles/eraq-e-ajami/',t('Encyclopaedia Iranica · Persian Iraq','ایرانیکا · عراق عجم')],['https://www.iranicaonline.org/articles/krziz-august-karl/',t('Encyclopaedia Iranica · Old Tehran','ایرانیکا · تهران قدیم')],['https://www.loc.gov/item/2009582796/',t('Library of Congress · Tehran plan','کتابخانهٔ کنگره · نقشهٔ تهران')],['https://www.hitehranhostel.com/wp-content/uploads/2017/02/Tehran-Map-in-1900-1024x733.jpg','A. F. Stahl · Teheran'],['https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC_Rev_4_publication_English.pdf','UNSD · ISIC Rev. 4'],['https://telegram.me/s/zananepazhoheshgartarikh1396?after=2986',t('Memorial announcement','یادبود سیروس سعدوندیان')]];
 return `<article class="wrap reading about"><div class="eyebrow">${star} ${brand()}</div><h1>${t('Sources & methodology','منابع و روش کار')}</h1>${items.map(([a,b,c])=>`<h2>${a}</h2><p>${b}</p>${c||''}`).join('')}<div class="refs">${refs.map(([url,label])=>`<a class="textlink" href="${url}" target="_blank" rel="noopener">${label} ${I('link')}</a>`).join('')}</div></article>`
}
let section='',active,mode='chart',metric=0,chosen=null,filter='',topic='all',period='',rowQuery='',sortKey=-1,sortDir=1,sector='',zoom=1,bookzoom=1;
function render(keep=false){
 const [dest,id,view]=location.hash.slice(1).split('/');
 const old=section;section=dest||'home';
 if(!keep){
   if(old!==section||!id){filter='';period='';topic='all'}
   if(id!==active?.id){metric=0;chosen=null;zoom=1;rowQuery='';sortKey=-1;sector=''}
   mode=['table','compare'].includes(view)?view:'chart';
 }
 header();let html;
 if(section==='explore'||section==='maps'){
   active=byId(id)||(section==='maps'?byId('birthplaces'):byId('compare-population'));
   if(section==='maps'&&!mapType(active))active=byId('birthplaces');if(mode==='compare'&&!canCompare(active))mode='chart';
   html=explorer();
 }else if(section==='book')html=book(id);
 else if(section==='intro')html=intro();
 else if(section==='about')html=about();
 else html=home();
 $('#main').innerHTML=html;
 document.title=(section==='home'?span():section==='intro'?name():['explore','maps'].includes(section)?L(active.title):tabs().find(a=>a[0]===section)?.[1]||span())+' · '+brand();
 if(['explore','maps'].includes(section)){catalog(true);figure()}
 if(!keep)window.scrollTo(0,0);
}
window.addEventListener('hashchange',()=>render());
window.addEventListener('keydown',e=>{
 if(section!=='book'||e.target.matches('input,select'))return;
 if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();const fwd=(e.key==='ArrowRight')!==fa;pageGo(page+(fwd?1:-1))}
});
render();
