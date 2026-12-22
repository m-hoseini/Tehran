# -*- coding: utf-8 -*-
"""Rebuild data/work.js from the checked transcriptions below. Uses only Python 3.
Amounts and printed grand totals are independent observations, never imputed.
Code is section plus optional division of the UN's ISIC Rev. 4, assigned here
to economic activities, not to individuals. A dash means no reliable fit.
https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC_Rev_4_publication_English.pdf
"""
import json
from pathlib import Path
sectors = {}
for line in """A Agriculture, forestry & fishing|کشاورزی، جنگلداری و ماهیگیری
B Mining & quarrying|استخراج معدن
C Manufacturing|تولید صنعتی و صنایع دستی
D Electricity & gas|برق و گاز
E Water, sewerage & waste|آب، فاضلاب و پسماند
F Construction|ساختمان
G Trade & motor vehicle repair|بازرگانی و تعمیر وسایل نقلیه
H Transportation & storage|حمل و نقل و انبارداری
I Accommodation & food services|اقامت و خدمات غذا
J Information & communication|اطلاعات و ارتباطات
K Finance & insurance|امور مالی و بیمه
L Real estate|املاک و مستغلات
M Professional, scientific & technical services|خدمات تخصصی، علمی و فنی
N Administrative & support services|خدمات اداری و پشتیبانی
O Public administration & defence|اداره امور عمومی و دفاع
P Education|آموزش
Q Health & social work|بهداشت و مددکاری اجتماعی
R Arts, recreation & sport|هنر، سرگرمی و ورزش
S Other services|سایر خدمات
T Household employment & own-use production|خدمات خانگی و تولید خانوار برای مصرف خود
U Extraterritorial organizations|سازمان‌های برون‌مرزی""".splitlines():
    sectors[line[0]]=line[2:].split('|')
data = []
dates = {1853:['1269 AH · 1231 SH','۱۲۶۹ ق · ۱۲۳۱ ش'],1917:['1296 SH','۱۲۹۶ ش'],1922:['1301 SH','۱۳۰۱ ش'],1932:['1311 SH','۱۳۱۱ ش']}
people=['People','نفر']
shops=['Shops','دکان']
total=[['Total','جمع']]
sex=[*total,['Male','مرد'],['Female','زن']]
def table(slug,title,year,pages,raw,note,cols=sex,unit=people,printed=None,kind='isic'):
    t=dict(id=slug,title=title.split('|'),year=year,date=dates[year],pages=str(pages),kind=kind,unit=unit,cols=cols,rows=[],codes=[],note=note.split('|'))
    assert len(t['title'])==len(t['note'])==2
    if printed is not None:
        t['total']=printed
        assert len(printed)==len(cols),(printed,cols)
    for line in raw.strip().splitlines():
        if not line or line.startswith('#'): continue
        nums,fa,en=line.split('|')
        code,*nums=nums.split()
        assert code=='-' or code[0] in sectors,code
        nums=[float(x) if '.' in x else None if x=='-' else int(x) for x in nums]
        assert len(nums)==len(cols),line
        if cols==sex and None not in nums and nums[0]!=sum(nums[1:]): print('Sex subtotal mismatch',slug,en,nums)
        t['rows'].append([en,fa,*nums])
        t['codes'].append(None if code=='-' else code)
    totals=[sum(x or 0 for x in series) for series in list(zip(*t['rows']))[2:]]
    print(slug,len(t['rows']),totals,'printed',printed)
    if kind!='isic': del t['codes']
    data.append(t)
    return t

table('trade-shops-1853','Active shops by trade|دکان‌های دایر به تفکیک صنف',1853,'17–18',"""
# p17
C10 199|خبازی|Bread baking
C10 2|کماجی|Komaj bread baking
- 640|بقالی و میوه‌فروشی و ماست‌بندی و چغندرفروشی|Groceries, fruit, yogurt making & beets
G47 109|تنباکوفروشی|Tobacco sellers
G47 99|سبزی‌فروشی|Greengrocers
G 377|علافی|Fodder dealers
I56 233|طباخی و دیزی‌پزی و جگرکی و کبابی و حلیم‌پزی|Cookshops, stews, liver, kebabs & halim
G47 227|عطاری و سقط‌فروشی و تریاک‌فروشی|Herbs, sundries & opium
C10 38|عصاری|Oil pressing
- 43|مسگری و مس‌فروشی و صفاری|Coppersmithing, copper sales & metalwork
- 37|نخودبریزی و آجیل‌فروشی و خشکبارفروشی|Chickpea roasting, nuts & dried fruit
- 85|نجاری|Carpentry
G47 111|سمساری و ماهوت‌فروشی و جوراب و عرقچین‌فروشی|Used goods, cloth, socks & skullcaps
- 31|کوزه‌گری و کوزه‌فروشی و کاسه‌فروشی و تاپوسازی|Making and selling pots, bowls & jars
G47 96|قصابی|Butchers
C 56|شیلانگری و دواتگری و قفل‌سازی و مجری‌سازی|Smiths, inkwells, locks & cases
C15 45|کفش‌دوزی|Shoemaking
C 51|شماعی و صابونی|Candle & soap making
# p18
C20 6|باروت‌کوبی|Gunpowder making
C14 70|کلاه‌دوزی|Hat sewing
S96 40|دلاکی|Bath attendants
S95 47|پاره‌دوزی|Patching
C10 28|قنادی|Confectionery
C13 56|علاقه‌بندی|Silk trim makers
C15 66|اروسی‌دوزی و لجین‌دوزی|Slipper & shoe sewing
K 45|صرافی|Money exchange
C32 41|زرگری|Goldsmiths
C13 62|صباغی|Textile dyeing
C13 49|حلاجی و لحاف‌دوزی|Cotton carding & quilt making
C13 4|چیت‌سازی|Printed cotton production
G47 74|خرده‌فروشی و خرازی|Petty retail & haberdashery
- 5|شیشه‌گری و شیشه‌فروشی|Glassmaking & glass retail
C10 14|حلوایی|Halva making
C15 5|دلودوزی|Leather buckets
A01 38|نعل‌بندی|Farriers
G47 6|کبوترفروشی و مرغ‌فروشی|Pigeons & poultry sales
C23 4|سنگتراشی|Stone cutting
R90 3|نقاشی و مذهب|Painting & illumination
G47 97|بزازی و دوخته‌فروشی و کرباس‌فروشی|Fabric, clothing & cotton cloth
G47 16|رزازی|Rice dealers
- 3|کفن‌نویسی|Shroud inscription
G47 31|کهنه‌فروش و کهنه‌چین|Second-hand goods
S96 11|اتوکشی|Ironing
G46 7|بنکداری|Wholesale
C15 17|دباغی و ساغری‌دوزی|Tanning & leather footwear
C14 87|خیاطی و لندره‌دوزی و کلیجه‌دوزی|Tailoring & outerwear
C13 4|نمدمالی|Felt making
C16 19|خراطی|Woodturning
C25 43|حدادی|Blacksmiths
C13 31|لوافی|Weaving
C 6|حکاکی|Engraving
- 28|صحافی و کتاب‌فروشی|Bookbinding & book sales
C17 1|کاغذگری|Paper making
C15 5|زین‌سازی|Saddlery
G47 15|تیرفروشی|Timber dealers
C13 4|قالی‌بافی و جاجیم‌بافی|Carpet & jajim weaving
C 4|قنداق‌سازی و غلاف‌گری|Gunstocks & sheaths
C 7|چادردوزی|Chador or tent sewing
G47 25|چینی‌فروشی و بلورفروشی|Porcelain & glassware
C15 36|سراجی و یخدان‌سازی و تکلتو‌دوزی و ترکش‌دوزی|Harnesses, cases, saddle pads & quivers
C 2|قلاب‌دوزی|Embroidery
G47 3|قلمدان‌فروشی|Pen case sellers
G47 16|گیوه‌فروشی|Giveh shoe sellers
C25 4|نعلچه‌گری|Shoe plates
C14 6|خزدوزی|Fur sewing
C16 3|خاتم‌سازی|Wood inlay
C 20|پالان‌دوزی و کپنه‌دوزی|Pack saddles & felt garments
- 1|قالب‌سازی|Moulds
C32 3|شانه‌سازی|Comb making
C24 3|ریخته‌گری|Foundries
C23 5|آینه‌سازی|Mirrors
G47 6|فرش‌فروشی|Rug dealers
C 3|روی‌سازی|Zinc work
G47 3|کلاه نمدفروشی|Felt hat sellers
C16 5|حصیربافی|Mat weaving
H52 70|انبار|Warehouses
""","The listed trades add to 3,792, one more than the stated 3,791 active shops. Bread and komaj bakers sum to 201. Combined trades stay together. Mixed sectors and ambiguous labels have no ISIC code.|جمع ردیف‌ها ۳٬۷۹۲ است، یک باب بیشتر از جمع چاپی ۳٬۷۹۱ دکان دایر. خبازی و کماجی زیر جمع ۲۰۱ باب به تفکیک آمده‌اند. ردیف‌های ترکیبی جدا نشده‌اند. فعالیت‌های چندبخشی یا مبهم کد آیسیک ندارند.",total,shops,[3791])

table('shops-1917','Taxable shops by trade|دکان‌های مشمول مالیات به تفکیک صنف',1917,244,"""
G47 400|بزازخانه|Cloth shops
G47 660|عطار|Herbalists
G 680|بقال، علاف، رزاز، میوه‌فروش|Grocers, fodder, rice & fruit sellers
I56 76|طباخ|Cookshops
C14 65|کلاه‌مال|Felt hats
C15 108|اروسی‌دوز|Slipper makers
A01 63|نعل‌بند|Farriers
C14 132|خیاط|Tailors
C25 35|نعلچی‌گر|Shoe plates
C23 72|فخار|Potters
C13 30|صباغ|Dyers
C13 16|حلاج|Cotton carders
C14 55|کلاه‌دوز|Hat sewing
G47 120|سبزی‌فروش|Greengrocers
C16 22|خراط|Woodturners
C13 78|علاقه‌بند|Silk trim makers
G47 111|خرازی‌فروش|Haberdashers
C10 74|قناد|Confectioners
K 46|صراف|Money changers
C25 73|مسگر، سفیدگر|Coppersmiths & tinners
C25 27|چیلانگر|Metalworkers
C13 5|نمدمال|Felt makers
I56 38|کله‌پز|Sheep’s head cookshops
G47 20|آجیل‌فروش|Nut sellers
C13 19|لباف|Weavers
C32 19|شماع|Candlers
C15 21|پالان‌دوز|Pack saddles
G47 30|تنباکوفروش|Tobacco sellers
G47 41|گیوه‌فروش|Giveh shoe sellers
G47 8|جوراب، تخت‌فروش|Socks & shoe soles
C15 31|ترکش‌دوز|Quiver makers
C 45|زرگر، دواتگر|Goldsmiths & metalworkers
C15 13|سراج|Harness makers
C10 38|عصار|Oil pressers
I56 416|قهوه‌خانه|Coffeehouses
C13 50|لحاف‌دوز|Quilt makers
""","The source counts only taxable trades. The listed trades sum to 3,737 against a printed 3,687. Several categories combine different trades, so these premises cannot be matched one to one with the earlier inventory.|منبع فقط اصناف مشمول مالیات را شمرده است. جمع ردیف‌ها ۳٬۷۳۷ است و در کتاب ۳٬۶۸۷ آمده است. برخی ردیف‌ها چند صنف را با هم آورده‌اند و تطبیق یک‌به‌یک با فهرست پیشین ممکن نیست.",total,shops,[3687])



districts = [['Arg','ارک'],['Dowlat','دولت'],['Hasanabad','حسن‌آباد'],['Sangalaj','سنگلج'],['Qanatabad','قنات‌آباد'],['Mohammadiyeh','محمدیه'],['Qajariyyeh','قاجاریه'],['Bazaar','بازار'],['Oudlajan','عودلاجان'],['Shahr-e Now','شهر نو']]
heads = """
# each line gives printed total(s), then districts (master/apprentice when split)
A 731/4 - 121 70 100 113 71/1 42/2 43 69 102|فلاحت|Agriculture
B 18 - 2 6 - - - 2 6 - -|استخراج معدن|Mining
- 9361/1319 131/2 849/42 178 1130/190 1272/117 1897/297 624/182 1728/308 1503/178 50|صنعت و حرفه|Industry & crafts
- 501/85 16 23/1 21/1 71/4 43/7 60/5 25/10 119/15 112/42 1|صنایع راجع به علوم|Scientific & artistic trades
H 2720/40 26 363 127 459 211 389/1 119/23 634/16 385 7|حمل و نقل|Transport
G 9918/1179 112 879/52 386/22 1219/80 1236/140 1520/177 524/112 2168/343 1819/253 55|کسب و تجارت|Trade
- 6369 136 976 382 1324 834 375 751 625 883 83|استخدام دولتی|Government employment
- 2003 19 220 98 253 169 122 54 485 581 2|مشاغل آزاد|Independent occupations
- 593 23 90 13 130 75 32 72 56 97 4|سرمایه‌داری|Capital owners
- 4540 39 561 162 575 150 115 209 390 328 11|استخدام شخصی|Private employment
- 104 3 2 10 16 26 26 - 9 2 10|متفرقه|Other
- 6402 286 775 631 1079 198 388 324 1086 943 692|اشخاص بی‌حاصل|No productive occupation (source term)
"""
women = """
- 655 - 17 1 61 58 177 116 89 135 -|حرفه و صنعت|Crafts & industry
G 33 - - - 1 4 6 - 12 10 -|کسب|Trade
- 150 2 1 5 69 29 15 1 7 21 -|مشاغل آزاد|Independent occupations
- 145 - 5 - 11 29 29 27 6 38 -|سرمایه‌دار|Capital owners
- 187 - 21 - 37 24 21 35 26 23 -|استخدام شخصی|Private employment
- 2637 30 194 25 301 228 263 5 320 393 878|اشخاص بی‌حاصل|No productive occupation (source term)
"""
def prepare_heads(raw,slug,title,pages,note):
    lines=[]
    cols=[]
    totals=[]
    district_values=[[] for x in districts]
    for line in raw.strip().splitlines():
        if line.startswith('#'):continue
        nums,fa,en=line.split('|')
        code,tot,*d=nums.split()
        assert len(d)==len(districts)
        def value(n):
            return sum(map(int,n.split('/'))) if n!='-' else None
        n=value(tot)
        master_app=tot.split('/') if '/' in tot else ['-','-']
        lines.append(f"{code} {n} {' '.join(master_app)}|{fa}|{en}")
        if '/' in tot:
            cols.extend([[en+' · master',fa+' · استاد'],[en+' · apprentice',fa+' · شاگرد']])
            totals.extend(map(int,master_app))
            for dest,val in zip(district_values,d):dest.extend((val+'/-').split('/')[:2])
        else:
            cols.append([en,fa])
            totals.append(n)
            for dest,val in zip(district_values,d):dest.append(val)
    district_lines = [f"- {' '.join(row)}|{fa}|{en}" for row,(en,fa) in zip(district_values,districts)]
    if slug=='women':
        lines=[line.replace(' - -|','|') for line in lines]
    table(slug+'-1922',title,1922,pages,'\n'.join(lines),note,
        total if slug=='women' else [*total,['Masters','استاد'],['Apprentices','شاگرد']])
    table(slug+'-districts-1922','Districts · '+title.replace('|','|محله‌ها · '),1922,pages,'\n'.join(district_lines),note,cols,people,totals,'tehran')

prepare_heads(heads,'heads','Occupations of household heads|مشاغل رؤسای خانواده','286–288',
    'Masters and apprentices are added where the source distinguishes them. The book lists women separately on the next page. Missing district entries are left blank. Some district sums disagree with the printed city totals, especially private employment.|هرجا منبع استاد و شاگرد را جدا شمرده، جمع این دو محاسبه شده است. زنان در صفحه بعد جداگانه آمده‌اند. ارقام ذکرنشده خالی‌اند. جمع برخی محله‌ها، به‌ویژه در استخدام شخصی، با جمع چاپی شهر تفاوت دارد.')
prepare_heads(women,'women','Women’s occupations|مشاغل زنان',289,
    'Separate list within the household heads chapter. The scope is narrower than the later whole-population table. Unlisted districts are blank. Some city totals differ from the district sums.|فهرست جداگانه در فصل رؤسای خانواده، با دامنه‌ای محدودتر از جدول کل جمعیت در دوره بعد. ارقام ذکرنشده خالی‌اند. برخی جمع‌های شهر با جمع محله‌ها فرق دارند.')

summary = """
A 5779 2912 2868 49 - 39 - - - 61 126|امور فلاحتی|Agriculture
- 75295 39304 35991 11071 592 364 17 13565 964 14304 34417|حرفه و صنعت|Crafts & industry
- 4927 2645 2282 680 3 358 - 550 - 1057 2279|صنایع راجع به علوم|Scientific & artistic trades
H 17731 9635 8096 1612 1 1330 - 3522 2 3172 8093|حمل و نقل|Transport
G 16064 8451 7613 2490 9 1420 21 653 - 3888 7583|تجارت و دلالی|Trade & brokerage
- 53118 28335 25783 1054 57 394 56 5342 185 11945 25385|امور کسبی|Local trades & services
- 40838 21321 19517 119 - 11128 41 817 - 9257 19476|دولتی و بلدی|State & municipal work
U99 460 246 214 15 - 139 - - - 92 214|مأمورین سیاسی و اعضای سفارت‌خانه‌ها|Diplomacy & embassies
- 43834 19157 24677 3538 882 7821 7792 414 38 7384 15965|مشاغل آزاد|Independent occupations
- 3945 1739 2216 26 152 - - 117 1298 1586 766|اشخاص بی‌حاصل|No productive occupation (source term)
"""
summary_cols=[*sex,['Owners / heads · M','رؤسا · مرد'],['Owners / heads · F','رؤسا · زن'],['Salaried · M','ماهیانه‌بگیر · مرد'],['Salaried · F','ماهیانه‌بگیر · زن'],['Apprentices / workers · M','شاگرد و کارگر · مرد'],['Apprentices / workers · F','شاگرد و کارگر · زن'],['Family · M','اعضای خانواده · مرد'],['Family · F','اعضای خانواده · زن']]
summary_note='Population associated with each occupation, including family members. Omitted cells remain blank and printed totals are preserved even when inconsistent. An additional 1,873 people (56 male, 1,817 female) had unknown means of support, bringing the printed total to 265,139.|جمعیت منتسب به هر شغل با احتساب اعضای خانواده. خانه‌های ذکرنشده خالی است و ارقام چاپی حتی در صورت ناسازگاری حفظ شده‌اند. با افزودن ۱٬۸۷۳ نفر (۵۶ مرد و ۱٬۸۱۷ زن) با وسیلهٔ ارتزاق نامعلوم، جمع چاپی به ۲۶۵٬۱۳۹ نفر می‌رسد.'
summary_note=summary_note.replace('|',' The printed female family total of 1,172,266 exceeds the city population. Subtracting the other female categories from 129,382 suggests 117,266.|')
summary_note+=' جمع چاپی زنانِ عضو خانواده، ۱٬۱۷۲٬۲۶۶ نفر، از جمعیت شهر بیشتر است. با کسر سایر گروه‌های زنان از ۱۲۹٬۳۸۲ رقم ۱۱۷٬۲۶۶ به دست می‌آید.'
table('livelihoods-1932','Livelihoods and household members|مشاغل و اعضای خانوار',1932,'411–413',summary,summary_note,summary_cols,people,[263266,133844,129382,30808,1702,22519,7927,25575,2487,53983,1172266])

def write():
    path=Path(__file__).resolve().parents[1]/'data'/'work.js'
    def js(v):
        return json.dumps(v,ensure_ascii=False,separators=(',',':'))
    path.write_text('// Generated from scripts/work.py\nwindow.sectors='+js(sectors)+';\nwindow.work=[\n'+',\n'.join(js(t) for t in data)+'\n];\n',encoding='utf8')

occupations="""
#386
A01 652 321 331|فلاح|Farmers
A01 1847 939 908|زارع و رعیت|Cultivators & tenant farmers
A01 64 30 34|اجاره‌دار|Agricultural leaseholders
A01 176 95 81|مباشرت|Farm stewards
A01 22 11 11|کتیراگیر|Tragacanth gatherers
A01 1814 923 891|باغبان|Gardeners
A01 22 9 13|دشتبان|Field wardens
A01 479 220 259|میراب|Irrigation managers
A01 314 167 147|گاودار|Cattle keepers
A01 42 22 20|چوپان|Shepherds
A01 8 6 2|گاوچران|Cattle herders
- 314 159 155|پیله‌ور|Pilehvar
#387
A01 24 9 15|شکارچی|Hunters
B 100 55 45|مهندس و متخصص معدن|Mining engineers & specialists
B 60 30 30|معدنچی|Miners
B08 115 64 51|کوه‌کن و کوه‌بر|Quarry workers
C13 143 63 80|نخ‌تاب|Thread twisters
C13 16 1 15|نخ‌ریس|Yarn spinners
C13 847 521 326|نساج|Weavers
C14 1723 843 880|جوراب‌باف|Hosiery knitters
C13 49 28 21|طناب‌باف|Rope makers
C13 41 6 35|نخ بازکن|Thread unwinders
C15 14 1 13|گیوه‌باف|Giveh weavers
C13 93 15 78|پشم‌ریس|Wool spinners
C13 734 439 295|قالی‌باف|Carpet weavers
C14 83 58 25|پیراهن کش‌باف|Knit shirts
C13 69 44 25|نمدمال|Felt makers
C13 15 9 6|عباباف|Aba weavers
C13 282 150 132|علاقه‌بند|Silk trimmings
C13 40 17 23|قلاب‌دوز|Crochet workers
#388
C13 109 63 46|یراق‌باف|Braid weavers
C13 6 1 5|گل‌دوز|Embroiderers
C13 14 7 7|ابریشم‌تاب|Silk twisters
C13 291 142 149|لواف|Fibre weavers
C16 269 134 135|حصیرباف|Mat weavers
C16 147 75 72|سبدباف|Basket makers
C13 60 30 30|موتاب|Hair spinners
C32 78 43 35|ماهوت پاک‌کن ساز|Clothes brush makers
C13 24 1 23|پیچه‌باف|Veil weavers
C13 5 2 3|موچاف|Hair weavers
C15 493 222 271|دباغ|Tanners
C15 24 12 12|پوست‌تراش|Hide scrapers
C15 32 15 17|چرم‌ساز|Leather makers
C15 747 376 371|سراج|Harness makers
C15 46 25 21|ترکش‌دوز و زین‌دوز و زین و برگ‌ساز|Quivers & saddlery
C 125 52 73|صندوق‌ساز|Chest makers
C15 9 5 4|کیسه‌دوز|Bag makers
C32 4 2 2|شلاق‌ساز|Whip makers
C15 124 73 51|پالان‌دوز|Pack saddles
C 176 89 87|زهتاب|Gut string makers
C32 15 9 6|غربال‌باف|Sieve weavers
- 12 5 7|خامه‌ساز|Khameh makers
#389
C16 117 52 65|خراط|Woodturners
- 5085 2676 2409|نجار|Carpenters
C16 176 84 92|اره‌کش|Sawyers
C16 50 30 20|قالب‌تراش|Wooden last makers
C 33 22 11|پاشنه‌ساز|Heel makers
C32 23 11 12|تارساز|Tar makers
C16 93 50 43|قاب‌ساز|Frame makers
C30 44 26 18|گاری‌ساز|Cart makers
C16 54 31 23|بشکه‌ساز|Barrel makers
C25 1843 989 854|آهنگر|Blacksmiths
C30 127 67 60|درشکه‌ساز|Carriage makers
C30 127 67 60|دوچرخه‌ساز|Bicycle makers
C 232 129 113|چرخ‌ساز|Wheel makers
C28 57 26 31|تلمبه‌ساز|Pump makers
C25 76 42 34|نعلچه‌گر|Shoe plate makers
A01 41 21 20|نعل‌بند|Farriers
C24 459 245 214|آهن‌ساز|Iron makers
C25 234 125 186|سیخ و سه‌پایه و غیره‌ساز|Skewers & trivets
C25 431 245 186|حلبی‌ساز|Tinsmiths
C25 121 58 48|اسلحه‌ساز|Arms makers
C25 106 58 48|چاقوساز|Knife makers
C25 160 81 79|قفل‌ساز|Lock makers
C25 33 18 15|لولاساز|Hinge makers
C25 846 442 404|کارگران آهنگری قورخانه|Arsenal smiths
C25 117 60 57|فلزتراش|Metal turners
C25 5 3 2|اره‌ساز|Saw makers
C32 11 7 4|نقره‌ساز|Silversmiths
C25 20 13 7|ورشوساز|Nickel silver workers
#390
C32 15 10 5|نشان‌ساز|Insignia makers
C24 230 120 110|ریخته‌گر|Foundry workers
C24 17 8 9|روی‌ساز|Zinc workers
C25 356 195 161|دواتگر|Metalware makers
F43 46 24 22|لوله‌کش|Plumbers
C25 479 259 220|مسگر|Coppersmiths
C25 16 10 6|چرخ‌کار|Lathe operators
C25 271 137 134|سفیدگر|Tinners
C25 7 4 3|ساچمه‌ریز|Shot casters
C25 21 11 10|سوهان‌کار|Metal filers
C23 28 12 16|بلورساز|Crystal makers
C23 25 14 11|آینه‌ساز|Mirror makers
C23 131 71 60|شیشه‌گر|Glassworkers
C23 1064 510 554|کوره‌پز|Kiln workers
C23 218 118 100|ظروف سفالی‌پز|Potters
C23 161 88 73|کاشی‌پز|Tile makers
C 39 23 16|سرچپق‌ساز|Pipe bowl makers
C23 8 4 4|چینی‌ساز|Porcelain makers
C23 16 10 6|تنورساز|Bread oven makers
C20 46 16 30|تیزاب‌گر|Acid makers
C 17 7 10|میناساز|Enamel workers
C21 174 83 91|دواساز|Medicine makers
C20 15 7 8|باروت‌کوب|Gunpowder makers
C25 25 13 12|فشنگ‌ساز|Cartridge makers

#391
C13 307 170 137|رنگرزی|Dyers
G45 16 8 8|رنگرزی اتومبیل|Vehicle painters
C13 35 18 17|صباغی|Textile dyeing
C10 314 150 164|عصار|Oil pressers
C20 337 142 195|صابون‌پز|Soap makers
C32 73 39 34|شماع|Candle makers
C20 39 28 11|عطرگیر و گلاب‌گیر|Perfume & rosewater distillers
C 45 26 19|عرق بیدمشک‌گیر|Willow distillers
- 457 279 178|شیرکچی|Shirkachi
C11 55 25 30|آب‌جوساز|Brewers
C20 80 43 37|رزین‌ساز|Resin makers
- 24 10 14|خاک‌شور|Earth washers
C20 48 18 30|سریشم‌پز|Glue makers
C10 15 8 7|نشاسته‌گر|Starch makers
C 32 19 13|تریاک‌مال|Opium processors
- 4 2 2|پوست انارگیر|Pomegranate peel workers
C10 399 173 226|سلاخ|Slaughterers
G47 1694 875 819|قصاب|Butchers
C10 42 18 24|پوست‌کن|Skinners
#392
C10 377 178 199|آسیابان|Millers
C10 5501 2734 2767|نانوا|Bakers
C10 24 16 8|سوخاری‌پز|Rusk makers
C10 320 165 155|ماست‌بند|Yogurt makers
C10 86 41 45|کره‌ساز|Butter makers
C10 65 31 34|کشک‌ساب|Kashk grinders
C11 56 33 23|لیمونادساز|Lemonade makers
C10 1124 583 541|قناد|Confectioners
C10 97 57 40|حلواپز|Halva makers
C10 63 45 18|کارگران کارخانه قند|Sugar factory workers
C10 49 33 16|شیره‌پز|Syrup makers
A01 484 220 264|بوجار|Grain cleaners
C10 7 4 3|نمک‌سا|Salt grinders
- 166 84 82|یخچالی|Icehouse workers
C10 7 3 4|آرد برنج‌کوب|Rice flour millers
C10 28 14 14|ادویه‌کوب|Spice grinders
C10 5 4 1|قهوه‌ساز|Coffee makers
C14 869 503 366|کلاه‌دوز|Hat sewers
C14 348 155 193|کلاه‌مال|Felt hat makers
#393
C14 5581 3746 2835|خیاط|Tailors
C14 20 11 9|عبادوز|Aba tailors
C13 18 6 12|زردوز|Gold embroiderers
C14 285 147 138|پیراهن‌دوز|Shirt makers
C14 46 22 24|خزدوز|Fur tailors
S95 132 66 66|رفوگر|Menders
S96 381 186 195|اتوکش|Ironers
S96 830 172 658|رخت‌شوی|Laundry workers
S96 38 13 25|لباس‌شوی|Clothes washers
C13 41 19 22|قدک‌ساز|Cotton cloth makers
C32 31 17 14|تکمه‌ساز|Button makers
C15 3825 2021 1804|کفاشی|Shoemakers
C15 30 15 15|گیوه و ملکی‌ساز|Giveh & maleki makers
C15 180 104 76|تخت گیوه‌کش|Giveh sole makers
C15 53 26 27|چکمه‌دوز|Bootmakers
S95 1678 921 757|پینه‌دوز|Cobblers
S96 124 66 58|واکسی|Shoe shiners
S96 2140 1153 987|سلمانی|Barbers
S96 3479 1298 2181|حمامی|Bathhouse workers
S96 231 190 41|تون‌تاب|Bath furnace attendants
S96 31 9 22|مشاطه|Beauticians
C20 14 7 7|سفیداب‌ساز|Cosmetic powder makers
C32 18 10 8|چترساز|Umbrella makers
#394
C32 27 18 9|عصاساز|Walking stick makers
C31 198 115 83|مبل‌ساز|Furniture makers
C13 34 15 19|پرده‌دوز|Curtain makers
C 92 53 39|چادردوز|Chador or tent sewers
C13 548 297 251|لحاف‌دوز|Quilt makers
C13 138 73 65|حلاج|Cotton carders
C32 57 32 25|پیانو و سایر آلات موسیقی‌ساز|Instrument makers
C 59 2 27|چراغ‌ساز|Lamp makers
C 30 18 12|سماورساز|Samovar makers
S95 50 24 26|چینی‌بندزن|China menders
S96 11 7 4|قالی‌شوی|Carpet cleaners
C32 44 19 25|دایره‌ساز|Frame drum makers
M71 90 48 42|مهندسی ساختمان|Building engineers
M71 687 360 327|معمار|Architects
F 10297 5166 5133|بنا|Builders
F 22 12 10|چینه‌کش|Earth wall builders
C23 244 150 94|خشت‌مال|Mud brick makers
F 4670 3070 1600|عمله|Construction labourers
C23 385 244 141|گچ‌کوب|Gypsum grinders
C23 31 18 13|سمنت‌ساز|Cement workers
C23 836 477 359|حجار|Stonecutters
C23 502 226 276|شیشه‌بر|Glass cutters
C23 365 192 173|آهک‌کوب|Lime crushers
F43 52 30 22|توال‌کوب|Ceiling lathers
F43 376 193 183|نقاش ساختمانی|House painters
F 623 336 287|مقنی|Qanat diggers
#395
C18 88 47 41|گراورساز|Printing engravers
C18 1019 523 496|مطبعه‌چی|Printers
R90 12 5 7|مذهب|Illuminators
C18 438 272 166|صحاف|Bookbinders
C17 64 37 27|مقواساز و جعبه‌ساز|Cardboard & box makers
M74 292 176 116|عکاس|Photographers
R90 11 7 4|مجسمه‌ساز|Sculptors
R90 727 366 361|نقاش|Painters
M74 25 15 10|طراح|Designers
C32 16 9 7|خامه‌ساز|Pen makers
C16 32 16 16|منبت‌کار|Woodcarvers
- 389 202 187|ساعت‌ساز|Watchmakers
C32 114 69 45|جواهرساز|Jewellers
C32 835 445 390|زرگر|Goldsmiths
C 8 3 5|زرکوب|Gold beaters
C 125 64 61|حکاک|Engravers
C25 14 6 8|قلم‌زن|Metal engravers
#396
C32 10 6 4|عروسک‌ساز|Doll makers
- 6 4 2|عتیقه‌ساز|Antique makers
J61 339 181 158|تلفنچی|Telephone operators
D35 341 179 162|کارگران برق|Electricity workers
- 22 13 9|مهندسین برق|Electrical engineers
C29 40 19 21|کروک‌دوز اتومبیل|Car hood makers
G45 1479 784 695|مکانیکچی اتومبیل|Car mechanics
C33 103 60 43|مکانیکچی هواپیما|Aircraft mechanics
H51 42 24 18|شوفر هواپیما|Pilots
H49 4167 2214 1953|شوفر اتومبیل|Motor drivers
H49 195 108 87|ماشین‌چی خط آهن|Locomotive drivers
- 162 84 78|اوراق‌چی|Vehicle breakers
- 750 382 368|گاراژدار|Garage operators
- 111 59 52|صاحبان اتومبیل کرایه|Hire car owners
H49 2507 1191 1316|درشکه‌چی|Carriage drivers
H49 1149 601 548|گاری‌چی و سورچی|Cart drivers & coachmen
- 674 538 136|مهتر|Grooms
#397
H49 101 43 58|صاحبان درشکه کرایه|Hire carriage owners
H49 31 16 15|ساربان|Camel drivers
H49 503 260 243|مکاری|Pack animal carriers
H49 - 135 88|خرکچی|Donkey drivers
H49 123 69 54|یخ‌کش|Ice carriers
H49 64 30 34|خاک‌کش|Earth carriers
H49 155 81 74|خاک روبه‌کش|Refuse carriers
H49 65 56 9|سوخت‌کش|Fuel carriers
H52 4823 2734 2089|حمال|Porters
H52 263 146 117|طبق‌کش|Tray carriers
K64 1515 769 746|اعضای بانکی|Bank employees
K64 61 38 23|اعضای مؤسسات رهنی|Mortgage institution staff
K 33 19 14|تجارت صرافی|Money exchange trade
K 281 145 136|صرافی|Money changers
G 1808 905 903|تجارت امتعه مخلوط خارجه|Foreign mixed goods
G 1334 668 666|تجارت امتعه مخلوط داخله|Domestic mixed goods
G 1397 812 585|تجارت اجناس ذرعی|Fabric by length

#398
G 674 384 290|تجارت اجناس سقط|Sundries trade
G 308 202 106|تجارت نفت و بنزین|Petroleum & petrol trade
G 101 56 45|تجارت دوا و جوهریات|Drugs & essences trade
G 225 138 87|تجارت اجناس ارزاقی|Provisions trade
G 134 79 55|تجارت پوست و چرم (۱)|Hides & leather trade (1)
G 346 196 150|تجارت پوست و چرم (۲)|Hides & leather trade (2)
G 196 113 83|تجارت اجناس دخانیه|Tobacco trade
G 40 22 18|تجارت شیشه و بلورآلات|Glass & crystal trade
G 32 18 14|تجارت آهن و فلزات|Iron & metals trade
G 67 35 32|تجارت گیوه|Giveh trade
G 527 310 217|تجارت جوراب و اجناس کشباف|Knitwear trade
G 56 26 30|تجارت فرش و قالی|Rug trade
G 263 154 109|تجارت ماشین‌آلات دستی|Hand tools trade
G 25 14 11|تجارت اجناس خرازی|Haberdashery trade
G 160 92 68|تجارت اجناس عتیقه|Antique trade
G45 160 92 68|تجارت اتومبیل و آلات یدکی آن|Cars & spares trade
G 70 31 39|تجارت رزین و لاستیک|Resin & rubber trade
G 73 37 36|تجارت مواد دهنی|Oil & fats trade
G 99 53 46|تجارت خشکبار|Dried fruit trade
G 26 12 14|تجارت کتیرا|Tragacanth trade
G 12 6 6|تجارت ابریشم|Silk trade
G 39 20 19|تجارت اجناس لوافی|Woven goods trade
G 21 10 11|تجارت متقال و کرباس|Cotton cloth trade
G 60 36 24|تجارت پنبه|Cotton trade
G 21 11 10|تجارت صابون|Soap trade
G 17 10 7|تجارت تریاک|Opium trade
G 12 6 6|تجارت ظروف لعابی و فلزی|Enamel & metalware trade
G 19 12 7|تجارت روده|Casings trade
#399
G 15 8 7|تجارت مبل و اثاثیه|Furniture trade
G 13 7 6|تجارت ذغال‌سنگ|Coal trade
G 45 28 17|تجارت کاغذ|Paper trade
G 6 2 4|تجارت فیلم و لوازم عکاسی|Photography goods trade
G 1265 696 569|تجارت اجناس متفرقه|Other goods trade
K66 132 66 66|دلال بروات صرافی|Exchange bill brokers
G46 361 180 181|دلال اجناس ذرعی|Textile brokers
G46 402 183 219|دلال سقط|Sundries brokers
L68 664 315 349|دلال ملک|Property brokers
G46 84 38 46|دلال اجناس دخانیه|Tobacco brokers
G46 21 8 13|دلال نفت و بنزین|Fuel brokers
G46 346 170 176|دلال اجناس ارزاقی|Provisions brokers
G46 18 7 11|دلال عتیقه|Antique brokers
G46 496 239 257|دلال فرش و قالی|Rug brokers
G46 225 101 124|دلال چهارپایان|Livestock brokers
G46 1232 236 596|دلال اجناس تجارتی مخلوط|Mixed goods brokers
G46 47 23 24|دلال جواهر|Jewellery brokers
G46 27 14 13|دلال کاغذ|Paper brokers
G46 134 67 67|دلال اجناس خرازی|Haberdashery brokers
- 6 2 4|دلال مسکوکات|Coin brokers
G46 96 47 49|دلال دواجات|Medicine brokers
- 109 54 55|دلال گاراژ|Garage brokers
G46 257 122 135|دلال اجناس متفرقه|Other brokers
#400
G47 254 140 114|پوست‌فروش|Hides
G47 168 82 86|چرم‌فروش|Leather
G47 862 435 427|دوخته‌فروش|Ready-made clothing
G47 258 126 132|لباس دوره‌فروش|Itinerant clothes sellers
G47 107 58 49|پیراهن‌فروش|Shirts
G47 66 28 38|جوراب‌فروش|Socks
G47 78 42 36|چهارقد و حوله‌فروش|Headscarves & towels
G47 35 13 22|کلاه‌فروش|Hats
G47 327 164 163|گیوه‌فروش|Giveh
G47 21 10 11|گالش‌فروش|Galoshes
G47 53 21 32|کفش‌فروش|Shoes
G47 22 11 11|عبافروش|Aba robes
G47 15 6 9|کف‌فروش|Soles
G47 345 198 147|ماهوت‌فروش|Broadcloth
G47 56 32 24|حریرفروش|Silk fabric
G47 2456 1336 1120|بزاز|Drapers
G47 20 8 12|شال‌فروش|Shawls
G47 13 6 7|کرباس و متقال‌فروش|Calico
G47 254 123 131|گونی و جوال‌فروش|Sacks & bags
G47 1045 548 497|دوافروش|Medicines
G47 2507 1240 1267|عطار|Herbs & spices
G47 26 14 12|عطرفروش|Perfume
G47 503 292 211|صابون‌فروش|Soap
#401
G46 452 254 198|بنکدار|Grain wholesalers
G47 795 474 321|رزاز|Rice dealers
G47 4990 2606 2384|بقال|Grocers
G47 72 34 38|برنج‌فروش|Rice sellers
G47 691 399 292|آجیل‌فروش|Nuts
G47 80 42 38|خشکه‌بارفروش|Dried fruit
G47 52 23 29|تخمه‌فروش|Seeds
G47 1313 690 623|سقط‌فروش|Sundries
G47 53 31 22|رنگ‌فروش|Paints
G47 748 390 358|سبزی‌فروش|Greengrocers
G47 272 146 126|تره‌بارفروش|Vegetables
G47 1446 741 705|میوه‌فروش|Fruit
G47 197 102 95|گردوفروش|Walnuts
G47 66 29 37|کره و روغن‌فروش|Butter & oils
G47 388 194 194|شیرفروش|Milk
G46 242 115 127|چوبدار|Livestock dealers
G46 246 122 124|گوسفندفروش|Sheep
#402
G47 240 111 129|مرغ‌فروش|Poultry
G47 214 154 60|تخم‌مرغ‌فروش|Eggs
G47 41 21 20|کبوترفروش|Pigeons
G47 1296 668 628|مشروب‌فروش|Beverages
G47 138 64 74|لیمونادفروش|Lemonade
G47 76 45 31|دوغ و شربت‌فروش|Doogh & sherbet
G47 116 35 51|بستنی‌فروش|Ice cream
G47 29 20 9|چای دارچین‌فروش|Cinnamon tea
G47 2 2 -|آب زرشک‌فروش|Barberry juice
G47 44 25 19|آب‌فروش|Water
G47 13 6 7|شیر قهوه و کاکائوفروش|Milk, coffee & cocoa
G47 21 9 12|شیره‌فروش|Syrup
G47 91 53 38|حلویات|Sweets
G47 36 24 12|نان قندی|Sweet bread
G47 55 37 18|نان‌فروش|Bread
G47 9 4 5|نمک‌فروش|Salt
G47 47 18 29|سرکه‌فروش|Vinegar
I56 264 133 131|جگرکی|Liver grills
I56 154 75 79|فرنی‌پز|Rice pudding cooks
I56 1187 553 634|آش‌پز|Soup cooks
I56 377 185 192|کله‌پز|Sheep’s head cooks
I56 6 4 2|دیزی‌پز|Dizi cooks
I56 202 106 96|سیراب‌فروش|Tripe
I56 535 272 263|کبابی|Kebab cooks
I56 128 62 66|لبوفروش|Cooked beet sellers
I56 52 31 21|طبخ متفرقه|Other cooking
#403
I55 786 423 363|مهمان‌خانه‌دار|Innkeepers
I56 254 130 124|رستوران‌چی|Restaurant keepers
I56 310 178 132|کافه‌چی|Café keepers
I56 3777 2201 1576|قهوه‌چی|Coffeehouse keepers
- 21 12 9|شیره‌خانه‌دار|Shireh house keepers
- 140 62 78|شیرکچی‌خانه‌دار|Shirkachi house keepers
I56 137 62 75|خوراک‌پز|Food cooks
I56 476 240 236|چلوکبابی|Chelow kebab cooks
I56 379 175 204|چلویی|Rice cooks
I56 732 404 328|طباخ|Cookshops
I55 289 140 149|کاروانسرادار|Caravanserai keepers
I55 77 34 35|مسافرخانه‌دار|Guesthouse keepers
G 1109 556 553|بارفروش|Produce dealers
G 1752 783 969|علاف|Fodder dealers
G47 32 14 18|هیزم‌فروش|Firewood
G47 33 16 17|ذغال چوب‌فروش|Charcoal
G47 111 64 47|ذغال سنگ‌فروش|Coal
G47 326 181 145|نفت و بنزین‌فروش|Fuel & petrol
- 2372 1319 1053|سیگاری|Cigarette trade
G47 492 14 7|توتون‌فروش|Tobacco
C12 75 45 47|توتون‌بر|Tobacco cutting
C12 25 13 12|تنباکوسای|Tobacco grinding
G47 74 40 34|تریاک‌فروش|Opium
#404
G47 1722 904 818|خرازی|Haberdashery
G47 470 262 208|خرده‌فروش|General retail
G47 414 210 204|بلورفروش|Glassware
G47 64 29 35|لوله و استکان‌فروش|Tubes & tea glasses
G47 81 44 37|بدل چینی‌فروش|Imitation china
N77 48 25 23|ظرف کرایه‌بده|Dish hire
G47 197 92 105|عتیقه‌فروش|Antiques
G47 193 115 78|جواهرفروش|Jewellery
G47 52 28 24|مهر و تسبیح و غیره فروش|Prayer beads & tablets
G47 75 40 35|عینک‌فروش|Eyewear
G47 744 416 328|فرش‌فروش|Rugs
G47 1547 787 760|سمسار|Second-hand dealers
G47 48 21 27|لحاف‌فروش|Quilts
G47 65 38 27|ساعت‌فروش|Watches
G47 25 13 12|ورشو‌فروش|Nickel silver
G47 32 8 24|مس‌فروش|Copper
G47 33 17 16|مبل‌فروش|Furniture
G47 9 3 6|قاشق‌فروش|Spoons
G47 19 10 9|جاروب‌فروش|Brooms
G47 24 15 9|لوازم چراغ برق‌فروش|Electric lighting supplies
G47 19 8 11|پرده‌فروش|Curtains
- 27 17 10|حراجی|Auction sales
G47 20 10 10|امانت‌فروش|Consignment sales
G47 27 12 15|ظروف لعابی‌فروش|Enamelware
G47 7 3 4|نمدفروش|Felt
#405
G 111 49 62|تیرفروش|Beams
G 36 17 19|میخ‌فروش|Nails
G 46 21 25|آهن‌فروش|Iron
G 264 128 136|چوب و تخته‌فروش|Lumber
G 61 30 31|لولافروش|Hinges
G47 416 240 176|کتاب‌فروش|Books
G47 192 105 87|روزنامه‌فروش|Newspapers
G47 153 86 67|لوازم التحریرفروش|Stationery
G47 33 19 14|کارت پستال‌فروش|Postcards
G47 155 89 66|کاغذفروش|Paper
G47 33 16 17|تمبرفروش|Stamps
K 23 12 11|صراف دوره‌گرد|Itinerant money changers
G47 234 133 101|بزاز دوره‌گرد|Itinerant drapers
G47 54 28 26|نفت‌فروش دوره‌گرد|Itinerant fuel sellers
G47 55 23 32|توتون‌فروش دوره‌گرد|Itinerant tobacco sellers
G47 1725 850 875|دست‌فروش|Hawkers
G47 676 351 325|طواف خشکه‌بار و میوه|Fruit hawkers
G47 476 255 221|طواف سبزیجات|Vegetable hawkers
S96 183 98 85|سلمانی دوره‌گرد|Itinerant barbers
G47 90 52 38|حلویات‌فروش دوره‌گرد|Sweets hawkers
- 585 304 281|هیزم‌شکن|Woodcutters
G47 123 64 59|یخ‌فروش|Ice hawkers
G47 15 10 5|سوزن سنجاقی|Needles & pins
G47 58 30 28|کاسه‌بشقابی|Crockery hawkers
G47 44 27 17|سیگار و کبریت‌فروش|Cigarettes & matches
G47 61 26 35|گل‌فروش|Flowers

#406
G47 22 13 9|سه‌پایه و آتش‌گردان و غیره فروش|Trivets & fire tools
M74 15 9 6|عکاسی دوره|Itinerant photographers
G47 26 12 14|کفش‌فروش دوره‌گرد|Itinerant shoe sellers
G47 9 4 5|زالوفروش|Leech sellers
- 34 21 13|کوت‌کش|Kut-kesh
G47 19 10 9|اسلحه‌فروش|Arms dealers
- 64 41 23|قپان‌دار|Weighers
G47 15 11 4|عصافروش|Walking sticks
G47 235 105 130|کهنه‌فروش|Second-hand goods
G47 17 7 10|تخم گل‌فروش|Flower seeds
G 20 9 11|پنبه‌فروش|Cotton
A01 33 18 15|پنبه‌پاک‌کن|Cotton ginners
G 15 10 5|پشم‌فروش|Wool
- 50 30 20|چراغ‌چی|Lamp attendants
F43 71 34 37|حفاری|Excavation
G 16 6 10|روده‌فروش|Casings
G 16 8 8|رزین و لاستیک کهنه‌فروش|Used rubber & resin
- 57 14 43|کتیرا پاک‌کن|Tragacanth cleaners
G47 6 3 3|یراق‌فروش|Trimmings
- 9 6 3|نی‌ساز و نی‌زن|Flute makers & players
R93 71 35 36|زورخانه‌چی|Traditional gym attendants
S96 56 28 28|رمال|Fortune tellers
- 113 54 59|دعانویس|Charm writers
- 43 29 14|لوطی|Luti
R93 11 5 6|شهرفرنگی|Peep show operators
R90 10 4 6|نقال|Storytellers
#407
- 164 96 68|کاسب نامعلوم|Unspecified trades
O84 3732 1659 2073|صاحب‌منصبان نظام|Military officers
O84 3853 2506 1347|افراد نظام|Military personnel
O84 314 169 145|صاحب‌منصبان پلیس|Police officers
O84 2742 1418 1324|افراد پلیس|Police personnel
O84 73 35 38|صاحب‌منصبان امنیه|Gendarmerie officers
O84 337 165 172|افراد امنیه|Gendarmerie personnel
O84 136 56 80|وزرای عظام|Ministers
O84 409 234 175|وکلای مجلس شورای ملی|National assembly deputies
O84 26169 13285 12884|مستخدمین ادارات دولتی|Government office staff
O84 1512 796 716|مستخدمین بلدی|Municipal staff
O84 361 186 175|گارد|Guards
O84 1075 751 324|احتساب و مأمورین نقلیه|Municipal inspectors & transport officers
O84 125 61 64|مأمورین اطفائیه|Firefighters
#408
U99 11 5 6|وزرای مختار|Ministers plenipotentiary
U99 35 17 18|سفرا و قنسول‌ها|Ambassadors & consuls
U99 179 98 81|اعضای تبعهٔ خارجی|Foreign embassy personnel
U99 23 126 109|مستخدمین ایرانی در سفارت‌خانه‌ها|Iranian embassy employees
S94 621 284 337|اهل علم|Religious scholars
S94 222 105 117|نماز|Prayer leaders
P85 71 35 36|مدرس|Religious teachers
- 374 267 107|طلبه|Seminary students
M69 256 136 120|صاحب محضر رسمی|Notaries
S94 415 204 211|واعظ|Preachers
S94 1369 656 713|روضه‌خوان|Religious reciters
S94 95 45 50|مداح|Devotional singers
S94 52 9 43|کشیش|Christian clergy
S94 27 15 12|ملای کلیمی|Jewish clergy
S94 7 3 4|ملای زردشتی|Zoroastrian clergy
#409
S94 10 8 2|روضه‌خوان کلیمی|Jewish reciters
Q86 2162 1062 1100|طبیب|Physicians
- 281 156 125|دندان‌ساز|Dental practitioners
M75 63 34 29|بیطار|Veterinarians
Q86 156 48 108|پرستاران مریض‌خانه‌ها|Hospital nurses
Q86 129 20 109|قابله|Midwives
Q86 3 1 2|شکسته‌بند|Bonesetters
M69 1279 596 683|وکیل عدلیه|Lawyers
P85 416 186 230|مدیران مدارس|School directors
P85 90 39 51|مکتب‌دار|Maktab instructors
P85 3824 1628 2196|معلم|Teachers
J58 252 107 145|جریده‌نگار|Newspaper writers
J58 24 11 13|نمایندگان جراید و مخبرین آن‌ها|Press representatives & reporters
J59 105 62 43|کارگران مؤسسات سینما|Cinema staff
P85 266 125 141|معلم موسیقی|Music teachers
- 1118 795 323|محصل|Students
- 122 57 65|محرر|Scribes
- 444 220 224|میرزا|Clerks
N82 130 69 61|کاغذنویس|Letter writers
S94 73 41 32|قاری|Quran reciters
S94 15 6 9|نماز میت‌خوان|Funeral prayer leaders
S96 37 17 20|غسال|Ritual washers
S96 23 9 14|قبرکن|Gravediggers
S94 21 12 9|مسئله‌گو|Religious instructors
#410
- 55 36 19|متولی|Trustees
- 6 5 1|لوله هنگ‌دار|Water jug attendants
R90 47 9 38|آرتیست و آکتور|Actors & performers
R90 29 6 23|ساززن، آوازه‌خوان|Musicians & singers
R90 235 126 109|مطرب|Entertainers
R93 26 16 10|بیلیاردچی|Billiard attendants
R93 21 11 10|مرشد زورخانه|Traditional gym masters
- 6098 2820 3278|ملاک|Landowners
K64 114 46 68|پول تنزیل‌بده|Money lenders
- 20319 7905 12414|استخدام شخصی|Private employment
T97 149 12 137|دایه|Wet nurses
- 233 138 95|سرایدار|Caretakers
- 534 310 224|دالان‌دار|Door attendants
- 287 129 158|خادم مستخدم|Servants
- 753 340 413|فراش|Attendants
- 173 84 89|خارکن|Thorn gatherers
- 147 64 83|سوخت جمع‌کن|Fuel collectors
- 281 216 65|مسکین|Destitute people
- 151 98 53|مجنون|Mental illness (source category)
#411
- 705 666 39|محبوس|People in custody
- 273 185 88|مریض|People recorded as ill
- 345 251 94|ایتام|Orphans
- 38 16 22|اطفال رضیع|Infants
- 1317 36 1281|معروفه|Sex workers (source category)
- 100 33 67|دلال محبت|Intimacy brokers
- 159 15 144|خانه‌دار|Housekeepers
- 17 2 15|دلال عقد و نکاح|Marriage brokers
- 526 193 333|سقا و سائل|Water carriers & alms seekers
- 33 18 15|درویش|Dervishes
"""
occ=table('occupations-1932','Population by occupation|جمعیت به تفکیک شغل',1932,'386–411',occupations,
    'These counts include family members, as the summary on pp. 411–413 shows. ISIC groups are approximate readings of historical activities. Some entries describe status. Both hides and leather rows on p. 398 are retained. Printed totals sometimes differ from the male and female counts.|طبق خلاصهٔ صفحات ۴۱۱ تا ۴۱۳، این ارقام اعضای خانواده را نیز در بر می‌گیرند. گروه‌بندی آیسیک تقریبی است و برخی ردیف‌ها وضعیت فرد را وصف می‌کنند. هر دو ردیف تجارت پوست و چرم در صفحهٔ ۳۹۸ حفظ شده‌اند. گاهی جمع چاپی با ارقام مردان و زنان نمی‌خواند.')
occ['sourcePages']=[]
for line in occupations.strip().splitlines():
    if line.startswith('#'): page=int(line[1:])
    elif line: occ['sourcePages'].append(page)


# Primary establishment count, separate half units, thirds, extra factories, branches and looms.
# The source's repeated silk braiding and oil pressing categories are retained.
premises = """
#378
C13 64|نساجی|Weaving
C14 70|جوراب‌بافی|Hosiery
C13 1|کارخانه پشم پاک‌کنی|Wool cleaning factory
C13 6|پشم‌تابی|Wool spinning
C14 23|کلاه‌مالی|Felt hats
C13 - - - - - 61|قالی‌بافی بیرون از خانه|Carpet weaving outside homes
C13 9|نمدمالی|Felt making
C13 44|علاقه‌بندی|Silk trims
C13 6|قلاب‌دوزی|Crochet
C13 15|یراق‌بافی (۱)|Braid weaving (1)
C13 52|لوافی|Fibre weaving
C16 18|حصیربافی|Mat weaving
C15 15|دباغی|Tanning
C15 45 2|سراجی|Harness making
C20 3|سریشم‌پزی|Glue making
C 50|صندوق‌سازی|Chest making
C15 21|پالان‌دوزی|Pack saddles
C 7|زهتابی|Gut strings
- 616 - - 2|نجاری|Carpentry
C16 25|خراطی|Woodturning
C32 18 1|تارسازی|Tar making
S95 4|چترسازی (تعمیر)|Umbrella repair
C10 3|عصارسازی|Oil press works
C32 12|غربال‌بافی|Sieve weaving
- 22|مکانیکچی برق|Electrical mechanics
G45 19|اتومبیل‌سازی (تعمیر)|Car repair
- 5|چرخ‌سازی (تعمیر)|Wheel repair
S95 78|دوچرخه‌سازی (تعمیر)|Bicycle repair
C30 24|درشکه و کالسکه‌سازی|Carriages
C25 210|آهنگری|Blacksmiths
C25 23|نعلچه‌گری|Shoe plates
A01 50 8|نعل‌بندی|Farriers
C24 72|آهن‌سازی|Iron making
C25 20|آهن‌تراشی|Iron turning
C25 172 4|حلبی‌سازی|Tinsmiths
C25 12|اسلحه‌سازی|Arms
C25 12|چاقوسازی|Knives
C25 13 8|قفل‌سازی|Locks
C24 55|ریخته‌گری|Foundries
C25 11 5|چرخ‌کاری|Lathe work
C 7 4|نقره‌سازی و میناکاری|Silverwork & enamel
C25 83 7|دواتگری|Metalware
C25 89|مسگری|Coppersmiths
C25 54|سفیدگری|Tinners
C23 9|آینه‌سازی|Mirrors
#379
C23 33|شیشه‌بری|Glass cutting
C23 13 - - 1|کاشی‌پزی|Tiles
C23 6|شیشه‌گری|Glassmaking
G47 57 3|اجناس فخاری‌فروشی|Pottery sales
C 4|سرچپق و قلیان‌سازی|Pipe bowls & hookahs
C13 50 1|رنگرزی پارچه|Textile dyeing
G45 2|رنگرزی اتومبیل|Car painting
- 14|رزین‌سازی (تعمیر)|Rubber repair
C10 9|عصاری|Oil pressing
C20 10 - - 2|صابون‌پزی|Soap making
C20 3|گلاب‌گیری|Rosewater distilling
G47 264|قصابی|Butchers
C10 293|خبازی|Bakeries
C10 18|ماست‌بندی|Yogurt making
C10 10|کشک‌سابی|Kashk grinding
C10 8|کره‌سازی|Butter making
C11 9|لیمونادسازی|Lemonade
C10 114|قنادی|Confectionery
C14 148|کلاه‌دوزی|Hat sewing
C14 - 3|عبادوزی|Aba sewing
C14 497 3|خیاطی|Tailors
S95 13|رفوگری|Mending
C14 23|پیراهن‌دوزی|Shirt making
S96 57|اتوکشی|Ironing
C15 280|کفش‌دوزی|Shoemaking
C15 21|گیوه‌بافی|Giveh weaving
C15 11|تخته‌کشی|Sole making
S95 375 1|پینه‌دوزی|Cobblers
- 39|کهنه‌چینی|Rag collection
S96 324|سلمانی|Barbers
S96 237|حمام‌های عمومی و نمره|Public & private-room baths
C31 23 1|مبل‌سازی|Furniture
C 12|چادردوزی|Chador or tent sewing
C13 85|لحاف‌دوزی|Quilt making
C13 10|حلاجی|Cotton carding
C16 11|خاتم‌سازی|Wood inlay
S95 3|پیانوسازی (تعمیر)|Piano repair
C 19|چراغ‌سازی|Lamps
S95 3|چینی‌بندزنی|China repair
C23 23|گچ‌کوبی|Gypsum grinding
C23 40|حجاری|Stone cutting
C18 27|مطبعه|Printing
C18 42|صحافی|Bookbinding
M74 43|عکاسی|Photography
R90 34|نقاشی|Painting
- 5|تابلوسازی|Sign making
- 22 66|ساعت‌سازی|Watchmaking
C32 26 38|زرگری|Goldsmiths
C32 11|جواهرسازی|Jewellery making
C 8|حکاکی|Engraving
C10 7|آسیاب آرد (خارج شهر)|Flour mills outside city
C23 3|آسیاب گچ‌کوبی|Gypsum mills
C30 1|ارابه‌سازی|Wagons
C25 2|سه‌پایه و سیخ و غیره‌سازی|Trivets & skewers
C10 2|آرد برنج‌کوبی|Rice flour mills
C20 1|باروت‌کوبی|Gunpowder
C16 4|بشکه‌سازی|Barrel making
C23 1|کارخانه بلورتراشی|Crystal cutting factory
C13 7|پرده‌دوزی|Curtains
C 4|پاشنه‌سازی|Heels
S95 67|پاره‌دوزی|Patching
C 1|کارخانه پنبه هیدروفیلی|Absorbent cotton factory
R90 2|پیکرنگاری|Figurative art
C15 1|ترکش‌دوزی|Quivers
C20 5|تیزاب‌گری|Acid making
S95 6|گرامافون‌سازی (تعمیر)|Gramophone repair
C28 3|تلمبه‌سازی|Pumps
C14 2|کارخانه کش‌بافی (تریکوتری)|Knitwear factories
C12 22|کارخانه توتون‌کوبی|Tobacco grinding factories
C15 9|جامه‌دان‌سازی|Suitcases
C 5|جعبه‌سازی|Boxes
C23 3|بدل چینی‌سازی|Imitation porcelain
C25 6|چلن‌گری|Metalwork
C32 12|تکمه‌سازی|Buttons
C15 1|دلوسازی|Leather buckets
C24 2|روی‌سازی|Zinc work
S95 17|رفوگری قالی|Carpet repair
C13 1|زردوزی|Gold embroidery
C20 1|رنگ‌سازی|Paint production
C10 2|کارخانه زردچوبه‌کوبی|Turmeric mills
C16 2|سبدبافی|Basket weaving
#380
C10 10|خبازی سوخاری‌پزی|Rusk baking
C12 5|کارخانه سیگارپیچی|Cigarette factories
C23 3|مصالح سمنت‌سازی|Cement works
C32 4|شماعی|Candles
C32 2|شلاق‌سازی|Whips
C11 7|عرق و الکل‌کشی (خارج شهر)|Distilling outside city
C25 1|فشنگ‌سازی|Cartridges
C13 1|فتیله‌بافی|Wick weaving
C 6|قاب‌سازی|Frames
C25 10|قوطی‌سازی|Tins
C29 1|کروک‌سازی|Car hoods
S95 5|گالش‌سازی (تعمیر)|Galoshes repair
G45 1|گلگیرسازی (تعمیر)|Mudguard repair
C30 6|گاری‌سازی|Carts
C15 6|گیوه و ملکی‌دوزی|Giveh & maleki shoes
S96 2|لکه‌گیری و لباس‌شویی|Laundry
G45 10|لاستیک‌چسبانی|Tyre patching
- 16|مکانیک ماشین‌های موتوری|Motor mechanics
C16 4|منبت‌کاری|Wood carving
C32 8|ماهوت پاک‌کن سازی|Clothes brushes
C25 1|نیکل‌سازی|Nickel work
C10 2|نشاسته‌گری|Starch
C 2|حقه و افورسازی|Pipe fittings
C13 15|یراق‌بافی (۲)|Braid weaving (2)
C13 3|یراق‌دوزی|Braid sewing
- 276|درشکه‌خانه و گاراژهای شخصی|Carriage houses & private garages
- 427|طویله|Stables
G45 12|نمایندگی فروش اتومبیل|Car dealerships
H 182|گاراژهای حمل و نقل|Transport garages
K64 5 - - - 5|مؤسسات بانکی|Banks
K64 9|مؤسسات رهنی|Mortgage institutions
K 27 13|صرافی|Money changers
L68 25|دلالی ملک|Real estate brokers
K 10|تجارت برات و عمل صرافی|Bills & exchange
G 38|تجارت قالی|Carpet trade
G 70|تجارت اجناس سقط|Sundries trade
G 10|تجارت نفت و بنزین|Fuel trade
G 3|تجارت امانت‌فروشی|Consignment trade
G 111|تجارت مخلوط اجناس داخلی|Mixed domestic goods
G 47|تجارت اجناس خرازی|Haberdashery trade
G 14|تجارت مخلوط اجناس خارجی|Mixed foreign goods
G 1|تجارت ابریشم|Silk trade
G 8|تجارت خشکبار|Dried fruit trade
G 2|تجارت روده|Casings trade
G 1|تجارت پشم|Wool trade
G 5|تجارت کرباس|Cotton cloth trade
G 26|تجارت اجناس دخانیه|Tobacco trade
G 11|تجارت پوست|Hides trade
G 13|تجارت جواهر|Jewellery trade
G46 13|تجارت دواجات عمدهٔ خارجه|Imported medicines wholesale
G 22|تجارت چرم|Leather trade
G 7|تجارت ساعت|Watch trade
G 4|تجارت شال و برک و ترمه|Shawl, barak & termeh trade
G 1|تجارت شیشه|Glass trade
G 2|تجارت طلا و نقره|Gold & silver trade
G 30|تجارت اجناس عتیقه|Antiques trade
G 8|تجارت گالش|Galoshes trade
G 2|تجارت نخ|Thread trade
G 21|تجارت بلورآلات|Crystal trade
G 113|تجارت اجناس ذرعی|Fabric by length trade
G 3|تجارت پنبه|Cotton trade

#381
G 7|تجارت فلزات|Metals trade
G 3|تجارت کتیرا|Tragacanth trade
G 2|تجارت نمک|Salt trade
G 23|تجارت جواهرفروشی|Jewellery dealing
G46 35|دلالی اجناس تجارتی|Commercial brokers
- 1|مؤسسه شیمیایی|Chemical enterprise
G45 37|اشیا یدکی اتومبیل|Car parts
- 23 2|اوراق‌چی|Vehicle breakers
G47 88 2|آجیل‌فروشی|Nut sellers
G 4|آهن‌فروشی|Iron sellers
G47 1|افزارفروشی|Tools
G47 13|لوازم الکتریک‌فروشی|Electrical goods
G 7|امانت خانگی‌فروشی|Household consignment sales
G47 5|ابریشم‌فروشی|Silk
G47 5|آردفروشی|Flour
G 29|امتعه داخله‌فروشی (اجناس وطنی)|Domestic goods
G46 144|بنکدار جنس ذرعی|Cloth wholesalers
G47 273 2|بزازی|Drapers
G47 1174 6|بقالی|Grocers
G47 57|بلورفروشی|Glassware
G46 21|بنکداری حبوب|Grain wholesalers
G47 63|بنزین‌فروشی|Petrol
A01 2|بوجاری|Grain cleaning
G47 1|پرفروشی|Feathers
G47 7|پوست‌فروشی|Skins
G47 12|پیراهن‌فروشی|Shirts
G 3|پنبه‌فروشی|Cotton
G47 4|تمبرفروشی|Stamps
G47 6|تنباکوفروشی|Pipe tobacco
G47 13|توتون‌فروشی|Tobacco
G47 47|جوراب‌فروشی|Hosiery
G47 1|لوازم جراحی‌فروشی|Surgical supplies
G47 6|چرخ خیاطی‌فروشی|Sewing machines
G47 6|چینی‌فروشی|Porcelain
Q86 4|جراحی|Surgery
G47 307 3|خرازی‌فروشی|Haberdashers
G47 135|خرده‌فروشی|General retail
G47 123|دواخانه|Pharmacies
G47 90|دوخته‌فروشی|Ready-made clothing
G47 17|ذغال چوب‌فروشی|Charcoal
G47 24|ذغال سنگ‌فروشی|Coal
G47 108|رزازی|Rice
G 11|رزین‌فروشی|Resin
G47 9|رنگ‌فروشی|Paint
G47 3|روغن‌فروشی|Oil
G47 3|زین و برگ‌فروشی|Saddlery
G47 2|زیره‌فروشی|Cumin
G47 116 3|سبزی‌فروشی|Greengrocers
C10 32|حلویات‌پزی|Sweet makers
G47 194|سقط‌فروشی|Sundries
G47 229|سمساری|Second-hand dealers
C10 2|سیراب‌پزی (کارخانه)|Tripe processing factories
- 338 2|سیگاری|Cigarette trade
C23 1|سمنت‌سازی|Cement
G47 4|سیراب‌فروشی|Tripe shops
G47 44 1|ظروف سفالی‌فروشی|Pottery shops
G47 24|شیرفروشی|Milk
G47 5|شیره‌فروشی|Syrup
G47 3|شربت‌آلات‌فروشی|Sherbets
- 25|شیرک‌چی خانه|Shirkachi houses
G47 1|شورفروشی|Pickles
G47 36|صابون‌فروشی|Soap
N77 3|ظروف کرایه‌بده|Dish hire
G47 2|عبافروشی|Aba robes
G47 557 2|عطاری|Herbalists
G47 5|عطرفروشی|Perfume
G 565 4|علافی|Fodder
G47 3|عینک‌فروشی|Eyewear
G47 2|اشیا فولادی‌فروشی|Steel goods
G47 114|قالی‌فروشی|Carpets
G47 7|کارت‌پستال‌فروشی|Postcards
G47 17|کاغذفروشی|Paper
- 1|کارخانه کتیرا پاک‌کنی|Tragacanth cleaning plant
G47 8|کبوترفروشی|Pigeons
- 63|کتاب‌خانه|Book houses
G47 3|کشمش‌فروشی|Raisins
G47 145|کفش‌فروشی|Shoes
#382
G47 7|کلاه‌فروشی|Hats
G47 2|گل‌فروشی|Flowers
G47 21|گونی‌فروشی|Sacks
H 63|دفاتر گاراژهای حمل و نقل|Transport garage offices
G47 6|گرامافون‌فروشی|Gramophones
G47 14|لحاف‌فروشی|Quilts
G47 6|لولافروشی|Hinges
G47 4|لوازم کفاشی‌فروشی|Shoemaking supplies
G47 2|لوله‌فروشی|Pipes
G47 65|لوازم التحریرفروشی|Stationery
G47 2|لوازم عکاسی‌فروشی|Photography supplies
G47 12|لبنیات‌فروشی|Dairy
G47 1|لوازم موسیقی‌فروشی|Musical supplies
G47 21|ماهوت‌فروشی|Broadcloth
G47 26|مرغ‌فروشی|Poultry
G47 - 3|مرکب‌فروشی|Ink
G47 300 4|میوه‌فروشی|Fruit
G47 178|مشروب‌فروشی غیر از خانه‌های مشروب‌فروشی|Liquor shops excluding private houses
G47 14|میخ‌فروشی|Nails
G47 20|مبل‌فروشی|Furniture
G 5|میادین بارفروشی|Produce markets
G47 4|نخ‌فروشی|Thread
G47 4|نفت‌فروشی|Fuel oil
G47 9|نقره‌فروشی|Silver
G47 1|نیل‌فروشی|Indigo
S96 8 3|واکسی|Shoe shining
G47 3|ورشوفروشی|Nickel silver
M69 21|دارالوکاله|Law offices
P85 12|مکتب|Maktab schools
I55 36|مهمانخانه|Hotels
I56 55|کافه|Cafés
I56 33|رستوران|Restaurants
I56 615|قهوه‌خانه|Coffeehouses
I56 46|چلوکبابی|Chelow kebab
I56 30|پلویی|Rice dishes
I56 14|فرنی‌پزی|Rice pudding
I56 51|کله‌پزی|Sheep’s head cooks
I56 25|جگرکی|Liver grills
I56 111|کبابی|Kebabs
I56 52|طباخی|Cookshops
I56 10|حلیم‌پزی|Halim
I56 13|لبوپزی|Cooked beets
I56 22|آش‌پزی|Soup cooks
G47 2 2|الک و بادبزن‌فروشی|Sieves & fans
- 2|پوست انارکوبی|Pomegranate peel grinding
G47 10|تخم‌مرغ‌فروشی|Eggs
G47 12 - 4|تریاک‌فروشی|Opium
G 57|تیرفروشی (خارج شهر)|Timber outside city
G47 3|تخت‌خواب‌فروشی|Beds
G47 77|تره‌بارفروشی|Vegetables
S96 14|رمالی|Fortune telling
R93 18|زورخانه|Traditional gyms
N82 6|کاغذنویسی|Letter writing
- 54|یخچالی (خارج و داخل شهر)|Icehouses inside & outside city
K65 3|کمپانی بیمه|Insurance companies
R93 3|کلوب ورزش|Sports clubs
R93 1|میدان فوتبال|Football fields
R93 2|میدان تنیس|Tennis courts
I55 8|پانسیون|Boarding houses
I55 11|مسافرخانه|Guesthouses
R93 3|بیلیارد|Billiard halls
J58 8|ادارات جراید|Newspaper offices
J59 14|سینما|Cinemas
R90 2|تآتر|Theatres
P85 6|دارالتعلیم ماشین تحریر|Typing schools
J61 1|شرکت کل تلفن|Telephone company
D35 7|کارخانه چراغ برق|Electric power stations
- 4|دارالتجزیه|Laboratories
P85 1|دارالتعلیم رقص|Dance school
Q86 19|مطب‌های خصوصی غیر از منازل اطبا|Private clinics outside doctors’ homes
"""
def padded(raw):
    for line in raw.strip().splitlines():
        if line and not line.startswith('#'):
            nums,fa,en=line.split('|')
            yield nums+' -'*(7-len(nums.split()))+'|'+fa+'|'+en
prem=table('premises-1932','Shops, workshops and other premises|دکاکین صنفی و اماکن تجاری و صنعتی',1932,'378–382','\n'.join(padded(premises)),
    'Main counts are whole premises as listed. Half and third units, additional factories, bank branches and carpet looms are recorded separately. The loom count excludes homes. Coverage includes some sites outside the city. Repeated labels are preserved.|ستون اصلی شمار اماکن کامل است. تعداد نیم‌باب‌ها، ثلث‌باب‌ها، کارخانه‌های افزوده، شعب بانک و دستگاه‌های قالی‌بافی جداست. دستگاه‌های خانگی نیامده‌اند. چند ردیف شامل اماکن بیرون شهر است. عنوان‌های تکراری حفظ شده‌اند.',
    [['Whole premises','مکان کامل'],['Half units','نیم‌باب'],['Third units','ثلث‌باب'],['Extra factories','کارخانهٔ افزوده'],['Branches','شعبه'],['Looms','دستگاه']],['Units','واحد'])
prem['sourcePages']=[]
for line in premises.strip().splitlines():
    if line.startswith('#'): page=int(line[1:])
    elif line: prem['sourcePages'].append(page)


# Match by source labels. Do not allocate a mixed line across several later trades.
# Each row lists its early, taxable and final register keys. Blank means no clean match.
# Trade-name variants checked in Dehkhoda, entries لباف and چلنگر
# https://vajehyab.com/dehkhoda/لباف
# https://vajehyab.com/dehkhoda/چلنگر
trade_crosswalk="""
Greengrocers|سبزی‌فروشی|سبزی‌فروشی|سبزی‌فروش|سبزی‌فروشی
Confectioners|قنادی|قنادی|قناد|قنادی
Hat sewing|کلاه‌دوزی|کلاه‌دوزی|کلاه‌دوز|کلاه‌دوزی
Silk trimmings|علاقه‌بندی|علاقه‌بندی|علاقه‌بند|علاقه‌بندی
Woodturners|خراطی|خراطی|خراط|خراطی
Felt making|نمدمالی|نمدمالی|نمدمال|نمدمالی
Shoe plates|نعلچه‌گری|نعلچه‌گری|نعلچی‌گر|نعلچه‌گری
Farriers|نعل‌بندی|نعل‌بندی|نعل‌بند|نعل‌بندی
Money changers|صرافی|صرافی|صراف|صرافی
Dyers|صباغی و رنگرزی پارچه|صباغی|صباغ|رنگرزی پارچه
Pipe tobacco|تنباکوفروشی|تنباکوفروشی|تنباکوفروش|تنباکوفروشی
Oil pressing|عصاری|عصاری|عصار|عصاری
Weaving|لوافی و لبافی|لوافی|لباف|لوافی
Cloth shops|بزازی||بزازخانه|بزازی
Cookshops|طباخی||طباخ|طباخی
Small ironwares|چلنگری||چیلانگر|چلن‌گری
Coffeehouses|قهوه‌خانه||قهوه‌خانه|قهوه‌خانه
Herbalists|عطاری||عطار|عطاری
Tailors|خیاطی||خیاط|خیاطی
Haberdashers|خرازی||خرازی‌فروش|خرازی‌فروشی
Nut sellers|آجیل‌فروشی||آجیل‌فروش|آجیل‌فروشی
Quilt makers|لحاف‌دوزی||لحاف‌دوز|لحاف‌دوزی
Cotton carders|حلاجی||حلاج|حلاجی
Sheep’s head cookshops|کله‌پزی||کله‌پز|کله‌پزی
Felt hats|کلاه‌مالی||کلاه‌مال|کلاه‌مالی
Candle makers|شماعی||شماع|شماعی
Pack saddles|پالان‌دوزی||پالان‌دوز|پالان‌دوزی
Harness makers|سراجی||سراج|سراجی
Quiver makers|ترکش‌دوزی||ترکش‌دوز|ترکش‌دوزی
Giveh shoe sellers|گیوه‌فروشی|گیوه‌فروشی|گیوه‌فروش|
Bread bakeries|خبازی|خبازی||خبازی
Fodder traders|علافی|علافی||علافی
Carpentry|نجاری|نجاری||نجاری
Butchers|قصابی|قصابی||قصابی
Shoe sewing|کفش‌دوزی|کفش‌دوزی||کفش‌دوزی
Patching|پاره‌دوزی|پاره‌دوزی||پاره‌دوزی
Gunpowder making|باروت‌کوبی|باروت‌کوبی||باروت‌کوبی
Rice dealers|رزازی|رزازی||رزازی
Ironing|اتوکشی|اتوکشی||اتوکشی
Engraving|حکاکی|حکاکی||حکاکی
Goldsmiths|زرگری|زرگری||زرگری
Embroidery|قلاب‌دوزی|قلاب‌دوزی||قلاب‌دوزی
Chador or tent sewing|چادردوزی|چادردوزی||چادردوزی
Stone cutting|سنگتراشی و حجاری|سنگتراشی||حجاری
Blacksmiths|حدادی و آهنگری|حدادی||آهنگری
Wood inlay|خاتم‌سازی|خاتم‌سازی||خاتم‌سازی
Mirrors|آینه‌سازی|آینه‌سازی||آینه‌سازی
Foundries|ریخته‌گری|ریخته‌گری||ریخته‌گری
Mat weaving|حصیربافی|حصیربافی||حصیربافی
Zinc work|روی‌سازی|روی‌سازی||روی‌سازی
"""
registries=[{row[1]:row[2] for row in d['rows']} for d in [data[0],data[1],prem]]
for d,entries in zip([data[0],data[1],prem],registries):
    assert len(entries)==len(d['rows']), 'Repeated trade key in '+d['id']
lines=[]
for line in trade_crosswalk.strip().splitlines():
    en,fa,*keys=line.split('|')
    assert len(keys)==3 and sum(bool(k) for k in keys)>=2
    nums=[str(d[k]) if k else '-' for d,k in zip(registries,keys)]
    lines.append(f"- {' '.join(nums)}|{fa}|{en}")
cross=table('compare-trades','Shop trades across three registers|مقایسهٔ اصناف در سه آمار',1932,'17–18, 244, 378–382','\n'.join(lines),
    'Only separately named trades are matched. The registers cover active shops, taxable shops, and whole premises respectively. The last column excludes fractional units and extra factories. Blank means absent or bundled with another trade. Changing coverage limits comparisons of growth.|فقط صنف‌هایی که مستقل آمده‌اند تطبیق داده شده‌اند. آمارها به ترتیب دکان‌های دایر، دکان‌های مشمول مالیات و اماکن کامل را در بر می‌گیرند. در ستون آخر کسرهای باب و کارخانه‌های افزوده نیامده‌اند. خانهٔ خالی یعنی صنف ذکر نشده یا با صنف دیگری ادغام شده است. تغییر پوشش آمار مقایسهٔ رشد را محدود می‌کند.',
    [['1853 · active','۱۲۳۱ · دایر'],['1917 · taxable','۱۲۹۶ · مالیاتی'],['1932 · whole','۱۳۱۱ · باب کامل']],shops,None,'matrix')
cross['date']=['1231–1311 SH','۱۲۳۱ تا ۱۳۱۱ ش']
write()

