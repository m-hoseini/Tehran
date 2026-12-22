"""Build data/appendices.js from transcriptions of appendices 4 to 10.
Run from the archive root. Dashes mark missing data. Differences between
column sums and printed totals are reported for review.
"""
from pathlib import Path
import json
A=[]
def pair(x):return x.split('|') if isinstance(x,str) else x
def nums(x):return [None if a=='-' else float(a) if '.' in a else int(a) for a in x.split()] if isinstance(x,str) else x
def add(slug,title,pages,kind,cols,rows,note,total='',unit='Count|تعداد'):
 if isinstance(rows,str):rows=[r.rsplit('=',1) for r in rows.strip().splitlines()]
 rr=[pair(label)+nums(ns) for label,ns in rows]
 cc=[pair(c) for c in cols.split(';')] if isinstance(cols,str) else cols
 for r in rr:assert len(r)==len(cc)+2,r
 d=dict(id=slug,title=pair(title),year=year,date=pair(date),pages=str(pages),kind=kind,unit=pair(unit),cols=cc,rows=rr,note=pair(note))
 if total:
  d['total']=nums(total)
  assert len(cc)==len(d['total']),slug
  diffs=[sum(n for n in c if n is not None)-t if t is not None else None for c,t in zip(list(zip(*rr))[2:],d['total'])]
  if any(diffs):print(slug,diffs)
 for k in ('title','unit','note','date'):assert len(d[k])==2,k
 A.append(d)
def save():
 Path('data/appendices.js').write_text('window.appendices=[\n'+',\n'.join(json.dumps(d,ensure_ascii=False,separators=(',',':')) for d in A)+'\n];\n',encoding='utf8')
 print(len(A),sum(len(d['rows']) for d in A))
year=1917
date='1296–97 SH|۱۲۹۶–۹۷ ش'
add('transport-1296','Taxed vehicles and animals|وسایل نقلیه و حیوانات مشمول مالیات','430–433','line','Vehicles|وسایل نقلیه;Animals|حیوانات;Automobiles|اتومبیل;Carriages|کالسکه;Cabs|درشکه;One-horse cabs|درشکهٔ تک‌اسبه;Wagons|عرابه;Mail wagons|عرابهٔ پستی;Carts|گاری;Cargo bicycles|دوچرخهٔ باری;Bicycles|دوچرخه;Motorcycles|موتوسیکلت;Horses and mules|اسب و قاطر;Pack donkeys|الاغ بارکش;Riding donkeys|الاغ سواری',"""
Saratan|سرطان=244 2383 - 46 115 4 21 1 - 53 - - 751 1506 126
Asad|اسد=588 4103 - 49 419 4 29 6 - 75 6 - 1924 1972 207
Sonboleh|سنبله=400 2690 - 36 264 5 22 1 - 66 6 - 1241 1307 142
Mizan|میزان=407 2694 1 45 259 7 27 - - 57 5 - 1343 1246 105
Aqrab|عقرب=302 1884 1 38 199 3 14 - - 38 9 - 935 874 75
Qows|قوس=315 1802 2 50 224 3 11 - - 18 7 - 1107 606 89
Jadi|جدی=291 1551 3 49 200 3 10 - - 16 10 - 913 378 60
Dalv|دلو=246 1356 1 41 168 3 7 - - 17 8 1 818 468 70
Hut|حوت=278 1906 5 52 197 3 3 - - 16 2 - 981 851 74
Hamal|حمل=266 1030 1 34 130 3 17 21 3 49 8 - 643 330 57
Sowr|ثور=206 904 1 31 115 3 10 5 - 30 11 - 569 289 46
Jawza|جوزا=227 1368 1 33 125 3 10 5 - 40 10 - 688 609 71
""",'Only taxed vehicles and animals enter this record. The series starts in Saratan 1296. The first three months of that year are unavailable. The last three entries belong to 1297. Monthly totals are as printed.|این آمار فقط وسایل نقلیه و حیوانات مشمول مالیات را در بر می‌گیرد. دوره از سرطان ۱۲۹۶ آغاز می‌شود. آمار سه ماه نخست آن سال در دست نیست. سه ردیف پایانی مربوط به ۱۲۹۷ است. جمع ماه‌ها مطابق متن است.')
year=1923
date='1302–04 SH|۱۳۰۲–۰۴ ش'
add('police-1302','Police operations across Iran|عملیات پلیس در سراسر کشور','434–435','bar','People|نفر;Incidents|نوبت',"""
Brought before minor courts|جلب به محاکم خلاف=19754 -
Arrests referred to justice authorities|دستگیری و تحویل به عدلیه=8438 -
Fire responses|عملیات اطفای حریق=- 114
People helped after poisoning|معاونت به مسمومان=498 -
Rescued from drowning|نجات غرق‌شدگان=19 -
Transferred to shelters|تحویل به دارالمساکین=2381 -
Transferred to psychiatric institutions|تحویل به دارالمجانین=57 -
Abandoned children taken into care|جمع‌آوری اطفال سرراهی=193 -
Sick people assisted in public places|جمع‌آوری بیماران فقیر از معابر=722 -
Injured people assisted|معاونت به مجروحان=543 -
""",'The introduction on PDF page 12 identifies this as national data. The police report covers 27 months from Jadi 1302 to Hut 1304. Fire responses count incidents.|در درآمد کتاب در صفحهٔ ۱۲ این آمار مربوط به کل کشور دانسته شده است. گزارش ۲۷ ماه از جدی ۱۳۰۲ تا حوت ۱۳۰۴ را پوشش می‌دهد. اطفای حریق به نوبت شمرده شده است.')
add('police-vehicles-1302','Vehicle registration and driving permits across Iran|شماره‌گذاری و جواز رانندگی در سراسر کشور','435','bar','Registered vehicles|وسایل شماره‌شده;Driving permits|جواز رانندگی',"""
Automobiles|اتومبیل=621 415
Horse cabs|درشکه=43 218
Motorcycles|موتوسیکلت=82 56
""",'National police report for 27 months. Registration is recorded by vehicle and permits by document.|گزارش ۲۷ ماههٔ پلیس کل کشور است. شماره‌گذاری بر حسب دستگاه و جواز بر حسب ورقه است.')
add('police-property-1302','Recovered property across Iran|اموال بازیافته در سراسر کشور','435','bar','Value (tomans)|ارزش (تومان);Items|فقره',"""
Items returned from public places|اشیای بازگردانده‌شده از اماکن عمومی=1924 635
Items with unknown owners|اشیای با مالک نامعلوم=583 -
Unclaimed estates handed to authorities|اموال متوفیان بلاوارث=586 -
Items returned from public cabs|اشیای بازگردانده‌شده از درشکه‌ها=- 196
""",'This is a national report. The monetary column uses historical tomans, with no conversion to present-day values.|گزارش مربوط به کل کشور است. ارزش‌ها به تومان همان دوره آمده و به ارزش امروز تبدیل نشده‌اند.')
year=1931
date='Dey 1310 SH|دی ۱۳۱۰ ش'
deaths='Deaths|مرگ'
add('mortality-1310','Recorded causes of death in Dey|علل ثبت‌شدهٔ مرگ در دی‌ماه','436–437','bar',deaths,"""
Typhoid fever|حصبه=13
Mohreqeh fever|محرقه=1
Smallpox|آبله=5
Whooping cough|سیاه‌سرفه=2
Measles|سرخک=12
Scarlet fever|مخملک=2
Diphtheria|دیفتری=3
Influenza|گریپ=39
Intermittent fever and fainting|تب و نوبهٔ غش=10
Pulmonary tuberculosis|سل ریوی=35
Intestinal tuberculosis|سل روده=1
Dysentery|دوسنطاریا=38
Unspecified cancer|سرطان مطلق=1
Breast cancer|سرطان پستان=1
Head cancer|سرطان سر=1
Stomach cancer|سرطان معده=1
Uterine cancer|سرطان رحم=2
Wasting|کاشکسی=3
Anaemia|بی‌خونی=2
Phlegmon (source term)|فلمگون (داءالفیل)=1
Erysipelas|باد سرخ=7
Syphilis|سیفلیس=13
Septicemia|سپتی‌سمی=1
Scrofula|خنازیر=1
Heart disease|مرض قلبی=12
Nosebleed|رعاف=1
Paralysis|فلج=6
Meningitis|مننژیت=5
Alcohol-related delirium|جنون خمری=1
Suppurative ear infection|ورم گوش چرکی=1
Pneumonia|ذات‌الریه=115
Pleurisy|ذات‌الجنب=23
Shortness of breath|تنگ نفس=3
Bronchopneumonia|برنکوپنومنی=13
Bronchitis|برنشیت=7
Diarrhoea and enteritis, under two|اسهال و ورم روده، زیر دو سال=22
Diarrhoea and enteritis, older group|اسهال و ورم روده، از دو به بالا=14
Intestinal obstruction|انسداد روده=2
Gastritis|ورم معده=3
Liver inflammation|ورم کبد=5
Jaundice|یرقان=1
Kidney inflammation|ورم کلیه=25
Urinary infection|انفکسیون آلت بول=1
Bladder inflammation|ورم مثانه=1
Childbirth|وضع حمل=3
Puerperal fever|حمای نفاسی=4
Gangrene|قانقاریا=4
Peritonitis|ورم صفاق=1
Stroke|سکته=18
Dropsy|استسقا=14
Colic|قولنج=1
Unknown illness|نامعلوم در مرض=175
Frailty in old age|ضعف پیری=16
Lack of milk|بی‌شیری=2
Knee fracture|شکستگی زانو=1
Buried under rubble|زیر آوار رفته=2
Drowning|مغروق=1
Burns|سوختگی=3
Suicide|خودکشی=2
Fall into a well|در چاه افتاده=1
""",'These are historical descriptions. The book adds 11 miscarriages and 4 premature births to its 701 deaths for a separate total of 716. The individual causes sum to 704.|اصطلاحات تاریخی‌اند. کتاب ۱۱ سقط و ۴ نوزاد نارس را به ۷۰۱ مرگ می‌افزاید و جمع جداگانهٔ ۷۱۶ را می‌دهد. مجموع ردیف‌های علل مرگ ۷۰۴ است.','701',deaths)
year=1922
date='1301–02 SH|۱۳۰۱–۰۲ ش'
add('mortality-age-1301','Deaths by age group|مرگ‌ومیر به تفکیک سن','460–461','bar',deaths,"""
Under 1|زیر یک سال=1105
1–2|۱–۲=538
3–4|۳–۴=415
5–9|۵–۹=143
10–15|۱۰–۱۵=149
16–25|۱۶–۲۵=367
26–35|۲۶–۳۵=365
36–45|۳۶–۴۵=305
46–55|۴۶–۵۵=204
56–65|۵۶–۶۵=199
66–99|۶۶–۹۹=256
100+|۱۰۰ و بالاتر=17
Unknown|نامعلوم=494
""",'The source spans Farvardin 1301 to Farvardin 1302. Unequal age bands are preserved. The age groups sum to 4,557 deaths. The printed total is 4,287.|دوره از فروردین ۱۳۰۱ تا فروردین ۱۳۰۲ است. فاصلهٔ نامساوی گروه‌های سنی حفظ شده است. مجموع گروه‌های سنی ۴٬۵۵۷ و جمع چاپی ۴٬۲۸۷ مرگ است.','4287',deaths)
add('mortality-causes-1301','Causes recorded in the annual mortality report|علل ثبت‌شده در گزارش سالانهٔ تلفات','460–461','bar',deaths,"""
Persistent fever|تب لازم=436
Pleurisy|ذات‌الجنب=415
Intermittent fever|تب و نوبه=361
Diarrhoea|اسهال=340
Smallpox|آبله=270
Pneumonia|ذات‌الریه=221
Stillbirth and miscarriage|مرده‌زایی و سقط=215
Typhus|تیفوس=163
Dropsy|استسقا=122
Whooping cough|سیاه‌سرفه=116
Liver inflammation|ورم کبد=68
Respiratory arrest|وقفهٔ تنفس=66
Syphilis|سفلیس=50
Kidney inflammation|ورم کلیه=39
Partial stroke|سکتهٔ ناقص=38
Complete stroke|سکتهٔ کامل=38
Heart disease|مرض قلب=36
Measles|سرخک=33
Typhoid fever|حصبه=30
Rubella|سرخجه=30
Old age|کهولت=30
Homicide|قتل=30
Childbirth|زایمان (سر زا رفتن)=30
Colic|قولنج=29
Intestinal obstruction|انسداد روده=27
Bloody diarrhoea|اسهال خونی=27
Shortness of breath|تنگی نفس=25
Cancer|سرطان=24
Malnutrition|سوءتغذیه=23
Throat obstruction|خناق=19
Bronchopneumonia|برونکوپنومونی=18
Anthrax|سیاه‌زخم=18
Meningitis|مننژیت=16
Jaundice|یرقان=14
Croup|کروپ=14
Cholera-like illness|شبه‌وبا=11
Suicide|خودکشی=10
Lung disease|امراض ریه=10
Enteritis|ورم روده=10
Puerperal fever|تب زایمان=9
Scrofula|خنازیر=9
Nervous disorders|امراض عصبی=7
Anaemia|کم‌خونی=7
Stomach illness|مرض معده (زخم معده؟)=6
Melancholia|مالیخولیا=6
Peritonitis|ورم شکم (پریتونیت)=4
Diabetes|مرض قند=3
Mental illness (historical term)|جنون (هیستری)=3
Rabies|هاری=3
Blood disorders|امراض خون=3
Albuminuria|آلبومینوری=3
Uterine disorders|امراض رحم=3
Digestive disorders|امراض گوارشی=3
Scarlet fever|مخملک=2
Badnazleh (source term)|بادنزله=2
Bleeding|خون‌ریزی=2
Appendicitis|آپاندیس=2
Starvation|گرسنگی=2
Anthrax, second entry|سیاه‌زخم، ثبت دوم=1
Scurvy (source term)|اسکوری=1
Dizziness|سرگیجه=1
Sexually transmitted disease|امراض جنسی=1
Opium ingestion|نوشیدن تریاک=1
Alcoholism|الکلیسم=1
Unknown|نامعلوم=674
""",'Farvardin 1301 to Farvardin 1302. Historical categories are retained, including two entries for سیاه‌زخم. The causes sum to 4,231 deaths. The age table reports 4,287.|از فروردین ۱۳۰۱ تا فروردین ۱۳۰۲. دسته‌بندی تاریخی، از جمله دو ردیف سیاه‌زخم، حفظ شده است. مجموع علل مرگ ۴٬۲۳۱ و جمع چاپی جدول سنی ۴٬۲۸۷ مرگ است.',unit=deaths)
year=1931
date='1310 SH|۱۳۱۰ ش'
months='Farvardin|فروردین;Ordibehesht|اردیبهشت;Khordad|خرداد;Tir|تیر;Mordad|مرداد;Shahrivar|شهریور;Mehr|مهر;Aban|آبان;Azar|آذر;Dey|دی;Bahman|بهمن;Esfand|اسفند'.split(';')
show="""
6791 997 210 250 1242 135 - 999 1233 69 275 906 82 238 91 64
7467 1321 991 182 1011 86 - 315 1221 60 694 868 81 434 68 135
5327 2160 408 123 1396 98 - 125 485 20 133 142 61 69 40 68
7282 2418 1964 247 628 200 - 150 897 70 83 263 42 120 20 180
6560 2594 649 248 1356 82 - 196 961 23 102 188 25 59 24 53
9316 2297 1037 624 2403 76 22 536 1353 38 257 268 42 246 27 90
14559 5059 2625 946 2671 177 - 257 2006 26 221 328 38 123 36 46
12044 3112 2864 917 2021 103 188 698 1124 69 554 226 - 18 17 23
13436 2872 2713 319 2746 270 117 629 1917 17 776 467 79 330 72 112
15205 1716 3262 287 4595 125 95 770 2203 26 1031 621 43 200 61 170
12851 2744 1560 565 3680 283 894 718 1409 84 395 264 28 174 45 38
25205 3214 4317 1333 6121 636 608 1088 4279 295 1320 1118 172 450 159 95
"""
cinema="""
99784 5300 60283 17348 7854 2993 2643 1956 - 524 217 672 4
73518 5231 39775 13942 5677 4171 1413 2208 - 390 158 541 2
63779 4307 38130 11905 3098 2237 1665 1707 - 73 231 422 4
67465 8208 42271 9088 3777 1430 989 1363 4 14 57 258 6
99755 8910 58858 15393 7101 3423 1466 2970 39 760 71 761 3
117025 6794 64069 19675 10544 4690 2756 4352 16 1837 215 2072 5
106304 2692 59865 19584 9840 3895 3124 4773 18 1257 247 1003 6
89737 3146 50603 15493 7080 4111 2869 4059 - 1055 349 969 3
89758 990 51739 15252 7041 4452 3252 4545 - 1247 98 1140 2
92449 1079 50453 17869 7535 4002 2923 5705 - 1538 135 1210 -
58584 752 32620 10674 5517 1878 1653 3595 - 969 114 812 -
74815 1468 36869 13805 7710 2571 7055 1759 - 1795 1418 365 -
"""
def digits(x):return str(x).translate(str.maketrans('0123456789.','۰۱۲۳۴۵۶۷۸۹٫'))
def price(n):
 if n==0.5:return '10 shahis|۱۰ شاهی'
 if n==41:return '41+ rials|۴۱ ریال و بیشتر'
 return str(n)+' rial'+('s' if n>1 else '')+'|'+digits(n)+' ریال'
stage_tiers=[2,3,4,5,6,7,8,10,12,15,20,25,30,40,41]
film_tiers=[0.5,1,2,3,4,5,6,7,8,10,12,25]
stage_counts='136074 30304 22600 6041 29870 2271 1924 6481 19088 797 5841 5659 711 2553 660 1074'
film_counts='1032973 48877 585545 180018 82774 39853 31808 38993 77 11459 3310 10225 35'
add('performances-1310','Theatre attendance by month|تماشای نمایش به تفکیک ماه','438–442','line','All tickets|کل بلیت‌ها;'+';'.join(price(v) for v in stage_tiers)+';35 rials|۳۵ ریال',list(zip(months,[q+' '+('110' if i==7 else '-') for i,q in enumerate(show.strip().splitlines())])),'Admissions count visits, so the same person can appear repeatedly. Aban lists 110 tickets at 35 rials. The annual breakdown has no separate 35-rial row. Published monthly and annual totals differ.|ارقام تعداد دفعات حضور است و یک نفر ممکن است چند بار آمده باشد. در آبان ۱۱۰ بلیت ۳۵ ریالی ثبت شده ولی جمع سالانه ردیف جداگانه‌ای برای آن ندارد. جمع ماه‌ها و کل چاپی یکسان نیست.',stage_counts+' -','Visits|دفعه')
add('cinema-1310','Cinema attendance by month|سینما به تفکیک ماه','444–447','line','All tickets|کل بلیت‌ها;'+';'.join(price(v) for v in film_tiers),list(zip(months,cinema.strip().splitlines())),'Admissions count visits. Ticket prices range from ten shahis to 25 rials. Printed totals are kept even where monthly entries disagree.|ارقام دفعات حضور را نشان می‌دهد. قیمت بلیت از ده شاهی تا ۲۵ ریال است. جمع‌های چاپی حتی هنگام مغایرت با اجزای ماهانه حفظ شده‌اند.',film_counts,'Visits|دفعه')
stage_values='1065598 61008 67800 24164 148350 13626 13468 51848 190880 9564 87615 113180 17775 76590 26400 173330'
film_values='2019631.5 24438.5 585545 360036 248322 159412 159040 233952 539 91672 33100 122700 875'
def annual(tiers,a,b):return {k:[c,v] for k,c,v in zip(tiers,nums(a)[1:],nums(b)[1:])}
st=annual(stage_tiers,stage_counts,stage_values)
fi=annual(film_tiers,film_counts,film_values)
add('ticket-prices-1310','Cinema and theatre ticket prices|بهای بلیت سینما و نمایش','441–447','bar','Cinema visits|دفعات سینما;Theatre visits|دفعات نمایش;Cinema revenue (rials)|خرج سینما (ریال);Theatre revenue (rials)|خرج نمایش (ریال)',[(price(k),[fi.get(k,[None,None])[0],st.get(k,[None,None])[0],fi.get(k,[None,None])[1],st.get(k,[None,None])[1]]) for k in sorted(set(stage_tiers+film_tiers))],'Annual admissions and ticket expenditure are transcribed independently. Some published totals differ from ticket price multiplied by visits. Ten shahis are half a rial.|دفعات مراجعه و هزینه‌های سالانه مستقل از هم نقل شده‌اند. برخی رقم‌های چاپی با حاصل‌ضرب قیمت در دفعات برابر نیستند. ده شاهی برابر نیم ریال است.','1032973 136074 2019631.5 1065598')
add('entertainment-1310','Cinema and theatre attendance|مقایسهٔ تماشای سینما و نمایش','438–447','line','Cinema|سینما;Theatre|نمایش',[(label,[nums(cin)[0],nums(perf)[0]]) for label,cin,perf in zip(months,cinema.strip().splitlines(),show.strip().splitlines())],'Attendance counts repeat visits by the same person. Monthly totals differ from annual figures printed in the book.|هر بار حضور جداگانه شمرده شده است و یک نفر ممکن است چند بار آمده باشد. مجموع ماه‌ها با رقم سالانهٔ کتاب تفاوت دارد.','1032973 136074','Visits|دفعه')
year=1931
date='1309–10 SH|۱۳۰۹–۱۰ ش'
schcols='Students|شاگردان;Teachers|آموزگاران;Schools|مدارس'
add('schools-area-1310','Schools in Tehran and surrounding settlements|مدارس تهران و حومه','448–458','bar',schcols+';Male students|شاگرد پسر;Female students|شاگرد دختر;Male teachers|آموزگار مرد;Female teachers|آموزگار زن',"""
Tehran city|تهران=30862 1690 151 18875 11987 1030 660
Surroundings|حومه=1889 58 32 1736 153 53 5
""",'City figures are derived by subtracting the printed surroundings subtotal from the combined total. The book counts students and teachers at school-year end. A school can occupy more than one building.|ارقام شهر از تفاضل جمع کل و جمع حومه به‌دست آمده‌اند. مبنای شمارش، پایان سال تحصیلی است. تعداد مدرسه با شمار ساختمان‌ها لزوماً یکسان نیست.','32751 1748 183 20611 12140 1083 665')
add('schools-type-1310','School enrolment by level and sector|شاگردان بر حسب نوع و مقطع مدرسه','448–458','bar',schcols,"""
Public higher · boys|عالیهٔ دولتی پسران=451 52 3
Public secondary · boys|متوسطهٔ دولتی پسران=2782 207 9
Public technical · boys|فنی دولتی پسران=230 35 3
Public primary · boys|ابتدایی دولتی پسران=7927 304 34
Public secondary · girls|متوسطهٔ دولتی دختران=182 14 1
Public primary · girls|ابتدایی دولتی دختران=3099 116 11
Non-state secondary · boys|متوسطهٔ غیردولتی پسران=4730 282 14
Non-state primary · boys|ابتدایی غیردولتی پسران=2640 127 28
Non-state secondary · girls|متوسطهٔ غیردولتی دختران=6946 422 30
Non-state primary · girls|ابتدایی غیردولتی دختران=1636 112 18
""",'School type refers to Tehran city. The source includes 15 boys in its last group. Printed category subtotals differ from the city total derived from page 458.|گروه‌ها مربوط به شهر تهران‌اند. در آخرین گروه ۱۵ پسر نیز ثبت شده است. جمع گروه‌های چاپی با رقم محاسبه‌شدهٔ شهر از صفحهٔ ۴۵۸ متفاوت است.')
def schools(slug,title,pages,data,total='',note=None):
 add('schools-'+slug+'-1310',title,pages,'bar',schcols,data,note or 'The register lists schools at the end of the 1309–10 SH school year. All figures follow the printed entries.|این فهرست مربوط به پایان سال تحصیلی ۱۳۰۹–۱۳۱۰ است. ارقام مطابق مدخل‌های چاپی‌اند.',total)
schools('state','Public higher, secondary and technical schools|مدارس دولتی عالیه، متوسطه و فنی','448–450',"""
Medicine, pharmacy and dentistry|طب و دواسازی و دندان‌سازی=243 23 1
Law and political science|حقوق و علوم سیاسی=58 11 1
Higher teachers’ college|دارالمعلمین عالی=150 18 1
Dar ol-Fonun|دارالفنون=366 30 1
Elmiyeh|علمیه=295 28 1
Servat|ثروت=435 29 1
Sharaf|شرف=415 31 1
Marefat|معرفت=235 19 1
Commerce|تجارت=305 25 1
Pahlavi|پهلوی=209 15 1
Cyrus|سیروس=315 16 1
Kamaliyeh|کمالیه=207 14 1
Industrial school|مدرسهٔ صنعتی=178 20 1
Physical education|مدرسهٔ ورزش=22 6 1
Music school|مدرسهٔ موسیقی=30 9 1
Women’s teachers’ college|دارالمعلمات=182 14 1
""",note='The final entry is the girls’ secondary school. It had five male teachers and nine female teachers. The other institutions are listed as boys’ schools.|ردیف دارالمعلمات تنها مدرسهٔ متوسطهٔ دولتی دختران است و ۵ معلم مرد و ۹ معلم زن داشت. سایر مدارس در گروه پسران آمده‌اند.')
schools('public-boys','Public primary schools for boys|مدارس ابتدایی دولتی پسران','449–450',"""
Servat|ثروت=220 8 1
Sharaf|شرف=204 9 1
Elmiyeh|علمیه=184 8 1
Khayyam|خیام=171 9 1
Amir Atabak|امیراتابک=279 9 1
Ashraf|اشرف=231 9 1
Targhib|ترغیب=279 9 1
Farabi|فارابی=266 9 1
Ibn Sina|ابن‌سینا=239 9 1
Khaqani|خاقانی=216 9 1
Basirat|بصیرت=201 9 1
Hedayat|هدایت=192 9 1
Onsori|عنصری=267 9 1
Asjadi|عسجدی=248 9 1
Hakim Nezami|حکیم نظامی=236 9 1
Mowlavi|مولوی=250 9 1
Iman|ایمان=285 9 1
Saadat|سعادت=198 9 1
Rudaki|رودکی=271 9 1
Sanai|سنایی=240 9 1
Manuchehri|منوچهری=186 9 1
Safavi|صفوی=230 9 1
Naser Khosrow|ناصرخسرو=254 9 1
Danesh|دانش=206 9 1
Sorayya|ثریا=214 9 1
Hesbiyeh|حسبیه=213 9 1
Farrokhi|فرخی=252 9 1
Eqbal|اقبال=211 9 1
Daqiqi|دقیقی=210 9 1
Ansariyeh|انصاریه=253 9 1
Towfiq|توفیق=211 9 1
Farhang|فرهنگ=211 9 1
Taraqqi|ترقی=326 9 1
Allameh|علامه=273 9 1
""",'7927 304 34')
schools('public-girls','Public primary schools for girls|مدارس ابتدایی دولتی دختران','451',[([f'School no. {i}',f'مدرسهٔ شمارهٔ {digits(i)}'],[n,t,1]) for i,(n,t) in enumerate([(245,11),(405,12),(277,11),(238,11),(357,11),(371,11),(337,12),(304,11),(299,12),(145,7),(121,7)],31)],'3099 116 11')
schools('private-secondary-boys','Non-state secondary schools for boys|مدارس متوسطهٔ غیردولتی پسران','451–452',"""
American|آمریکایی=427 41 1
Tadayyon|تدین=480 30 1
Franco-Persian|فرانکوپرسان=167 16 1
Ferdowsi|فردوسی=289 14 1
Aqdasiyeh|اقدسیه=306 22 1
Armenian|ارامنه=511 25 1
Tarbiyat|تربیت=467 23 1
Ettehadiyeh|اتحادیه=291 14 1
Zoroastrian|زرتشتیان=245 17 1
Eslam|اسلام=284 18 1
Saint Louis|سن‌لویی=211 15 1
Soviet|شوروی=388 16 1
Alliance Kalimian|آلیانس کلیمیان=430 15 1
Alliance Bani Israel|آلیانس بنی‌اسرائیل=284 16 1
""",'4730 282 14')
schools('private-primary-boys','Non-state primary schools for boys|مدارس ابتدایی غیردولتی پسران','452–453',"""
Technical arts|فنی هنر=98 5 1
Nushirvan|نوشیروان=357 15 1
Shariat|شریعت=172 9 1
Sharaf-e Ahmadi|شرف احمدی=203 8 1
Sharaf-e Mohammadi|شرف محمدی=225 9 1
Tamaddon-e Iran|تمدن ایران=239 10 1
Sadat|سادات=145 8 1
Orphans’ charity|خیریهٔ ایتام=38 6 1
Takmil|تکمیل=109 8 1
American|آمریکایی=241 17 1
Alliance Kalimian branch|شعبهٔ آلیانس کلیمیان=540 11 1
Kindergartens|کودکستان=118 7 3
Adult classes|کلاس‌های اکابر=135 14 14
""",'2640 127 28')
schools('private-secondary-girls','Non-state secondary schools for girls|مدارس متوسطهٔ غیردولتی دختران','453–455',"""
American|آمریکایی=409 14 1
Namus|ناموس=407 21 1
Effatiyeh Eslami|عفتیهٔ اسلامی=250 22 1
Mokhaddarat-e Eslami|مخدرات اسلامی=226 30 1
Shams ol-Madares|شمس‌المدارس=219 15 1
Tarbiyat-e Banat|تربیت بنات=575 27 1
Jeanne d’Arc|ژاندارک=522 14 1
Kowkabiyeh Saadat|کوکبیهٔ سعادت=218 14 1
Dokhtaran|دختران=192 18 1
Nowbavegan|نوباوگان=139 14 1
Esmatiyeh|عصمتیه=121 13 1
Hasanat|حسنات=248 12 1
Heshmatiyeh Dushezegan|حشمتیهٔ دوشیزگان=198 14 1
Badriyeh|بدریه=161 13 1
Mahmudiyeh Dushezegan|محمودیهٔ دوشیزگان=124 9 1
Zoroastrian|زرتشتیان=262 16 1
Hejab-e Nesvan|حجاب نسوان=166 12 1
Dorrat ol-Madares|درّةالمدارس=190 18 1
Tarbiyat-e Dokhtaran|تربیت دختران=105 9 1
Franco-Persian|فرانکوپرسان=178 15 1
Nosratiyeh Pardegian|نصرتیهٔ پردگیان=327 19 1
Alliance Pardegian|آلیانس پردگیان=225 14 1
Taraqqi-e Banat|ترقی بنات=138 17 1
Adult women|اکابر نسوان=42 9 1
Esmat|عصمت=88 5 1
Entezamiyeh|انتظامیه=166 8 1
Alliance Kalimian|آلیانس کلیمیان=609 14 1
Tarbiyat-e Nesvan|تربیت نسوان=247 12 1
Sadatiyeh|ساداتیّه=90 5 1
No-Akhtaran|نواختران=106 9 1
""",'6946 422 30',note='The source reports 51 male and 371 female teachers. Staff are counted as printed even when the sex breakdown for an individual school is inconsistent.|در متن ۵۱ معلم مرد و ۳۷۱ معلم زن گزارش شده‌اند. رقم کل آموزگاران هر مدرسه حتی در صورت ناسازگاری با تفکیک جنسیتی حفظ شده است.')
schools('private-primary-girls','Non-state primary schools for girls|مدارس ابتدایی غیردولتی دختران','455–456',"""
Khavatin-e Asemiyeh|خواتین عاصمیه=47 4 1
Dabestan-e Banat|دبستان بنات=62 4 1
Zahraviyeh|زهراویه=241 10 1
Nosratiyeh|نصرتیه=157 9 1
Parvaresh-e Namus|پرورش ناموس=70 10 1
Tarbiyat-e Navamis|تربیت نوامیس=72 5 1
Hormatiyeh Sadat|حرمتیهٔ سادات=61 6 1
Nesvan-e Iran|نسوان ایران=156 7 1
Masumiyeh|معصومیه=49 7 1
Fatemiyeh|فاطمیه=88 6 1
Tahiyyeh Parvaresh|تهیهٔ پرورش=104 9 1
Azamiyeh Tabatabai|اعظمیهٔ طباطبایی=133 9 1
Tayyebat|طیبات=59 4 1
Nosratiyeh Farhang|نصرتیهٔ فرهنگ=127 8 1
Saint Joseph|سن ژزف=80 3 1
Showkatiyeh|شوکتیه=100 6 1
Women’s industrial school|صنعتی نسوان=19 6 1
Parvaresh-e Dushezegan|پرورش دوشیزگان=11 2 1
""",'1636 112 18',note='Saint Joseph reported 15 boys and 65 girls. The book includes them in this group.|سن ژزف با ۱۵ پسر و ۶۵ دختر در این گروه آمده است.')
schools('surroundings','Primary schools outside Tehran|مدارس ابتدایی حومهٔ تهران','456–458',"""
Azimiyeh|عظیمیه=194 6 1
Firuzkuh|فیروزکوه=55 3 1
Varamin|ورامین=66 2 1
Javadabad|جوادآباد=39 1 1
Emamzadeh Jafar|امامزاده جعفر=55 1 1
Eyvanaki|ایوانکی=58 2 1
Khuvar|خوار=47 2 1
Karaj|کرج=66 2 1
Fashand|فشند=34 1 1
Ali Shah Avaz|علی شاه عوض=42 2 1
Qasemabad-e Qand Shah|قاسم‌آباد قندی‌شاه=35 1 1
Robat Karim|رباط کریم=56 1 1
Kan|کن=50 1 1
Tajrish · boys|تجریش پسران=125 4 1
Sahebqaraniyeh · boys|صاحبقرانیه پسران=67 2 1
Naran-e Lavasan|ناران لواسان=41 1 1
Damavand · boys|دماوند پسران=95 4 1
Gilan-e Damavand|گیلان دماوند=48 1 1
Aradan|آرادان=58 1 1
Baraghan|برغان=42 1 1
Eshtehard|اشتهارد=55 1 1
Evin|اوین=58 1 1
Lavizan|لویزان=50 1 1
Qolhak|قلهک=57 1 1
Rudehen|رودهن=22 1 1
Kardan|کردان=49 1 1
Tajrish · girls|تجریش دختران=68 2 1
Sahebqaraniyeh · girls|صاحبقرانیه دختران=46 2 1
Damavand · girls|دماوند دختران=39 1 1
Taheriyeh|طاهریه=101 5 1
Kheyriyeh|خیریه=25 1 1
""",'1889 58 32',note='The printed total is 32 schools. The list contains 31 named entries. The final two entries are non-state boys’ schools. Some names indicate institutions rather than exact places.|در منبع جمع مدارس ۳۲ باب است و ۳۱ مدخل نام‌دار در فهرست دیده می‌شود. دو مورد پایانی مدارس غیردولتی پسران‌اند. برخی نام‌ها مربوط به مدرسه‌اند و محل دقیق آن را نشان نمی‌دهند.')
A.sort(key=lambda d:int(str(d['pages'])[:3]))
save()
