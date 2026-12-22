"""Local trade listings. Run after early.py. Row counts follow the individual lists.
Numerals after the trade key specify the printed number of premises (default one).
Repeated entries with an identical label are summed within each list.
"""
from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]/'data'
early=json.JSONDecoder().raw_decode((root/'early.js').read_text(encoding='utf8').split('window.early=')[1].strip())[0]
lanes=next(t for t in early if t['id']=='shop-status-1853')['rows']
quarters=next(t for t in early if t['id']=='market-lanes-1853')['rows']
terms={}
for term in """g G47 بقالی Grocers
f G علافی Fodder dealers
b C10 خبازی Bread bakers
v G47 سبزی‌فروشی Greengrocers
h A01 نعل‌بندی Farriers
sh I56 کله‌پزی Sheep’s head cookshops
d S96 دلاکی Bath attendants
a G47 عطاری Herbalists
t G47 تنباکوفروشی Pipe tobacco
p S95 پاره‌دوزی Patching
o C10 عصاری Oil pressing
m G47 قصابی Butchers
dz I56 دیزی‌پزی Dizi cookshops
ke I56 کبابی Kebab shops
yo C10 ماست‌بندی Yogurt makers
dy C13 صباغی Dyers
mo K صرافی Money changers
ta C14 خیاطی Tailors
wh G46 بنکداری Wholesalers
qu C13 لحاف‌دوزی Quilt makers
sl C15 اروسی‌دوزی Slipper makers
po C23 کوزه‌گری Potters
cu C25 مسگری Coppersmiths
tu C16 خراطی Woodturners
ca - نجاری Carpenters
re G47 خرده‌فروشی Petty retail
ht C14 کلاه‌دوزی Hat sewing
ch C چادردوزی Chador or tent sewing
fr G47 تره‌بارفروشی Fresh produce
ct C25 مسگری_و_صفاری Coppersmiths and tinners
ck I56 طباخی_و_کبابی_و_حلیم‌پزی Cooks, kebabs and halim
fu G47 میوه‌فروشی Fruit sellers
li I56 جگرکی Liver cookshops
ko C10 کماجی Komaj bakers
kj C14 کلیجه‌دوزی Coat making
so C15 کفش‌دوزی Shoemaking
co C10 قنادی Confectioners
cq C13 حلاجی_و_لحاف‌دوزی Cotton carders and quilt makers
us G47 سمساری Second-hand dealers
nu - نخودبریزی_و_خشکبارفروشی_و_آجیل‌فروشی Roasted chickpeas, dried fruit and nuts
su Q86 جراحی Surgeons
bw - کاسه‌فروشی_و_کاسه‌گری Bowl sales and production
ir C25 آهنگری Blacksmiths
fe C13 نمدمالی Felt makers
ra G47 کهنه‌چینی_و_کهنه‌فروشی Rag collectors and sellers
sk G47 جوراب‌فروشی Sock sellers
pr G47 چینی‌فروشی Porcelain dealers
ma C16 حصیربافی Mat weavers
ps - کوزه‌فروشی_و_کوزه‌گری Pottery sales and production
in C25 دواتگری Inkwell makers
cs C شماعی_و_صابونی Chandlers and soap makers
tr C13 علاقه‌بندی Silk trimmings
if C25 شیلانگری_و_سوهان‌سازی Light ironwork and file making
bx C16 صندوق‌سازی Chest makers
go C32 زرگری Goldsmiths
be G47 چغندرفروشی Beet sellers
ge C15 گرجی‌دوزی Georgian-style shoes
gu C20 باروت‌کوبی Gunpowder makers
pi G47 کبوترفروشی Pigeon sellers
ha C10 حلوایی Halva makers
it S96 اتوکشی Ironing
gi C15 گیوه‌کشی Giveh footwear
bo G47 کتاب‌فروشی Booksellers
ti G47 تیرفروشی Timber dealers
sc P85 مکتب‌خانه Maktabs
ci C13 چیت‌سازی Printed cotton
ri G47 رزازی Rice dealers
gl C23 شیشه‌گری Glassmakers
en C حکاکی Engravers
wa H52 انبار Warehouses
dr G47 بزازی Drapers
mc - مسگری_و_مس‌فروشی Copperwork and sales
ro C10 نخودبریزی Chickpea roasters
bu C15 دلودوزی Leather buckets
rs G47 دوخته‌فروشی Ready-made clothing
bi - صحافی_و_کتاب‌فروشی Bookbinding and sales
st C23 سنگ‌تراشی Stonecutters
pa C17 کاغذگری Papermakers
lw C14 لندره‌دوزی Outerwear
sa C15 سراجی Harness makers
hl I56 حلیم‌پزی Halim cookshops
ja C13 جاجیم‌بافی Jajim weavers
lo C25 قفل‌سازی Locksmiths
bxr C16 مجری‌سازی Case makers
qa C قلیان‌سازی Water pipe makers
df G47 خشکبارفروشی Dried fruit sellers
sm C25 سماورسازی Samovar makers
rg G47 کهنه‌فروشی Used goods sellers
gs C16 قنداق‌سازی Gunstock makers
wv C13 لوافی Weavers
gr H52 انبار_گندم_و_جو_و_کاه Grain and straw stores
nt G47 آجیل‌فروشی Nut sellers
md Q86 مطب Medical practices
dn G47 خشکبارفروشی_و_آجیل‌فروشی Dried fruit and nuts
pn R90 نقاشی Painting
ki I56 طباخی Cookshops
bb C18 چاپ‌خانه Printing presses
sw C32 شماعی Chandlers
sp C20 صابونی Soap makers
ls C25 شیلانگری Light ironwork (shilangari)
lc C25 چلنگری Light ironwork (chelangari)
pt G47 کوزه‌فروشی Pottery dealers
tp C23 تاپوسازی Storage jar makers
mt C16 بوریابافی Reed mat weavers
cc C13 حلاجی Cotton carders
py G47 مرغ‌فروشی Poultry sellers
sr - کفن‌نویسی Shroud inscription
tn C15 دباغی Tanners
sg C15 ساغری‌سازی Leather shoes
as I56 آشپزی Cooks
sd C15 زین‌سازی Saddlers
rh G47 خربزه‌فروشی Melon sellers
mi C13 علاقه‌بندی_مخصوص Specialist silk trimmings
mix - علاقه‌بندی_و_صرافی_و_غیره Trimmings, money changing and others
tc G47 توتون‌فروشی Leaf tobacco
gw G47 بلورفروشی Glassware
ss G47 جوراب_و_عرقچین‌فروشی Socks and skullcaps
pe G47 قلمدان‌فروشی Pen cases
sb C25 شمشیرسازی Sword makers
gd - زرگری_و_دکه Goldsmiths and stalls
se C غلاف‌گری Sheath makers
ic C15 یخدان‌سازی Travelling chests
ar C15 ترکش‌دوزی Quiver makers
gv G47 گیوه‌فروشی Giveh shoe sellers
wo G47 ماهوت‌فروشی Woollen cloth
ns C25 نعلچه‌گری Shoe plates
ff C14 خزدوزی Fur sewing
wi C16 خاتم‌سازی Wood inlay
hb G47 خرازی Haberdashers
sn G47 سقط‌فروشی Sundries
do - بزازی_و_غیره Cloth dealers and other trades
pk C15 پالان‌دوزی Pack saddles
ml - قالب‌سازی Mould makers
op G47 تریاک‌فروشی Opium sellers
cm C32 شانه‌سازی Comb makers
zn C روی‌سازی Zinc work
lj C15 لجین‌سازی Leather footwear
mr C23 آینه‌سازی Mirror makers
ru G47 فرش‌فروشی Rug dealers
fo C24 ریخته‌گری Foundries
bn C18 صحافی Bookbinders
al G47 الیجه‌فروشی Alijeh cloth
ln G47 لنگ‌فروشی Bath wraps
cb G47 کرباس‌فروشی Cotton cloth
br G47 یراق‌فروشی Braid and fittings
fh G47 کلاه‌نمدفروشی Felt hats
fd I56 فرنی‌پزی Rice pudding
tk C15 تکلتودوزی Saddle pads
cpw C13 قالی‌بافی Carpet weavers
em C قلاب‌دوزی Embroidery
kn C کپنه‌دوزی Felt coats
pc G47 چیت_بروجردی‌فروشی Borujerd printed cotton
cn C25 زنجیرسازی Chains
mk I56 شیرپزی Milk cookshops
mw C13 موج‌بافی Moj textile weaving
pf G47 عطرفروشی Perfume sellers
vg G47 شیشه‌فروشی Glass sellers
cae H52 انبار_کاه Straw stores
ag G47 عقیق‌فروشی Agate sellers
sx C25 صفاری Tinners
fi C25 سوهان‌سازی File makers
wl C23 کاسه‌گری Bowl makers
ws G47 کاسه‌فروشی Bowl sellers
jm I55 کاروان‌سرای_حاج_عبدالعظیم_هراتی Haji Abdolazim Herati caravanserai
ba S96 سلمانی Barbers
bbt C10 چغندرپزی Beet cooks
sgk C10 سنگکی Sangak bakers
wg H52 انبار_گندم Wheat stores
wgq H52 انبار_بقالی Grocery stores
tnq C25 سفیدگری Tinners
drs G47 بزازی_که_دوخته‌فروشی_می‌نامند Cloth retailers called ready-made shops
wfl H52 انبار_سوخت Fuel stores
kh I55 کاروانسرای_قافله‌انداز Caravanserai
wgb H52 انبار_گندم_و_جو Wheat and barley stores
tim - تیمچهٔ_بابا_ذوالفقار_و_حاجی_عبدالعلی_و_حاجی_محمدصادق Baba Zolfaqar, Haji Abdolali and Haji Mohammad Sadeq timcheh
bl C10 خبازی_لواشی Lavash bakers
pnk R90 دکهٔ_نقاشی Painting stall
pm G47 انارفروشی Pomegranate sellers
csu G47 مس‌فروشی Copper dealers
sf - سوختدان_ماست‌بندی Fuel for yogurt making
sps G47 صابون‌فروشی Soap sellers
lar - لارفروشی Lar sellers (uncertain term)
hs I56 حلیم‌فروشی Halim sellers
rc - کهنه‌چینی Rag collectors
kk - دکه Stalls
js G47 جاجیم‌فروشی Jajim sellers
cw C32 دکهٔ_شماعی Chandler’s stall
tw C13 نواربافی Ribbon weaving
bs H52 انبار_تکیه Tekyeh stores""".splitlines():
    k,code,fa,en=term.split(' ',3)
    assert k not in terms,k
    terms[k]=[en,fa.replace('_',' '),None if code=='-' else code]
q=[
# 22
'g33 f21 b8 v5 h2 sh1 d3 a9 t6 p1 o1 m4 dz8 ke3 yo2 dy1 mo3 ta3 wh1 qu1 sl2 po1 cu1 tu1 ca1 re1 ht1 ch2 fr1',
# 25
'g176 f114 ct12 a68 v29 b59 t32 m34 ck39 o11 dy17 ta18 sh10 fu22 li8 p14 ca35 tu8 ht5 ko1 kj1 sl9 so9 co8 re21 cq21 us6 nu5 su3 bw12 ir15 fe2 ra21 sk1 pr2 ma1 h9 ps13 in4 cs13 d11 tr11 if7 bx1 mo2 go23 be5 yo4 ge3 gu6 pi1 ha4 it3 gi3 dz12 bo1 ti6 sc6 ci1 ri1 gl1 en1 wa14',
# 36–37
'g73 b33 m14 sh8 fu19 dy14 f51 dr1 mc5 v16 it3 d7 ro2 ko1 t14 ha2 cs9 a32 bu3 cq7 tr5 ke8 rs3 ca12 h8 ir8 dz14 pi1 yo6 ki10 p12 su5 bi18 st2 ps7 pa1 re18 lc1 pn1 sl8 lw1 sa1 co3 o4 hl2 li6 be1 tu2 ja2 lo3 bx1 ri1 bxr1 qa1 df2 us10 mo1 ta3 sm2 en1 rg3 gs1 ht1 sc3 wv2 gr14 nt2 go1 ci1',
# 48–49
'g122 f85 cs4 ca11 b37 m18 a27 md1 dz17 v19 sl7 ta10 fu11 ke4 p3 dn2 h8 sc2 su2 d6 t10 cq4 dy8 co4 ct6 o9 yo3 hl4 ki6 sh4 ht11 ri2 it2 fe1 ir3 li1 wv1 tr2 bn1 mo1 go1 dr3 us1 bxr1 in1 so1 lo1 sd1 wa27',
# 70
'b38 g102 t9 f85 fu4 v16 ki9 sc4 sh8 a40 o8 dz10 ke3 cu7 nt5 ca9 m10 pt3 so2 sw7 sp3 bb7 d2 ht1 p4 co1 ls3 tr4 sl1 mo1 go3 dy4 cc3 hl2 re2 gl1 tp1 ha4 mt2 h6 be3 yo3 py1 st1 ri1 sr1 rg2 it1 wh1 li1 tn7 sg1 wa15 as1 po1 ma1 qu1',
# 74–75. Unoccupied shops (51 closed, 46 ruined, 42 unfinished) excluded.
'm16 p13 v4 ca16 a40 us48 t33 mi13 mix40 so30 rg5 rh15 g24 d11 tu8 re22 tc3 ro18 dz8 sl39 ki16 h5 ri11 ta21 cu12 f20 gw23 ht51 b24 ss30 co12 bxr2 ch2 sh7 pe3 qu8 cc4 pt3 lc16 dy17 sb4 gd15 se3 ar19 ic4 gv16 kj8 mo11 lw19 cs16 wo8 fu13 ns4 ff6 wi2 hb7 sr2 sn8 in4 en4 dr58 do32 wv28 ir17 pk18 bu2 ml1 op1 cm2 zn2 lj3 su2 mr5 it2 ru6 fo3 bn8 al1 ln1 cb3 br1 ci2 fh2 wh5 fd1 o4 sa8 tk5 cpw1 nt1 sd2 em1 kn2 pc2 ha4 rs1 cn3 mk1 yo1 mw1 pf1 vg2 py3'
]
def parse(line):
    d={}
    for token in line.split():
        key,n=re.fullmatch(r'([a-z]+)([0-9]*)',token).groups()
        assert key in terms,key
        d[key]=d.get(key,0)+int(n or 1)
    return d
def base(slug,title,pages,note,kind='isic'):
    return dict(id='shops-'+slug+'-1853',title=title.split('|'),pages=pages,year=1853,date=['1231 SH · 1269 AH','۱۲۳۱ ش · ۱۲۶۹ ق'],kind=kind,unit=['Shops','دکان'],note=note.split('|'))
def build(d,src,cols,tot):
    parsed=[parse(s) for s in src]
    keys=list(dict.fromkeys(k for a in parsed for k in a))
    d.update(rows=[terms[k][:2]+[a.get(k) for a in parsed] for k in keys],codes=[terms[k][2] for k in keys],cols=cols,total=tot)
    assert len(cols)==len(tot)==len(src)
    print(d['id'],len(keys),[sum(a.values()) for a in parsed],tot)
    return parsed
pages='22, 25, 36–37, 48–49, 70, 74–75'
byquarter=base('by-quarter','Active trades in the quarters and market lanes|اصناف دایر در محله‌ها و راسته‌های بازار',pages,
'The five residential quarters and the main market are separate lists. Market entries exclude 51 closed, 46 ruined and 42 unfinished premises. Oudlajan’s entries sum to 1,015 against 1,016 printed. Market trades sum to 1,115, although removing idle sites from 1,236 gives 1,097. Repeated entries are added, combined trades remain together, and a blank means no separate count.|پنج محلهٔ مسکونی و راسته‌های اصلی بازار جداگانه ثبت شده‌اند. در راسته‌های بازار ۵۱ باب بسته، ۴۶ باب مخروبه و ۴۲ باب ناتمام کنار گذاشته شده‌اند. در عودلاجان مجموع ردیف‌ها ۱۰۱۵ و جمع چاپی ۱۰۱۶ است. در راسته‌ها ۱۱۱۵ باب در ردیف‌های صنفی آمده ولی از ۱۲۳۶ باب پس از کسر موارد غیردایر ۱۰۹۷ باب می‌ماند. عنوان‌های تکراری جمع و ردیف‌های ترکیبی حفظ شده‌اند. خانهٔ خالی یعنی رقم جداگانه نیامده است.')
quarterValues=build(byquarter,q,[x[:2] for x in quarters],[x[3] for x in quarters])
tradeMap=base('trade-map','Shop trades across five quarters|پراکندگی اصناف در محله‌های تهران','22, 25, 36–37, 48–49, 70',
'Each point represents a whole quarter. The separate market register is excluded. Only trades separately counted in at least three quarters are shown. Missing entries remain blank.|هر نقطه نمایندهٔ یک محله است. سیاههٔ جداگانهٔ راسته‌های بازار در این نقشه نیامده است. فقط صنف‌هایی نمایش داده می‌شوند که در دست‌کم سه محله رقم جداگانه دارند. خانه‌های فاقد رقم خالی مانده‌اند.','tehran')
keys=[k for k in terms if sum(k in a for a in quarterValues[:5])>=3]
tradeMap.update(cols=[terms[k][:2] for k in keys],rows=[row[:2]+[a.get(k) for k in keys] for row,a in zip(quarters,quarterValues[:5])],sourcePages=[22,25,36,48,70])
data=[tradeMap,byquarter]

# Local trade counts keyed to the same order as the separate lane status list.
def lane_table(slug,name,pages,start,src,extra='|'):
    group=lanes[start:start+len(src)]
    cols=[[s.split(' · ',1)[1] for s in r[:2]] for r in group]
    notes=['The columns follow the separate lane lists, which sometimes include endowments or unnamed groups. The published active counts are retained even when individual trades add to a different figure. Repeated labels are summed. Blanks have no separate count.', 'ستون‌ها به ترتیب فهرست گذرها و گاه موقوفات یا گروه‌های بی‌نام تنظیم شده‌اند. شمار چاپی دکان‌های دایر حتی در صورت تفاوت با جمع اصناف حفظ شده است. عنوان‌های تکراری جمع شده‌اند و خانهٔ خالی نشان‌دهندهٔ نبود رقم جداگانه است.']
    d=base(slug,'Shop trades in '+name[0]+' lanes|اصناف گذرهای '+name[1],pages,'|'.join((a+' '+b).strip() for a,b in zip(notes,extra.split('|'))))
    build(d,src,cols,[r[3] for r in group])
    data.append(d)
lane_table('sangalaj',('Sangalaj','سنگلج'),'57–63',16,[
# 57
'g5 sp1 f2 ca1',
'wa7 f6 ca1 g6 m1 md1 a1 dz1 b2 v1 sl1',
'g6 f6 b4 wa2 ta1 dz1 m1 a1 fu1 ke1 p1 nt1 h1 sc1 su1',
# 58
'wv1 hb2 ta3 tr3 t3 ki1 g5 ri1 nt1 h2 bn1 ht9 sl5 co1 ir2 cc1 qu1 mo1 a2 go1 sh1 cu1 fu1 pt1 o1 us1 d1 dr3 in1 so1 bxr1 lo1 sw1 sd1 m1 tu1 it1 v1 f2',
'f8 ta2 d1 ht1 wa3 ca3 b4 g6 sp1 m2 a2 v2 t1 sw1 tn1 dy1 co1 fu2 ir1 o1 dz2 ke1 h2',
# 59
'g6 f6 yo1 v1 wa1 m1 b1 dz1',
'g9 f6 sc1 a2 dz2 m1 v2 b3 o1 wa1',
'm1 wa1 hl1 b1 g2 f2 v1 a1',
'g8 f3 dz1 b1',
# 60
'g13 f8 b3 a4 ki1 m1 v1 dz1 ca1 hl1',
'ca1 h1 ta1 m1 v2 a1 b2 g2 bs3 d1 fu1 f3 a1 g3 dy1 fu1',
'f2 wa2 v1 fu1 a2 cu1 d2 o1 cc1 sl1 ca1 g4 sh1 hl1 co1 b1 ht1 ri1 t1 dz1',
# 61
'sgk1 f4 a1 t1 ki1 dy1 g1 fu1',
'f3 g3 v1',
'yo1 co1 t1 a1 hl1 wa1 g1 b1 m1 p1 fu1 f1',
'd1 cu1 fu2 v1 t2 g2 a1 ke1 wg1 dy1 o1 sh1 b1',
# 62
'wa1 g2 f1 fu1 it1 b1',
'f3 m1 g2 b1 a2 p1 v1 ta1 ca1',
'b2 g6 f4 ki1 m1 v2 dy1 wa1',
'g1 ta1 ht1 tnq1 dz1',
# 63
'g7 f3 a2 b2 t1 dz1 o1 m1',
'b1 m1 g8 f5 dz3 yo1 bb2',
't1 m1 ca3 b3 o2 pt1 g11 wgq1 v1 f8 a2 wg1 dz1 sh1 ke1 cu1 fe1 h1 ki3 ir1 bs1 dy2 li1'
], 'The two endowments on page 60 are combined in one column. The Dabbaghkhaneh list adds to 34 against the printed 36.|دو موقوفهٔ صفحهٔ ۶۰ در یک ستون جمع شده‌اند. مجموع ردیف‌های دباغ‌خانه ۳۴ باب است و در کتاب ۳۶ باب آمده است.')

lane_table('bazaar',('Bazaar','بازار'),'42–46',6,[
# 42
'rh1 f1 sh1 dy4 drs3 cu1 d1 it1 fu1 ro2 ko1 t2 b2 ha1 sw1 g4 a2 bu1 m2 qu1 cc1 ke1 tr1 rs1 h1 ir1 ca1',
'dz2 fu1 dy1 f8 wfl2 bu1 ir1 ca2 b5 yo2 g10 ke1 v2 m1 hl1 t1 su1 lw1 a3 o1 cae1 sl1 kh1 sh1 ki1 pi1',
# 43
'f15 g9 dz2 a4 b2 ki3 sw1 sp1 li1 rh2 d1 sa1 m1 h3 wv1 wa2 p1 ca2 sh1 o1 lo1 dy1 wgb5 tim1',
'st2 cu2 bn9 po1 pa1 dz1 ke2 b4 bl1 re11 pnk1 ta2 mo1 a1 su1 us7 g6 ir1 lo1 pm1 en1 rg2 bo6 fu1 csu2 gs1 ht1 tr2 li1 rh1 m3 t1 yo1 sf1 df1 p1 sps1 lc1 bxr1 qa1 d1 sl1 sm1',
# 44
'sw1 sp1 g3 a3 ki1 m1 v1 f3 ht1 dz1 b2 p2 rh1 bx1 sl1 d1 nt1 ir1 kk2 re2 tu1 us1 fu1',
'g1 b6 f7 a6 ri1 rh2 p1 lo1 g7 h2 v5 fu3 js2 re4 nt1 ke1 dz2 sh2 cw1 m3 ir3 cc1 li1 o1 po3 su1 ca2 rg1 hl1 t2 d2 sl2 dy1 sc2 as1 bu1 ki1 co1 be1',
# 45
'dy1 p1 g14 h1 v4 b6 tr2 ha1 ir1 wa1 ke1 t5 a6 pt2 it1 dz1 ca3 d1 re1 f5 fu2 dy5 o1 li1 co1 sw1 m2 ke1 p1 su1 cu1 wg1 sc1 cc1 yo3 sh1 qu1',
'f6 g8 a2 b3 li1 p1 v1 m2 t1 ki2 sh1 dz2 o1',
# 46
'g4 f2 a3 v1 ci1 tw1',
'a3 ki1 b1 g7 go1 v1 f5 dz1 ke1 m1 p1 fu1 li1'
])
lane_table('oudlajan',('Oudlajan','عودلاجان'),'27–30',0,[
# 27
'cu3 g54 f31 a14 v8 ki14 b12 t5 m10 cae1 tr2 o2 dy2 ta4 en1 fu4 sh1 li4 wa7 p3 ca6 tu1 ht3 sl5 qu1 us4 su2 lar1 ko1 d3 so2 co1 rh7 df2 ir1 ag1 rg1 pr1 po1 ma1 h1 in1 sw1 mo2 ls1 go1 be1 hl1 yo1 ge1',
# 27–28
'f23 cc8 ki6 g31 go3 wa2 v6 ca9 pt3 po2 sp1 fu5 p7 o2 tu2 a19 gu5 pi1 re6 h6 d3 yo1 gi2 it1 t8 us2 tr2 so3 qu3 m6 co4 dy7 b16 ls2 ha1 ta10 cu2 in3 sw5 rh2 ir3 sl2 li1 dz2 su1 hl2 bo1 ti5 hs1 nt1',
# 28
'g41 a9 f27 ki5 sh4 sc4 v7 go1 tr1 b7 t6 ca2 sw1 ta1 o1 sx1 m4 ci1 ba1 dz1 qu1',
# 29
'f25 g40 o4 ca10 a16 bbt1 m6 t5 sl1 b15 sh3 sw3 fu5 li1 tr2 dz7 ki5 wa1 co1 v1 sx4 ta3 cc1 qu2 re2 dy2 d1 ls1 yo1 ti1 hl1 so1 pt2 sc2 it1 mk1 go6 gl1',
# 29–30
't8 g14 fu5 m3 ri1 li2 a5 ki4 ht2 tu5 sw3 ro2 sl1 v2 tr3 b7 f9 ca7 dy6 sx2 a5 it1 ls2 fe1 ir12 be2 bx1 co2 qu3 h1 sh2 sk1 ke1 so2 kj1 ws1 wl11 re5 cc2 po4 pt3 dz1 gu1 ha1 fi1 ba1 o1 h1 p2 rc20 wa2 jm1',
# 30
'go12 m4 g2'
], 'Page 30 lists 18 Jewish-quarter shops by trade without a separate active total.|صفحهٔ ۳۰ اصناف ۱۸ دکان محلهٔ یهودی‌ها را بدون جمع جداگانهٔ دکان‌های دایر می‌آورد.')
(root/'localwork.js').write_text('// Generated from scripts/localwork.py\nwindow.localwork=[\n'+',\n'.join(json.dumps(t,ensure_ascii=False,separators=(',',':')) for t in data)+'\n];\n',encoding='utf8')
