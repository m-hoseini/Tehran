// Further printed summaries, plus alternate map orientations of existing cross-tabulations.
window.detail=[
{id:'shares-1301',title:['District shares per 1,000 residents','سهم محله‌ها از هر هزار نفر'],year:1922,date:['1301 SH','۱۳۰۱ ش'],pages:'263–264',kind:'tehran',unit:['Per 1,000','در هزار'],cols:[['Printed share','سهم چاپی']],
 rows:[['Arg','ارک',11],['Dowlat','دولت',121],['Hasanabad','حسن‌آباد',88],['Sangalaj','سنگلج',157],['Qanatabad','قنات‌آباد',104],['Mohammadiyeh','محمدیه',107],['Qajariyyeh','قاجاریه',65],['Bazaar','بازار',163],['Oudlajan','عودلاجان',159],['Shahr-e Now','شهر نو',25]],
 note:['These are the published shares per thousand. Several differ from those calculated from the municipal headcounts on pages 258–261.','سهم‌ها به ازای هر هزار نفر عیناً از متن گرفته شده‌اند. چند سهم با نتیجهٔ محاسبه از آمار جمعیت بلدی صفحه‌های ۲۵۸ تا ۲۶۱ تفاوت دارد.']},
{id:'age-summary',title:['Age distribution in six groups','توزیع جمعیت در شش گروه سنی'],year:1932,date:['1311 SH','۱۳۱۱ ش'],pages:'335',kind:'bar',unit:['Percent','درصد'],cols:[['Population share','سهم از جمعیت']],rows:[['0–4','۰–۴',12.5],['5–14','۵–۱۴',21],['15–39','۱۵–۳۹',42.5],['40–49','۴۰–۴۹',11],['50–59','۵۰–۵۹',7],['60+','۶۰ و بیشتر',6]],
 note:['Six age bands from the census commentary. Ages are expressed in completed years, using the intervals in the text.','شش گروه سنی گزارش تفسیری سرشماری. سنین برحسب سال تمام و مطابق فاصله‌های متن بیان شده‌اند.']},
{id:'marital-summary',title:['Marital status within each sex','درصدهای تأهل به تفکیک جنس'],year:1932,date:['1311 SH','۱۳۱۱ ش'],pages:'334–335',kind:'matrix',unit:['Percent','درصد'],cols:[['Men','مردان'],['Women','زنان']],rows:[['Single','مجرد',57.5,41.5],['Married','متأهل',40,41],['Widowed','بیوه',2.5,17.5]],note:['The census commentary expresses each percentage within the corresponding sex, including children.','در توضیحات سرشماری درصدهای هر ستون از کل جمعیت همان جنس، شامل کودکان، محاسبه شده‌اند.']}
];
const origin1870=window.early.find(d=>d.id==='affiliations-1870');
window.origins.push({id:'origins-1870',title:['Origins and lineage of civilians','خاستگاه و تبار غیرنظامیان'],year:1870,date:origin1870.date,pages:'112',kind:'iran',unit:['People','نفر'],cols:[['Total','جمع']],rows:origin1870.cols.map((c,i)=>[...c,origin1870.total[i]]),geo:['tehran','isfahan','azer',null,null],note:origin1870.note});
for(const id of ['household-size-1301','household-size-1311','children-1301']){
 const d=window.census.find(d=>d.id===id);
 const kids=id.startsWith('children');
 window.detail.push({...d,id:'mapped-'+id,kind:'tehran',
 title:kids?['Families by district and number of children','خانواده‌ها بر حسب محله و شمار فرزندان']:['Household size by district','اندازهٔ خانوار به تفکیک محله'],
 cols:d.rows.map(r=>isNaN(+r[0])?r.slice(0,2):[r[0]+(kids?(r[0]==='1'?' child':' children'):(r[0]==='1'?' person':' people')),r[1]+(kids?' فرزند':' نفر')]),
 rows:d.cols.slice(1).map((name,j)=>[...name,...d.rows.map(r=>r[j+3])]),total:d.rows.map(r=>r[2]),derivedFrom:id
 })
}
