"""Build the 1301 and 1311 SH census tables in data/census.js.
Run from the archive root. A dash stands for a missing observation.
Column sums are compared with printed totals for review. Some totals
cover a broader population or are not additive, e.g. percentages.
"""
import json
datasets=[]
def pair(s):return s.split('|') if isinstance(s,str) else s
def numbers(x):return [None if n=='-' else (float(n) if '.' in n else int(n)) for n in x.split()] if isinstance(x,str) else x
def table(slug,title,pages,kind,cols,rows,note,total=None,unit='People|نفر'):
 if isinstance(cols,str):cols=cols.split(';')
 cols=[pair(c) for c in cols]
 if isinstance(rows,str):
  rows=[r.rsplit('=',1) for r in rows.strip().splitlines()]
 rows=[pair(label)+list(numbers(nums)) for label,nums in rows]
 for r in rows:assert len(r)==len(cols)+2,(slug,r,len(cols))
 d=dict(id=slug,title=pair(title),year=year,date=pair('1301 SH|۱۳۰۱ ش' if year==1922 else '1311 SH|۱۳۱۱ ش'),pages=str(pages),kind=kind,unit=pair(unit),cols=cols,rows=rows,note=pair(note))
 if total:
  d['total']=numbers(total)
  assert len(cols)==len(d['total']),slug
  diffs=[sum(n for n in c if n is not None)-t if t is not None else None for c,t in zip(list(zip(*rows))[2:],d['total'])]
  if any(diffs):print(slug,diffs)
 datasets.append(d)
district='Arg|ارک;Dowlat|دولت;Hasanabad|حسن‌آباد;Sangalaj|سنگلج;Qanatabad|قنات‌آباد;Mohammadiyeh|محمدیه;Qajariyyeh|قاجاریه;Bazaar|بازار;Oudlajan|عودلاجان;Shahr-e Now|شهر نو'.split(';')
def mapdata(slug,title,pages,cols,rows,note,total=None,unit='People|نفر',labels=None):
 if isinstance(rows,str):rows=rows.strip().splitlines()
 if labels==None:labels=district
 assert len(rows)==len(labels)
 table(slug,title,pages,'tehran',cols,list(zip(labels,rows)),note,total,unit)
def digits(i):return str(i).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
def size_data(s):
 rows=[]
 for r in s.strip().splitlines():
  k,*nums=numbers(r)
  rows.append(([str(k),digits(k)],nums))
  if sum([n for n in nums[1:] if n])!=nums[0]:print('mismatch',k,nums)
 return rows
year=1922
hh='Households|خانوار'
fam='Families|خانواده'
people='People|نفر'
bysex='Total|جمع;Male|مرد;Female|زن'
mapdata('districts-1301','Municipal population by district|جمعیت بلدی به تفکیک ناحیه','258–261',bysex+ ';Live-in servants|مستخدمان شبانه‌روزی;Male servants|نوکر;Female servants|کلفت','''
2713 1455 1258 326 93 232
22423 10911 11512 3478 1337 2150
10030 5191 4839 1478 673 805
32878 15904 16974 2705 956 1749
21658 10396 11262 1599 519 1080
22385 10890 11495 273 79 194
13648 6510 7138 759 253 506
34017 16868 17149 1726 406 1320
33418 16272 17146 1393 619 1574
3085 1457 1628 238 81 157
''','The municipal total excludes 13,745 people counted separately. The book gives 210,000 overall. Several servant subtotals disagree with the breakdown by sex, notably in Oudlajan.|جمع بلدی، ۱۳٬۷۴۵ نفر را که جداگانه شمارش شده‌اند در بر نمی‌گیرد. جمع کل در کتاب ۲۱۰٬۰۰۰ نفر است. جمع مستخدمان در چند ناحیه به‌ویژه عودلاجان با تفکیک جنسیتی نمی‌خواند.','196255 95854 100401 14827 5016 9811')
mapdata('housing-1301','Houses and households|خانه‌ها و خانوارها','258–261','Houses|خانه;Households|خانوار','''
275 613
2406 5019
1247 1845
3468 7075
2599 4964
3539 5936
1649 3259
3724 8280
3466 7786
372 286
''','A house could contain several households. The district rows add to 22,745 houses, 1,000 more than the published total. Page 270 gives 5,091 in Dowlat and 285 in Shahr-e Now.|هر خانه ممکن بود چند خانوار را در بر گیرد. جمع نواحی ۲۲٬۷۴۵ خانه و هزار باب بیش از کل چاپی است. در صفحهٔ ۲۷۰ تعداد خانوار دولت ۵٬۰۹۱ و شهر نو ۲۸۵ آمده است.','21745 45134','Count|تعداد')
mapdata('status-1301','Infants and marital status|شیرخواران و وضعیت تأهل','258–261','Infant boys|پسر شیرخوار;Infant girls|دختر شیرخوار;Single men|مرد مجرد;Single women|زن مجرد;Married men|مرد متأهل;Married women|زن متأهل','''
27 53 839 553 496 419
426 425 5533 5059 3615 9362
106 106 2778 1933 1634 1995
899 780 8307 8182 5742 6218
515 537 5661 5666 3701 3979
515 486 5755 6049 4541 4766
222 184 3606 3736 2429 2712
946 970 9520 8558 5996 6301
1005 988 8728 8471 5960 6115
6 23 1097 1122 253 326
''','Live-in staff were counted separately. The published figures have internal inconsistencies. In Dowlat the entry for married women repeats the entire female count of 9,362.|مستخدمان شبانه‌روزی جدا شمرده شده‌اند. ارقام چاپی ناسازگاری دارند. در دولت عدد ۹٬۳۶۲ برای زنان متأهل و کل زنان یکسان درج شده است.','4687 4552 51824 49329 34327 36709')
mapdata('density-1301','Population density|تراکم جمعیت','262–263','People per hectare|نفر در هکتار;Area (m²)|مساحت (متر مربع);Residents|ساکنان','''
65 416700 2713
68 3300400 22423
30 3296040 10030
111 2956030 32878
69 3135600 21658
78 2875600 22385
66 2074600 13648
205 1657920 37017
212 1574800 33418
10 3170600 3085
''','The book reports density per 10,000 m². Its Bazaar row gives 37,017 people here versus 34,017 on PDF page 260. The printed density is consistent with the latter.|در کتاب تراکم برای هر ده هزار متر مربع آمده است. جمعیت بازار در این بخش ۳۷٬۰۱۷ و در صفحهٔ ۲۶۰ برابر ۳۴٬۰۱۷ نفر است. تراکم چاپی با رقم دوم سازگار است.','80 24458295 196255','Measure|مقدار')
table('household-size-1301','Households by number of members|خانوارها به تفکیک تعداد اعضا','266–270','bar',['All districts|کل نواحی']+district,size_data("""
1 6417 181 897 154 707 448 617 438 1838 1130 10
2 8407 92 1010 280 1339 1030 1317 572 1364 1381 40
3 7943 84 880 317 236 907 1259 547 1280 1357 40
4 6910 84 734 357 1098 871 957 535 1030 1185 59
5 5293 53 576 266 864 618 707 451 767 929 62
6 3760 52 405 187 659 431 451 276 571 681 47
7 2532 24 259 117 428 291 273 205 467 449 18
8 1587 13 151 72 299 160 140 105 368 272 7
9 999 12 83 33 190 89 81 75 262 171 3
10 592 3 45 29 96 56 40 28 205 90 -
11 323 5 21 14 76 31 28 10 83 54 -
12 147 6 11 7 30 11 14 7 21 39 2
13 81 1 8 5 23 7 6 6 11 14 -
14 61 - 7 3 12 6 3 2 13 15 -
15 26 - 2 - 5 4 2 2 4 7 -
16 13 1 2 1 2 1 1 - 2 3 -
17 13 - - - 4 - 2 - 2 5 -
18 8 - - 1 2 1 1 - 1 2 -
19 5 1 - - - - 1 - 3 - -
20 1 - - - - - - - 1 - -
21 6 1 - - 1 2 - - 1 1 -
22 4 - - 1 2 - - - - 1 -
23 1 - - - - - - - 1 - -
24 3 - - 1 1 - - - 1 - -
25 1 - - - - - - - 1 - -
45 1 - - - 1 - - - - - -
"""),'Each row is a household size. Unlisted districts are left blank. Totals are as printed and do not always equal the breakdown. Page 270 omits the 11-person count in its recap.|هر سطر تعداد اعضای خانوار است. نواحی ذکرنشده خالی مانده‌اند. جمع‌های چاپی همیشه با اجزا برابر نیستند. در خلاصهٔ صفحهٔ ۲۷۰ تعداد خانوارهای یازده‌نفره نیامده است.','45134 613 5091 1845 7075 4964 5936 3259 8280 7786 285',hh)
table('children-1301','Families by number of children|خانواده‌ها به تفکیک تعداد فرزندان','272–275','bar',['All districts|کل نواحی']+district,size_data("""
0 18932 294 2249 687 2847 2090 2397 1874 3514 2867 117
1 7656 91 827 233 1282 925 1156 379 1408 1208 47
2 6012 65 584 272 921 707 884 327 1165 1039 48
3 4548 52 510 213 756 531 604 264 729 850 39
4 3318 50 402 134 522 363 401 182 578 665 21
5 2181 26 255 108 352 191 - 127 398 480 7
6 1290 13 121 54 210 99 147 59 257 326 4
7 604 7 81 23 92 41 53 19 123 164 1
8 289 6 31 13 55 9 34 10 49 83 -
9 158 2 18 5 18 5 10 6 31 60 1
10 65 2 6 2 12 3 7 - 14 19 -
11 36 1 1 2 2 - 4 8 7 11 -
12 19 3 1 - 1 - - 2 2 10 -
13 13 1 4 - 2 - - - 3 3 -
14 5 - - - 2 - 2 - - 1 -
15 1 - - - - - - - 1 - -
16 1 - - - - - - - 1 - -
21 1 - - - 1 - - - - - -
22 1 - 1 - - - - - - - -
"""),'The book reports 42% of families without children. Some rows differ from district sums. Mohammadiyeh is not specified for five children.|کتاب سهم خانواده‌های بی‌فرزند را ۴۲ درصد گزارش کرده است. جمع برخی سطرها با ارقام نواحی برابر نیست. محمدیه در ردیف پنج فرزند ذکر نشده است.',unit=fam)
table('faith-1301','Population by religious group|جمعیت به تفکیک دین','276–277','bar',bysex+';Infants|شیرخوار;Single|مجرد;Married|متأهل;Live-in servants|مستخدم شبانه‌روزی',"""
Muslim|مسلمان=185079 90133 94946 8555 95381 67129 14014
Christian|مسیحی=3247 1633 1614 96 1750 1105 296
Jewish|یهودی=5881 3005 2876 498 3138 2092 153
Zoroastrian|زرتشتی=605 354 251 24 342 199 40
Other groups|سایر ملل متنوعه=1443 - - - - - -
""",'These are the historical groupings in the book. Only a total is given for other groups.|دسته‌ها برگرفته از اصطلاحات تاریخی کتاب‌اند. برای سایر گروه‌ها تنها جمع کل آمده است.')
table('literacy-1301','Literacy and school attendance|سواد و تحصیل','278–279','bar','Literate|باسواد;Illiterate|بی‌سواد;Students|محصل;Literate men|مردان باسواد;Literate women|زنان باسواد;Illiterate men|مردان بی‌سواد;Illiterate women|زنان بی‌سواد;Boys studying|پسران محصل;Girls studying|دختران محصل',"""
Muslim|مسلمان=31019 154060 14130 22861 8158 67273 86788 9904 4226
Armenian|ارمنی=1036 2211 609 626 410 1007 1204 320 289
Jewish|کلیمی=1772 4109 1110 1349 423 1656 2453 789 321
Zoroastrian|زرتشتی=397 208 75 174 223 180 28 52 23
""",'Students are included among literate people. The published literacy totals differ from the sum of the community entries. The book labels the second group Armenian here.|محصلان در شمار باسوادان‌اند. مجموع ردیف‌های گروه‌ها با کل چاپ‌شده یکسان نیست. گروه دوم در این آمار ارمنی نامیده شده است.','34035 160777 15924 25016 9019 70109 90668 11065 4859')
mapdata('marriage-1301','Household heads by marital status|وضعیت تأهل رؤسای خانواده‌ها','284–285','Single men|مردان مجرد;Single women|زنان مجرد;1 wife|یک زن;2 wives|دو زن;3 wives|سه زن;4 wives|چهار زن;5 wives|پنج زن;6 wives|شش زن;14 wives|چهارده زن','''
208 32 354 16 2 1 - - -
1232 237 3444 160 14 2 1 - -
370 30 1402 36 5 2 - - -
1417 480 4975 187 13 2 - - 1
866 372 3584 128 13 - - 1 -
1004 512 4230 171 15 2 1 1 -
626 184 2378 64 7 - - - -
2509 460 5046 245 18 2 - - -
1415 620 5400 307 36 8 - - -
42 - 237 6 - - - - -
''','The source groups married household heads by the number of wives. Unlisted counts are blank. Printed totals are retained.|در منبع، رؤسای متأهل بر پایهٔ شمار همسران دسته‌بندی شده‌اند. موارد ذکرنشده خالی و جمع‌های چاپی حفظ شده‌اند.','9690 2927 31050 1320 121 19 2 2 1')
year=1932
district[6]='Sharq|شرق'
def save():
 for d in datasets:
  assert all(len(d[k])==2 for k in ('title','date','unit','note'))
  assert all(len(c)==2 for c in d['cols'])
 with open('data/census.js','w',encoding='utf8') as f:f.write('window.census=[\n'+',\n'.join(json.dumps(d,ensure_ascii=False,separators=(',',':')) for d in datasets)+'\n];\n')
 print(len(datasets),sum(len(d['rows']) for d in datasets))
count='Count|تعداد'
def inventory(slug,title,pages,data,note="",unit=count):
 items=[r.split('=') for r in data.strip().splitlines()]
 values=[numbers(r) for _,r in items]
 for (k,_),v in zip(items,values):assert len(v)==11,k
 if note:note=pair(note)
 else:note=['','']
 for i,s in enumerate(['Blank cells indicate that the item was not listed for that district.','خانهٔ خالی یعنی رقم آن ناحیه در فهرست نیامده است.']):
  note[i]=(note[i]+' '+s).strip()
 mapdata(slug+'-1311',title,pages,[k for k,_ in items],list(zip(*[v[1:] for v in values])),note,[v[0] for v in values],unit)
inventory('roads','Streets, squares and alleys|خیابان‌ها، میدان‌ها و کوچه‌ها','292–294','''
Streets|خیابان=218 5 40 53 23 26 11 12 8 1 39
Alleys|کوچه=3602 5 230 298 616 373 310 242 842 650 10
Public squares|میدان عمومی=25 2 2 2 3 2 7 - 5 1 1
''','Streets were counted by their former names. One long road could therefore appear multiple times. Market squares are counted separately.|خیابان‌ها را با نام‌های قدیمی شمرده‌اند و یک خیابان بلند ممکن است چند بار آمده باشد. میدان‌های خرید و فروش جداگانه شمارش شده‌اند.')
inventory('homes','Residential buildings and rooms|عمارات و خانه‌های مسکونی','294–295','''
Buildings|کل بناها=27975 161 3664 2221 3789 3579 3150 3119 3702 3736 854
Private|شخصی=17438 109 1733 1106 2131 2316 2331 2375 2567 2433 337
Rented|اجاره‌ای=10200 49 1870 1104 1624 1210 755 729 1089 1279 491
Under construction|در حال ساخت=337 3 61 11 34 53 64 15 46 24 26
Rooms|کل یرد=174044 2854 29847 16830 22191 23003 13909 16515 20500 23899 4496
Private rooms|یرد شخصی=115259 2441 17360 9589 13029 15489 11413 12618 14498 16843 1979
Rented rooms|یرد اجاره‌ای=57913 387 12230 7192 9077 7430 2496 3880 5722 7028 2471
Rooms under construction|یرد در حال ساخت=872 26 257 49 85 84 - 17 280 28 46
''','The inventory includes buildings under construction. Its total differs from the occupancy comparison on PDF page 310. The unit called a yerd (یرد) here is a covered, enclosed space large enough for a bed.|بناهای در دست ساخت نیز شمرده شده‌اند. جمع این آمار با جدول سکونت در صفحهٔ ۳۱۰ فرق دارد. یرد فضای سرپوشیده و محصوری است که دست‌کم یک تخت‌خواب در آن جا شود.')
inventory('lodging','Hospitals and accommodation|بیمارستان‌ها و مراکز اقامت','295–296','''
Hospitals|مریض‌خانه=12 - 4 5 2 - - - - - 1
Hotels|مهمان‌خانه=36 - 23 4 2 - - - - 7 -
Boarding houses|پانسیون=8 - 2 4 - - - - - 2 -
Inns|مسافرخانه=10 - 1 - 2 - - - - 7 -
Upper-storey lodgings|بالاخانه=128 - 7 25 37 - - 1 8 20 -
Hospital rooms|یرد مریض‌خانه=582 - 343 156 42 - - - - - 41
Hotel rooms|یرد مهمان‌خانه=313 - 210 36 17 - - - - 50 -
Boarding rooms|یرد پانسیون=105 - 34 64 - - - - - 7 -
Inn rooms|یرد مسافرخانه=139 - 15 - 48 - - - - 76 -
Upper-storey rooms|یرد بالاخانه=370 - 13 84 116 - - 5 26 106 -
''','The reported total of 128 upper-storey lodgings exceeds the listed district count of 98.|جمع چاپی ۱۲۸ بالاخانه بیش از جمع ۹۸ مورد در نواحی است.')
inventory('schools','Schools and places of worship|مدارس و عبادتگاه‌ها','296–297','''
Modern schools|مدارس علوم جدید=115 2 18 23 14 16 5 5 15 17 -
Active traditional schools|مدارس دایر علوم قدیمه=36 1 4 - 5 2 - - 14 10 -
Inactive traditional schools|مدارس بایر علوم قدیمه=10 - - - 5 - - - 4 1 -
Active mosques|مساجد دایر=233 5 27 5 35 21 17 11 54 56 2
Inactive mosques|مساجد بایر=27 2 2 2 7 4 3 - 3 4 -
Other places of worship|معابد ملل متنوعه=20 - 1 3 1 - - - 1 14 -
Modern school rooms|یرد مدارس جدید=2075 74 329 439 439 334 60 67 173 257 -
Traditional school rooms (active)|یرد مدارس قدیمهٔ دایر=674 23 145 - 114 27 - - 203 162 -
Traditional school rooms (inactive)|یرد مدارس قدیمهٔ بایر=45 - - - 43 - - - 1 1 -
Active mosque rooms|یرد مساجد دایر=1054 17 132 32 156 107 116 22 297 172 2
Inactive mosque rooms|یرد مساجد بایر=106 2 2 2 59 16 9 - 12 4 -
Other worship rooms|یرد سایر معابد=83 - 5 19 6 - - - 16 37 -
''','These are physical premises and rooms (یرد). They differ in scope from education statistics counting schools and pupils.|ارقام مربوط به بناها و یردهای آن‌هاست و دامنه‌ای متفاوت از آمار آموزشی مدارس و شاگردان دارد.')
inventory('markets','Markets and trading courtyards|بازارها، سراها و تیمچه‌ها','297–298','''
Bazaars|بازار=36 - - - - - 3 - 30 3 -
Trading squares|میدان خرید و فروش=4 - - - - - 2 - 1 1 -
Local bazaars|بازارچه=38 - - - 8 4 11 3 9 3 -
Covered courtyards|تیمچه=12 - 2 - - - - - 6 4 -
Courtyard shops|حجرهٔ تیمچه=217 - 39 - - - - - 126 52 -
Trading compounds|سرای=28 - - - - - - - 27 1 -
Passages|دالان سرا=47 - - - - - - - 46 1 -
Compound shops|حجرهٔ سرا=1693 - - - - - - - 667 26 -
Loading bays|بارانداز=40 - - - - - - - 33 7 -
''','The two entries for compound shops sum to 693, although the printed total is 1,693.|تعداد حجره‌های سرا در دو ناحیه ۶۹۳ است، در حالی که جمع چاپی ۱٬۶۹۳ است.')
inventory('shopfronts','Shops and warehouses|دکان‌ها و انبارها','298–299','''
Active shops|دکان دایر=13887 243 2494 1085 1412 1152 880 421 3764 1969 367
Inactive shops|دکان بایر=1967 32 302 173 300 152 201 111 416 174 106
Shops under construction|دکان در حال ساخت=163 23 13 - 16 53 22 2 18 16 -
Warehouses|انبار=853 12 48 44 43 52 75 61 370 141 7
Active shop rooms|یرد دکان دایر=14510 385 2494 1093 1605 1191 883 428 3882 2173 412
Inactive shop rooms|یرد دکان بایر=2003 33 302 173 300 161 218 111 425 174 106
Shop rooms under construction|یرد دکان در حال ساخت=176 23 13 - 22 60 22 2 18 16 -
Warehouse rooms|یرد انبار=1070 93 53 57 51 56 125 61 370 173 31
''','This inventory counts premises and rooms, independent of the trade or occupation of the people using them.|این فهرست بنا و یرد را مستقل از نوع کسب‌وکار یا شغل افراد می‌شمارد.')
inventory('industry','Factories, workshops and printing houses|کارخانه‌ها، اماکن صنعتی و مطبعه‌ها','299','''
Industrial sites|کارخانه و اماکن صنعتی=60 1 19 7 2 4 16 4 5 1 1
Printing houses|مطبعه=27 5 11 - - - - 1 2 6 -
Industrial rooms|یرد صنعتی=364 2 114 29 15 41 97 13 31 9 13
Printing rooms|یرد مطبعه=507 14 421 - - - - 13 12 29 -
''','Printed totals for printing houses and rooms differ from their district entries.|جمع مطبعه‌ها و یردهای آن‌ها با جمع ردیف‌های نواحی متفاوت است.')
inventory('transport','Garages, caravanserais and stables|گاراژها، کاروان‌سراها و طویله‌ها','299–301','''
Public garages|گاراژ عمومی=182 6 22 43 17 7 10 16 16 22 23
Private garages|گاراژ شخصی=276 3 95 59 31 26 12 15 11 21 3
Active caravanserais|کاروان‌سرای دایر=295 - 35 18 26 34 30 15 71 30 36
Inactive caravanserais|کاروان‌سرای بایر=9 1 4 - - - - - 3 - -
Active stables|طویلهٔ دایر=352 7 34 25 32 41 63 25 63 48 14
Inactive stables|طویلهٔ بایر=75 - - - 9 - 39 - 7 4 16
Public garage rooms|یرد گاراژ عمومی=1711 101 316 125 187 153 100 131 98 232 268
Private garage rooms|یرد گاراژ شخصی=498 3 200 63 46 44 45 42 23 29 3
Caravanserai rooms (active)|یرد کاروان‌سرای دایر=3813 - 219 130 117 900 245 100 1528 400 174
Caravanserai rooms (inactive)|یرد کاروان‌سرای بایر=72 4 22 - - - - - 46 - -
Stable bays (active)|طاق طویلهٔ دایر=810 47 140 60 78 90 65 74 118 109 29
Stable bays (inactive)|طاق طویلهٔ بایر=108 - - - 21 - 39 - 7 10 31
''','Several printed totals disagree with the district entries. Stables are measured in buildings and vaulted bays.|جمع چند ستون با ردیف‌های نواحی برابر نیست. طویله‌ها را به باب و طاق شمرده‌اند.')
inventory('recreation','Cinemas, cafés and recreation|سینما، کافه و تفریحگاه','301–302','''
Cinemas|سینما=15 - 5 4 1 1 - - 2 1 1
Restaurants|رستوران=33 1 15 4 3 2 - - 2 2 4
Cafés|کافه=55 1 28 15 5 5 - - - 1 -
Coffeehouses|قهوه‌خانه=614 10 100 58 77 52 44 27 142 58 46
Traditional gyms|زورخانه=18 - - 3 1 1 2 - 6 5 -
Public gardens|باغات ملی=3 - - 2 - - 1 - - - -
Cinema rooms|یرد سینما=172 - 57 59 20 12 - - 11 6 7
Restaurant rooms|یرد رستوران=329 4 101 121 53 23 - - 9 8 10
Café rooms|یرد کافه=351 4 117 65 47 109 - - - 9 -
Coffeehouse rooms|یرد قهوه‌خانه=693 13 121 61 86 63 49 31 149 69 51
Gym rooms|یرد زورخانه=39 - - 12 3 4 2 - 6 12 -
Public garden rooms|یرد باغات ملی=28 - - 28 - - - - - - -
''','The census distinguishes cafés and traditional coffeehouses. A room is one یرد in the inventory.|کافه و قهوه‌خانه دو ردیف جداگانه‌اند. شمار اتاق‌ها بر حسب یرد است.')
inventory('baths','Baths and ice houses|حمام‌ها و یخچال‌ها','302–303','''
Active baths|حمام دایر=237 3 30 11 39 38 10 15 46 39 6
Inactive baths|حمام بایر=19 - - 1 3 - - - 4 10 1
Bath furnaces|گلخن حمام=91 1 17 3 8 34 2 15 5 - -
Ice houses|یخچال=54 - 4 3 - 19 5 18 - - 5
Ice pits|گود یخچال=73 - 6 3 - 33 5 20 - - 6
Ice stores|یخچال (یخ‌چاون)=93 - 9 7 - 36 5 27 - - 9
Ice house lodgings|یرد مسکونی یخچال=94 - 7 5 - 38 12 21 - - 11
Bath bays (active)|طاق حمام دایر=1096 9 106 54 134 159 35 20 419 144 16
Bath bays (inactive)|طاق حمام بایر=42 - - - 9 - - - 14 18 1
Furnace rooms|یرد گلخن=167 2 36 9 20 45 2 15 22 - -
''','Baths are recorded in buildings and vaulted bays. The ice-house inventory distinguishes pits, storage and residential rooms.|حمام‌ها بر حسب باب و طاق، و یخچال‌ها به تفکیک گود، محل ذخیره و یرد مسکونی ثبت شده‌اند.')
inventory('public-facilities','Civic and religious facilities|تأسیسات عمومی و اماکن مذهبی','303–304','''
Public cisterns|آب‌انبار عمومی=35 - 1 - 6 2 3 - 18 5 -
Wayside water fountains|سقاخانه=55 - 3 4 10 9 3 2 4 20 -
Shrines|امام‌زاده=11 1 - - 1 - 1 - 4 4 -
Mausoleums|مقبره=6 - 1 1 - - 1 - 1 - 2
Mills|آسیاب=13 - 5 5 1 - - 2 - - -
Cemeteries beyond town|قبرستان خارج شهر=3 - - 1 - - 1 1 - - -
Mortuaries beyond town|غسال‌خانهٔ خارج شهر=2 - - 1 - - 1 - - - -
Gate rooms|اتاق‌های جنب دروازه=20 - 11 - - 4 5 - - - -
Shrine rooms|یرد امام‌زاده=104 1 - - 3 - 7 - 79 14 -
Mausoleum rooms|یرد مقبره=12 - 4 2 - - 2 - 2 - 2
Mill rooms|یرد آسیاب=34 - 15 6 4 - - 9 - - -
Cemetery rooms|یرد قبرستان=6 - - 4 - - - 2 - - -
Public lavatories|مستراح عمومی=10.5 3 - 0.5 3 - - 1 3 - -
''','The source records half a public lavatory in Hasanabad. The two mortuaries give a total of 19 bays. Only 12 in Mohammadiyeh are specified.|برای حسن‌آباد نیم باب مستراح عمومی ثبت شده است. از ۱۹ طاق دو غسال‌خانه، فقط ۱۲ طاق محمدیه مشخص شده است.')
inventory('forts','Forts outside the city|قلعه‌های خارج از شهر','303',"""
Forts|قلعه=11 - 1 5 - - 2 3 - - -
Houses|خانه=131 - - 117 - - 14 - - - -
Rooms|یرد=555 - 17 450 - - 48 40 - - -
""",'The source gives room counts alone for houses in the forts of Dowlat and Sharq.|برای خانه‌های قلعه‌های دولت و شرق فقط تعداد یرد آمده است.')
inventory('land' ,'Gardens and vacant land|باغ‌ها و زمین‌های بایر','304–305','''
Enclosed vacant lots|اراضی بایر محصور=238 1 10 46 9 14 61 63 20 9 5
Unenclosed vacant lots|اراضی بایر غیرمحصور=359 - 35 49 21 39 81 56 1 2 75
Small planted gardens|باغچهٔ مشجر بی‌بنا=31 - 3 - - - 13 9 - - 6
Planted gardens|باغ مشجر بی‌بنا=153 - 19 37 - - 3 62 - 1 31
''',unit='Plots|قطعه')
mapdata('occupancy-1311','Residents per room and per home|تراکم سکونت در خانه و اتاق','306–311','People per room|نفر در هر یرد;Residents|ساکنان;Homes|خانه;Rooms|یرد;Rooms per home|یرد در هر خانه;People per home|نفر در هر خانه','''
1.5 1155 146 730 5 7
1 29863 3656 29232 8 8
1 18022 2330 16870 7 7
2 41433 3783 21992 6 12
1.5 32136 3579 23003 6 9
2.5 31584 3150 13909 4.5 10
1.5 26766 3122 16555 5 7.5
2 39293 3699 20480 5.5 11
1.5 35633 3730 23800 6 9
1.5 6838 850 4421 5 7.5
''','Figures exclude government buildings and separately counted institutions. These are rounded averages as printed. The text on PDF page 308 gives 7 to 12 occupants for central and southern homes.|بناهای دولتی و مؤسسات جداشماری‌شده در آمار نیستند. میانگین‌ها به صورت گرد شدهٔ کتاب درج شده‌اند. متن صفحهٔ ۳۰۸ از سکونت ۷ تا ۱۲ نفر در خانه‌های مرکز و جنوب می‌گوید.','1.5 262723 28045 170992 6 9',count)
mapdata('moat-1311','Inside and outside the old moat|داخل و خارج حریم خندق','312–314','Inside · people|داخل، نفر;Outside · people|خارج، نفر;Inside · households|داخل، خانوار;Outside · households|خارج، خانوار;Inside · homes|داخل، خانه;Outside · homes|خارج، خانه','''
1460 - 638 - 161 -
26597 4090 6742 1566 3249 416
17359 953 4623 268 2080 258
41524 - 10490 - 3789 -
32133 33 8143 29 3572 7
31410 174 8244 26 3136 14
23898 2868 5624 692 2669 453
39409 - 10785 - 3702 -
35714 - 9688 - 3836 -
- 7517 - 2933 - 854
''','Shahr-e Now lies outside the old moat. The printed outside total includes another 45,000 non-municipal residents. Some household and home counts disagree across tables.|شهر نو بیرون خندق بود. جمع چاپی بیرون خندق شامل ۴۵ هزار نفر غیربلدی نیز هست. شمار خانوار و خانه در جدول‌های مختلف گاه متفاوت است.','249504 60635 64977 5523 26094 2002',count)
mapdata('districts-1311','Municipal residents by district and sex|ساکنان بلدی به تفکیک ناحیه و جنسیت','330–332',bysex,'''
1460 909 551
30687 15413 15274
18312 9784 8528
41524 21220 20304
32166 16031 16135
31584 15598 15986
26766 13113 13653
39409 20147 19262
35714 17696 18018
7517 4029 3488
''','These 265,139 residents exclude 45,000 non-municipal residents. The printed female entries for Arg and Dowlat on PDF page 331 are inconsistent with the district figures. Here female counts are district totals less male counts.|در رقم ۲۶۵٬۱۳۹ ساکن، ۴۵٬۰۰۰ نفر غیربلدی نیامده‌اند. ارقام زنان ارک و دولت در صفحهٔ ۳۳۱ با جمع نواحی نمی‌خواند. در این جدول شمار زنان از تفاضل جمع ناحیه و شمار مردان محاسبه شده است.','265139 133940 131199')
mapdata('presence-1311','Residents and people present on census day|جمعیت مقیم و حاضر در سرشماری','316–319, 332','Residents|مقیم;Present population|جمعیت حاضر;Temporarily absent|غایب;Visitors|میهمان و مسافر;Present residents, ordinary|مقیم حاضر;Separately counted|علیحده;All present residents|کل مقیمان حاضر','''
1460 1509 48 97 1107 305 1412
30687 29943 1014 270 28849 824 29673
18312 17846 713 247 17309 290 17599
41524 41259 586 321 40847 91 40938
32166 32174 179 187 31957 30 31987
31584 31114 495 25 31089 - 31089
26766 26115 687 36 26079 - 26079
39409 38896 635 122 38658 116 38774
35714 35401 579 266 35054 81 35135
7517 7401 145 29 6693 679 7372
''','Totals include 45,000 non-municipal residents without a district. For Oudlajan we use 35,714 residents from page 332 in place of 7,517 on page 318. For Mohammadiyeh we use 31,089 present residents from page 319 in place of 301,089.|جمع‌ها شامل ۴۵٬۰۰۰ نفر غیربلدی بدون ناحیه‌اند. برای جمع عودلاجان، رقم ۳۵٬۷۱۴ صفحهٔ ۳۳۲ جایگزین ۷٬۵۱۷ صفحهٔ ۳۱۸ شد. برای ساکنان حاضر محمدیه نیز رقم ۳۱٬۰۸۹ صفحهٔ ۳۱۹ به جای ۳۰۱٬۰۸۹ آمده است.','310139 306658 5081 1600 257642 47416 305058')
mapdata('density-1311','Population density within the old limits|تراکم جمعیت در محدودهٔ قدیم','320–322','People per hectare|نفر در هکتار;Area (m²)|مساحت (متر مربع);Residents|ساکنان;Per 1,000 residents|سهم از هزار نفر','''
35 416700 1460 6
82 3300400 26597 103
53 3296040 17359 68
140 2956030 41524 161
102 3135600 32133 125
109 2875600 31410 122
115 2074600 23898 93
238 1657920 39409 154
227 1574800 35714 139
24 3170600 7517 29
''','For comparison with earlier counts the census excludes newly attached settlements but retains Shahr-e Now. The citywide average rose from 80 to 105 people per hectare.|برای مقایسه با دورهٔ قبل، آبادی‌های تازه‌پیوسته کنار گذاشته شده و شهر نو در محدوده مانده است. میانگین شهر از ۸۰ به ۱۰۵ نفر در هکتار رسیده است.','105 24458290 257021 1000','Measure|مقدار')
mapdata('households-1311','Households by district|خانوارها به تفکیک ناحیه','324–329','All households|جمع خانوار;Single-person|منفرد;Multi-person|متعدد;Enumerated separately|جداشماری','''
638 110 223 305
8308 1008 6476 824
4890 810 3790 290
10490 1346 9053 91
8172 1037 7105 30
8280 688 7592 -
6316 623 5693 -
10785 1859 8810 116
9688 1976 7631 81
2933 660 1594 679
''','The census distinguishes households headed by one person from families related by descent. Page 327 gives 1,986 one-person households in Oudlajan instead of 1,976 here.|سرشماری، خانوار زیر نظر یک سرپرست را از خانوادهٔ خویشاوند متمایز کرده است. در صفحهٔ ۳۲۷ به جای ۱٬۹۷۶ خانوار یک‌نفرهٔ عودلاجان، ۱٬۹۸۶ آمده است.','70500 10117 57967 2416',hh)
table('household-size-1311','Households by number of members|خانوارها به تفکیک تعداد اعضا','327–329','bar',['All districts|کل نواحی']+district,size_data("""
1 10117 110 1008 810 1346 1037 688 623 1859 1986 660
2 12849 45 1437 770 2064 1606 1754 1162 2021 1561 429
3 11923 46 1383 775 1838 1452 1689 1043 1818 1497 382
4 10632 41 1108 686 1614 1292 1503 1006 1612 1440 330
5 8392 22 905 569 1209 979 1147 942 1274 1138 207
6 6017 20 670 364 955 736 721 619 949 877 106
7 3425 24 325 230 511 446 392 358 512 558 69
8 1792 8 230 153 313 212 192 209 278 171 26
9 1136 6 144 104 190 134 93 118 151 180 16
10 659 1 85 47 142 93 41 75 77 87 11
""")+[('11–63|۱۱ تا ۶۳','1142 10 189 92 217 155 60 161 118 122 18'),('Separate institutions|مؤسسات جداشماری‌شده','2416 305 824 290 91 30 - - 116 81 679')],'The final size class combines 11–63 people. The source adds a separate group for institutions. Some district subtotals differ from printed totals.|ردهٔ پایانی اندازه، ۱۱ تا ۶۳ نفر را یک‌جا می‌آورد. مؤسسات جداگانه آمده‌اند. جمع برخی نواحی با کل چاپی متفاوت است.','70500 638 8308 4890 10490 8172 8280 6316 10785 9688 2933',hh)
mapdata('marital-men-1311','Marital status of male residents|وضعیت تأهل مردان','330–332','Total male|مردان;Never married|پسر;Married|متأهل;Widowed|همسر درگذشته;Divorced|طلاق داده','''
909 509 381 13 6
15413 9177 5781 330 125
9784 5861 3717 157 49
21220 12216 8359 468 178
16031 9064 6689 240 38
15598 8581 6799 188 30
13113 7678 5324 71 40
20147 11423 8283 264 177
17696 10342 7032 195 127
4029 2301 1662 61 5
''','The source uses “boys” for all never-married males, including adults. The Sangalaj components exceed the printed total by one.|اصطلاح «پسر» در منبع همهٔ مردان هرگز ازدواج‌نکرده را شامل می‌شود. جمع اجزای سنگلج یک نفر بیش از کل چاپی است.','133940 77152 54027 1986 775')
mapdata('marital-women-1311','Marital status of female residents|وضعیت تأهل زنان','331–332','Total female|زنان;Never married|دختر;Married|متأهل;Widowed|شوهر درگذشته;Divorced|طلاق گرفته','''
1460 229 221 86 15
15274 5989 6219 2529 538
8528 3747 3341 1293 147
20304 8568 8271 2981 494
16135 6812 6416 2711 196
15986 6621 6954 2231 180
13653 5743 5879 1928 103
19262 7792 8141 3004 325
18018 7912 7163 2562 381
3488 1141 2024 296 27
''','The totals on PDF page 331 for Arg and Dowlat conflict with their components. The source also repeats Hasanabad in place of Dowlat. The sequence of districts and page 332 identify the intended rows.|در صفحهٔ ۳۳۱ جمع ارک و دولت با اجزا نمی‌خواند. نام حسن‌آباد نیز به‌جای دولت تکرار شده است. ترتیب نواحی و ارقام صفحهٔ ۳۳۲ مبنای تشخیص بوده است.','131199 54543 54630 19609 2417')
age_data="""
2922 2699 2922 - - - 2699 - - -
2956 2852 2956 - - - 2852 - - -
3663 3501 3663 - - - 3501 - - -
3538 3465 3538 - - - 3465 - - -
3692 3531 3692 - - - 3531 - - -
3259 3260 3259 - - - 3260 - - -
3176 2882 3176 - - - 2882 - - -
3913 3679 3913 - - - 3679 - - -
3244 3253 3244 - - - 3253 - - -
2503 2728 2503 - - - 2727 1 - -
3155 2777 3155 - - - 2775 2 - -
2555 2266 2555 - - - 2247 19 - -
3182 2482 3182 - - - 2452 30 - -
2053 1909 2053 - - - 1852 56 1 -
2075 1921 2074 1 - - 1713 188 - 20
2357 2228 2352 5 - - 1681 541 1 5
2303 2548 2272 31 - - 1662 870 4 12
1886 2327 1854 32 - - 1272 1032 3 20
2052 2778 1978 74 - - 1340 1372 16 50
1385 1952 1295 89 - 1 678 1190 24 60
2205 4818 1950 254 - 1 1059 3519 79 161
2192 2737 1901 287 3 1 505 2091 55 86
1989 2692 1612 372 1 4 554 2012 46 80
1856 1953 1475 370 5 6 386 1441 47 79
2174 2640 1355 798 9 12 363 2114 67 96
9505 11011 4947 4456 37 65 971 9136 472 432
14275 13102 4480 9501 129 165 650 10797 1148 507
10732 7695 1774 8692 144 122 255 6054 1108 278
12332 9267 1144 10717 316 155 128 6074 2811 254
4871 3737 292 4332 171 76 32 2053 1559 93
7162 7592 348 6369 362 83 60 2434 4972 126
2080 2042 58 1896 111 15 11 862 1155 14
3505 3709 111 3085 271 38 22 521 3138 28
852 723 25 716 102 9 3 167 547 6
1329 1489 26 1119 173 11 8 102 1375 4
323 145 7 280 32 4 2 15 127 1
522 581 8 440 71 3 2 28 547 4
35 47 1 27 7 - - 2 45 -
66 166 1 42 21 2 - 4 162 -
19 27 1 11 7 - 1 - 26 -
46 76 - 31 14 1 1 2 73 -
"""
age_rows=[]
for i,r in enumerate(age_data.strip().splitlines()):
 nums=numbers(r)
 lo=i if i<25 else 25+5*(i-25)
 label=f'{lo}' if i<25 else f'{lo}–{lo+4}' if lo<100 else '100+'
 age_rows.append(([label,digits(label)],nums))
 for j in range(2):
  if sum(a or 0 for a in nums[2+4*j:6+4*j])!=nums[j]:print('mismatch',label,j,nums)
table('age-1311','Population by five-year age group|هرم سنی جمعیت در گروه‌های پنج‌ساله','338–345','pyramid','Male|مرد;Female|زن',[([f'{i*5}–{i*5+4}',digits(f'{i*5}–{i*5+4}')],[sum(r[1][j] for r in age_rows[i*5:(i+1)*5]) for j in [0,1]]) for i in range(5)]+[(label,ns[:2]) for label,ns in age_rows[25:]],'Ages below 25 are regrouped from single years. Age 100 and above is open-ended. The age table on page 345 differs from the municipal count on page 332.|سنین زیر ۲۵ سال از ردیف‌های تک‌ساله در گروه‌های پنج‌ساله جمع شده‌اند. آخرین گروه شامل همهٔ افراد صدساله و بالاتر است. جمع جدول سن صفحهٔ ۳۴۵ با رقم بلدی صفحهٔ ۳۳۲ تفاوت دارد.','133939 131287')
table('age-detail-1311','Age, sex and marital status|سن، جنس و وضعیت تأهل','338–345','matrix','Male|مرد;Female|زن;Single males|پسر;Married men|مرد متأهل;Widowers|مرد بیوه;Divorced men|مرد طلاق داده;Single females|دختر;Married women|زن متأهل;Widows|زن بیوه;Divorced women|زن طلاق گرفته',age_rows,'Single years up to 24 are followed by five-year groups and ages 100+. Dashes in the source are blank. The age table’s published totals are preserved even where individual entries disagree.|تا ۲۴ سالگی سن کامل، پس از آن گروه‌های پنج‌ساله و در پایان صدساله و بالاتر آمده است. خط تیره‌های منبع خالی مانده‌اند. جمع‌های چاپی حتی در صورت مغایرت با ردیف‌ها حفظ شده‌اند.','133939 131287 77152 54027 1986 775 54534 54729 19608 2416')
mapdata('families-1311','Families by number of children|خانواده‌ها به تفکیک تعداد فرزندان','353–356',['Families|خانواده']+[(str(i)+' children' if i!=1 else '1 child')+'|'+digits(i)+' فرزند' for i in range(11)]+['11 or more|۱۱ و بیشتر'],'''
673 274 88 86 56 48 24 25 21 17 6 12 16
8890 2586 1870 1407 1138 740 461 270 164 95 50 29 80
4985 775 1105 898 739 468 336 222 144 105 71 57 85
11437 1674 2308 2022 1676 1162 830 611 362 263 188 113 228
8847 1818 1670 1487 1440 1343 259 233 157 137 88 78 137
13281 2006 1836 1632 1422 1124 4052 414 266 196 124 86 123
9906 1596 1778 1706 2200 524 1320 248 172 130 76 52 106
12746 2525 2030 1848 1431 1164 999 736 554 461 323 290 385
9934 3230 1770 1750 610 460 426 344 284 178 170 272 440
2361 714 441 86 357 185 137 76 44 56 29 18 39
''','Families are kinship units, distinct from households. Counts include children born over the marriage. The source gives 1,639 families with eight children here and 1,638 in the detailed table.|خانواده، واحد خویشاوندی و متفاوت از خانوار است. فرزندان به دنیا آمده در طول زندگی زناشویی شمارش شده‌اند. برای هشت فرزند اینجا ۱٬۶۳۹ و در گزارش تفصیلی ۱٬۶۳۸ خانواده آمده است.','83030 17176 14896 13193 10977 7218 8844 3179 2168 1639 1125 1007 1639',fam)
mapdata('family-status-1311','Families by marital history|خانواده‌ها به تفکیک وضعیت ازدواج','353–356','Families|خانواده;Married|متأهل;Widower|مرد بیوه;Widow|زن بیوه;Divorced|طلاق داده و گرفته','''
673 553 13 86 21
8890 5357 330 2529 674
4985 3339 157 1293 196
11437 7327 467 2971 672
8847 5662 240 2711 234
13281 10652 188 2231 210
9906 7764 71 1928 143
12746 8976 264 3004 502
9934 6669 195 2562 508
2361 1972 61 296 32
''','Classifications are those used by the census in its family statistics. The book gives different counts in its individual-level marital status tables.|این دسته‌بندی در آمار خانواده‌های سرشماری به کار رفته است. در جدول وضعیت تأهل افراد ارقام متفاوتی گزارش شده است.','83030 58271 1986 19611 3192',fam)
mapdata('child-survival-1311','Children surviving to the census|بقای فرزندان تا زمان سرشماری','351–352','Surviving (%)|زنده‌مانده (درصد);Died (%)|فوت‌شده (درصد);Births|فرزندان به‌دنیا‌آمده;Families|خانواده‌ها','''
69 31 1556 673
88 12 18709 8890
80 20 14147 4985
78 22 34347 11437
75 25 22781 8847
84 16 25585 13281
79 21 27598 9906
67 33 42447 12746
68 32 26334 9934
60 40 5530 2361
''','Percentages refer to children born to the families before the census. They are not annual mortality rates. Page 351 prints 23,609 births citywide, which conflicts with the district counts.|درصدها به فرزندان به‌دنیا‌آمدهٔ خانواده‌ها تا روز سرشماری مربوط‌اند و نرخ سالانهٔ مرگ‌ومیر نیستند. کل چاپی ۲۳٬۶۰۹ تولد در صفحهٔ ۳۵۱ با جمع نواحی ناسازگار است.','77 23 23609 83060','Measure|مقدار')
births="""
0 17176 - - -
1 14896 14896 94 6
2 13193 23386 86 14
3 10977 32931 86 14
4 7218 28872 85 15
5 8844 44220 89 11
6 3179 19074 71 29
7 2168 15176 68 32
8 1638 13104 60 40
9 1125 10125 57 43
10 1007 10070 54 46
11 442 4862 52 -
12 539 4668 57 43
13 206 2678 46 54
14 189 2646 37 63
15 90 1350 38 62
16 41 656 23 77
17 32 554 41 59
18 37 666 39 61
19 11 209 39 61
20 21 420 35 65
21 10 210 36 64
22 3 66 27 73
23 2 46 48 52
24 3 72 25 75
25 3 75 27 73
26 2 52 15 85
27 4 108 49 51
29 2 58 33 67
34 2 68 59 41
"""
table('children-1311','Births and survival by number of children|تولد و بقا بر حسب شمار فرزندان','346–351','bar','Families|خانواده;Births|تولد;Surviving (%)|زنده‌مانده (درصد);Died (%)|فوت‌شده (درصد)',[([r.split()[0],digits(r.split()[0])],r.split(' ',1)[1]) for r in births.strip().splitlines()],'Rows indicate the number of children ever born. Some birth totals conflict with the family counts, including the two- and twelve-child rows. An impossible printed 488% for eleven children is left blank.|ردیف‌ها شمار کل فرزندان به‌دنیا‌آمده را نشان می‌دهند. جمع تولدها، از جمله در ردیف‌های دو و دوازده فرزند، با تعداد خانواده‌ها سازگار نیست. رقم ناممکن ۴۸۸ درصد در ردیف یازده فرزند خالی مانده است.',unit=count)
table('wives-1311','Married men by number of wives|مردان متأهل به تفکیک تعداد همسران','358–359','bar','Married men|مردان متأهل;Permanent wives|زوجهٔ عقدی;Temporary wives|زوجهٔ صیغه',"""
1|۱=52600 52507 93
2|۲=1301 2348 252
3|۳=102 273 33
4|۴=16 51 13
5|۵=6 15 15
8|۸=1 3 5
18|۱۸=1 1 17
""",'Rows show the number of wives reported per man. The city and district totals differ slightly in their breakdown of marriage types.|هر ردیف تعداد همسران هر مرد را نشان می‌دهد. تفکیک ازدواج دائم و موقت در جمع شهر و نواحی اندکی تفاوت دارد.','54027 55198 430')
mapdata('marriage-1311','Marriages by district and contract|ازدواج‌ها به تفکیک ناحیه و نوع عقد','359–361','Married men|مردان متأهل;Permanent wives|زوجهٔ عقدی;Temporary wives|زوجهٔ صیغه;1 wife|یک همسر;2 wives|دو همسر;3 wives|سه همسر;4 wives|چهار همسر;5 wives|پنج همسر;8 wives|هشت همسر;18 wives|هجده همسر','''
381 396 16 353 26 1 1 - - -
5781 5887 45 5661 112 4 1 1 1 1
3717 3788 9 3646 65 4 1 1 - -
8359 8564 42 8135 206 14 3 1 - -
6689 6973 23 6418 236 34 1 - - -
6799 6923 26 6653 142 4 - - - -
5324 5347 23 5278 46 - - - - -
8283 8474 50 8062 197 24 - - - -
7032 7143 87 6878 125 17 9 3 - -
1662 1699 109 1516 146 - - - - -
''','Wives and married men are separate counts. Dowlat’s last entry reads one wife in print, but lists one permanent and 17 temporary wives. It is matched to 18 from the city breakdown.|شمار همسران و مردان متأهل دو شاخص جداگانه‌اند. آخرین مورد دولت یک همسر چاپ شده ولی یک عقدی و ۱۷ صیغه دارد. مطابق جدول کل شهر در گروه ۱۸ همسر قرار گرفته است.','54027 55198 430 52600 1301 102 16 6 1 1')
table('faith-1311','Population by religious group|جمعیت به تفکیک دین','362–364','bar',bysex,"""
Muslim|مسلمان=251514 126910 124604
Jewish|کلیمی=6568 3300 3268
Armenian|ارمنی=4593 2411 2182
Zoroastrian|زرتشتی=845 431 414
Christian (separate category)|عیسوی=1619 882 737
""",'Armenian and Christian appear separately in the source. These figures cover the municipal population. They use different groups from the 1301 SH census.|ارمنی و عیسوی به‌صورت دو گروه جدا در منبع آمده‌اند. ارقام مربوط به جمعیت بلدی‌اند و دسته‌بندی با سرشماری ۱۳۰۱ متفاوت است.','265139 - -')
mapdata('communities-1311','Religious communities by district|گروه‌های دینی به تفکیک ناحیه','362–364','Muslim · male|مسلمان، مرد;Muslim · female|مسلمان، زن;Jewish · male|کلیمی، مرد;Jewish · female|کلیمی، زن;Armenian · male|ارمنی، مرد;Armenian · female|ارمنی، زن;Zoroastrian · male|زرتشتی، مرد;Zoroastrian · female|زرتشتی، زن;Christian · male|عیسوی، مرد;Christian · female|عیسوی، زن','''
902 543 - - 3 5 - - 4 3
14652 14628 6 8 548 486 42 30 159 128
6588 5708 589 534 1615 1420 305 291 687 575
21002 20033 10 18 132 177 57 57 19 19
15989 16084 6 12 35 37 - - 1 2
15581 15970 - - 7 9 - - 10 7
13091 13637 5 4 17 12 - - - -
19972 19053 - - - - - - - -
15137 15488 2546 2524 13 6 - - - -
3996 3460 14 7 9 5 10 16 - -
''','The Bazaar passage repeats Oudlajan’s entries after the first Muslim counts. The repeated figures are omitted for Bazaar. Missing categories remain blank. Several published totals differ from the rows.|پس از دو رقم نخست بازار، اعداد عودلاجان تکرار شده‌اند. اعداد تکراری به بازار نسبت داده نشده‌اند. موارد ذکرنشده خالی مانده‌اند. بعضی جمع‌های منبع با ردیف‌ها نمی‌خوانند.','126910 124604 3300 3268 2411 2182 431 414 882 737')
mapdata('literacy-1311','Literacy by district|سواد به تفکیک ناحیه','366–369','Literacy (%)|درصد باسواد;Literate|باسواد;Illiterate|بی‌سواد;Literate men|مردان باسواد;Literate women|زنان باسواد;Illiterate men|مردان بی‌سواد;Illiterate women|زنان بی‌سواد','''
36 508 952 400 108 509 443
37 11378 19309 7137 4241 8276 11033
51 9784 8926 5255 4131 4529 4397
39 16278 24967 10475 5812 10475 14492
25 8118 24048 5596 2522 10435 13613
19 4297 27287 3381 916 12217 15070
22 6081 27685 4166 1915 8947 18738
28 10921 28488 8283 2638 11864 16624
35 12787 22927 8640 4147 9056 13871
14 1017 6500 750 267 3279 3221
''','Literacy required reading and writing. Rates are transcribed from PDF page 367. They do not always match the counts on pages 368–369. Sharq’s printed illiterate count alone exceeds the district population.|ملاک سواد، توانایی خواندن و نوشتن بوده است. درصدهای نقل‌شده از صفحهٔ ۳۶۷ همیشه با ارقام صفحات ۳۶۸ و ۳۶۹ سازگار نیستند. رقم بی‌سوادان شرق از کل ساکنان ناحیه بیشتر است.','30.5 81050 184090 54353 26697 79587 104503',count)
table('disability-1311','Disability categories in the census|گروه‌های معلولیت در سرشماری','384','bar',bysex,"""
Blind in one eye|نابینا از یک چشم=126 81 45
Blind in both eyes|نابینا از هر دو چشم=135 82 53
Deaf|ناشنوا=34 17 17
Unable to speak|ناتوان از گفتار=27 16 11
Blind, deaf and unable to speak|نابینا، ناشنوا و ناتوان از گفتار=5 4 1
Deaf and unable to speak|ناشنوا و ناتوان از گفتار=37 24 13
Impairment of one arm|محدودیت یک دست=61 39 23
Impairment of one leg|محدودیت یک پا=65 49 16
Impairment of both legs|محدودیت دو پا=16 11 5
Impairment of one arm and leg|محدودیت یک دست و پا=5 3 2
Partial paralysis|فلج نیمهٔ بدن=8 7 1
Full paralysis|فلج تمام بدن=29 17 12
Mental impairment, historical category|اختلال روانی در دسته‌بندی تاریخی=256 178 78
""",'The census used historical classifications with no exact modern clinical equivalents. The one-arm total is printed as 61 although the sex counts sum to 62.|گروه‌های تاریخی سرشماری معادل دقیق تشخیص‌های پزشکی امروز نیستند. در ردیف یک دست، جمع چاپی ۶۱ نفر و مجموع دو جنس ۶۲ نفر است.')
table('vital-events-1311','Births, deaths, marriages and divorces|تولد، مرگ، ازدواج و طلاق','414–415','line','Births|تولد;Deaths|مرگ;Marriages|ازدواج;Divorces|طلاق',"""
Farvardin|فروردین=187 507 68 4
Ordibehesht|اردیبهشت=248 461 73 9
Khordad|خرداد=432 501 79 6
Tir|تیر=302 516 50 4
Mordad|مرداد=352 501 88 6
Shahrivar|شهریور=516 579 97 16
Mehr|مهر=492 561 78 14
Aban|آبان=410 606 152 35
Azar|آذر=445 751 103 52
Dey|دی=412 754 143 140
Bahman|بهمن=665 774 207 16
Esfand|اسفند=628 514 91 30
""",'Counts follow the Solar Hijri calendar. The source excludes miscarriages and premature births from its death total. Its published totals are shown separately from the monthly entries.|ترتیب ماه‌ها هجری شمسی است. منبع، کودکان سقط‌شده و نارس به‌دنیا‌آمده را از جمع مرگ‌ها کنار گذاشته است. جمع‌های چاپی جدا از ارقام ماهانه آمده‌اند.','5089 7025 1229 332','Events|واقعه')

# Comparison tables use the printed citywide series and retain separate coverage.
source={d['id']:d for d in datasets}
years='1922|۱۳۰۱;1932|۱۳۱۱'
a,b=[source['household-size-'+k]['rows'] for k in ('1301','1311')]
size_pairs=[(x[:2],[x[2],y[2]]) for x,y in zip(a[:10],b[:10])]
size_pairs+=[('11 or more|۱۱ و بیشتر',[sum(x[2] for x in a[10:]),b[10][2]]),(b[11][:2],[None,b[11][2]])]
table('compare-household-size','Household size a decade apart|اندازهٔ خانوار به فاصلهٔ یک دهه','266–270, 327–329','matrix',years,size_pairs,'The 1922 entries for 11 to 45 members are combined to match the 1932 class of 11 to 63. The 1932 census counted 2,416 institutions separately. Both totals include every row shown.|خانوارهای ۱۱ تا ۴۵ نفرهٔ ۱۳۰۱ برای مقایسه با گروه ۱۱ تا ۶۳ نفرهٔ ۱۳۱۱ با هم جمع شده‌اند. در ۱۳۱۱ شمار ۲٬۴۱۶ مؤسسه جداگانه ثبت شده است. جمع هر ستون همهٔ ردیف‌ها را در بر می‌گیرد.','45134 70500',hh)
a,b=[source['literacy-'+k] for k in ('1301','1311')]
table('compare-literacy','Literacy among men and women|سواد مردان و زنان در دو سرشماری','278–279, 366–369','matrix',years,[(a['cols'][i],[a['total'][i],b['total'][j]]) for i,j in [(0,1),(3,3),(4,4),(1,2),(5,5),(6,6)]],'The 1922 breakdown is by religious group and the 1932 breakdown by district. Only the city totals are compared here. The 1922 table omits 1,443 residents of other groups. The 1932 literacy counts exceed the municipal population by one.|جدول ۱۳۰۱ بر حسب دین و جدول ۱۳۱۱ بر حسب ناحیه تنظیم شده است. در اینجا فقط جمع‌های شهری مقایسه می‌شوند. ۱٬۴۴۳ نفر از سایر گروه‌ها در جدول سواد ۱۳۰۱ نیامده‌اند. مجموع آمار سواد در ۱۳۱۱ یک نفر بیش از جمعیت بلدی است.')
a,b=[source['districts-'+k] for k in ('1301','1311')]
labels=district.copy()
labels[6]='Qajariyyeh / Sharq|قاجاریه / شرق'
mapdata('compare-sex','Male and female residents by district|جمعیت مردان و زنان نواحی در دو سرشماری','258–261, 330–332','Men · 1922|مردان ۱۳۰۱;Men · 1932|مردان ۱۳۱۱;Women · 1922|زنان ۱۳۰۱;Women · 1932|زنان ۱۳۱۱',[[x[3],y[3],x[4],y[4]] for x,y in zip(a['rows'],b['rows'])],'Both counts cover municipal residents. The seventh district, Qajariyyeh in 1922 and Sharq in 1932, has a reported area of 2,074,600 m² in both census rounds. Female counts in 1932 use district totals less male counts.|هر دو دوره ساکنان بلدی را در بر می‌گیرند. ناحیهٔ هفتم با نام قاجاریه در ۱۳۰۱ و شرق در ۱۳۱۱ در هر دو سرشماری ۲٬۰۷۴٬۶۰۰ متر مربع وسعت داشته است. شمار زنان ۱۳۱۱ از تفاضل جمع ناحیه و شمار مردان به دست آمده است.','95854 133940 100401 131199',labels=labels)
for d in datasets:
 if d['id'].startswith('compare-'): d['date']=['1922–1932','۱۳۰۱–۱۳۱۱ ش']
save()
