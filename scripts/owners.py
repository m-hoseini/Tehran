"""Separate Bazaar ownership list, PDF 212–220. Keep each printed holding intact."""
from pathlib import Path
from collections import Counter
import json

# Counts without a qualifier use bab. 'd' gives dang only, 'b/d' records
# both measures where the source prints both. A dash means no stated count.
register = """
212
#بازار|Bazaar
3.5 کریم خان|Karim Khan
7 ورثهٔ حاجی حسن کلاه‌دوز|Heirs of Haji Hasan Kolahduz
3 آقا سید محمود جواهری|Aqa Seyyed Mahmud Javaheri
3 عبدالکریم یزدی|Abdolkarim Yazdi
3 حاجی حیدر ریخته‌گر|Haji Heydar Rikhtehgar
6.5 ورثهٔ حاجی محمد اسماعیل ارباب|Heirs of Haji Mohammad Esmail Arbab
4 وقفی حاجی شیخ علی پیش‌نماز|Endowment of Haji Sheikh Ali Pishnamaz
213
5 حکیم الهی، ملک دیوان تیول خودشان|Hakim Elahi, Divan property held as tuyul
1 حاجی شیخ جعفر عرب و ربابه خانم|Haji Sheikh Jafar Arab and Robabeh Khanom
d4.5 وقفی آقا محمد|Aqa Mohammad’s endowment
1/1.5 حاجی سید آقا|Haji Seyyed Aqa
3 حاجی شیخ محمد طهرانی|Haji Sheikh Mohammad Tehrani
2 موقوفهٔ تکیهٔ زرگرها|Zargarha tekyeh endowment
4 ورثهٔ میرزا محمد پیش‌نماز|Heirs of Mirza Mohammad Pishnamaz
2 حاجی علی حاجی حبیب|Haji Ali Haji Habib
2 حاجی شیخ حسین حاجی میرزا هادی|Haji Sheikh Hossein Haji Mirza Hadi
4 حاجی شیخ رضای کتاب‌فروش|Haji Sheikh Reza-ye Ketabforush
2 کربلایی اسدالله|Karbalai Asadollah
1 کربلایی اسماعیل گیوه‌فروش|Karbalai Esmail Givehforush
2 وقف دست آقا سید احمد|Endowment held by Aqa Seyyed Ahmad
1 گماشتهٔ حاجی حسن آقا|Agent of Haji Hasan Aqa
1 صرافی میرزا حسن مال سید یزدی و حاجی آقا بزاز|Mirza Hasan’s exchange, Seyyed Yazdi and Haji Aqa Bazzaz
4 مشیر خلوت|Moshir Khalvat
1 آقا محمدتقی فرش‌فروش|Aqa Mohammad Taqi Farshforush
1 وقف مسجد جمعه|Friday Mosque endowment
1 ورثهٔ میرزا کوچک|Heirs of Mirza Kuchak
1 سید عبدالرسول|Seyyed Abdorrasul
1 حاجی میرزا حسین حکیم|Haji Mirza Hossein Hakim
1 موقوفهٔ مدرسهٔ شیخ عبدالحسین|Sheikh Abdolhossein School endowment
1 ورثهٔ آقا سید محمود خیاط‌باشی|Heirs of Aqa Seyyed Mahmud Khayyat Bashi
6 آقا شیخ جعفر سلطان‌العلما|Aqa Sheikh Jafar Soltan ol-Olama
2 ورثهٔ آقا علی مدرس|Heirs of Aqa Ali Modarres
2 ورثهٔ ملاباجی|Heirs of Molla Baji
2 ورثهٔ حاجی ابوالحسن معمار|Heirs of Haji Abolhasan Memar
1 شمس‌العلی حکیم|Shams ol-Ali Hakim
1 محمد ابراهیم نایب فراشخانه|Mohammad Ebrahim Nayeb Farrashkhaneh
1 ورثهٔ حاجی میرزا ابوالفضل|Heirs of Haji Mirza Abolfazl
1 حاجی سید احمد صراف|Haji Seyyed Ahmad Sarraf
1 حاجی محمد حسین ارباب|Haji Mohammad Hossein Arbab
2 ورثهٔ منجم‌باشی|Heirs of Monajjem Bashi
2 علی خان و مشهدی ابوالقاسم|Ali Khan and Mashhadi Abolqasem
2 ورثهٔ سید محمد جواهری|Heirs of Seyyed Mohammad Javaheri
1 ورثهٔ حاجی سید محمد ایضاً|Heirs of Haji Seyyed Mohammad, likewise
1 آقا شیخ فضل‌الله|Aqa Sheikh Fazlollah
2 آقا محمد ابراهیم ارباب|Aqa Mohammad Ebrahim Arbab
1 ورثهٔ حاجی هادی خان حاجی شیخ عبدالله|Heirs of Haji Hadi Khan Haji Sheikh Abdollah
1/6 سرای حاجی زمان مال ورثهٔ آقا محمد ابراهیم ارباب|Saray-e Haji Zaman, heirs of Aqa Mohammad Ebrahim Arbab
1 سرای خدایی اشتراکی سید محمود و سید مرتضی و آقا میرزا محمد|Saray-e Khodai, shared by Seyyed Mahmud, Seyyed Morteza and Aqa Mirza Mohammad
1/6 سرای حاجی حسن، وقفی دست ورثه|Saray-e Haji Hasan, endowment held by heirs
1/6 سرای گبرها مال مشیر خلوت|Saray-e Gabrha, Moshir Khalvat
214
1 حمام حاجی سید محسن، اشتراکی ۶ نفر (ورثه ۲، وقف ۱، دو صغیر ۲، سرهنگ توپخانه ۱ دانگ)|Haji Seyyed Mohsen bath, six co-owners (heirs 2, endowment 1, two minors 2, artillery colonel 1 dang)
1/6 سرای حاجی ملا علی مال علاءالدوله|Saray-e Haji Molla Ali, Ala od-Dowleh
1/6 حاجی سید محسن مال ورثه (قاسم خان و حاجی ابوالحسن معمار)|Haji Seyyed Mohsen, heirs Qasem Khan and Haji Abolhasan Memar
1 حسن خان سرهنگ توپخانه|Hasan Khan, artillery colonel
1 حاجی آقا محمد شاه عبدالعظیمی|Haji Aqa Mohammad Shah Abdolazimi
1 کریم خان و عباس خان|Karim Khan and Abbas Khan
1 خبازی مال ورثهٔ حاجی محمد اسماعیل ارباب و آقا محمد صادق طهرانی|Bakery, heirs of Haji Mohammad Esmail Arbab and Aqa Mohammad Sadeq Tehrani
#چهارسوق کوچک تا بازار نو|Small Chaharsuq to Bazar-e Now
6 حاجی شیخ رضای کتاب‌فروش و میرزا علی اکبر طهرانی|Haji Sheikh Reza-ye Ketabforush and Mirza Ali Akbar Tehrani
1 آقا اسدالله میرزا|Aqa Asadollah Mirza
1 حاجی آقا محمدتقی|Haji Aqa Mohammad Taqi
2 حاجی آقا محمد شاه عبدالعظیمی و حاجی میرزا محمود|Haji Aqa Mohammad Shah Abdolazimi and Haji Mirza Mahmud
3 حاجی سید آقای جواهری و میرزا مسیح|Haji Seyyed Aqa-ye Javaheri and Mirza Masih
4 آقا محمد صادق ارباب|Aqa Mohammad Sadeq Arbab
2 حاجی میرزا محمدتقی حکیم|Haji Mirza Mohammad Taqi Hakim
2 میرزا حبیب با ورثهٔ حاجی محمد اسماعیل ارباب|Mirza Habib and heirs of Haji Mohammad Esmail Arbab
7 وقف مدرسهٔ مروی|Marvi School endowment
7 وقف مدرسهٔ عبدالله خان|Abdollah Khan School endowment
1 حاجی محمد حسین جواهری|Haji Mohammad Hossein Javaheri
3 حسین خان|Hossein Khan
2 سادات اخوی|Sadat-e Akhavi
2 حاجی میرزا حسین|Haji Mirza Hossein
2 مدیر دربار آقا محمد حسن رشتی|Modir-e Darbar Aqa Mohammad Hasan Rashti
1 حاجی سید محمد صراف|Haji Seyyed Mohammad Sarraf
2 شیخ غلام علی|Sheikh Gholam Ali
2 ورثهٔ آقا سید حسین لاریجانی|Heirs of Aqa Seyyed Hossein Larijani
1 حاجی میرزا آقا|Haji Mirza Aqa
5 وقف، دست جناب میرزای آشتیانی|Endowment held by Mirza-ye Ashtiani
2 ورثهٔ حاجی ملاحسن، دست آقا سید علی اکبر|Heirs of Haji Molla Hasan, held by Aqa Seyyed Ali Akbar
1 مغازه مال صبیهٔ ملک|Shop of Malek’s daughter
1 حاجی شیخ محمد علی پسر حاجی علی نقی کاشانی|Haji Sheikh Mohammad Ali, son of Haji Ali Naqi Kashani
1 حاجی شیخ عبدالحسین|Haji Sheikh Abdolhossein
1 حاجی محمد جواد|Haji Mohammad Javad
1 حسین آقا محمد جواد|Hossein Aqa Mohammad Javad
47 آقای امام جمعه|Aqa-ye Emam Jomeh
45 بازار زرگرها مال ورثهٔ حکیم هاشم علی خان اوغلی بیگ، حاتم و حسن خان سرتیپ|Goldsmiths’ Bazaar, heirs of Hakim Hashem Ali Khan Oghli Beyg, Hatem and Hasan Khan Sartip
215
#بازار نو تا کوچهٔ قهرمان میرزا|Bazar-e Now to Qahreman Mirza lane
65 آقای صدر اعظم|Aqa-ye Sadr-e Azam
2 حکیم‌باشی|Hakim Bashi
8 میرزا سید احمد خان معتمدالحرم|Mirza Seyyed Ahmad Khan Motamed ol-Haram
5 موقوفهٔ مدرسهٔ دارالشفاء|Dar osh-Shefa School endowment
6 حاجی صغرا خانم|Haji Soghra Khanom
1 ورثهٔ حاجی علی نقی کاشانی|Heirs of Haji Ali Naqi Kashani
4 حاجی محمد رضای صراف|Haji Mohammad Reza-ye Sarraf
1 حاجی سید نصرالله چهارسوق کوچک|Haji Seyyed Nasrollah of the Small Chaharsuq
1 نواب|Navvab
1 بزازخانهٔ ورثهٔ حاجی محمد اسماعیل ارباب|Cloth shop of the heirs of Haji Mohammad Esmail Arbab
1 آقا سید فتح‌الله|Aqa Seyyed Fathollah
1 آقا سید حبیب‌الله|Aqa Seyyed Habibollah
1 آقا شیخ موسی|Aqa Sheikh Musa
1 سرای حاجی علی احمد کور، مال حسین علی سقاباشی|Saray-e Haji Ali Ahmad Kur, Hossein Ali Saqqa Bashi
1 ورثهٔ حاجی ملاحسن عمو|Heirs of Haji Molla Hasan Amu
1 حاجی شیخ رضا کتاب‌فروش|Haji Sheikh Reza Ketabforush
1 شیخ موسی و شیخ ابوالقاسم|Sheikh Musa and Sheikh Abolqasem
1 حاجی شیخ رضا و حاجی مهدی|Haji Sheikh Reza and Haji Mehdi
1 میرزا بزرگ|Mirza Bozorg
1 میرزا عبدالله حاجی نصرالله خان|Mirza Abdollah Haji Nasrollah Khan
1 آقا میر حسین پیش‌نماز|Aqa Mir Hossein Pishnamaz
1 حاجی شیخ رضا و حاجی مهدی کتاب‌فروش|Haji Sheikh Reza and Haji Mehdi Ketabforush
11 وقف تکیهٔ امامزاده زید، دست سید علی اکبر|Emamzadeh Zeyd tekyeh endowment held by Seyyed Ali Akbar
1 حاجی داداش حریرفروش|Haji Dadash Harirforush
0.5 میرزا حسن خان سرتیپ|Mirza Hasan Khan Sartip
1 سید جعفر لاریجانی|Seyyed Jafar Larijani
1 ورثهٔ مرحوم حاجی ملا علی اکبر|Heirs of the late Haji Molla Ali Akbar
1/6 حاجی کاظم و حاجی محمد علی (۳ دانگ وقف، ۳ دانگ)|Haji Kazem and Haji Mohammad Ali (3 dang endowed, 3 dang)
7 حاجی ملک‌التجار|Haji Malek ot-Tojjar
1 حاجی شیخ رضا کتاب‌فروش و حاجی میرزا عبدالله ورثهٔ حاجی میرزا محمد سمسار|Haji Sheikh Reza Ketabforush and Haji Mirza Abdollah, heirs of Haji Mirza Mohammad Samsar
3 ورثهٔ حاجی ولی|Heirs of Haji Vali
1 حاجی شیخ رضا کتاب‌فروش|Haji Sheikh Reza Ketabforush
2 میرزا نصرالله خان|Mirza Nasrollah Khan
2 حاجی خانم|Haji Khanom
1 تیمچهٔ ارمنی‌ها، حاجی آقا، ملک حاجی غنی و سنبل خانم|Armeniha timcheh, Haji Aqa, property of Haji Ghani and Sonbol Khanom
1 تیمچهٔ زرگرها، حاجی آخوند شیروانی|Zargarha timcheh, Haji Akhund Shirvani
1 تیمچهٔ حاجب‌الدوله، مال ابراهیم میرزا و حاجی آقا موسی و اعتمادالحرم|Hajeb od-Dowleh timcheh, Ebrahim Mirza, Haji Aqa Musa and Etemad ol-Haram
- بازار سقط‌فروش‌ها، مال حضرت علیا، در تعداد تیمچه است|Saqatforushha Bazaar, Hazrat-e Olya, included among the timchehs
216
102 بازار اُروسی‌دوزها، مال عصمت‌الدوله|Orusiduzha Bazaar, Esmat od-Dowleh
#بازار حراج|Haraj Bazaar
62 دکاکین حاجی غنی و ورثهٔ معیرالممالک و حاجی محمد حسین و حاجی محمد حسن و آقا عبدالحسین|Shops of Haji Ghani, heirs of Moayer ol-Mamalek, Haji Mohammad Hossein, Haji Mohammad Hasan and Aqa Abdolhossein
- تیمچهٔ حسن دبوری، مال آقا غلام حسین و حاجی میرزا مهدی|Hasan Daburi timcheh, Aqa Gholam Hossein and Haji Mirza Mehdi
- دالان ارمنی‌ها که بزازخانه شده، مال حاجی آقا موسی|Armeniha passage converted to a cloth market, Haji Aqa Musa
- دالان گبرها، مال حاجی آقا موسی|Gabrha passage, Haji Aqa Musa
- تیمچهٔ زرگرها، وقف|Zargarha timcheh, endowment
6 دکاکین بازار کلاه‌دوزها، وقف مدرسهٔ ملا آقا رضا|Kolahduzha Bazaar shops, Molla Aqa Reza School endowment
4 ابوالفتح خان و محمد حسن خان|Abolfath Khan and Mohammad Hasan Khan
2 ورثهٔ حاجی ابوالحسن معمار|Heirs of Haji Abolhasan Memar
3 میرزا زکی وزیر|Mirza Zaki Vazir
4 ورثهٔ صدر اعظم نوری|Heirs of Sadr-e Azam Nuri
1 حاجی سنبل خانم|Haji Sonbol Khanom
2 مجدالسلطان|Majd os-Soltan
1 ورثهٔ حاجی استاد علی معمار|Heirs of Haji Ostad Ali Memar
2 موقوفهٔ مدرسهٔ سپه‌سالار|Sepahsalar School endowment
4 خواهر علاءالدوله|Sister of Ala od-Dowleh
1 جهانگیر خان|Jahangir Khan
1 ظل‌السلطان|Zell os-Soltan
18 ظل‌السلطان|Zell os-Soltan
1 مال زن شاه مرحوم، وجیه‌السلطنه|Vajih os-Saltaneh, wife of the late shah
5 بازار شیخ عبدالحسین مال محمد حسن خان|Sheikh Abdolhossein Bazaar, Mohammad Hasan Khan
1 موقوفهٔ سپه‌سالار|Sepahsalar endowment
2 ورثهٔ شیخ عبدالحسین|Heirs of Sheikh Abdolhossein
4 آقا شیخ مرتضی حکیم، وقف|Aqa Sheikh Morteza Hakim, endowment
4 ورثهٔ حاجی میرزا رضا حکیم|Heirs of Haji Mirza Reza Hakim
3 وقف، دست میرزای آشتیانی|Endowment held by Mirza-ye Ashtiani
1 شمس‌المعالی|Shams ol-Maali
1 آقا سید محمد|Aqa Seyyed Mohammad
1 حاجی صدرالحاجیه|Haji Sadr ol-Hajieh
1 میرزا ابوالقاسم خان لشکرنویس|Mirza Abolqasem Khan Lashkarnevis
4 آقا سید علی اکبر|Aqa Seyyed Ali Akbar
1 وقف، دست آقا شیخ تقی|Endowment held by Aqa Sheikh Taqi
3 بازار امیر وجیه‌السلطنه|Amir Vajih os-Saltaneh Bazaar
12 موقوفهٔ مدرسهٔ شیخ عبدالحسین|Sheikh Abdolhossein School endowment
6 ورثهٔ صدر اعظم نوری|Heirs of Sadr-e Azam Nuri
5 بهرام خان حضرت علیا|Bahram Khan Hazrat-e Olya
2 مجیدالسلطان|Majid os-Soltan
2 حاجی کلب علی خان سرتیپ|Haji Kalb Ali Khan Sartip
3 حاجی آقا هادی مجتهد|Haji Aqa Hadi Mojtahed
1 موقوفهٔ مدرسهٔ قنبر علی خان|Qanbar Ali Khan School endowment
11 ملک ظل‌السلطانی|Zell os-Soltani property
217
1 موثق‌الدوله|Movassaq od-Dowleh
3 موقوفهٔ مسجد سپه‌سالار|Sepahsalar Mosque endowment
3 نظام‌الملک|Nezam ol-Molk
3 ورثهٔ حاجی ابوالحسن معمار|Heirs of Haji Abolhasan Memar
1 شمس‌المعالی|Shams ol-Maali
#دم سر دالانی ملک تا دم حمام چال|Malek passage to Hammam Chal
2 حاجی حاتم|Haji Hatem
4 موقوفهٔ مسجد سپه‌سالار|Sepahsalar Mosque endowment
16 ظل‌السلطانی|Zell os-Soltani
7 محمد حسن خان|Mohammad Hasan Khan
1 موقوفهٔ سعدالدوله|Saad od-Dowleh endowment
2 حاجی حسن پسر حاجی محمد مهدی|Haji Hasan, son of Haji Mohammad Mehdi
1 حاجی سید علی ولد آقا محمد علی پیش‌نماز|Haji Seyyed Ali, son of Aqa Mohammad Ali Pishnamaz
1 حاجی استاد علی|Haji Ostad Ali
4 حاجی ملک|Haji Malek
3 حاجی حسین محمد|Haji Hossein Mohammad
3 دختر میرزا رضا مستوفی|Daughter of Mirza Reza Mostowfi
9 بازار توتون‌فروش‌ها، اخترالسلطنه|Tutunforushha Bazaar, Akhtar os-Saltaneh
17 حاجی آقا غنی|Haji Aqa Ghani
6 بازار مسگرها، مرصع خانم عمهٔ شاه مرحوم|Mesgarha Bazaar, Morassa Khanom, aunt of the late shah
2 حاجی حسین پسر حاجی عبدالعظیم هراتی|Haji Hossein, son of Haji Abdolazim Herati
2 حاجی علی اکبر|Haji Ali Akbar
3 میرزا محمد خان خواجه|Mirza Mohammad Khan Khajeh
25 ابوالفتح خان|Abolfath Khan
7 بازار پشت سبز میدان مال محمد حسن خان و ابوالفتح خان|Bazaar behind Sabzeh Meydan, Mohammad Hasan Khan and Abolfath Khan
#بازار مسگرها جمع چهارسوق|Mesgarha Bazaar, Chaharsuq
1 خبازی مال امام جمعه و شیخ موسی|Bakery, Emam Jomeh and Sheikh Musa
1 میرزا کریم خان صدر اعظمی|Mirza Karim Khan Sadr-e Azami
1 منشی خلوت|Monshi Khalvat
1 امام جمعه و شیخ محمد|Emam Jomeh and Sheikh Mohammad
2 میرزا محمود|Mirza Mahmud
1 حاجی شیخ محمد علی|Haji Sheikh Mohammad Ali
1 امام جمعه|Emam Jomeh
1 آقا سید محمد بزاز طهرانی|Aqa Seyyed Mohammad Bazzaz Tehrani
3 حسن خان سرتیپ|Hasan Khan Sartip
1 آقا شیخ جعفر|Aqa Sheikh Jafar
2 میرزا علی اکبر خان سرهنگ|Mirza Ali Akbar Khan Sarhang
1 حاجی میرزا حسین سنگ‌تراش|Haji Mirza Hossein Sangtarash
2 میرزا نصرالله|Mirza Nasrollah
1 حاجی میرزا علی اکبر هراتی|Haji Mirza Ali Akbar Herati
1 حاجی استاد حسن معمار|Haji Ostad Hasan Memar
218
#مسگرهای جنب خانهٔ حاجی ملا علی|Mesgarha beside Haji Molla Ali’s house
1 حاجی علی|Haji Ali
2 حاجی میرزا بزرگ پیش‌نماز|Haji Mirza Bozorg Pishnamaz
7 دست میرزای آشتیانی|Held by Mirza-ye Ashtiani
26 ورثهٔ مرحوم حاجی ملا علی|Heirs of the late Haji Molla Ali
d6 سرای ضرابخانه، وقفی مال سلطان‌العلما و شیخ فضل‌الله|Saray-e Zarrabkhaneh, endowment of Soltan ol-Olama and Sheikh Fazlollah
5 دکان درب کاروانسرا مال آقا شیخ فضل‌الله|Shops by the caravanserai entrance, Aqa Sheikh Fazlollah
- سرای شاه، وقف شاه نجف، دست جناب میرزا|Saray-e Shah, Shah Najaf endowment held by Jenab-e Mirza
4 دکان جزو کاروانسرا|Shops within the caravanserai
- سرای قیصریهٔ خالصه، ملک آقا شیخ باقر شده|Saray-e Qeysariyeh-ye Khaleseh, now property of Aqa Sheikh Baqer
12 آقا شیخ جعفر سلطان‌العلما|Aqa Sheikh Jafar Soltan ol-Olama
#چهارسوق بزرگ تا دروازهٔ حضرت عبدالعظیم|Great Chaharsuq to Hazrat Abdolazim Gate
22 آقا شیخ جعفر سلطان‌العلما|Aqa Sheikh Jafar Soltan ol-Olama
6 حسن خان|Hasan Khan
1 آقا سید علی محمد و آقا سید علی اکبر|Aqa Seyyed Ali Mohammad and Aqa Seyyed Ali Akbar
20 حاجی میرزا عبدالله هراتی|Haji Mirza Abdollah Herati
3 سید جعفر لاریجانی|Seyyed Jafar Larijani
1 حاجی حیدر|Haji Heydar
2 آقا میرزا عبدالرحیم تاجر|Aqa Mirza Abdorrahim Tajer
1 مال آقا|Property of Aqa
1 حاجی شیخ احمد|Haji Sheikh Ahmad
2 حاجی سید آقا جواهری|Haji Seyyed Aqa Javaheri
2 ورثهٔ حاجی محمد اسماعیل ارباب|Heirs of Haji Mohammad Esmail Arbab
3 آقا شیخ مهدی نوهٔ ملا آقا بزرگ|Aqa Sheikh Mehdi, grandson of Molla Aqa Bozorg
4 حاجی سید محمود جواهری|Haji Seyyed Mahmud Javaheri
2 حاجی محمد رضا|Haji Mohammad Reza
3 حاجی شیخ عبدالحسین|Haji Sheikh Abdolhossein
1 مشهدی محمد حسن صراف|Mashhadi Mohammad Hasan Sarraf
5 آقا شیخ علی پیش‌نماز|Aqa Sheikh Ali Pishnamaz
1 حاجی محمود صراف|Haji Mahmud Sarraf
1 سادات اخوی|Sadat-e Akhavi
2 حاجی شیخ عبدالحسین|Haji Sheikh Abdolhossein
1 حاجی میرزا هادی صندوقدار نظام‌الملک|Haji Mirza Hadi, treasurer of Nezam ol-Molk
2 حاجی میرزا عبدالباقی ارباب حکیم|Haji Mirza Abdolbaqi Arbab Hakim
4 میرزا بزرگ پیش‌نماز|Mirza Bozorg Pishnamaz
1 حاجی سید محمود|Haji Seyyed Mahmud
1 حاجی محمد اسماعیل|Haji Mohammad Esmail
1 بحرالعلوم|Bahr ol-Olum
1 عیال حاجی میرزا محمد شال‌فروش|Wife of Haji Mirza Mohammad Shalforush
1 حاجی میرزا حسن لاریجانی|Haji Mirza Hasan Larijani
6 آقا عبدالامین تاجر|Aqa Abdolamin Tajer
1 حاجی سید حسین لاریجانی|Haji Seyyed Hossein Larijani
2 مؤید خلوت|Moayyed Khalvat
1 حاجی حسن علی خان|Haji Hasan Ali Khan
1 میرزا عبدالکریم|Mirza Abdolkarim
219
1 حاجی محمد علی تاجر|Haji Mohammad Ali Tajer
1 حاجی محمد اسماعیل ارباب|Haji Mohammad Esmail Arbab
1 آقا سید عبدالله بزاز، وقف|Aqa Seyyed Abdollah Bazzaz, endowment
5 مرجان خانم|Marjan Khanom
2 میرزا رضا خان|Mirza Reza Khan
2 حاجی سید محمد صراف|Haji Seyyed Mohammad Sarraf
1 حاجی سید احمد تاجر|Haji Seyyed Ahmad Tajer
16 حاجی سید آقا|Haji Seyyed Aqa
1 میرزا حسن صراف|Mirza Hasan Sarraf
1 میرزا حسن خان مستوفی|Mirza Hasan Khan Mostowfi
1 میرزا رضا مستوفی|Mirza Reza Mostowfi
1 جناب میرزای آشتیانی|Jenab-e Mirza-ye Ashtiani
1 حاجی قاضی|Haji Qazi
2 حاجی عباس فرش‌فروش|Haji Abbas Farshforush
1 آقا سید محمود|Aqa Seyyed Mahmud
2 آقا سید عبدالله بزاز|Aqa Seyyed Abdollah Bazzaz
1 علی اکبر بیگ فراش|Ali Akbar Beyg Farrash
2 حاجی حیدر ریخته‌گر|Haji Heydar Rikhtehgar
1 حاجی سید آقا|Haji Seyyed Aqa
1 آقا سید محمود|Aqa Seyyed Mahmud
2 حاجی خانم|Haji Khanom
2 ورثهٔ میرزا آقای حشمت‌الدوله|Heirs of Mirza Aqa-ye Heshmat od-Dowleh
1 آقا محمد جعفر|Aqa Mohammad Jafar
2 حاجی سید احمد جواهری|Haji Seyyed Ahmad Javaheri
2 حاجی محمد اسماعیل|Haji Mohammad Esmail
5 حاجی سید احمد|Haji Seyyed Ahmad
1 حاجی محمد باقر عطار|Haji Mohammad Baqer Attar
2 وقارالسلطنه|Vaqar os-Saltaneh
2 حاجی علی ارباب|Haji Ali Arbab
1 حاجی میرزا سید علی|Haji Mirza Seyyed Ali
1 ورثهٔ مرحوم حاجی ملا علی|Heirs of the late Haji Molla Ali
1 نوهٔ حاجی میرزا آقای مازندرانی|Grandchild of Haji Mirza Aqa-ye Mazandarani
1 شیخ|Sheikh
9 آقا علی اصغر عرب|Aqa Ali Asghar Arab
5 حاجی میرزا معصوم آقا|Haji Mirza Masum Aqa
1 حاجی علی آقا شاه عبدالعظیمی|Haji Ali Aqa Shah Abdolazimi
1 عبدالحسین میرزا|Abdolhossein Mirza
1 حاجی صمد بقال|Haji Samad Baqqal
1 نوهٔ حاجی میر معصوم|Grandchild of Haji Mir Masum
1 آقا مهدی ارباب|Aqa Mehdi Arbab
1 آقا سید احمد جواهری|Aqa Seyyed Ahmad Javaheri
16 حاجی میرزا عبدالله خراسانی|Haji Mirza Abdollah Khorasani
2 نوهٔ حاجی شیخ محمد مازندرانی|Grandchild of Haji Sheikh Mohammad Mazandarani
1 آقا میر بلورفروش|Aqa Mir Bolurforush
11 کربلایی مهدی، وقف|Karbalai Mehdi, endowment
4 آقا شیخ محمدتقی سمسار|Aqa Sheikh Mohammad Taqi Samsar
2 بشیرالسلطنه|Bashir os-Saltaneh
3 آقا محمد ارباب|Aqa Mohammad Arbab
1 حاجی علی|Haji Ali
1 حاجی شیخ عبدالحسین|Haji Sheikh Abdolhossein
14 نوهٔ حاجی ابوطالب، وقف|Grandchild of Haji Abutaleb, endowment
1 آقا سید عبدالله|Aqa Seyyed Abdollah
1 نوادهٔ حشمت‌الدوله|Descendant of Heshmat od-Dowleh
9 حاجی سید کاظم|Haji Seyyed Kazem
1 حاجی سید آقا سقط‌فروش|Haji Seyyed Aqa Saqatforush
1 خانهٔ میرزا حسن|Mirza Hasan’s house
220
13 منیرالسلطنه|Monir os-Saltaneh
1 حاجی شیخ محمد|Haji Sheikh Mohammad
3 حاجی حیدر علی|Haji Heydar Ali
3 حاجی عباس نوهٔ رحیم کن‌کن|Haji Abbas, grandson of Rahim Kankan
3 آقا سید محمد باقر پیش‌نماز|Aqa Seyyed Mohammad Baqer Pishnamaz
1 مشهدی موسی|Mashhadi Musa
1 آقا سید احمد تاجر|Aqa Seyyed Ahmad Tajer
1 شاه پلنگ|Shah Palang
1 حاجی محمد مهدی|Haji Mohammad Mehdi
3 حاجی عباس نعل‌بند|Haji Abbas Nalband
1 میرزا محمد خان|Mirza Mohammad Khan
7 سید لاریجانی|Seyyed Larijani
1 آقا سید حسین معین‌التجار|Aqa Seyyed Hossein Moin ot-Tojjar
1 آقا شیخ محسن|Aqa Sheikh Mohsen
17 حاجی محمد حسین جواهری|Haji Mohammad Hossein Javaheri
1 میرزا علی نقی مشرف|Mirza Ali Naqi Moshref
1 آقا سید رضا لاریجانی|Aqa Seyyed Reza Larijani
1 حاجی حیدر ریخته‌گر|Haji Heydar Rikhtehgar
#کاروانسراها|Caravanserais
d6 سرای عالم‌شکن، مال مسیو نیکلا ارمنی|Saray-e Alam Shekan, Monsieur Nikola Armani
d6 سرای حاجی شیخ جعفر|Saray-e Haji Sheikh Jafar
d1 تیمچهٔ قیصریه، خالصه|Qeysariyeh timcheh, crown property
d3 تیمچهٔ قیصریه، شیخ صادق و شیخ حسن و شیخ احمد بدون نوشته تصرف کرده‌اند|Qeysariyeh timcheh, held without written record by Sheikh Sadeq, Sheikh Hasan and Sheikh Ahmad
- تیمچهٔ امین اقدس، مال حاجی رضا خان خزانه|Amin Aqdas timcheh, Haji Reza Khan Khazaneh
d6 نقاره‌خانه، دست آقا سید علی اکبر|Naqqareh Khaneh, held by Aqa Seyyed Ali Akbar
- دو دالان، گردن‌کج، مال میرزا یوسف خان|Two passages, Gardan Kaj, Mirza Yusef Khan
- سرای دوست علی خان، مال حاجی اکبر تاجر و حاجی محمد حسین شال‌فروش|Saray-e Dust Ali Khan, Haji Akbar Tajer and Haji Mohammad Hossein Shalforush
- سرای میرزا، مال حاجی محمد علی آقا میرزا حسن|Saray-e Mirza, Haji Mohammad Ali Aqa Mirza Hasan
d6 سرای چناری‌ها، مال بشیرالملک|Saray-e Chenariha, Bashir ol-Molk
- سرای دالان نواب، حاجی سید محمد صراف تازه باز کرده|Saray-e Dalan Navvab, newly opened by Haji Seyyed Mohammad Sarraf
- سرای یزدی‌ها، مال حاجی آقا هادی پیش‌نماز و حاجی میرزا حسین لاریجانی|Saray-e Yazdiha, Haji Aqa Hadi Pishnamaz and Haji Mirza Hossein Larijani
- سرای دالان دراز، مال آقا عبدالباقی و آقا محمد و آقا سید رضا و حاجی میرزا عبدالله|Saray-e Dalan Deraz, Aqa Abdolbaqi, Aqa Mohammad, Aqa Seyyed Reza and Haji Mirza Abdollah
- سرای سلیمان خان به شراکت آقا محمد و آقا عبدالباقی|Saray-e Soleyman Khan, jointly held by Aqa Mohammad and Aqa Abdolbaqi
- سرای حاجی نادعلی، مال آقا شیخ فضل‌الله|Saray-e Haji Nad Ali, Aqa Sheikh Fazlollah
- سرای قزوینی‌ها، مال آقا سید جعفر و آقا میرزا علی قلی و وقف|Saray-e Qazviniha, Aqa Seyyed Jafar, Aqa Mirza Ali Qoli and endowment
- سرای حاجی عبدالوهاب، مال حاجی آقا حسن و حاجی ملک|Saray-e Haji Abdolvahhab, Haji Aqa Hasan and Haji Malek
"""

def number(s):
    return float(s) if '.' in s else int(s)

owners=dict(id='owners-1899', title=['Bazaar shop owners and endowments','صاحبان دکان‌ها و موقوفات بازار'], year=1899, date=['1278–79 SH · 1317 AH','۱۲۷۸–۷۹ ش · ۱۳۱۷ ق'], pages='212–220',kind='matrix',unit=['Premises / shares','باب و دانگ'],cols=[['Premises (bāb)','تعداد (باب)'],['Shares (dāng)','سهم (دانگ)']],rows=[],sourcePages=[])
for entry in register.strip().splitlines():
    if entry.isdigit():
        page=int(entry)
        continue
    if entry.startswith('#'):
        section_fa,section_en=entry[1:].split('|')
        continue
    amount,labels=entry.split(' ',1)
    fa,en=labels.split('|')
    count=share=None
    if amount.startswith('d'):
        share=number(amount[1:])
    elif '/' in amount:
        count,share=map(number,amount.split('/'))
    elif amount!='-':
        count=number(amount)
    owners['rows'].append([en+' · '+section_en,fa+' · '+section_fa,count,share])
    owners['sourcePages'].append(page)

rows=owners['rows']
counts=Counter(row[0] for row in rows)
for i,r in enumerate(rows,1):
    if counts[r[0]]>1:
        r[0]+=' · '+str(i)
        r[1]+=' · '+str(i).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))
owners['note']=[
    'Entries follow the printed order. Each keeps joint owners, heirs or trustees together. Repeated names remain separate and numbers after identical labels show row order. A bāb counts premises, including some non-shop buildings. A dāng is a sixth share. The last section lists caravanserais, some without a count. The inventory on PDF 212 reports 1,325 shops and 34 caravanserais and timchehs. These listings overlap that inventory.',
    'ردیف‌ها به ترتیب کتاب‌اند. مالکان مشترک، ورثه یا متولیان هر مدخل با هم آمده‌اند. نام‌های تکراری جدا مانده‌اند و عدد پس از عنوان‌های یکسان شمارهٔ ردیف است. باب واحد شمارش بناست و گاه بنایی جز دکان را نیز در بر می‌گیرد. هر دانگ یک ششم است. بخش آخر کاروانسراها را گاهی بدون تعداد آورده است. این فهرست با آمار ۱٬۳۲۵ دکان و ۳۴ کاروانسرا و تیمچه در صفحهٔ ۲۱۲ همپوشانی دارد.'
]
assert len(rows)==len(owners['sourcePages'])
assert all(len({r[j] for r in rows})==len(rows) for j in (0,1))
print(len(rows),Counter(owners['sourcePages']),sum(r[2] or 0 for r in rows))
Path('data/owners.js').write_text('// Generated from scripts/owners.py\nwindow.owners='+json.dumps([owners],ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8')
