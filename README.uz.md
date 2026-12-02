<p align="center">
  <a href="README.md">🇷🇺 Русский</a> &nbsp;·&nbsp;
  <b>🇺🇿 Özbekça (2026)</b> &nbsp;·&nbsp;
  <a href="README.en.md">🇬🇧 English</a>
</p>

# Tilora — özbek, rus va ingliz tillari böyiça şaxsiy öqituvçi va madaniy ustoz

<p align="center">
  <img src="docs/screenshots/tilora_cover.jpg" alt="Tilora — özbek, rus va ingliz tillari öqituvçisi" width="420" style="border-radius:16px">
</p>

<p align="center">
  <b>Windows uçun stolüstü ilova · Oflayn (Ollama) va Bulut API · Yangi 2026 özbek alifbosi (ÖRQ-1184) · BlackBox v2 (Ed25519 + AES-256-GCM)</b>
</p>

---

## Madaniy missiya: özbek tilini dunyo miqyosida tarğib qiliş

**Tilora** — oddiy til örganiş dasturidan köproq narsa. Bu **raqamli madaniy köprik** bölib, özbek tilini Özbekiston hududidan taşqarida keng tarğib qiliş, şuningdek, **ingliz tilida sözlaşuvçi xorijiy mutaxassislar, sayyohlar, diplomatlar, tadqiqotçilar, tadbirkorlar va xorijdagi vatandoşlarimiz** özbek xalqining tili, urf-odatlari, qadriyatlari va boy madaniyatini çuqur anglaşlari uçun yaratilgan.

Nima uçun Tilora xalqaro miqyosda muhim:
- **`Ingliz tili ↔ Özbek tili` töğridan-töğri madaniy köprigi.** Köp yillar davomida ingliz tilini biluvçi xorijliklar uçun jonli nutqqa asoslangan zamonaviy özbek tili qöllanmalari yetişmas edi. Tilora bu tösiqni olib taşlaydi: u özbek iboralarining nozik maʼnolarini tabiiy ingliz va rus tillarida tuşuntirib, Toşkent, Samarqand, Buxoro va hududlarda odamlar *aslida qanday* gapirişini körsatadi.
- **Til — madaniyat va anʼanalar kaliti.** Mexanik tarjimon *«Xuş kelibsiz»* yoki *«Oş bölsin»* iboralarini sözma-söz ögiradi, lekin özbek **mehmondöstligi**, kattalarga hurmat (*siz / sen*, *aka, opa, ustoz* murojaatlari), **mahalla** falsafasi, xalq maqollari, iboralar va mehmondorçilik odobining çuqur mohiyatini yetkaza olmaydi. Tilora har bir suhbatda şu madaniy muhitni mehr va aniqlik bilan oçib beradi.
- **2026-yilgi yangi özbek lotin alifbosini ommalaştiriş.** Yangi alifbo (ÖRQ-1184 qonuni: `Ö/ö`, `Ğ/ğ`, `Ş/ş`, `Ç/ç`) dvigatel darajasida joriy etilgani tufayli xorijiy talabalar, universitetlar va xalqaro jamoalar ilk kundan zamonaviy adabiy meʼyorni örganadilar.
- **Şablonli bot emas — jonli filolog ustoz.** Tilora 17 ta akademik luğat va jonli özbek tili korpusiga tayanadi, öquvçining darajasini va maqsadini eslab qoladi hamda iliq, samimiy tarzda muntazam amaliyotni yölga qöyadi.

---

## Mundarija
- [Madaniy missiya](#madaniy-missiya-özbek-tilini-dunyo-miqyosida-tarğib-qiliş)
- [Asosiy imkoniyatlar](#asosiy-imkoniyatlar)
- [Interfeys skrinşotlari](#interfeys-skrinşotlari)
- [Örnatiş va bilim paketlari (luğatlar va korpus)](#örnatiş-va-bilim-paketlari-luğatlar-va-korpus)
- [30 kunlik sinov davri va faollaştiriş](#30-kunlik-sinov-davri-va-faollaştiriş)
- [Xavfsizlik va BlackBox v2](#xavfsizlik-va-blackbox-v2)
- [Köp beriladigan savollar (FAQ)](#köp-beriladigan-savollar-faq)
- [Minnatdorçilik, manbalar va mualliflik huquqlari](#minnatdorçilik-manbalar-va-mualliflik-huquqlari)
- [Aloqa](#aloqa)

---

## Asosiy imkoniyatlar

### 1. 2026-yilgi yangi özbek lotin alifbosi (ÖRQ-1184)
Dvigatel darajasida yangi imlo nazorati:
- `Oʻ / oʻ` → **`Ö / ö`** · `Gʻ / gʻ` → **`Ğ / ğ`** · `Sh / sh` → **`Ş / ş`** · `Ch / ch` → **`Ç / ç`**
- Luğatlar va korpusdan qidirişda `2026 ↔ 1995` köprigi avtomatik işlaydi, inglizça sözlar esa özgarmasdan saqlanadi.

### 2. Töliq oflayn (Ollama) yoki Taşqi API — aqlli konfigurator
- Ilk işga tuşirişda videokarta (VRAM), tezkor xotira (RAM) va diskdagi böş joy avtomatik aniqlanadi.
- **Kuçli/örta kompyuter (≥ 4 GB VRAM yoki ≥ 12 GB RAM):** Ollama va **`gemma4:e4b`** modelini bir bosișda örnatiş.
- **Har qanday oddiy noutbuk:** **Google Gemini**, **OpenRouter** yoki **FreeLLMAPI** orqali tayyor qöllanma bilan ulaniş.

### 3. Multimodallik va ovoz
- **Rasm va skrinşotlar:** lavhalar, menyular, darslik sahifalari va yozuşmalarni tahlil qiliş.
- **Video:** kadrlarni ajratiş va ovoz yölini matnga ögiriş (`ffmpeg`).
- **Hujjatlar:** `.pdf`, `.docx`, `.txt`, `.md`, `.csv`, `.srt` fayllarini öqiş.
- **Ovoz:** mikrofondan ovozli xabar yuboriş + tabiiy neyron talaffuz (`uz-UZ-MadinaNeural`, `en-US-AriaNeural`, `ru-RU-SvetlanaNeural`).

### 4. Ikki bosqiçli vektor-graf xotira
- **1-bosqiç (fundamental):** 17 ta luğat va jonli til korpusi.
- **2-bosqiç (şaxsiy, faqat kompyuteringizda):** qisqa va uzoq muddatli xotira, örganilgan sözlar va maqsadlar grafi, çeksiz suhbatlar.

### 5. Darslar mexanizmi, içki taqvim va progress
- Içki taqvim (`📅`): darslarni rejalaştiriş, **vaqti va mavzusini `✎` tugmasi bilan özgartiriş**, taymerli darsni boşlaş (`▶` → `✔ Darsni yakunlaş`).
- Progress paneli: ötilgan darslar, ketma-ket kunlar seriyasi (🔥), amaliyot daqiqalari, yangi sözlar.
- **Google Calendar** bilan sinxronizatsiya (`.ics` eksport, havolalar va iCal öqiş).

### 6. Qulay Windows oynasi va maxfiylik
- Ekranning öng çetiga yopişuvçi **yon panel (`◫`)**, ixçam **yorliq (`❯`)** va **tizim treyi**.
- **Parol bilan himoya (`🔒`):** PBKDF2-HMAC-SHA256 asosida suhbatlarni qulflaş.

---

## Interfeys skrinşotlari

### Asosiy suhbat va jonli dars (2026 özbek alifbosi)
![Tilora asosiy suhbat](docs/screenshots/03_chat_uz2026.png)

### Içki taqvim, darslar jadvali va progress statistikasi
![Taqvim va progress](docs/screenshots/04_calendar.png)

### Birinçi işga tuşiriş: til tanlaş va kompyuter konfiguratori
| Tilni tanlaş (`RU` / `UZ` / `EN`) | Konfigurator (Ollama / API) |
|---|---|
| ![Til tanlaş](docs/screenshots/01_lang.png) | ![Konfigurator](docs/screenshots/02_configurator.png) |

### Sozlamalar, xotira va litsenziya oynasi
| Sozlamalar, model va xotira | 30 kunlik sinov va litsenziya |
|---|---|
| ![Sozlamalar](docs/screenshots/05_settings.png) | ![Litsenziya](docs/screenshots/06_license.png) |

---

## Örnatiş va bilim paketlari (luğatlar va korpus)

### Tezkor boşlaş (Windows 10/11, Python 3.11+)
```powershell
git clone https://github.com/TrueImmortal82/Tilora.git
cd Tilora
pip install -r requirements.txt
```
Naşriyotçi tomonidan berilgan `.security\sovereign_512.key` kalitini joylaştirib, **`run_blackbox.bat`** faylini işga tuşiring.

### Luğatlar va korpus paketlarini ulaş
**[GitHub Releases (v1.0.0)](https://github.com/TrueImmortal82/Tilora/releases/tag/v1.0.0)** sahifasidan quyidagi paketlarni yuklab oling:
- **`tilora-dicts.zip`** (~56.4 MB) — 17 ta luğat indeksi (`fts.sqlite` + `vec/`).
- **`tilora-corpus.zip`** (~654.4 MB) — jonli özbek tili korpusi indeksi (`corpus.sqlite`, 90 mln söz).

**Ulaş tartibi:**
1. **Ilova orqali (tavsiya etiladi):** `⚙ Sozlamalar → Bilimlar (paketlar) → Paket ulaş (.zip)…` → `tilora-dicts.zip` va `tilora-corpus.zip` fayllarini navbat bilan tanlang (qayta işga tuşiriş şart emas).
2. **Qölda:** arxivlarni `%APPDATA%\Tilora\` papkasiga oçib qöying.

---

## 30 kunlik sinov davri va faollaştiriş

- Ilk işga tuşirişdan boşlab **30 kunlik töliq sinov davri** (`⏳ 30 kun`) beriladi. Sinov qurilmaning apparat identifikatori (**`HWID`**) va vaqtni orqaga surişga qarşi himoya bilan taʼminlangan.
- **Töliq versiyani faollaştiriş uçun:** litsenziya oynasidan `HWID` kodini nusxalab **`mobil4you@gmail.com`** manziliga yuboring. Ed25519 bilan imzolangan `TILORA-...` kaliti **töliq oflayn** işlaydi.

---

## Xavfsizlik va BlackBox v2

**`dist/Tilora.bbx`** konteyneri **Ed25519** raqamli imzosi va **AES-256-GCM** şifrlanişi bilan himoyalangan bölib, faqat tezkor xotirada (RAM) işlaydi. Barça suhbatlar va xotira **faqat sizning kompyuteringizda** (`%APPDATA%\Tilora`) saqlanadi.

---

## Köp beriladigan savollar (FAQ)

<details>
<summary><b>1. Faqat ingliz tilini biladigan xorijlik özbek tilini noldan örgana oladimi?</b></summary>

Ha! Ilk ekranda **English** tilini tanlang — Tilora barça tuşuntirişlarni ravon ingliz tilida olib borib, özbek tili, urf-odatlari va madaniyatini bosqiçma-bosqiç örgatadi.
</details>

<details>
<summary><b>2. Tilora internetsiz işlaydimi?</b></summary>

Ha! **Mahalliy (Ollama)** rejimida `gemma4:e4b` modeli bilan suhbat, rasm tahlili, luğatlar, korpus, xotira va taqvim 100% oflayn işlaydi.
</details>

<details>
<summary><b>3. Dars vaqtini qanday özgartiriş mumkin?</b></summary>

Taqvimni (`📅`) oçing va kerakli dars yonidagi **`✎`** tugmasini bosing — sana, vaqt, davomiylik va mavzuni özgartirib **`💾`** bilan saqlang.
</details>

---

## Minnatdorçilik, manbalar va mualliflik huquqlari

> **Muhim (uçinçi şaxslar huquqlari haqida ogohlantiriş):**  
> Özbek tili korpusi va barça 17 ta luğatga bölgan mualliflik va turdoş huquqlar **Tilora loyihasiga tegişli EMAS** — ular faqat öz qonuniy mualliflari, naşriyotlari va huquq egalariga tegişlidir.  
> Tilora luğatlar va korpusni **sotmaydi** va asosiy dastur kodiga kiritmaydi; qidiruv paketlari alohida, bepul va faqat taʼlim hamda maʼlumotnoma maqsadida asl manbalarni va litsenziyalarni (jumladan, korpus uçun **ODC-By**) körsatgan holda tarqatiladi. Huquq egasining **`mobil4you@gmail.com`** manziliga birinçi murojaati bilanoq har qanday material paketlardan darhol olib taşlanadi.

Samimiy minnatdorçilik:
- **Özbekiston Respublikasi Raqamli texnologiyalar vazirligi** — oçiq **[Uzbek Language Corpus (`Digitaluz/uzbek-language-corpus`)](https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus)** korpusi uçun (v1.4, ODC-By; 5,63 mln hujjat, 6,06 mlrd söz).
- **[ZiyoUZ.com](https://n.ziyouz.com/) elektron kutubxonasi** hamda 17 ta luğat mualliflari va muharrirlari: **Z. M. Maʼrufov**, **S. Akobirov**, **A. Xöjaxonov**, **M. Qöşjonov**, **Ş. Rahmatullayev**, **A. Hojiyev**, **M. Sodiqova**, **Ş. Bötayev**, **A. Irisqulov**, **William Dirks**, **Nicholas Awde**, **Umida Hikmatullaeva**, **A. Tixonov**, **N. Xatamov**, **S. Yemelyanova**, **M. Tixonova**, **V. Krasnyh**, **S. Gayupov**, **O. Azizov**, **Z. Rizayeva**, **D. Ziyadullayeva**, **N. Nefedova**.
- **Oçiq texnologiyalar:** Ollama, Google Gemma 4/3, FastAPI, Uvicorn, pywebview, Tesseract OCR, FFmpeg, Microsoft Edge Neural TTS, Cryptography.

---

## Aloqa
- **Muallif va litsenziyalaş:** **mobil4you@gmail.com**
- **Repozitoriy:** https://github.com/TrueImmortal82/Tilora
- **Relizlar va bilim paketlari:** https://github.com/TrueImmortal82/Tilora/releases
- **Litsenziya:** [LICENSE.md](LICENSE.md)
