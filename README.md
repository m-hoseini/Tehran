# Tehran Archive · بایگانی تهران

Open **index.html** after extracting the website folder. No server or internet connection is needed. Keep the folders and the Persian PDF alongside the page. For an English or Persian link use `?lang=en` or `?lang=fa` before the page fragment. The site is a local edition and has not been published.

پس از باز کردن بستهٔ وبگاه، **index.html** را در مرورگر اجرا کنید. به اینترنت یا سرور نیازی نیست. پوشه‌ها و کتاب را کنار فایل اصلی نگه دارید. با کلید فارسی در بالای صفحه می‌توانید زبان را تغییر دهید.

## Author and source · پدیدآورنده و منبع

In memory of Sirous Sa’dvandian (سیروس سعدوندیان), author of *Number of Buildings and Population from Dar al-Khelāfeh to Tehran (1852–1932)*. Tehran, Printing and Publishing Organization of the Ministry of Culture and Islamic Guidance, first edition, spring 1380 SH (2001). Cover by Masoud Sepehr. ISBN 964-422-340-3. His signed introduction is on PDF pages 10–12. The printed book and scans carry the original publisher’s rights notice.

به یاد سیروس سعدوندیان، نویسندهٔ *عدد ابنیه، شمار نفوس از دارالخلافه تا تهران، ۱۲۳۱–۱۳۱۱ خورشیدی*. تهران، سازمان چاپ و انتشارات وزارت فرهنگ و ارشاد اسلامی، چاپ نخست، بهار ۱۳۸۰. طرح جلد مسعود سپهر. درآمد به قلم نویسنده در صفحه‌های ۱۰ تا ۱۲ پرونده آمده است.

## Finding records · راهنمای داده‌ها

- **#maps/birthplaces** opens the 1932 Iranian birthplace list on PDF page 376. Regional labels use representative towns. The 1922 table counts household heads. The 1870 record mixes birthplace and affiliation.
- **#explore/compare-population/compare** shows aligned quarter names. Missing observations stay blank. The two 1884 reports are alternatives. District names and enumeration methods changed over time.
- **#explore/occupations-1932** groups activities by ISIC Rev. 4. These counts include family members. Codes are editorial assignments. The letter denotes the section. Digits give the division when supported. A blank code means no defensible single activity could be assigned.
- **#book/376** displays the full original page. Use the PDF number field, chapter selector or arrow keys. Page references in the data refer to the PDF. The printed page is usually three lower.
- **#about** explains changes in coverage, units and geographic approximations. The map of Tehran is a schematic guide to the relative positions of historical quarters. It does not supply survey boundaries.

در صفحهٔ نقشه‌ها می‌توانید زادگاه‌های ثبت‌شده در صفحهٔ ۳۷۶ را ببینید. برای منطقه‌ها از شهر نمونه استفاده شده است. نقشهٔ تهران جای محله‌ها را به‌صورت تقریبی نشان می‌دهد. در بخش کاوش داده‌ها، جدول‌ها را با موضوع، سال، واژه یا شمارهٔ صفحه بیابید. ارقام هر سرشماری با توجه به محدوده، تعریف و واحد همان سرشماری خوانده شوند. ردیف‌های مشاغل سال ۱۳۱۱ اعضای خانواده را هم در بر می‌گیرند. کدهای آیسیک افزودهٔ این نسخه هستند.

## Data files · داده‌های قابل دریافت

**Tehran-data.zip** contains a bilingual catalog, a separate UTF-8 CSV for each dataset, and **archive.json** with all tables and their geographic anchors and section labels. The website’s CSV button downloads the complete current dataset. Select a header to sort a column. Search works in Persian and English.

In the JSON, titles, notes, units, and column names are English–Persian pairs. Each row starts with the two category labels followed by the numeric values in column order. A null or empty field marks a missing or inapplicable value. A reported zero remains zero. Totals are separate and may conflict with the rows. The page and sourcePages fields locate the table and individual entries, respectively. Derived comparisons, alternate map views, subtotals, and overlapping registers are included. Do not add together counts from different files. The archive is a statistical selection from the scan. Narrative passages and some granular entries or property descriptions remain only in the book.

بستهٔ داده‌ها شامل فهرست دوزبانه، فایل CSV هر جدول و مجموعهٔ کامل به صورت JSON است. دو خانهٔ نخست هر ردیف به ترتیب برچسب انگلیسی و فارسی هستند. خانهٔ خالی یعنی رقم ثبت نشده یا موضوعیت ندارد. صفر با خانهٔ خالی تفاوت دارد. جمع چاپی ممکن است با اجزا متفاوت باشد. از جمع زدن جدول‌های هم‌پوشان، مقایسه‌ها و بازنمایی‌های متفاوت یک جدول بپرهیزید. برای بررسی هر رقم به توضیح جدول و تصویر صفحهٔ مربوط رجوع کنید.

## Maintenance

The web page reads the local data scripts directly. Main census and register transcriptions can be rebuilt from the Python files under **scripts** using Python 3, starting with census.py before early.py. Additional records live directly in data/series.js, origins.js, provisions.js and detail.js. From the website root run `node scripts/export.cjs` and then `python scripts/package.py` to validate datasets and package both ZIP files. Browser tests are independent of the site runtime. With Playwright and Chromium installed, run `node scripts/check-browser.cjs` from the root. Set `CHROME_PATH` to use a different Chromium executable.

The Iran outline is based on [Natural Earth](https://www.naturalearthdata.com/) at 1:50m. Representative city coordinates are rounded from [GeoNames](https://www.geonames.org/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Classification reference is [UNSD ISIC Rev. 4](https://unstats.un.org/unsd/classifications/Econ/Download/In%20Text/ISIC_Rev_4_publication_English.pdf). Fonts are Newsreader, DM Sans and Vazirmatn. Their licenses are in assets. The homepage engraving is a modern AI-generated illustration. See the methodology page for map references, secondary sources and credits.
