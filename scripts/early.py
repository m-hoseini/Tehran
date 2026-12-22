import json
from pathlib import Path
from itertools import chain
SH = {
1853:'1231 SH · 1269 AH|۱۲۳۱ ش · ۱۲۶۹ ق',
1870:'1248 SH · 1286 AH|۱۲۴۸ ش · ۱۲۸۶ ق',
1884:'1263 SH · 1301 AH|۱۲۶۳ ش · ۱۳۰۱ ق',
1899:'1278–79 SH · 1317 AH|۱۲۷۸–۷۹ ش · ۱۳۱۷ ق',
1918:'1297 SH · 1336–37 AH|۱۲۹۷ ش · ۱۳۳۶–۳۷ ق'
}
people='People|نفر'
buildings='Buildings|باب'
houses='Houses|خانه'
total='Total|جمع'
men='Men|مردان'
women='Women|زنان'
children='Children|اطفال'
area={
'a':'Arg|ارگ','o':'Oudlajan|عودلاجان','c':'Chal Meydan|چال میدان','s':'Sangelaj|سنگلج','b':'Bazaar|بازار','x':'Outside the city|خارج شهر','t':'Outside Tupkhaneh Square|بیرون میدان توپخانه','d':'Dowlat|دولت','h':'Hasanabad|حسن‌آباد','r':'Shadabad|شادآباد','q':'Qajariyeh|قاجاریه','n':'Shahr-e Now|شهرنو','k':'Qanatabad|قنات‌آباد'
}
data=[]
def both(s):return s.split('|')
def maprows(codes,*nums):
    assert len(codes)==len(nums)
    return [[*both(area[k]),*r] for k,r in zip(codes,nums)]
def plain(*items):return [[*both(name),*v] for name,*v in items]
def add(id,title,year,pages,kind,unit,cols,rows,note,tot=None):
    d=dict(id=id,title=both(title),year=year,date=both(SH[year]),pages=str(pages),kind=kind,unit=both(unit),cols=list(map(both,cols)),rows=rows,note=both(note))
    if tot is not None:
        assert len(tot)==len(cols)
        d['total']=tot
        print(id,'differences vs totals:',[(sum(x or 0 for x in r)-t if t!=None else None) for r,t in zip(zip(*(r[2:] for r in rows)),tot)])
    assert all(len(r)==len(cols)+2 for r in rows)
    assert all(len(s)==2 for s in [d['title'],d['date'],d['unit'],d['note'],*d['cols']])
    data.append(d)
# 1884
p1=maprows('asocbt',[1235,483,436,316],[30870,11171,10753,8856],[16490,5537,6344,4609],[21501,8578,12923,None],[26147,13937,12210,None],[6880,3509,3371,None])
add('population-1884-a','Residents by quarter · first count|نفوس محله‌ها · گزارش نخست',1884,'120–122','tehran',people,[total,men,women,children],p1,
'Children were listed separately in only three quarters. The printed city total also covers separately listed groups, with no allocation to quarters. The second register on PDF 124 gives a very different total.|تنها سه محله رقم جداگانهٔ اطفال دارند. جمع چاپی شهر گروه‌های جداگانه را نیز در بر دارد که سهم محله‌ها در آنها مشخص نیست. جمع دفتر دوم در صفحهٔ ۱۲۴ پرونده بسیار متفاوت است.',[106482,44772,46037,13781])
add('houses-1884-a','Private and rental houses|خانه‌های شخصی و اجاره‌ای',1884,'120–122','tehran',houses,['Private|شخصی','Rented|اجاره‌ای'],maprows('asocbt',[109,4],[1506,186],[1684,97],[1865,26],[2285,220],[753,358]),'This count covers houses. In 1870 the tenure count covered people.|واحد این گزارش خانه است. در گزارش ۱۲۴۸ ش وضعیت سکونت افراد شمارش شده بود.',[8202,891])
add('groups-1884-a','Groups listed outside the quarter totals|گروه‌های جدا از جمع محله‌ها',1884,'121–122','bar',people,[total],plain(('Kiln residents|ساکنان کوره‌پزخانه‌ها',1375),('Students living in schools|طلاب ساکن مدارس',63),('Caravanserai residents|ساکنان کاروانسراها',83),('Bathhouse furnace residents|ساکنان تون حمام',36),('Jewish residents|کلیمیان',1136),('Armenian residents|ارامنه',575),('Zoroastrian residents|زرتشتیان',181)),
'The first report lists these separately. The six quarter totals and these seven groups add to 106,572, which is 90 above the printed 106,482. The difference is unresolved.|گزارش نخست این گروه‌ها را جدا آورده است. جمع شش محله و این هفت گروه ۱۰۶٬۵۷۲ است که ۹۰ نفر از جمع چاپی ۱۰۶٬۴۸۲ بیشتر است. علت اختلاف مشخص نیست.')
p2=maprows('asocbt',[1241,491,434,316],[42453,17363,15145,9945],[27795,12185,11220,4390],[32462,16710,18759,None],[33085,17710,15375,None],[10115,5168,4947,None])
add('population-1884-b','Residents by quarter · second register|نفوس محله‌ها · دفتر دوم',1884,'124–162','tehran',people,[total,men,women,children],p2,
'The Arg figure is the sum of its three groups and covers the citadel perimeter. Chal Meydan’s male and female counts sum to 35,469, above the printed 32,462. The city figure of 361,131 cannot be reconstructed from these quarters. See also the first count.|رقم دور ارگ حاصل جمع سه گروه است. جمع مردان و زنان چال میدان ۳۵٬۴۶۹ است که از رقم چاپی ۳۲٬۴۶۲ بیشتر است. جمع ۳۶۱٬۱۳۱ نفری دفتر از این محله‌ها به دست نمی‌آید. گزارش نخست را هم ببینید.',[361131,164218,158977,37936])
add('reports-1884','Two accounts of the same year|دو گزارش از یک سال',1884,'120–162','tehran',people,['First report|گزارش نخست','Second register|دفتر دوم'],[[*r[:3],r2[2]] for r,r2 in zip(p1,p2)],
'Rows match names, with boundaries uncertain. Arg in the first report is compared with the perimeter of Arg in the second. These are alternative records, so the difference is not population growth. Totals are those printed in each source.|تطبیق بر پایهٔ نام است و مرزها قطعی نیست. ارگ در گزارش نخست با دور ارگ در دفتر دوم سنجیده شده است. اختلاف دو روایت هم‌زمان را نمی‌توان رشد جمعیت دانست. جمع‌ها عین ارقام چاپی‌اند.',[106482,361131])
def fa(n):return str(n).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
entry_landmarks = {
(126,1):'Mirza Shafi bath|حمام میرزا شفیع',(126,3):'Qavam od-Dowleh bath|حمام قوام‌الدوله',(126,5):'Mirza Isa garden|باغ میرزا عیسی',
(127,2):'Qazvin Gate|دروازهٔ قزوین',(127,3):'Mehdi Khan bath|حمام مهدی خان',(127,4):'Rokn od-Dowleh bath|حمام رکن‌الدوله',(127,5):'Moayer ol-Mamalek bath|حمام معیرالممالک',(127,6):'Mirza Mahmud stable|سرطویلهٔ میرزا محمود',
(128,1):'Mirza Mahmud stable|سرطویلهٔ میرزا محمود',(128,3):'Mirza Reza bath|حمام میرزا رضا',(128,4):'Haji Rajab Ali School|مدرسهٔ حاجی رجب علی',(128,5):'Mirza Rafi Khan bath|حمام میرزا رفیع خان',(128,6):'Mirza Ali Akbar bath|حمام میرزا علی اکبر',
(129,3):'Arab Daftar stable|سرطویلهٔ عرب دفتر',(129,4):'Pachenar bath|حمام پاچنار',(129,5):'Haji Mohammad Hossein caravanserai|کاروانسرای حاجی محمدحسین',(129,6):'Seyyed Sadeq School|مدرسهٔ سید صادق',
(130,1):'Mirza Yusef stable|سرطویلهٔ میرزا یوسف',(130,4):'Sari Aslan bath|حمام ساری اصلان',(130,5):'Hakim Morteza’s shops|دکان‌های حکیم مرتضی',(130,6):'Mirza Zaki School|مدرسهٔ میرزا زکی',
(131,1):'Galubandak bath|حمام گلوبندک',(131,2):'Khalil Khan caravanserai|کاروانسرای خلیل‌خان',(131,5):'Teymur Mirza bath|حمام تیمور میرزا',
(132,1):'Nosrat od-Dowleh bath|حمام نصرت‌الدوله',(132,2):'Sheikh Hadi Mosque|مسجد شیخ هادی',(132,5):'Hasanabad garden|باغ حسن‌آباد',
(133,1):'Mirza Heydar Ali caravanserai|کاروانسرای میرزا حیدرعلی',(133,2):'Zinat od-Dowleh bath|حمام زینت‌الدوله',(133,3):'Allahverdi Khan bath|حمام الله‌وردی خان',(133,4):'Royal stable|اصطبل مبارکه',(133,5):'Moshir Lashkar stable|سرطویلهٔ مشیر لشکر',
(134,2):'Mirza Yusef’s shops|دکان‌های میرزا یوسف',(134,4):'Mirza Hossein Vazir stable|سرطویلهٔ میرزا حسین وزیر',(134,5):'Azod ol-Molk bath|حمام عضدالملک',(134,6):'Yunes Khan Mosque|مسجد یونس خان',
(135,3):'Qorban Ali coffeehouse|قهوه‌خانهٔ قربان‌علی',(135,4):'Farmanfarma bath|حمام فرمان‌فرما',(135,5):'Mirza Hossein School|مدرسهٔ میرزا حسین',(135,6):'Mirza Abdolhossein bath|حمام میرزا عبدالحسین',(135,7):'Hasan Ali Khan Mosque|مسجد حسن علی خان',
(136,2):'Vazir Daftar baths|حمام‌های وزیر دفتر',(136,3):'Mostowfi ol-Mamalek bath|حمام مستوفی‌الممالک',
(137,1):'Vakil Lashkar bath|حمام وکیل لشکر',(137,2):'Moin ol-Molk bath|حمام معین‌الملک',(137,3):'Qasem Ali Khan bath|حمام قاسم علی خان',(137,4):'Ali Asgar Beyg bath|حمام علی عسگر بیگ',(137,5):'Haji Nowruz Ali Mosque|مسجد حاجی نوروز علی',(137,6):'Haji Reza Qoli School|مدرسهٔ حاجی رضا قلی',(137,7):'Nosrat od-Dowleh School|مدرسهٔ نصرت‌الدوله',
(138,1):'Vazir Nezam baths|حمام‌های وزیر نظام',(138,2):'Abolfath Khan garden|باغ ابوالفتح خان',
(141,4):'Sadr od-Dowleh stable|طویلهٔ صدرالدوله',(143,3):'Mirza Abbas Qoli stable|طویلهٔ میرزا عباس قلی',(143,4):'Ataollah Khan stable|طویلهٔ عطاءالله خان',
(145,1):'Khalil Khan stable|سرطویلهٔ خلیل خان',(145,4):'Hedayatollah Khan stable|طویلهٔ هدایت‌الله خان',(145,5):'Molla Aqa Reza School|مدرسهٔ ملا آقا رضا',(146,1):'Mahmud Khan stable|طویلهٔ محمودخان',
(153,3):'Haji Abolhasan caravanserai|کاروانسرای حاجی ابوالحسن'
}

def entries(code,pgs,lines,labels={},kids=True):
    rows=[]
    for line in lines.strip().splitlines():
        p,*groups=line.split(';')
        for i,g in enumerate(groups,1):
            idx=i+{('o',138):2,('c',146):2,('t',156):4}.get((code,int(p)),0)
            label=labels.get((int(p),i),entry_landmarks.get((int(p),idx),'|'))
            e,f=both(label)
            en=(e+' · ' if e else '')+f'PDF {p}.{idx}'
            pe=(f+' · ' if f else '')+f'ص {fa(p)}، ردیف {fa(idx)}'
            nums=[int(x) if x!='-' else None for x in g.split()]
            assert len(nums)==3+kids,(p,i,g)
            rows.append([en,pe,*nums])
    en,pe=both(area[code])
    add('entries-1884-'+code,f'{en} · street register|{pe} · دفتر گذرها',1884,pgs,'matrix','People / houses|نفر و باب',[men,women]+([children] if kids else [])+[houses],rows,
    'The labels identify streets or landmarks named in an entry. PDF references give page and row order. Repeated entries are retained. Headings can overlap the detailed counts and are excluded. The last column counts houses.|نام‌ها به گذر یا بنای ذکرشده در هر ردیف و شماره‌ها به صفحه و ترتیب ردیف در آن صفحه اشاره دارند. ردیف‌های تکراری حفظ شده‌اند. جمع‌های بالای بخش‌ها به‌دلیل احتمال همپوشانی نیامده‌اند. ستون آخر تعداد خانه‌هاست.')
entries('s','125–138','''
125;580 596 31 195;213 229 178 68;19 14 19 9
126;127 68 56 23;159 136 119 40;183 141 110 38;147 132 84 37;203 137 102 33
127;100 99 95 40;131 94 100 36;184 149 98 42;86 86 85 24;93 91 112 24;126 133 133 31
128;126 133 133 31;117 162 165 36;139 152 170 32;119 111 149 29;130 147 178 35;282 196 179 36;116 127 131 36
129;106 124 180 36;166 130 149 36;119 136 120 35;160 146 139 32;143 131 149 30;121 143 191 35
130;155 175 202 35;107 105 114 24;105 115 117 32;133 157 156 33;128 147 136 35;158 135 137 33
131;101 116 148 31;144 167 137 43;125 129 87 36;85 97 85 28;93 88 122 24;152 113 50 40
132;167 160 118 36;143 126 54 39;141 121 110 44;140 117 100 39;173 147 127 40
133;159 115 135 41;143 175 126 31;376 217 269 -;270 249 241 47;224 252 260 43;173 203 212 44
134;185 195 213 44;207 165 196 42;190 156 106 44;209 203 208 48;128 133 99 33;127 109 121 31
135;82 72 75 36;82 72 75 36;59 60 48 35;87 100 94 32;126 120 110 29;104 138 110 31;97 95 103 30
136;126 118 95 36;162 174 126 32;174 150 110 28;107 113 139 32;101 106 120 32;126 127 163 31
137;181 173 156 32;129 148 144 32;113 121 115 31;130 163 138 39;131 117 106 34;134 155 110 35;177 184 139 40
138;164 186 104 35;182 224 115 35
''',{(125,1):'Mohammadiyeh to Khaniabad|محمدیه تا خانی‌آباد',(125,2):'Darvishha|درویش‌ها',(126,4):'Qavam od-Dowleh|قوام‌الدوله'})
entries('o','138–146','''
138;94 89 81 24;80 95 90 23;840 641 584 208
139;72 80 42 17;81 83 75 25;239 221 144 50
140;148 181 131 52;364 291 294 118;62 98 44 14;203 172 86 54
141;179 186 71 20;92 123 96 29;40 58 34 14;124 149 102 37;26 27 17 7
142;204 117 95 46;451 472 267 78;257 250 178 58
143;172 177 81 32;171 203 119 45;87 90 54 24;67 69 38 15;63 79 53 16;46 32 22 8
144;146 197 131 48;171 137 87 35;39 48 37 12;177 208 146 51;75 111 58 20
145;40 29 15 14;93 120 102 28;16 16 24 7;114 151 128 38;367 301 274 114;76 107 95 46;151 185 38 54
146;167 200 152 51;193 225 311 76
''',{(138,1):'Naseriyeh|ناصریه',(138,3):'Khodabandehlu|خدابنده‌لوها',(139,1):'Behind Marvi School|پشت مدرسهٔ مروی',(139,2):'Mirza Ali Khan|میرزا علی خان',(139,3):'Mirza Aqa Khan|میرزا آقا خان',(140,1):'Pamenar|پامنار',(140,2):'Sar Takht|سرتخت',(140,3):'Mirza Gholam Shah|میرزا غلام شاه',(140,4):'Nasir od-Dowleh|نصیرالدوله',(141,1):'Ezzat od-Dowleh|عزت‌الدوله',(141,2):'Haji Molla Shokrallah|حاجی ملا شکرالله',(141,3):'Behind Hayat-e Shahi|پشت حیاط شاهی',(141,5):'Amin-e Lashkar|امین لشکر',(142,1):'Marvi School|مدرسهٔ مروی',(142,2):'Moʿezz od-Dowleh|معزالدوله',(142,3):'Shemiran Gate|دروازهٔ شمیران',(143,1):'Mohandes Bashi|مهندس‌باشی',(143,2):'Shahsevanha|شاهسون‌ها',(143,5):'Esmaʿil Khan|اسماعیل خان',(143,6):'Zargar Bashi|زرگرباشی',(144,1):'Mirza Fazlollah Khan|میرزا فضل‌الله خان',(144,2):'Haji Ali|حاجی علی',(144,3):'Sadat-e Akhavi|سادات اخوی',(144,4):'Ajodan-e Makhsus|آجودان مخصوص',(144,5):'Moʿezz od-Dowleh|معزالدوله',(145,7):'Sarcheshmeh|سرچشمه'})
entries('c','146–149','''
146;94 182 32;164 233 41
147;172 217 42;1266 1740 321;1124 2151 350;1634 2009 351;1026 1560 280
148;750 1489 235;474 810 144;675 1124 183;550 906 240;938 1416 188;609 866 170
''',{(146,1):'Dar Dar|در دار',(146,2):'Mirza Ali Mostowfi|میرزا علی مستوفی',(147,1):'Hammam-e Navvab|حمام نواب',(147,2):'Saghirha|صغیرها',(147,3):'Hammam Khanom|حمام خانم',(147,4):'To Timcheh-ye Abolfath|تا تیمچهٔ ابوالفتح',(147,5):'Vaqayeʿnegar|وقایع‌نگار',(148,1):'Abolqasem Khan|ابوالقاسم خان',(148,2):'Kharqaniha|خرقانی‌ها',(148,3):'Sar Pulak|سر پولک',(148,4):'Arab quarter|محلهٔ عرب‌ها',(148,5):'Abdolazim Gate|دروازهٔ حضرت عبدالعظیم',(148,6):'Sar-e Qabr-e Aqa|سر قبر آقا'},False)
entries('b','150–156','''
150;844 719 180;317 279 72;532 441 91;1048 944 209
151;783 638 189;213 251 41;289 348 70;15 22 9;100 129 32
152;225 246 48;235 240 48;231 193 48;274 236 44;271 274 48;243 243 52;253 252 52
153;370 292 64;123 160 28;263 268 47;257 262 48;223 196 44;223 201 40;267 186 48
154;286 169 40;219 129 40;200 185 40;226 191 44;229 199 44;260 197 48;301 191 52
155;269 215 52;233 158 44;245 181 48;202 142 44;283 226 56;326 257 60;813 580 160
156;210 249 40;206 145 47;618 346 67;1375 - -
''',{(150,1):'Pachenar|پاچنار',(150,2):'Pachenar|پاچنار',(150,3):'Abbasabad|عباس‌آباد',(150,4):'Mohammadiyeh Gate|دروازهٔ محمدیه',(151,1):'Luti Saleh|لوطی صالح',(151,2):'Gowd-e Zanburak Khaneh|گود زنبورک‌خانه',(151,3):'Abdolazim Gate|دروازهٔ حضرت عبدالعظیم',(151,4):'Armenian alley|کوچهٔ ارمنی‌ها',(151,5):'Ghariban|غریبان',(153,2):'Outside Mohammadiyeh Gate|بیرون دروازهٔ محمدیه',(156,3):'Shah Mosque|مسجد شاه',(156,4):'Kiln residents|ساکنان کوره‌پزخانه‌ها'},False)
entries('t','156–161','''
156;18 13 6
157;19 21 10;140 100 19;23 37 6;142 121 46;109 118 16
158;111 100 46;276 267 122;134 105 34;77 79 24;107 104 40;162 181 40
159;57 65 20;220 243 73;156 173 40;79 64 24;196 170 48
160;84 73 22;164 166 54;225 228 84;185 201 70;121 125 44;192 140 64
161;63 48 22;165 171 66;185 155 59
''',{(156,1):'Ala od-Dowleh House|خانهٔ علاءالدوله',(157,1):'Meydan-e Mashq|میدان مشق',(157,2):'Ala od-Dowleh|علاءالدوله',(157,3):'Amin os-Soltan|امین‌السلطان',(157,4):'Borj-e Nush|برج نوش',(157,5):'Street|خیابان',(158,1):'Dowlat Gate|دروازهٔ دولت',(158,2):'Taherabad|طاهرآباد',(158,3):'Mother of Seyf ol-Molk|والدهٔ سیف‌الملک',(158,4):'Malek osh-Shoʿara|ملک‌الشعرا',(158,5):'Aziz od-Dowleh|عزیزالدوله',(158,6):'Aziz od-Dowleh|عزیزالدوله',(159,1):'Seyf ol-Molk|سیف‌الملک',(159,2):'Seyf ol-Molk House|خانهٔ سیف‌الملک',(159,3):'Mokhber od-Dowleh|مخبرالدوله',(159,4):'Dowlat Gate and Lalezar|دروازه دولت و لاله‌زار',(159,5):'Lalezar to British Embassy|لاله‌زار تا سفارت انگلیس',(160,1):'Etezad od-Dowleh|اعتضادالدوله',(160,2):'Barbariha|بربری‌ها',(160,3):'Bagh-e Kont|باغ کنت',(160,4):'Bagh-e Kont|باغ کنت',(160,5):'Nezamiyeh|نظامیه',(160,6):'Sardar|سردار',(161,1):'Sepahsalar Gardens|باغ سپهسالار',(161,2):'Amin-e Hozur|امین حضور',(161,3):'Amin-e Hozur houses|خانه‌های امین حضور'},False)
# 1870
pop70=maprows('aocsbx',[3014,1333,890,420,371],[36495,13012,13109,5214,5160],[34547,11740,11766,5871,5180],[29673,11002,10973,4169,3529],[26684,9550,10045,3851,3228],[16853,7335,5607,2100,1811])
add('population-1870','Civilian population by quarter|جمعیت غیرنظامی محله‌ها',1870,'109–116','tehran',people,[total,'Adult men|مردان بزرگ','Adult women|زنان بزرگ','Through age 5|تا ۵ سال','Over 5 to 15|بیش از ۵ تا ۱۵ سال'],pop70,
'Of 155,736 residents, 8,480 military personnel are counted separately. Quarter totals sum to 147,266, ten more than the stated civilian count. Age-group sums differ in Chal Meydan and Bazaar. The label for 52,305 in the city summary is ambiguous, so only the stated total is used.|از ۱۵۵٬۷۳۶ نفر، ۸٬۴۸۰ نظامی جدا شمارش شده‌اند. مجموع محله‌ها ۱۴۷٬۲۶۶ نفر است، ده نفر بیش از جمع غیرنظامیان. جمع گروه‌های سنی در چال میدان و بازار با کل محله برابر نیست. به‌دلیل ابهام در عنوان رقم ۵۲٬۳۰۵ در خلاصه، تنها جمع کل نقل شده است.',[147256,None,None,None,None])
add('tenure-1870','People in owned and rented homes|افراد صاحب‌خانه و اجاره‌نشین',1870,'111–116','tehran',people,['Owner group|صاحب‌خانه','Tenant group|اجاره‌نشین'],maprows('aocsbx',[2190,824],[29152,7343],[17925,16622],[22707,6966],[18686,7988],[11233,5620]),
'Includes adults and children. The Bazaar groups sum to 26,674, ten below the stated quarter total. The other five agree with their quarter totals.|بزرگسالان و کودکان را در بر می‌گیرد. جمع دو گروه بازار ۲۶٬۶۷۴ است، ده نفر کمتر از کل محله. پنج محلهٔ دیگر با جمع گزارش‌شده برابرند.',[101893,45363])
add('affiliations-1870','Origin and affiliation by quarter|اصل و انتساب ساکنان هر محله',1870,'110–116','tehran',people,['Tehran|تهرانی','Isfahan|اصفهانی','Azerbaijan|آذربایجانی','Qajar|قاجار','Other|متفرقه'],
maprows('aocsbx',[182,76,194,70,1492],[11498,1989,1960,1268,19780],[9975,3103,973,358,20138],[1884,1205,2043,104,22437],[10012,2384,9485,91,12812],[2694,1208,1546,117,11288]),
'The census combined lineage with geography. Tehran includes people of Tehrani origin or born there. Qajar is a lineage, and Azerbaijan a region. The Azerbaijan figure for Bazaar alone exceeds the city count. These inconsistencies remain visible.|تبار و جغرافیا در این شمارش در هم آمیخته‌اند. تهرانی شامل اهل تهران یا زادهٔ آن است. قاجار تبار است و آذربایجان منطقه. تعداد آذربایجانی‌های بازار به‌تنهایی از رقم کل شهر بیشتر است. این اختلاف‌ها حفظ شده‌اند.',[39245,9955,8201,2008,87847])
add('status-1870','Adult social categories in the census|گروه‌بندی اجتماعی بزرگسالان در سرشماری',1870,'109–116','tehran',people,['Other men|سایر مردان','Enslaved men and eunuchs|غلامان و خواجگان','Male servants|نوکران','Other women|سایر زنان','Enslaved women|کنیزان','Female servants|خدمتکاران زن'],
maprows('aocsbx',[744,13,576,676,99,115],[9549,271,3192,10538,1041,1530],[10861,88,791,11186,282,298],[8120,147,2735,9601,487,885],[7184,155,2191,8924,435,686],[6186,62,1087,5138,181,288]),
'Historical categories reflect the unequal legal and social positions recorded by enumerators. The Oudlajan passage repeats conflicting counts for the first male group, 9,549 and 3,149. The first is used because the three groups then sum to 13,012. City figures are as printed.|این دسته‌بندی تاریخی بازتاب نابرابری اجتماعی و حقوقی زمان سرشماری است. گزارش عودلاجان برای گروه اول مردان دو رقم ۹٬۵۴۹ و ۳٬۱۴۹ دارد. با رقم نخست جمع سه گروه به ۱۳٬۰۱۲ می‌رسد. ارقام کل شهر مطابق متن است.',[42648,856,10568,46063,2525,3802])
add('military-1870','The military count|شمار سپاهیان',1870,'110–111','bar',people,[total],
plain(('Soldiers|سربازان',5508),('Court attendants and guards|غلامان پیشخدمت و حاضر رکاب',1148),('Gunners|توپچیان',700),('Nosrat cavalry|سوارهٔ نصرت',420),('Regular cavalry|سوارهٔ نظام',300),('Camel artillery|زنبورکچیان',150),('Musicians|موزیکانچیان',133),('Special guards|غلامان مخصوص',121)),
'The military count was reported separately from civilian quarters. Together they give the printed population of 155,736.|سپاهیان جدا از غیرنظامیان محله‌ها شمرده شده‌اند. جمع این دو گروه در متن ۱۵۵٬۷۳۶ نفر است.',[8480])
add('houses-1870','Houses inside and outside the city|خانه‌های داخل و خارج شهر',1870,'108–117','tehran',houses,[houses],maprows('aocsbx',[195],[2558],[2347],[1969],[1488],[1024]),
'The six entries on PDF 117 sum to 9,581. The introductory count on PDF 108 gives 9,580. The outside areas have no single map location.|جمع شش ردیف در صفحهٔ ۱۱۷ پرونده ۹٬۵۸۱ است. در مقدمه در صفحهٔ ۱۰۸ رقم ۹٬۵۸۰ آمده است. محلات خارج شهر نقطهٔ مشخصی روی نقشه ندارند.',[9580])
add('groups-1870','Additional groups in the census|گروه‌های دیگر در سرشماری',1870,'108–109, 116–117','bar',people,[total],plain(('Students living in schools|طلاب ساکن مدارس',1463),('Residents leaving for summer pastures|افراد راهی ییلاق در تابستان',7000),('Residents recorded with disabilities|افراد دارای معلولیت ثبت‌شده',115),('Zoroastrians|زرتشتیان',115),('Europeans|فرنگیان',130),('Armenians|ارامنه',1006),('Jewish residents|یهودیان',1588)),
'These observations can overlap. The earlier narrative on PDF 108–109 reports 1,588 Jewish residents in 160 houses.|گروه‌ها ممکن است همپوشانی داشته باشند. در صفحه‌های ۱۰۸ و ۱۰۹ پرونده از ۱٬۵۸۸ یهودی ساکن ۱۶۰ خانه یاد شده است.')
add('facilities-1870','Buildings and amenities|بناها و امکانات شهری',1870,'117','bar',buildings,[total],plain(('Mosques|مساجد',47),('Schools|مدارس',35),('Tekyehs|تکایا',34),('Bakeries|نانوایی‌ها',180),('Public baths|حمام‌های عمومی',190),('Caravanserais|کاروانسراها',130),('Ice houses|یخچال‌ها',20),('Kilns|کوره‌پزی‌ها',70),('Private stables|اصطبل‌های اختصاصی',277),('Jewish households’ houses|خانه‌های یهودیان',160)),
'The source warns that some buildings may have been missed. The final row is a subset of the houses listed separately.|در متن به احتمال از قلم افتادن برخی بناها اشاره شده است. ردیف آخر بخشی از خانه‌های شمارش‌شده است.')
# 1899
inventory=['All entries|جمع ثبت‌شده',houses,'Shops|دکان','Caravanserais|کاروانسرا','Public baths|حمام عمومی','Mosques and schools|مسجد و مدرسه','Gardens|باغ و باغچه','Tekyehs|تکیه','Ice houses|یخچال','Factories|کارخانه','Barracks|سربازخانه','Churches|کلیسا','Squares|میدان','Hospitals|مریض‌خانه','Synagogues|معبد یهود','State schools|مدرسهٔ دولتی','Stables|طویله','Police deputies|نواب']
i99=maprows('dsbco',
[5514,2705,2546,52,38,23,40,7,8,3,4,2,2,2,0,2,70,10],
[6675,4448,1824,24,59,14,155,9,10,1,1,4,0,0,0,0,117,9],
[5136,2625,2333,60,27,20,9,14,2,2,0,1,1,0,0,0,37,5],
[4854,3372,1403,23,28,6,3,5,4,0,2,0,2,0,0,0,None,6],
[3586,2125,1314,27,30,16,8,8,0,0,0,0,0,0,2,0,52,4])
add('inventory-1899','Buildings in the five quarters|ابنیهٔ پنج محلهٔ شهر',1899,'169','tehran','Entries|موارد ثبت‌شده',inventory,i99,
'The table covers 1899–1900. Zero means none, while Chal Meydan stables were not counted. The final column is police deputies. Some printed totals include these officials, so use the houses column for housing comparisons.|جدول مربوط به ۱۸۹۹ تا ۱۹۰۰ است. صفر یعنی «ندارد» و طویله‌های چال میدان شمارش نشده‌اند. ستون آخر تعداد نواب است. برخی جمع‌های چاپی نواب را نیز در بر دارند. برای مقایسهٔ مسکن ستون خانه را ببینید.',
[25765,15275,9420,186,182,79,215,43,24,6,7,7,5,2,2,2,276,34])
add('inventory-check-1899','Quarter totals in two parts of the book|جمع محله‌ها در جدول و شرح کتاب',1899,'169–232','tehran','Entries|موارد ثبت‌شده',['Summary table|جدول','Quarter description|شرح محله','Police deputies|نواب'],
maprows('dsbco',[5514,None,10],[6675,6664,9],[5136,5131,5],[4854,4848,6],[3586,3582,4]),
'Compare PDF 169 with the headings on PDF 185, 204, 222 and 232. Most differences match the numbers of deputies. Sangalaj differs by 11 with nine deputies.|جدول صفحهٔ ۱۶۹ پرونده را با شرح صفحه‌های ۱۸۵، ۲۰۴، ۲۲۲ و ۲۳۲ مقایسه کنید. بیشتر اختلاف‌ها برابر تعداد نواب است. سنگلج ۹ نایب دارد اما اختلاف دو رقم ۱۱ است.')
# In the 1317 AH register each patuq (a local police district) has a heading.
# Keep the headings and the smaller street or property lists in separate datasets.
# In the UTF-8 transcription, @ starts a patuq and # marks a quarter.
pcols={
't': 'Printed total|جمع چاپی','h':houses,'d':'Shops|دکان','k':'Stalls|دکه','j':'Maghāzeh|مغازه',
'c':'Caravanserais|کاروانسرا','x':'Timchehs|تیمچه','q':'Coffeehouses|قهوه‌خانه',
'b':'Baths|حمام','s':'Stables|طویله و اصطبل','g':'Gardens|باغ و باغچه',
'M':'Mosques and schools jointly|مسجد و مدرسه با هم','m':'Mosques|مسجد','l':'Schools|مدرسه',
'e':'Tekyehs|تکیه','i':'Ice houses|یخچال','w':'State schools|مدرسهٔ دولتی','p':'Prayer houses|نمازخانه',
'f':'Factories|کارخانه','a':'Barracks|سربازخانه','y':'Churches|کلیسا','v':'Squares|میدان','u':'Hospitals|مریض‌خانه',
'r':'Synagogues|معبد یهود','z':'Mills|آسیاب','n':'Storehouses|انبار'
}
patrols=[]
streets={}
pgrange={}
for line in Path('scripts/patrols.txt').read_text(encoding='utf-8-sig').splitlines():
    if not line:continue
    if line.startswith('#'):
        _,district,pg=line.split()
        pgrange[district]=pg
        streets[district]=[]
        continue
    page,desc=line.split(' ',1)
    name,raw=desc.split(';')
    vals={}
    for field in raw.split():
        key,number=('h',field) if field.isdigit() else (field[0],field[1:])
        assert key in pcols and key not in vals,line
        vals[key]=int(number)
    if page.startswith('@'):
        label=both(name)
        patrols.append((int(page[1:]),[q+' · '+x for q,x in zip(both(area[district]),label)],vals))
    else:
        names=[n if n.startswith(x+' · ') else n+' · '+x for n,x in zip(both(name),label)]
        streets[district].append((int(page),names,vals))
def patuq_table(id,title,pg,entries,note):
    keys=[k for k in pcols if any(k in v for _,_,v in entries)]
    rows=[[*names,*[vals.get(k) for k in keys]] for p,names,vals in entries]
    add(id,title,1899,pg,'matrix','Recorded sites|مورد ثبت‌شده',[pcols[k] for k in keys],rows,note)
    data[-1]['sourcePages']=[p for p,n,v in entries]
patuq_table('patrols-1899','Local police districts and the separate market|پاتوق‌های محله‌ها و بازار مستقل','170–240',patrols,
'Each row uses the heading for a police district (patuq) or a joint return. The market on PDF 212 is listed separately. Caravanserais there and on PDF 205 include timchehs. Mohammad Kashi’s 147 shops are 135 + 12. The stable counts on PDF 170 and 188 are ambiguous and left blank. On PDF 188 and 190, houses include other buildings. Printed totals often differ from the details.|هر ردیف از عنوان یک پاتوق یا شرح مشترک چند پاتوق آمده است. بازار صفحهٔ ۲۱۲ جداست. کاروانسراها در این ردیف و صفحهٔ ۲۰۵ تیمچه‌ها را هم شامل می‌شوند. ۱۴۷ دکان محمد کاشی جمع ۱۳۵ و ۱۲ است. رقم طویله در صفحه‌های ۱۷۰ و ۱۸۸ مبهم و خالی است. رقم خانه در صفحه‌های ۱۸۸ و ۱۹۰ عمارات را هم در بر دارد. جمع‌های چاپی در مواردی با تفصیل برابر نیستند.')
qualifiers={
'd': 'The number of shops for Saed od-Dowleh on PDF 175 is unknown.|رقم دکان‌های ساعدالدوله در صفحهٔ ۱۷۵ معلوم نیست.',
's': 'Garden figures include small gardens. The entry for Vahhab counts 13 individual listings on PDF 204.|شمار باغ‌ها باغچه‌ها را نیز در بر می‌گیرد. برای وهاب ۱۳ باغ نام‌برده در صفحهٔ ۲۰۴ شمرده شده‌اند.',
'b': 'The ownership list on PDF 212–220 is separate. Yusef’s 259 houses and 351 shops differ from the heading’s 213 and 357.|سیاههٔ مالکان صفحه‌های ۲۱۲ تا ۲۲۰ جداست. ۲۵۹ خانه و ۳۵۱ دکان یوسف در شرح با ۲۱۳ و ۳۵۷ در عنوان متفاوت‌اند.',
'c': 'The joint return for Mohammad and Hasan includes 395 shops. The heading for Hasan alone gives 372.|در شرح مشترک محمد و حسن ۳۹۵ دکان آمده است. رقم عنوان حسن به‌تنهایی ۳۷۲ است.',
'o': 'Heydar’s two sections list 71 and 241 shops. The heading on PDF 239 reads 32.|دو گذر حیدر ۷۱ و ۲۴۱ دکان دارند. در عنوان او در صفحهٔ ۲۳۹ رقم ۳۲ آمده است.'
}
for district,records in streets.items():
    en,pe=both(area[district])
    q1,q2=both(qualifiers[district])
    patuq_table('lanes-1899-'+district,f'{en} · lanes and properties|{pe} · گذرها و املاک',pgrange[district],records,
    f'Selected building types in the local lists. The second name generally identifies the police district. Shop and facility lists can cover several lanes. Entries may overlap, so use the quarter table for totals. {q1}|گزیده‌ای از انواع بنا در فهرست‌های محلی. نام دوم اغلب نام پاتوق است. فهرست دکان‌ها و بناهای عمومی گاه چند گذر را در بر می‌گیرد. به دلیل احتمال همپوشانی، برای جمع از جدول محله‌ها استفاده کنید. {q2}')

# 1918
area['r']='Shahabad|شاه‌آباد'
p18=maprows('adhsrcqbon',[3990,247],[27260,2705],[12570,1202],[54070,4492],[30030,2999],[42500,3526],[15340,1274],[41010,3726],[49090,4065],[4390,434])
add('estimate-1918','Population estimated from houses|برآورد جمعیت بر پایهٔ خانه‌ها',1918,'248–249','tehran','People / houses|نفر و باب',['Estimated residents|نفوس تخمینی',houses],p18,
'For 1918–19 the Finance Ministry used 10–12 people per house and five per caravanserai with adjustments for court and military staff. Outside districts were excluded. The house counts add to 24,670, compared with 24,660 printed.|در سال ۱۲۹۷ ش وزارت مالیه برای هر خانه ۱۰ تا ۱۲ و برای هر کاروانسرا ۵ نفر در نظر گرفت و شمار کارکنان دربار و نظامیان را تعدیل کرد. محلات خارج شهر در برآورد نیامده‌اند. جمع خانه‌ها ۲۴٬۶۷۰ در برابر رقم چاپی ۲۴٬۶۶۰ است.',[280250,24660])
pr18=maprows('adhskcqbon',
[945,171,9,77,67,612,4,None,5],
[5034,1396,125,418,1184,1833,41,None,37],
[2312,550,80,175,572,866,39,16,14],
[6434,2793,199,458,1500,1416,33,None,35],
[3831,2074,50,428,865,388,7,None,19],
[4697,2449,148,182,929,926,38,13,12],
[2378,875,140,322,259,744,9,15,14],
[8506,2340,57,376,1329,4367,4,None,32],
[6342,2643,164,344,1258,1848,61,None,24],
[817,251,85,333,98,37,9,None,4])
add('property-1918','Residential and rental property|خانه‌های مسکونی و مستغلات اجاره‌ای',1918,'252–254','tehran','Properties|ملک',[total,'Residential houses|خانهٔ مسکونی','Vacant houses|خانهٔ بایر','Vacant shops|دکان بایر','Active houses|خانهٔ دایر','Active shops|دکان دایر','Caravanserais|کاروانسرا','Gardens|باغچه','Baths|حمام'],pr18,
'The city total includes 90 ice houses recorded without a quarter. Blank garden cells are unreported. This inventory lists Qanatabad where the population estimate lists Shahabad. They are kept separate.|جمع شهر ۹۰ یخچال فاقد تفکیک محله را هم شامل می‌شود. خانه‌های خالی ستون باغچه گزارش نشده‌اند. در این فهرست قنات‌آباد آمده و در برآورد جمعیت شاه‌آباد. این دو نام جدا مانده‌اند.',[41386,15542,1507,3113,8061,13037,245,45,196])
# 1853
i53=maprows('aobsc',[232,275,27,205],[2619,2907,958,1661],[1524,1728,302,1222],[1695,2028,751,944],[1802,None,279,1523])
add('houses-1853','Houses in the five old quarters|خانه‌های پنج محلهٔ قدیم',1853,'16–68','tehran','Houses / courtyards|باب و دست',[houses,'Courtyard units (dast)|دست حیاط','Nowkar owners|مالکانِ نوکر','Other owners|سایر مالکان'],i53,
'The chapter dates this survey to 1853, the cover to 1852. One house (bāb) could contain several courtyard units (dast). Nowkar includes officials and people in service. Royal and chief ministerial residences and settlements beyond the gates were excluded. See PDF 16, 20, 24, 36, 48 and 68.|آغاز فصل سال ۱۸۵۳ و پشت جلد ۱۸۵۲ را نشان می‌دهد. هر باب خانه ممکن بود چند دست حیاط داشته باشد. عنوان «نوکر» شامل صاحب‌منصبان و خدمتگزاران هم می‌شد. خانه‌های سلطنتی و صدراعظم و آبادی‌های بیرون دروازه‌ها جدا بودند. صفحه‌های ۱۶، ۲۰، ۲۴، ۳۶، ۴۸ و ۶۸ پرونده را ببینید.',[7872,8697,2028,5844])
add('inventory-1853','What the first inventory counted|آنچه در نخستین سیاهه شمرده شد',1853,'16–18','bar',buildings,[total],plain((houses,7872),('Shops in use|دکان‌های دایر',3791),('Shops out of use|دکان‌های بایر',429),('Other premises|سایر ابنیه',680)),
'The 429 inactive shops include 132 closed, 15 empty, 82 unfinished and 61 ruined in the published breakdown. Those four figures add to 290. The register does not give a population total.|در تفصیل ۴۲۹ دکان بایر، ۱۳۲ بسته، ۱۵ خالی، ۸۲ ناتمام و ۶۱ مخروبه آمده است. جمع این چهار عدد ۲۹۰ است. این سیاهه رقم جمعیت ندارد.',[12772])
add('amenities-1853','Public and commercial premises|بناهای عمومی و تجاری',1853,'17','bar',buildings,[total],plain(('Tekyehs|تکایا',54),('Shrines|امامزاده‌ها',9),('Mosques|مساجد',112),('Schools|مدارس',19),('Armouries and workshops|جبه‌خانه و دارالصناعه',4),('Artillery and arsenal|توپخانه و قورخانه',4),('Baths outside homes|حمام‌های خارج از خانه',153),('Medical and surgical practices|مطب و جراحی',14),('Maktabs|مکتب‌خانه‌ها',14),('Printing houses|چاپخانه‌ها',12),('Government warehouses|انبارهای دولت',2),('Caravanserais and timchehs|کاروانسرا و تیمچه',47),('Mint|ضراب‌خانه',1),('External stables|طویله‌های خارج از خانه',165),('Cisterns|آب‌انبارها',70)),
'The 680 premises are listed separately from houses and shops. The bath count excludes baths attached to houses.|این ۶۸۰ بنا جدا از خانه‌ها و دکان‌ها آمده‌اند. حمام‌های متصل به خانه‌ها در این رقم نیامده‌اند.',[680])
add('facilities-1853','Places of worship, baths and other sites|عبادتگاه‌ها، حمام‌ها و بناهای دیگر',1853,'20–72','tehran',buildings,['Mosques|مساجد','Tekyehs|تکایا','Shrines|امامزاده‌ها','Schools|مدارس','Baths|حمام‌ها','External stables|طویله‌های خارج از خانه','Cisterns|آب‌انبارها'],
maprows('aobsc',[3,3,2,2,14,22,None],[34,12,1,4,53,33,33],[29,17,3,6,30,45,20],[21,12,None,6,33,53,19],[20,10,2,None,16,12,None]),
'Quarter summaries on PDF 20–24, 36, 48 and 68. Arg includes nine attached and five detached baths. Oudlajan lists 34 mosques plus one shrine in the summary and 35 jointly in the detailed list. Separate bazaar lanes are omitted.|خلاصهٔ محله‌ها در صفحه‌های ۲۰ تا ۲۴، ۳۶، ۴۸ و ۶۸ پرونده آمده است. ارگ ۹ حمام متصل و ۵ حمام بیرون از خانه دارد. خلاصهٔ عودلاجان ۳۴ مسجد و یک امامزاده دارد که در تفصیل با هم ۳۵ مورد شده‌اند. راسته‌های مستقل بازار جدا هستند.')
add('market-lanes-1853','Shops and market lanes|دکان‌ها و راسته‌های بازار',1853,'20–75','tehran',buildings,['Shops|دکان‌ها','In use|دایر','Out of use|بایر'],
maprows('aobsc',[128,127,1],[1146,1016,130],[685,538,147],[551,516,35],[506,476,30])+plain(('Separate market lanes|راسته‌های مستقل بازار',1236,None,None)),
'Market lanes are listed separately from the Bazaar residential quarter on PDF 74. The six entries total 4,252 against 4,220 in the city summary. PDF 42 and 57 give alternative counts of 670 for Bazaar and 553 for Sangalaj.|راسته‌های بازار در صفحهٔ ۷۴ پرونده جدا از محلهٔ بازار آمده‌اند. مجموع شش ردیف ۴٬۲۵۲ است در برابر ۴٬۲۲۰ در خلاصهٔ شهر. در صفحه‌های ۴۲ و ۵۷ برای بازار و سنگلج ارقام دیگری برابر ۶۷۰ و ۵۵۳ دیده می‌شود.',[4220,3791,429])
add('lanes-1853','Houses by lane and ownership group|خانه‌ها به تفکیک گذر و گروه مالک',1853,'26–70','matrix','Houses / courtyards|باب و دست',[houses,'Nowkar owners|مالکانِ نوکر','Other owners|سایر مالکان','Courtyard units|دست حیاط'],
plain(('Oudlajan · Hayat-e Shahi and Arab quarter|عودلاجان · حیاط شاهی و محلهٔ عرب‌ها',672,335,337,774),('Oudlajan · Shemiran Gate|عودلاجان · دروازهٔ شمیران',440,214,226,500),('Oudlajan · Sarcheshmeh|عودلاجان · سرچشمه',1058,332,726,1159),('Oudlajan · Oudlajan lane|عودلاجان · گذر عودلاجان',294,77,217,314),('Oudlajan · Armenian and Jewish homes|عودلاجان · خانه‌های ارامنه و یهود',155,None,None,160),
('Bazaar · Ghariban|بازار · غریبان',154,27,127,210),('Bazaar · Qaterchiha|بازار · قاطرچی‌ها و میان گود',121,12,109,125),('Bazaar · Armenian homes|بازار · خانه‌های ارامنه',28,None,None,30),('Bazaar · Kharqaniha|بازار · خرقانی‌ها',39,10,29,None),('Bazaar · Abbasabad|بازار · عباس‌آباد',228,56,172,234),('Bazaar · Malekabad|بازار · ملک‌آباد',152,26,126,164),('Bazaar · Seyyed Naser od-Din|بازار · سید ناصرالدین',47,11,36,53),('Bazaar · Khoda Afarin|بازار · خداآفرین',162,39,123,182),('Bazaar · Haft Tan|بازار · هفت تن',63,4,59,79),('Bazaar · Hammam Chal|بازار · حمام چال',96,28,68,120),('Bazaar · Pachenar|بازار · پاچنار',244,66,178,289),('Bazaar · Jameh Mosque|بازار · مسجد جامع',88,9,79,109),('Bazaar · Nowruz Khan|بازار · نوروزخان',101,14,87,132),
('Sangalaj · Galubandak|سنگلج · گلبندک',308,164,144,403),('Sangalaj · Qurkhaneh|سنگلج · قورخانه',165,85,80,175),('Sangalaj · Afsharha|سنگلج · افشارها',231,95,136,249),('Sangalaj · Dabbaghkhaneh|سنگلج · دباغ‌خانه',227,65,162,241),('Sangalaj · Dar-e Khaneqah|سنگلج · درب خوان‌گاه',226,125,101,288),('Sangalaj · Baba Faraj|سنگلج · پایین، جمعی بابا فرج',485,217,268,617),
('Chal Meydan · unnamed|چال میدان · بی‌نام',802,118,684,None),('Chal Meydan · Sar Pulak|چال میدان · سر پولک',275,40,235,None),('Chal Meydan · Hammam Khanom|چال میدان · حمام خانم',420,78,342,None),('Chal Meydan · Bagh-e Pesteh Beyg|چال میدان · باغ پسته بیگ',305,43,262,None)),
'The named sections and separately enumerated communities on PDF 26, 37–39, 49–55 and 69–70 use two measures. Do not add courtyard units to houses. Smaller alley registers remain in the scan.|گذرها و گروه‌های جداگانهٔ صفحه‌های ۲۶، ۳۷ تا ۳۹، ۴۹ تا ۵۵ و ۶۹ تا ۷۰ با دو واحد ثبت شده‌اند. تعداد دست حیاط را با تعداد باب خانه جمع نکنید. جزئیات کوچه‌های کوچک‌تر در تصویر کتاب است.')
add('gates-1853','Settlements outside the gates|آبادی‌های بیرون دروازه‌ها',1853,'97–100','matrix','Sites|مورد',[houses,'Shops|دکان‌ها','Mosques|مسجد','Caravanserais|کاروانسرا','Kilns|کوره','Gardens|باغ'],
plain(('Mohammadiyeh Gate|دروازهٔ محمدیه',75,90,None,6,None,None),('Shah Abdolazim Gate|دروازهٔ شاهزاده عبدالعظیم',None,76,1,3,20,None),('Dulab Gate|دروازهٔ دولاب',None,7,None,None,13,None),('Shemiran Gate|دروازهٔ شمیران',41,20,1,None,None,9),('Barbari quarter|محلهٔ بربری‌ها',29,6,1,None,None,None),('Dowlat Gate|دروازهٔ دولت',None,None,None,None,None,3),('Qazvin Gate|دروازهٔ قزوین',None,14,None,2,None,None)),
'These sites were excluded from the city inventory. The summary also lists three baths and five stables. The Qazvin shop count combines 11 active and three vacant. Some itemized totals differ from the summary.|این محل‌ها در جمع شهر نیستند. در خلاصه سه حمام و پنج طویله نیز آمده است. شمار دکان‌های قزوین از جمع ۱۱ دایر و سه بایر به دست آمده است. بعضی جزئیات با خلاصه یکسان نیستند.',[115,204,3,11,33,12])
add('ownership-1853','Ownership and courtyard units|گروه مالکان و دست حیاط',1853,'16–17','matrix','Houses / courtyards|باب و دست',[houses,'Courtyard units|دست حیاط'],
plain(('Nowkar · 4–5 courtyards|نوکر · چهار یا پنج دست',20,86),('Nowkar · 1–3 courtyards|نوکر · یک تا سه دست',2008,2494),('Raʿiyat and tradespeople|رعایا و کسبه',5575,5839),('Armenian owners|ارامنه',96,180),('Turkmen owners|تراکمه',44,None),('Jewish owners|یهود',129,134)),
'The register mixes occupations, social status and religious or ethnic identity. Its last three groups include 269 houses and reportedly 278 courtyard units. The two available courtyard counts alone sum to 314. The missing count is left blank.|در این فهرست شغل و جایگاه اجتماعی با هویت دینی یا قومی درآمیخته است. برای سه گروه آخر ۲۶۹ باب خانه و ۲۷۸ دست حیاط ثبت شده، اما جمع دو رقم موجود دست حیاط به تنهایی ۳۱۴ می‌شود. رقم غایب خالی مانده است.',[7872,8697])
add('courtyards-1853','Houses by number of courtyards|خانه‌ها بر پایهٔ شمار حیاط',1853,'24, 36, 48','tehran','Houses / courtyards|باب و دست',['1–3 · houses|۱ تا ۳ · باب','1–3 · courtyards|۱ تا ۳ · دست','4–5 · houses|۴ تا ۵ · باب','4–5 · courtyards|۴ تا ۵ · دست'],
maprows('obs',[2615,2891,4,16],[1518,1706,6,22],[1689,2002,6,26]),
'Three quarters use these ranges. The 22 courtyards printed for six larger Bazaar houses fall short of the implied minimum of 24. Arg groups three to five courtyards together and is excluded.|این دسته‌بندی در سه محله آمده است. برای شش خانهٔ بزرگ بازار ۲۲ دست نوشته شده که از حداقل ۲۴ کمتر است. در ارک سه تا پنج دست یک گروه است و در این جدول نیامده است.')
add('arg-1853','The citadel’s houses in detail|تفصیل خانه‌های ارک',1853,'20','bar',houses,[houses],
plain(('Amirs and khans|امرا و خوانین',27),('Nowkar · one or two courtyards|نوکر · یک یا دو دست',55),('Scholars|علما و فضلا',10),('Raʿiyat|رعیتی',107),('Turkmens|ترکمان‌ها',33)),
'The five categories add to 232. The earlier summary on the same page assigns 27 houses to nowkar, while the detail assigns 27 to amirs and khans and 55 to nowkar. Both versions are preserved.|جمع این پنج گروه ۲۳۲ است. در خلاصهٔ همان صفحه ۲۷ باب به نوکر نسبت داده شده اما در تفصیل ۲۷ باب از آن امرا و خوانین و ۵۵ باب از آن نوکر است. هر دو روایت حفظ شده‌اند.',[232])
# The smallest named returns take precedence over their headings in this list.
stalls53=[]
def stalls(code,lines):
    en,pe=both(area[code])
    for line in lines.strip().splitlines():
        page,entry=line.split(' ',1)
        label,values=entry.split(';')
        e,p=both(label)
        vals=[int(v) if v!='-' else None for v in values.split()]
        stalls53.append((int(page),[f'{en} · {e}',f'{pe} · {p}',*vals]))
stalls('o','''
27 Arab quarter and Hayat Shahi|محلهٔ عرب‌ها و حیاط شاهی;290 236 54
27 Pamenar and Shemiran Gate|پامنار و دروازهٔ شمیران;276 249 27
28 Sar-e Chalanbak|سرچلنبک;142 129 13
29 Sarcheshmeh|سرچشمه;229 194 35
29 Oudlajan lane|سرگذر عودلاجان;191 187 4
30 Jewish quarter|محلهٔ یهودی‌ها;18 - -
''')
stalls('b','''
42 Hammam Chal|حمام چال;57 40 17
42 Khoda Afarin and Haft Tan|خداآفرین و هفت تن;64 54 10
43 Abdolazim Gate and Qaterchiha|دروازهٔ عبدالعظیم و تکیهٔ قاطرچی‌ها;75 62 13
43 Jameh Mosque|مسجد جامع;100 95 5
44 Nowruz Khan|نوروز خان;44 33 11
44 Abbasabad|عباس‌آباد;107 88 19
45 Pachenar|پاچنار;130 90 46
45 Seyyed Naser od-Din|سید ناصرالدین;35 31 4
46 Pachenar and Ghariban|پاچنار و غریبان;22 12 10
46 Malekabad|ملک‌آباد;36 25 11
''')
stalls('s','''
57 Dam-e Chal Hesar|دم چال حصار;9 9 -
57 Unnamed group|گروه بی‌نام;32 29 3
57 Qurkhaneh lane|گذر قورخانه;30 29 1
58 Sanduqdar market|بازارچهٔ صندوق‌دار;69 68 1
58 Galubandak crossing|چهارراه گلبندک;50 49 1
59 Mashhadi Haji Ali|مشهدی حاجی علی;18 18 -
59 Abbas Qoli Khan|عباس قلی خان;28 28 -
59 Mirza Hossein Hakimbashi|میرزا حسین حکیم‌باشی;10 10 -
59 Gondashluha|گندشلوها;13 13 -
59 Dabbaghkhaneh|دباغ‌خانه;40 36 4
60 Tekyeh and school endowments|موقوفات تکیه و مدرسه;25 25 -
60 Mirza Abolhasan Khan|میرزا ابوالحسن خان;30 27 3
61 Dar-e Khvangah · unnamed|درب خوان‌گاه · بی‌نام;13 11 2
61 Emam Qoli market|بازارچهٔ امام قلی;8 7 1
61 Ab-Bakhshkan · endowment|آب‌بخش‌کن · موقوفه;13 13 -
61 Haji Rajab Ali’s heirs|ورثهٔ حاجی رجب علی;17 16 1
62 School endowments|موقوفات مدرسه;7 7 -
62 Ab-Bakhshkan · unnamed|آب‌بخش‌کن · بی‌نام;14 13 1
62 Haji Esmail House|درب خانهٔ حاجی اسماعیل;18 18 -
62 Mirza Yusef market|بازارچهٔ میرزا یوسف;14 5 9
63 Mohammad Hasan Sanduqdar|محمدحسن صندوق‌دار;19 18 1
63 Mir Shaban House|خانهٔ میر شعبان;27 21 6
63 Vali lane|گذر والی;51 50 1
''')
add('shop-status-1853','Shops in use and out of use by lane|دکان‌های دایر و بایر گذرها',1853,'27–30, 42–46, 57–64','matrix',buildings,[total,'In use|دایر','Out of use|بایر'],[r for p,r in stalls53],
'For three quarters the register divides shops into smaller local lists. Each lane total and each status count follows the text. The two status counts differ from the total for Pachenar on PDF 45. Blanks mean no separate figure.|سیاههٔ دکان‌های سه محله به گروه‌های کوچک‌تر تقسیم شده است. جمع هر ردیف و ارقام دایر و بایر از متن آمده‌اند. در پاچنار در صفحهٔ ۴۵ جمع دو وضعیت با کل برابر نیست. خانهٔ خالی یعنی رقم جداگانه نیامده است.')
data[-1]['sourcePages']=[p for p,r in stalls53]
add('market-facilities-1853','Buildings in the separate market lanes|بناهای راسته‌های مستقل بازار',1853,'74','bar',buildings,[total],
plain(('Caravanserais|کاروانسرا',17),('Timchehs|تیمچه',3),('Mosques|مسجد',5),('Baths|حمام',7),('Drinking fountains|سقاخانه',4),('Armouries|جبه‌خانه',2),('Chehel Tan|چهل تن',None),('Shrines|امامزاده',1),('Mint|ضراب‌خانه',1),('School|مدرسه',1),('Qeysariyeh|قیصریه',1)),
'The summary gives 52 sites in addition to 1,236 shops. The individually numbered categories add to 42. Chehel Tan has no separate number.|در خلاصهٔ راسته‌های بازار ۵۲ مکان علاوه بر ۱٬۲۳۶ دکان آمده است. جمع ردیف‌های دارای رقم ۴۲ است. برای چهل تن شماره‌ای جداگانه درج نشده است.',[52])
stalls53=[]
stalls('b','''
76 Zell os-Soltan market|بازارچهٔ ظل‌السلطانی;41 41 -
76 Shah Mosque endowment|وقف مسجد شاه;42 42 -
77 Takhteh Pol · moat|تخته پل · لب خندق;22 22 -
77 Takhteh Pol · armoury|تخته پل · متصل به قورخانه;25 25 -
77 Takhteh Pol · new shops|تخته پل · دکان‌های تازه‌ساز;42 - -
78 Takhteh Pol · Beyglarbeygi|تخته پل · بیگلربیگی;14 12 2
78 Unnamed group · PDF 78|گروه بی‌نام · صفحهٔ ۷۸;20 20 -
78 Goldsmiths’ market|بازار زرگرها;33 33 -
79 Aqa Mehdi Navvab · endowed land|آقامهدی نواب · زمین وقفی;16 16 -
79 Aqa Mehdi Navvab · own land|آقامهدی نواب · زمین ملکی;22 22 -
79 Unnamed group · PDF 79|گروه بی‌نام · صفحهٔ ۷۹;14 14 -
80 Abdollah Khan School|مدرسهٔ عبدالله خان;6 6 -
80 Marvi School|مدرسهٔ خان مروی;9 9 -
80 Unnamed group · PDF 80|گروه بی‌نام · صفحهٔ ۸۰;13 13 -
80 Haji Mohammad Baqer|حاجی محمدباقر;12 12 -
81 Unnamed group · PDF 81|گروه بی‌نام · صفحهٔ ۸۱;25 25 -
82 Unnamed group · PDF 82|گروه بی‌نام · صفحهٔ ۸۲;5 5 -
82 Seyyed osh-Shohada endowment|وقف سیدالشهدا;14 14 -
83 Beside Haji Molla Ali|جنب کاروانسرای حاجی ملاعلی;15 15 -
83 Dowlat market|بازار دولت;107 107 -
84 Takhteh Pol to Ali Qoli Mirza|تخته پل تا علی قلی میرزا;130 104 26
''')
add('market-status-1853','Shop status in the separate market lanes|وضعیت دکان‌های راسته‌های مستقل بازار',1853,'76–84','matrix',buildings,[total,'In use|دایر','Out of use|بایر'],[[r[0].split(' · ',1)[1],r[1].split(' · ',1)[1],*r[2:]] for p,r in stalls53],
'Groups with their own totals in the detailed market list. The four Takhteh Pol groups on PDF 77–78 sum to 103. The last entry excludes four separately counted stalls. A blank indicates no separately stated count.|گروه‌های دارای جمع مستقل در تفصیل بازار. جمع چهار گروه تخته پل در صفحه‌های ۷۷ تا ۷۸ برابر ۱۰۳ است. در ردیف آخر چهار دکهٔ جداگانه در شمار دکان‌ها نیامده است. جای خالی یعنی رقم جداگانه ثبت نشده است.')
data[-1]['sourcePages']=[p for p,r in stalls53]
rooms53=[]
for line in '''
80 Goldsmiths|زرگرها;17 4 15 - 10
81 Aqa Ahmad|آقا احمد;77 21 56 - -
84 Dowlat · five sites|دولت · پنج بنا;367 128 120 - -
86 Haji Molla Ali|حاجی ملا علی;- 31 48 - -
86 Haji Seyyed Mohsen|حاجی سید محسن;- 49 17 2 2
86 Haji Hasan Kolahduz|حاجی حسن کلاهدوز;- 138 68 - 2
87 Armenian caravanserai|کاروانسرای ارامنه;- 36 13 - 7
87 Khodayi|خدایی;- 49 - 6 2
88 Haji Zaman|حاجی زمان;37 6 18 4 -
88 Naqqareh Khaneh|نقاره‌خانه;- 9 27 2 2
88 Mint passage|دالان ضراب‌خانه;- 26 - - 2
89 Qeysariyeh|قیصریه;15 - - - -
89 Sheikh Jafar|شیخ جعفر;41 14 20 7 -
90 Haji Abutaleb|حاجی ابوطالب;- 6 32 - -
90 Shah|شاه;- 32 37 - 2
91 Haji Abdolvahhab|حاجی عبدالوهاب;- 13 24 14 2
91 Now|نو;- 35 12 14 3
92 Haji Nad Ali|حاجی نادعلی;- 8 19 12 -
92 Sheikh Reza timcheh|تیمچهٔ شیخ رضا;- 13 9 - -
92 Soleyman Khan timcheh|تیمچهٔ سلیمان خان;- 11 16 12 2
93 Dust Ali Khan|دوست علی خان;- 16 24 12 1
93 Dalan Deraz|دالان دراز;- 52 24 4 2
93 Yazdiha|یزدی‌ها;26 14 8 4 -
94 Haji Kamal · old|حاجی کمال · کهنه;- 11 16 4 -
94 Navvab and Zia os-Saltaneh|نواب و ضیاءالسلطنه;- 59 - - 10
94 Haji Kamal|حاجی کمال;- 10 18 4 -
94 Mirza Esmail|میرزا اسماعیل;- 12 18 4 -
95 Kaj Gardan|کج گردن;47 13 30 - -
96 Golshan|گلشن;41 10 19 4 -
96 Golshan · Haji Ali Qoli|گلشن · حاجی علی قلی;39 12 21 4 -
96 Alam Shekan|عالم شکن;48 16 28 4 -
'''.strip().splitlines():
    p,entry=line.split(' ',1)
    label,numbers=entry.split(';')
    rooms53.append((int(p),[*both(label),*[int(v) if v!='-' else None for v in numbers.split()]]))
add('caravanserai-1853','Inside the caravanserais and timchehs|حجره‌ها و دکه‌های کاروانسراها و تیمچه‌ها',1853,'80–96','matrix','Units|واحد',['Stated size|تعداد ثبت‌شده','Passages|دالان‌ها','Courtyard|صحن','Corners|زاویه‌ها','Stalls|دکه‌ها'],[r for p,r in rooms53],
'The entries count interior units, including shops and rooms. Passage and courtyard groups use printed subtotals when available, otherwise the listed parts are added. Stalls are separate. Other spaces, such as stables, are omitted. Section counts do not always match the stated size.|این فهرست شمار واحدهای درون بنا مانند حجره و دکان را نشان می‌دهد. برای دالان‌ها و صحن از جمع چاپی استفاده شده و در نبود آن، ارقام بخش‌ها جمع شده‌اند. دکه‌ها جدا هستند. فضاهای دیگری مانند طویله نیامده‌اند. حاصل جمع قسمت‌ها همیشه با تعداد ثبت‌شده برابر نیست.')
data[-1]['sourcePages']=[p for p,r in rooms53]
alley_rows=[]
alley_pages=[]
for line in '''
49 Mirza Kuchak Ashtiani to Monajjem Bashi|میرزا کوچک آشتیانی تا منجم‌باشی;38 15 23 53
50 Mirza Qorban to Kuchak Mohsen Mirza|میرزا قربان تا کوچک محسن میرزا;12 7 5 20
50 Zaki Khan|زکی‌خان;15 8 7 17
50 Mohsen Mirza to Galubandak|محسن میرزا تا سرگلبندک;19 4 15 23
50 Galubandak to Mostowfi Mehdi Olya|گلبندک تا مستوفی مهدعلیا;38 21 17 58
50 Mirza Abdolkarim to Haji Molla Mehdi|میرزا عبدالکریم تا حاجی ملامهدی;24 8 16 40
50 Mohammad Reza Khan to Mirza Zaki Nuri’s heirs|محمدرضا خان تا ورثهٔ میرزا زکی نوری;31 16 15 45
50 Mirza Yusef to Yakhchal|میرزا یوسف تا دم یخچال;26 13 13 30
50 Chaparkhaneh to Ali Reza Khan|چاپارخانه تا علی‌رضا خان;15 12 3 18
50 Mohammad Reza Khan Nasqchi|محمدرضا خان نسقچی;14 13 1 16
51 Gholamha-ye Bahramvand|غلام‌های بهرام‌وند;28 21 7 -
51 Shir Mohammad to Abed tekyeh|شیرمحمد تا تکیهٔ عابد;11 8 3 17
51 Abbas Qoli Khan to Qurkhaneh tekyeh|عباس‌قلی خان تا تکیهٔ قورخانه;37 18 19 48
51 Gandsheluha, Sherbatdarha and Mashhadi Ali Mohammad|گندشلوها و شربت‌دارها و مشهدی علی محمد;98 47 51 102
51 Abbas Ali Khan|عباس علی خان;67 38 29 73
51 Afsharha · unnamed|افشارها · بی‌نام;44 25 19 45
52 Mirza Hossein Hakim Bashi and Mirza Abdolrahim|میرزا حسین حکیم‌باشی و میرزا عبدالرحیم;29 23 6 38
52 Mirza Hossein|میرزا حسین;14 10 4 21
52 Gandsheluha|گندشلوها;35 11 24 -
52 Bajmaluha|باجمالوها;40 17 23 -
52 Qarqaniha|قرقانی‌ها;69 28 41 70
52 Aqa Hashem|آقاهاشم;22 10 13 24
52 Seyyed Rabi Khan|سید ربیع خان;38 7 31 40
53 Mohammad Hasan Khan|محمدحسن خان;22 12 10 24
53 Mirza Enayat|میرزا عنایت;32 8 24 33
53 Haji Vakil|حاجی وکیل;13 4 9 14
53 Haji Baba (Arabha)|حاجی بابا (عرب‌ها);19 6 12 -
53 Dehbashi Rajab Ali|دهباشی رجب‌علی;18 3 15 19
53 Jahan Shahi|جهان‌شاهی;29 5 14 30
53 Mohammad Hossein Khan Firuzkuhi|محمدحسین خان فیروزکوهی;17 7 10 20
53 Molla Hossein|ملاحسین;9 4 5 10
53 New houses by Haji Rajab Ali’s garden|خانه‌های جدید پهلوی باغ حاجی رجب‌علی;8 - - -
54 Aqa Mirza Hashem|آقا میرزا هاشم;29 12 7 35
54 Bagh-e Alvand · upper lane|باغ الوند · درب خوان‌گاه;32 15 17 39
54 Sadri bath to Dar-e Khaneqah|حمام صدری تا درب خوان‌گاه;9 3 6 10
54 Haji Molla Jafar Mosque to Faraj Iravani|مسجد حاجی ملاجعفر تا فرج ایروانی;7 5 2 12
54 Dar-e Khaneqah to Monshi ol-Mamalek|درب خوان‌گاه تا منشی‌الممالک;20 10 10 35
54 Mirza Reza Qoli bath to Ab Bakhsh Kon|حمام میرزا رضاقلی تا آب‌بخش‌کن;92 54 38 115
54 Mazandaraniha|مازندرانی‌ها;19 13 6 22
55 Jalayir Khorasani and Haji Esmail|جلایر خراسانی و حاجی اسماعیل;22 10 12 24
55 Karbalai Nasrollah|کربلایی نصرالله;6 3 3 -
55 Bagh-e Alvand · lower lane|باغ الوند · گذر پایین;51 34 17 72
55 Aqa Seyyed Mohammad and Haji Hossein|آقا سید محمد و حاجی حسین;18 10 8 19
55 Haji Baqqal|حاجی بقال;9 3 6 10
55 Haji Rajab Ali|حاجی رجب‌علی;107 59 48 119
55 Kermaniha to Chal Hesar|کرمانی‌ها تا چال حصار;17 7 10 20
55 Ramazan to Qomiha|رمضان تا قمی‌ها;39 10 29 43
56 Lower lane to Haji Mirza Yusef|کوچهٔ پایین تا حاجی میرزا یوسف;23 5 18 30
56 Vali to Khalajha|والی تا خلج‌ها;50 30 20 -
56 Khalajha|خلج‌ها;10 5 5 11
56 Baba Faraj|بابا فرج;38 12 26 -
56 Behind Seyyed Naser od-Din|پشت سید ناصرالدین;7 2 5 -
56 Mostafa Khan Mafi|مصطفی خان مافی;11 4 7 12
56 Safi Yar Khan|صفی یارخان;23 11 12 -
56 Kordbachehha|کردبچه‌ها;26 7 19 -
56 Behind Khosrow Khan’s garden|پشت باغ خسروخان;56 18 38 -
56 Torkamanha|ترکمان‌ها;11 - - -
56 Armeniha|ارمنی‌ها;42 - - 44
'''.strip().splitlines():
    p,rest=line.split(' ',1)
    label,counts=rest.split(';')
    alley_rows.append([*both(label),*[int(x) if x!='-' else None for x in counts.split()]])
    alley_pages.append(int(p))
add('alleys-1853','Sangalaj · houses by alley|سنگلج · خانه‌ها به تفکیک کوچه',1853,'49–56','matrix','Houses / courtyards|باب و دست',[houses,'Nowkar owners|مالکانِ نوکر','Other owners|سایر مالکان','Courtyard units|دست حیاط'],alley_rows,
'These entries fall under the six larger Sangalaj sections in the lane register. Many stretches are identified by their endpoints. The original owner counts sometimes disagree with the house totals, including Jahan Shahi, where they add to 19 against 29 houses.|این ردیف‌ها زیرمجموعهٔ شش گذر بزرگ سنگلج هستند. بسیاری از مسیرها با آغاز و پایانشان مشخص شده‌اند. گاه جمع دو گروه مالکان با شمار خانه‌ها نمی‌خواند، از جمله در جهان‌شاهی که حاصل جمع ۱۹ است و شمار خانه‌ها ۲۹.')
data[-1]['sourcePages']=alley_pages
for d in data:
    pages={
        'lanes-1853':[26]*5+[37]+[38]*8+[39]*4+[49,51,51,52,54,55,69,69,69,70],
        'gates-1853':[97,98,98,99,99,100,100],
        'courtyards-1853':[24,36,48],
        'houses-1853':[20,24,36,48,68],
        'facilities-1853':[21,24,36,48,68],
        'market-lanes-1853':[22,25,36,48,70,74],
    }.get(d['id'])
    if pages:
        assert len(pages)==len(d['rows'])
        d['sourcePages']=pages

# Name normalization for cross-round lookups. Match the 1922 and 1932 spelling in census.js.
def canonical(text):
    return text.replace("Sangelaj","Sangalaj").replace("Qajariyeh","Qajariyyeh").replace("شهرنو","شهر نو").replace("ارگ","ارک")
for d in data:
    for row in d['rows']:
        row[0]=canonical(row[0])
        if row[1]=='ارگ' or row[1]=='شهرنو': row[1]=canonical(row[1])
for d in data:
    if d['id']=='lanes-1853':
        d['note'][0]=d['note'][0].replace('Smaller alley registers remain in the scan.', 'The Sangalaj alley register gives the next level of detail.')
        d['note'][1]=d['note'][1].replace('جزئیات کوچه‌های کوچک‌تر در تصویر کتاب است.', 'جزئیات کوچه‌های سنگلج در جدول جداگانه آمده‌اند.')
    if d['id'].startswith('entries-1884-'):
        d['sourcePages']=[int(r[0].split('PDF ')[1].split('.')[0]) for r in d['rows']]
    if d['id']=='property-1918':
        d['note'][0]+=' The districts list 1,057 vacant houses and 44 gardens against 1,507 and 45 in the summary.'
        d['note'][1]+=' جمع محله‌ها برای خانه‌های بایر و باغچه‌ها ۱٬۰۵۷ و ۴۴ در برابر ۱٬۵۰۷ و ۴۵ در خلاصه است.'
    if d['id']=='houses-1853':
        d['note'][0]+=' The ownership split differs from the city summary by 289 houses.'
        d['note'][1]+=' تفکیک مالکیت با خلاصهٔ شهر ۲۸۹ باب تفاوت دارد.'
data.sort(key=lambda d:d['year'])
# The paired series are derived from the page-specific records, including data/census.js.
census=json.loads(Path('data/census.js').read_text(encoding='utf8').split('=',1)[1].rstrip('; \n'))
all_d={d['id']:d for d in data+census}
paired_name='Qajariyyeh / Sharq|قاجاریه / شرق'
pairs=[]
persian_dates={1853:1231,1870:1248,1884:1263,1899:1278,1918:1297,1922:1301,1932:1311}
def compare(id,title,unit,sources,note):
    names={}
    source_pages=[]
    cols=[]
    years=[]
    data_by_district=[]
    for src,which,*suffix in sources:
        d=all_d[src]
        y=d['year']
        years.append(y)
        if d['pages'] not in source_pages:source_pages.append(d['pages'])
        line={}
        for row in d['rows']:
            n=row[0]
            if n=='Separate market lanes': continue
            if n in ['Qajariyyeh','Sharq']: n=both(paired_name)[0];names[n]=both(paired_name)[1]
            else: names[n]=row[1]
            if isinstance(which,int): number=row[2+which]
            else:
                vals=[row[2+i] for i in which if row[2+i]!=None]
                number=sum(vals) if vals else None
            assert n not in line
            line[n]=number
        data_by_district.append(line)
        suff=both(suffix[0]) if suffix else ['','']
        cols.append([('1899–1900' if y==1899 else str(y))+suff[0],('۱۲۷۸–۷۹' if y==1899 else fa(persian_dates[y]))+suff[1]])
    rows=[[n,p,*[record.get(n) for record in data_by_district]] for n,p in names.items() if any(record.get(n)!=None for record in data_by_district)]
    dates=[f'{min(years)}–{max(years)}',fa(persian_dates[min(years)])+'–'+fa(persian_dates[max(years)])+' ش']
    pair=dict(id='compare-'+id,title=both(title),year=max(years),date=dates,pages=', '.join(source_pages),kind='tehran',unit=both(unit),cols=cols,rows=rows,note=both(note))
    pairs.append(pair)
compare('population','Residents across census rounds|جمعیت محله‌ها در دوره‌های مختلف',people,[
 ('population-1870',0,' · civilians| · غیرنظامی'),('population-1884-a',0,' · I| · ۱'),('population-1884-b',0,' · II| · ۲'),('estimate-1918',0,' · estimate| · برآورد'),('districts-1301',0),('districts-1311',0)],
 'Names link records with changing boundaries. Both 1884 accounts are shown. The 1918 estimate excludes outlying areas. The 1922 municipal count excludes separately counted residents. The 1932 count includes adjoining suburbs. District 7 is paired by number and area (PDF 263 and 321).|نام‌ها مبنای تطبیق‌اند و مرزها تغییر کرده‌اند. هر دو گزارش ۱۲۶۳ آمده است. برآورد ۱۲۹۷ حومه و آمار بلدی ۱۳۰۱ افراد جداگانه‌شماری‌شده را در بر نمی‌گیرد. در ۱۳۱۱ حومهٔ متصل هم آمده است. ناحیهٔ هفت بر پایهٔ شماره و مساحت تطبیق داده شد (صفحه‌های ۲۶۳ و ۳۲۱).')
compare('housing','Housing across census rounds|خانه‌ها در دوره‌های مختلف',houses,[
 ('houses-1853',0),('houses-1870',0),('houses-1884-a',[0,1]),('inventory-1899',1),('estimate-1918',1),('housing-1301',0),('homes-1311',0)],
 'Counts refer to physical houses. A house could contain multiple courtyards or households. The 1884 figure adds private and rented houses. The 1918 count comes from the population estimate. The 1932 list includes buildings under construction. Boundaries changed. A blank means no matching entry.|واحد مقایسه باب خانه است. در ۱۲۶۳ خانه‌های شخصی و اجاره‌ای با هم جمع شده‌اند. برای ۱۲۹۷ از سیاههٔ برآورد نفوس استفاده شده است. در ۱۳۱۱ ساختمان‌های در حال ساخت هم آمده‌اند. مرزها تغییر کرده‌اند. خانهٔ خالی یعنی ردیف همتا یافت نشد.')
compare('density','Population density on matched areas|تراکم جمعیت در مساحت‌های متناظر','People per hectare|نفر در هکتار',[
 ('density-1301',0),('density-1311',0)],
 'The density tables use the same reported district areas. District 7 is Qajariyyeh and later Sharq, both 2,074,600 m². The 1932 table excludes suburbs beyond the former moat except Shahr-e Now. Densities are as printed.|مساحت ثبت‌شدهٔ نواحی در دو جدول یکسان است. ناحیهٔ هفت با دو نام قاجاریه و شرق ۲٬۰۷۴٬۶۰۰ متر مربع است. جدول ۱۳۱۱ حومهٔ بیرون خندق را به‌جز شهر نو به حساب نیاورده است. تراکم‌ها عین ارقام چاپی‌اند.')
compare('households','Households a decade apart|خانوارها به فاصلهٔ یک دهه','Households|خانوار',[
 ('housing-1301',1),('households-1311',0)],
 'The 1922 columns use the opening district summary. The 1932 totals include separately enumerated households. The same number and printed area link district 7 under its two names.|برای ۱۳۰۱ از خلاصهٔ نواحی در آغاز فصل استفاده شد. جمع ۱۳۱۱ شامل خانوارهای جداگانه‌شماری‌شده است. ناحیهٔ هفت با دو نام، شماره و مساحت یکسان دارد.')
compare('shops','Shops by quarter over time|دکان‌های محله‌ها در گذر زمان',buildings,[
 ('market-lanes-1853',0),('inventory-1899',2),('property-1918',[3,5]),('shopfronts-1311',[0,1])],
 'The first survey counted 1,236 shops in separate market lanes, omitted here. The later property and frontage figures add active and inactive shops, excluding construction. Changes in coverage limit comparisons.|در نخستین آمار ۱٬۲۳۶ دکان راسته‌های مستقل بازار جدا آمده و اینجا منظور نشده‌اند. در دو آمار آخر دکان‌های دایر و بایر با هم جمع شده‌اند. دکان‌های در حال ساخت کنار گذاشته شده‌اند. دامنهٔ شمارش تغییر کرده است.')
compare('schools','Schools and mosques by quarter|مدرسه‌ها و مسجدهای محله‌ها',buildings,[
 ('facilities-1853',0,' · mosques| · مسجد'),('facilities-1853',3,' · schools| · مدرسه'),('inventory-1899',5,' · combined| · مشترک'),('inventory-1899',15,' · state schools| · مدرسهٔ دولتی'),('schools-1311',[3,4],' · mosques| · مسجد'),('schools-1311',[1,2],' · traditional| · مدرسهٔ قدیم'),('schools-1311',0,' · modern| · مدرسهٔ جدید')],
 'The middle register combines mosques and schools but lists state schools separately. The final register distinguishes modern and traditional schools. Active and inactive entries are added where both were recorded. Rooms are excluded.|در گزارش میانی مسجد و مدرسه با هم و مدارس دولتی جدا آمده‌اند. در گزارش آخر مدارس جدید و قدیم از هم تفکیک شده‌اند. در صورت وجود، شمار بناهای دایر و بایر با هم جمع شده‌اند. تعداد اتاق‌ها وارد محاسبه نشده است.')
compare('baths','Bathhouses across the city|حمام‌های شهر در چند دوره',buildings,[
 ('facilities-1853',4),('inventory-1899',4),('property-1918',8),('baths-1311',[0,1])],
 'Baths differ in scope. The earliest Arg entry includes nine attached baths. In 1899 only public baths were counted. The 1932 series combines active and inactive baths, excluding furnace rooms.|دامنهٔ شمارش حمام‌ها متفاوت است. در نخستین ردیف ارک ۹ حمام متصل به خانه هم آمده‌اند. آمار ۱۲۷۸ فقط حمام عمومی است. در ۱۳۱۱ حمام‌های دایر و بایر جمع شده‌اند و تون حمام جداست.')
compare('stables','Stables by quarter|اصطبل‌ها و طویله‌های محله‌ها',buildings,[
 ('facilities-1853',5),('inventory-1899',16),('transport-1311',[4,5])],
 'The first count covers stables outside houses. In 1899 the register explicitly says Chal Meydan was uncounted. Both active and inactive stables appear in 1932.|آمار نخست به طویله‌های خارج خانه مربوط است. در آمار ۱۲۷۸ قید شده که طویله‌های چال میدان شمارش نشده‌اند. در ۱۳۱۱ اصطبل‌های دایر و بایر با هم آمده‌اند.')
compare('caravanserais','Caravanserais by quarter|کاروانسراهای محله‌ها',buildings,[
 ('inventory-1899',3),('property-1918',6),('transport-1311',[2,3])],
 'The 1918 register lists active rental properties. For 1932 both active and inactive caravanserais are included. Names are aligned without assuming fixed boundaries.|سیاههٔ ۱۲۹۷ مستغلات اجاره‌ای دایر را آورده است. برای ۱۳۱۱ کاروانسراهای دایر و بایر با هم منظور شده‌اند. تطبیق بر پایهٔ نام به معنی ثابت ماندن حدود محله نیست.')
compare('cisterns','Water cisterns by quarter|آب‌انبارهای محله‌ها',buildings,[
 ('facilities-1853',6),('public-facilities-1311',0)],
 'The later count specifies public cisterns. Empty cells do not assert absence. The map uses the historical quarter names.|آمار جدیدتر به آب‌انبارهای عمومی اختصاص دارد. خانهٔ خالی به معنی نبود آب‌انبار نیست. نقشه از نام تاریخی محله‌ها استفاده می‌کند.')
compare('industry','Factories and industrial sites|کارخانه‌ها و مراکز صنعتی','Sites|مرکز',[
 ('inventory-1899',9),('industry-1311',0)],
 'The older register counts factories. The broader 1932 category covers industrial sites. Printing houses are listed separately in 1932.|دفتر قدیم کارخانه‌ها را شمرده است. عنوان گسترده‌تر ۱۳۱۱ مراکز صنعتی را پوشش می‌دهد. چاپخانه‌ها در ۱۳۱۱ جدا آمده‌اند.')
def output(name,series):
    return 'window.'+name+'=[\n'+',\n'.join(json.dumps(d,ensure_ascii=False,separators=(',',':')) for d in series)+'\n];\n'
Path('data/early.js').write_text('// Generated from scripts/early.py\n'+output('early',data)+output('comparison',pairs),encoding='utf8')
for name,ds in [('early',data),('comparison',pairs)]:
    print(name,len(ds),sum(len(d['rows']) for d in ds),'rows',sum(x!=None for d in ds for r in d['rows'] for x in r[2:]),'numeric values')
