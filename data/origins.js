// The keys below are links to geographic anchors, not replacements for the source labels.
(()=>{
const p=['People','نفر'],h=['Household heads','سرپرست خانوار'],tot=['Total','کل'],sex=[tot,['Male','مرد'],['Female','زن']],d22=['1301 SH','۱۳۰۱ ش'],d32=['1311 SH','۱۳۱۱ ش'];
window.anchors={
 tehran:[35.694,51.422],azer:[38.08,46.292,'Tabriz','تبریز'],gilan:[37.276,49.589,'Rasht','رشت'],maz:[36.563,53.06,'Sari','ساری'],gorgan:[36.843,54.444,'Gorgan','گرگان'],khor:[36.298,59.606,'Mashhad','مشهد'],kerman:[30.283,57.079],baluch:[29.496,60.863,'Zahedan','زاهدان'],khuz:[31.319,48.684,'Ahvaz','اهواز'],kurd:[35.315,46.999,'Sanandaj','سنندج'],lor:[33.488,48.356,'Khorramabad','خرم‌آباد'],kermanshah:[34.314,47.065],hamadan:[34.799,48.515],araq:[34.095,49.698,'Arak','اراک'],qom:[34.64,50.876],kashan:[33.982,51.428],isfahan:[32.652,51.675],yazd:[31.897,54.368],sistan:[31.031,61.495,'Zabol','زابل'],qazvin:[36.269,50.004],fars:[29.61,52.531,'Shiraz','شیراز'],khamseh:[36.676,48.496,'Zanjan','زنجان'],garus:[35.867,47.605,'Bijar','بیجار'],saveh:[35.021,50.357,'Saveh','ساوه']
};
const iran=[
['tehran','Tehran','طهرانی',209742,101783,107959],
['azer','Azerbaijan','آذربایجانی',9969,5685,4284],
['gilan','Gilan','گیلانی',2354,1278,1076],
['maz','Mazandaran','مازندرانی',1414,755,659],
['gorgan','Astarabad','استرآبادی',151,91,60],
['khor','Khorasan','خراسانی',2663,1600,1063],
['kerman','Kerman','کرمانی',461,291,170],
['baluch','Baluchistan','بلوچستانی',33,33,632],
['khuz','Khuzestan','خوزستانی',114,74,40],
['kurd','Kurdistan','کردستانی',787,565,222],
['lor','Lorestan','لرستانی',1138,690,448],
['kermanshah','Kermanshah','کرمانشاهی',736,426,310],
['hamadan','Hamadan','همدانی',2142,1280,862],
['araq','Persian Iraq','عراقی',5591,3555,2036],
['qom','Qom','قمی',3183,1747,1436],
['kashan','Kashan','کاشانی',5338,3269,2069],
['isfahan','Isfahan','اصفهانی',6138,3168,2520],
['yazd','Yazd','یزدی',1595,957,638],
['sistan','Sistan','سیستانی',8,6,2],
['qazvin','Qazvin','قزوینی',5429,3007,2422]
];
const hh=[
['tehran','Tehran','طهرانی',27135],['azer','Azerbaijan','آذربایجانی',3040],['araq','Persian Iraq','عراقی',2055],['kashan','Kashan','کاشانی',1913],['isfahan','Isfahan','اصفهانی',1796],['maz','Mazandaran','مازندرانی',1031],['yazd','Yazd','یزدی',991],['qazvin','Qazvin','قزوینی',960],['hamadan','Hamadan','همدانی',748],['qom','Qom','قمی',728],['khamseh','Khamseh','خمسه',637],['lor','Lorestan','لرستانی',624],['fars','Fars','فارسی',615],['khor','Khorasan','خراسانی',494],['gilan','Gilan','گیلانی',332],['kurd','Kurdistan','کردستانی',255],['kermanshah','Kermanshah','کرمانشاهی',250],[null,'Three western districts','ولایت ثلاث غربی',201],['kerman','Kerman','کرمانی',149],[null,'Three central districts','ولایت ثلاث مرکزی',127],[null,'Khorasan dependencies','توابع خراسانی',103],['saveh','Saveh and Zarand','ساوه و زرندی',101],[null,'Other Iranian','متفرقهٔ ایرانی',61],['gorgan','Astarabad','استرآبادی',31],['khuz','Khuzestan','خوزستانی',28],['garus','Garus','گروسی',25],['sistan','Sistan','سیستانی',5],['baluch','Baluchistan','بلوچستانی',4]
];
const nat=[
// name, nationality totals, male, female, then district counts in the order below. Blank cells were not listed.
['Afghanistan','افغان',78,35,43,null,8,53,9,5,null,3],
['Turkey','ترکیه',119,65,54,4,23,90,null,null,null,null,2],
['Iraq','عراق',350,186,164,5,32,228,13,null,null,20,16,36],
['Syria and the Levant','سوریه و شامات',246,123,123,2,3,220,21],
['Hejaz and Mesopotamia','حجاز و بین‌النهرین',8,6,2,null,null,null,8],
['Soviet Russia','روسیهٔ شوروی',963,536,427,4,495,359,30,4,28,7,36],
['Japan','ژاپن',15,9,6,null,null,15],
['Britain','انگلیس',255,138,117,null,69,122,12,2,18,18,null,4],
['France','فرانسه',248,132,116,null,79,122,46],
['Germany','آلمان',308,172,136,1,99,170,24,1,null,null,13],
['Netherlands','هلند',5,3,2,null,5],
['Belgium','بلژیک',26,16,10,null,4,15,7],
['Sweden','سوئد',6,4,2,null,8,6],
['Italy','ایتالی',97,54,43,null,48,47,null,null,null,null,2],
['Greece','یونان',55,29,26,1,25,29],
['Austria and Hungary','اتریش و هنگری',98,51,47,null,49,49],
['Czechoslovakia','چکواسلواکی',86,39,47,null,8,72],
['Poland','لهستان',61,32,29,null,29,32],
['Lithuania','لیتوانی',4,3,1,null,4],
['Romania','رومانی',14,9,5,null,8,6],
['Bulgaria','بلغار',14,6,8,1,null,14],
['Estonia','استونی',6,2,4,null,6],
['Switzerland','سوئیس',21,16,5,null,10,11],
['Yugoslavia','یوگوسلاو',14,9,5,null,14],
['Portugal','پرتغال',2,2,null,null,2],
['Denmark','دانمارک',2,1,1,null,null,null,2],
['Egypt','مصر',13,10,3,null,null,13],
['Sudan','سودان',5,3,2,null,null,5],
['United States','دول متحدهٔ جماهیر آمریکا',48,17,31,null,13,32,3],
['Venezuela','ونزوئلا',1,1,null,null,null,1],
['Australia','استرالیا',7,3,4,null,null,7]
];
const districts=[['Arg','ارک'],['Dowlat','دولت'],['Hasanabad','حسن‌آباد'],['Sanglaj','سنگلج'],['Qanatabad','قنات‌آباد'],['Mohammadiyeh','محمدیه'],['Oudlajan','عودلاجان'],['Shahr-e Now','شهر نو'],['Bazaar','بازار']];
window.origins=[
{id:'birthplaces',year:1932,date:d32,pages:'376',title:['Birthplaces in Iran','زادگاه ساکنان در ایران'],kind:'iran',cols:sex,unit:p,rows:iran.map(r=>r.slice(1)),geo:iran.map(r=>r[0]),note:['Table 14 counts residents by birthplace. Baluchistan records 33 in total but 33 men and 632 women. Isfahan records 6,138 but the two columns sum to 5,688. All three figures are preserved in each case. “Iraqi” in this section refers to the Iranian region around Arak.','جدول ۱۴ ساکنان را به تفکیک زادگاه می‌شمارد. در بلوچستان جمع ۳۳ نفر و شمار مردان و زنان به‌ترتیب ۳۳ و ۶۳۲ است. در اصفهان جمع ۶۱۳۸ نفر است اما شمار مردان و زنان به ۵۶۸۸ می‌رسد. هر سه رقم در هر دو ردیف حفظ شده‌اند. «عراقی» در بخش ایران به ناحیهٔ اراک اشاره دارد.']},
{id:'origins-1922',year:1922,date:d22,pages:'280',title:['Iranian birthplaces of household heads','زادگاه ایرانی سرپرستان خانوار'],kind:'iran',cols:[tot],unit:h,rows:hh.map(r=>r.slice(1)),geo:hh.map(r=>r[0]),total:[44437],note:['Table 7 counts household heads only. Four broad or ambiguous groups remain in the list without a point. The 1932 table covers residents, so changes in these counts do not measure migration. The rows add to 44,439, two more than printed.','جدول ۷ فقط سرپرستان خانوار را می‌شمارد. چهار گروه کلی یا مبهم در فهرست آمده‌اند و روی نقشه نقطه ندارند. چون جدول ۱۳۱۱ همهٔ ساکنان را در بر می‌گیرد، تغییر شمار افراد معیار مهاجرت نیست. جمع ردیف‌ها ۴۴٬۴۳۹ است، دو نفر بیش از جمع چاپی.']},
{id:'abroad',year:1932,date:d32,pages:'377',title:['Birthplaces outside Iran','زادگاه‌های خارج از ایران'],kind:'bar',unit:p,cols:sex,rows:[
['Turkey','ترکیه',214,111,103],['Iraq','عراقی',450,242,208],['Hejaz and Mesopotamia','حجاز و بین‌النهرین',171,96,75],['Syria and the Levant','سوری و شامی',1234,591,643],['Caucasus','قفقازی',474,236,238],['Afghanistan','افغانی',224,121,103],['India','هندی',54,33,21],['Japan','ژاپنی',15,9,6],['Soviet Russia','روس شوروی',261,144,117],['Russian Turkestan','ترکستان روس',188,76,110],
['Britain','انگلیسی',224,105,119],['France','فرانسوی',248,132,116],['Germany','آلمانی',308,172,136],['Austria','اتریشی',98,51,47],['Italy','ایتالیایی',101,58,43],['Greece','یونانی',55,29,26],['Netherlands','هلندی',8,3,5],['Belgium','بلژیکی',26,16,10],['Poland','لهستانی',61,32,29],['Switzerland','سویسی',24,19,5],['Romania','رومانیایی',14,9,5],['Lithuania','لیتوانی',4,3,1],['Czechoslovakia','چکواسلواکی',86,39,47],['Estonia','استونی',6,2,4],['Yugoslavia','یوگوسلاوی',14,9,5],['Portugal','پرتغالی',2,2,null],['Bulgaria','بلغاری',14,6,8],['Sudan','سودانی',5,3,2],['Egypt','مصری',18,14,4],['United States','دول متحدهٔ جماهیر آمریکا',48,17,31],['Venezuela','ونزوئلایی',1,1,null],['Australia','استرالیایی',7,3,4]],note:['Continuation of table 14. Birthplace and citizenship were asked separately. The women’s column is unreported for Portugal and Venezuela. Russian Turkestan is recorded as 188, but the sex breakdown adds to 186.','ادامهٔ جدول ۱۴. زادگاه و تابعیت به‌صورت جداگانه ثبت شده‌اند. شمار زنان برای پرتغال و ونزوئلا ذکر نشده است. جمع ترکستان روس ۱۸۸ و حاصل جمع دو ستون جنسیت ۱۸۶ است.']},
{id:'foreign-heads',year:1922,date:d22,pages:'280–281',title:['Household heads born abroad','سرپرستان خانوار متولد خارج'],kind:'bar',unit:h,cols:[tot],rows:[
['Caucasus','قفقازی',159],['Mesopotamia','بین‌النهرین',147],['Afghanistan','افغانی',71],['Ottoman territories','عثمانی',30],['India','هندی',12],['Russian Turkestan','ترکستان روسی',7],['Russia','روسی',120],['Britain','انگلیسی',40],['France','فرانسوی',34],['Germany','آلمانی',14],['Belgium','بلژیکی',13],['Other European','ممالک دیگر',9],['Switzerland','سویسی',7],['Italy','ایتالیایی',4],['Austria','اتریشی',4],['Netherlands','هلندی',3],['United States','آمریکایی',11],['Abyssinia','حبشی',11],['Egypt','مصری',1]],note:['The book gives 45,134 heads including those born in Iran. Here the historical labels describe birthplaces outside Iran.','کتاب با احتساب زاده‌شدگان ایران ۴۵۱۳۴ سرپرست ثبت کرده است. در این بخش عنوان‌های تاریخی برای زادگاه‌های خارج از ایران آمده‌اند.']},
{id:'citizens-1922',year:1922,date:d22,pages:'282',title:['Citizenship of household heads','تابعیت سرپرستان خانوار'],kind:'bar',unit:h,cols:[tot],rows:[['Iran','ایران',44576],['Ottoman','عثمانی',74],['Armenia','ارمنستان',6],['Caucasus','قفقاز',9],['Afghanistan','افغانستان',12],['Russia','روسیه',228],['Germany','آلمان',15],['Austria','اتریش',4],['Switzerland','سویس',7],['Italy','ایتالیا',5],['France','فرانسه',44],['Belgium','بلژیک',15],['Britain','انگلیس',114],['Sweden','سوئد',6],['Other','متفرقه',8],['United States','آمریکا',11]],total:[45134],note:['The first list gives Iran as 44,576. The ranking on the same page prints 44,567. The first reading is shown.','در فهرست نخست رقم ایران ۴۴۵۷۶ و در رتبه‌بندی همان صفحه ۴۴۵۶۷ است. اینجا رقم نخست آمده است.']},
{id:'citizens-1932',year:1932,date:d32,pages:'370–375',title:['Foreign nationals by citizenship','اتباع خارجی به تفکیک تابعیت'],kind:'bar',unit:p,cols:sex,rows:nat.map(r=>r.slice(0,5)),total:[3175,null,null],note:['The introductory summary gives 3,175. Figures in the country list and the separate account of citizenship and origin do not fully agree.','در مقدمه جمع ۳۱۷۵ نفر آمده است. فهرست کشورها و گزارش جداگانهٔ تابعیت و اصل‌ونسب کاملاً یکسان نیستند.']},
{id:'foreign-districts',year:1932,date:d32,pages:'371–375',title:['Foreign nationals by quarter','پراکندگی اتباع خارجی در محله‌ها'],kind:'tehran',unit:p,cols:nat.map(r=>r.slice(0,2)),rows:districts.map((d,i)=>[...d,...nat.map(r=>r[i+5]??null)]),note:['Only explicitly listed quarter counts are shown. For several countries, including Sweden, the district entries conflict with city totals.','تنها رقم‌هایی آمده‌اند که به‌صراحت برای محله‌ها ثبت شده‌اند. در چند مورد از جمله سوئد جمع محله‌ها با رقم کل شهر سازگار نیست.']}
];
})();
