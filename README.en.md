<p align="center">
  <a href="README.md">🇷🇺 Русский</a> &nbsp;·&nbsp;
  <a href="README.uz.md">🇺🇿 Özbekça (2026)</a> &nbsp;·&nbsp;
  <b>🇬🇧 English</b>
</p>

# Tilora — Personal AI Philologist & Cultural Tutor for Uzbek, Russian, and English

<p align="center">
  <img src="docs/screenshots/tilora_cover.jpg" alt="Tilora — Uzbek, Russian & English Language Tutor" width="420" style="border-radius:16px">
</p>

<p align="center">
  <b>Windows Desktop App · Offline (Ollama) & Cloud APIs · 2026 Uzbek Latin Alphabet (Law ЗРУ-1184) · BlackBox v2 (Ed25519 + AES-256-GCM)</b>
</p>

---

## Cultural Mission: Bringing the Uzbek Language & Heritage to the World

**Tilora** is designed as a **digital cultural bridge** — built to promote the Uzbek language beyond the borders of Uzbekistan and to empower **English-speaking learners, international travelers, diplomats, researchers, expats, business leaders, and global diaspora communities** to understand not just vocabulary, but the living culture, etiquette, and traditions of Uzbekistan.

Why Tilora matters globally:
- **A direct `English ↔ Uzbek` bridge without losing nuance.** Historically, English speakers wishing to learn Uzbek faced a shortage of high-quality, context-aware learning tools grounded in authentic everyday speech. Tilora closes this gap by explaining Uzbek grammar, register, and subtle meaning directly in natural English — showing how people *actually* speak across Tashkent, Samarkand, Bukhara, and beyond.
- **Language as a doorway to Uzbek culture and traditions.** A literal translator can render *“Xuş kelibsiz”* or *“Oş bölsin”* word-for-word, yet miss the soul of Uzbek hospitality (*mehmondöstlik*), the etiquette of respectful address (*siz* vs. *sen*, honorifics like *aka, opa, ustoz*), the social fabric of the *mahalla*, classical proverbs (*maqollar*), idioms, and the nuances of family gatherings and business negotiations. Tilora weaves this cultural depth naturally into every lesson and conversation.
- **Championing the 2026 Uzbek Latin Alphabet Reform.** Built from the ground up for the updated **2026 Uzbek Latin script** (Law № ЗРУ-1184: `Ö/ö`, `Ğ/ğ`, `Ş/ş`, `Ç/ç`), Tilora ensures international learners, universities, and organizations master the modern official standard from day one — while seamlessly understanding legacy 1995 Latin and Cyrillic inputs.
- **A warm, human-like philologist — never a robotic chatbot.** Backed by 17 authoritative dictionaries and a living Uzbek language corpus, Tilora remembers your goals, adapts to your pace, corrects mistakes gently, and turns daily practice into an engaging cultural journey.

---

## Table of Contents
- [Cultural Mission](#cultural-mission-bringing-the-uzbek-language--heritage-to-the-world)
- [Key Features](#key-features)
- [Interface Gallery](#interface-gallery)
- [System Requirements, Quick Start & Knowledge Packs](#system-requirements-quick-start--knowledge-packs)
- [30-Day Trial & Offline Ed25519 Activation](#30-day-trial--offline-ed25519-activation)
- [Security & BlackBox v2 Architecture](#security--blackbox-v2-architecture)
- [Frequently Asked Questions (FAQ)](#frequently-asked-questions-faq)
- [Acknowledgments, Data Sources & Copyright Notice](#acknowledgments-data-sources--copyright-notice)
- [Contact](#contact)

---

## Key Features

### 1. Native 2026 Uzbek Latin Alphabet Support (Law № ЗРУ-1184)
Engine-level streaming enforcement of the 2026 Uzbek Latin standard:
- `Oʻ / oʻ` → **`Ö / ö`** · `Gʻ / gʻ` → **`Ğ / ğ`** · `Sh / sh` → **`Ş / ş`** · `Ch / ch` → **`Ç / ç`**
- Transparent `2026 ↔ 1995` lookup bridge for dictionaries and corpus search, while preserving English text untouched.

### 2. 100% Offline (Ollama) or Cloud API — Smart Hardware Configurator
- Automatic detection of GPU (VRAM), RAM, and free disk space on first launch.
- **Capable PC (≥ 4 GB VRAM or ≥ 12 GB RAM):** One-click Ollama setup & local model download (**`gemma4:e4b`** recommended for strong Uzbek accuracy and native image understanding).
- **Any lightweight laptop / no GPU:** Guided setup for free external APIs (**Google Gemini / AI Studio**, **OpenRouter**, **FreeLLMAPI**) with one-click presets.

### 3. Multimodal Learning & Neural Voice
- **Photos & Screenshots:** Attach signs, menus, textbook pages, or handwritten notes — Tilora reads and explains them in context.
- **Video:** Automatic keyframe extraction and audio transcription (`ffmpeg`).
- **Documents:** Parse `.pdf`, `.docx`, `.txt`, `.md`, `.csv`, `.srt`, and more.
- **Voice:** Built-in microphone recording + natural neural speech synthesis in Uzbek (`MadinaNeural`), English (`AriaNeural`), and Russian (`SvetlanaNeural`).

### 4. Dual-Layer Vector + Graph Memory
- **Layer 1 (Reference Knowledge):** 17 bilingual, explanatory, synonym, and phraseological dictionaries + living Uzbek usage corpus.
- **Layer 2 (Personal, 100% Local):** Short-term and long-term memory, relational knowledge graph of your goals and learned vocabulary, and unlimited multi-chat sessions.

### 5. Structured Lessons, Built-in Calendar & Progress Tracking
- Built-in monthly calendar (`📅`): schedule lessons manually or via chat, **reschedule date/time/duration/topic anytime (`✎`)**, and launch guided timed lessons (`▶` → `✔ Finish Lesson`).
- Progress dashboard: completed lessons, daily streak (🔥), practice minutes, and new vocabulary count.
- **Google Calendar** integration: `.ics` export, direct event links, and optional secret iCal URL busy-time awareness.

### 6. Smart Windows Desktop UX & Privacy
- **Dockable right-edge side panel (`◫`)** with click-to-open floating **edge tab (`❯`)** and **system tray** icon.
- **Password Lock (`🔒`):** Protect your chats with PBKDF2-HMAC-SHA256 encryption.
- Auto-growing composer (up to 6 lines), **⏹ Stop** generation button, quote/copy/speak controls, and custom right-click menu.

---

## Interface Gallery

### Main Chat & Interactive 2026 Uzbek Lesson
![Tilora Main Chat](docs/screenshots/03_chat_uz2026.png)

### Built-in Calendar, Lesson Runner & Progress Stats
![Calendar & Progress](docs/screenshots/04_calendar.png)

### First-Run Experience: Language Picker & Hardware Configurator
| Language Selection (`RU` / `UZ` / `EN`) | Hardware Configurator (Ollama / API) |
|---|---|
| ![Language Picker](docs/screenshots/01_lang.png) | ![Hardware Configurator](docs/screenshots/02_configurator.png) |

### Settings, Memory & License Window
| Settings, Models & Memory | 30-Day Trial & Ed25519 License |
|---|---|
| ![Settings](docs/screenshots/05_settings.png) | ![License](docs/screenshots/06_license.png) |

---

## System Requirements, Quick Start & Knowledge Packs

### Requirements
- **OS:** Windows 10 / 11 (64-bit) with Microsoft Edge WebView2 (pre-installed on Windows).
- **Python:** 3.11 or 3.12.
- **Offline mode (Ollama):** GPU with ≥ 4–6 GB VRAM or ≥ 12 GB RAM + 7 GB free disk space.
- **External API mode:** Works on **any** Windows PC with an internet connection.

### Installation
1. Clone the repository:
   ```powershell
   git clone https://github.com/TrueImmortal82/Tilora.git
   cd Tilora
   ```
2. Install Python dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Place the publisher-provided launch key at `.security\sovereign_512.key` (or set `TILORA_SOVEREIGN_KEY_512`).
4. Double-click **`run_blackbox.bat`** (or run `python run_blackbox.py`).

### Adding Dictionary & Corpus Knowledge Packs
Download the optional knowledge packs from **[GitHub Releases (v1.0.0)](https://github.com/TrueImmortal82/Tilora/releases/tag/v1.0.0)**:
- **`tilora-dicts.zip`** (~56.4 MB) — searchable index of 17 authoritative dictionaries (`fts.sqlite` + `vec/`).
- **`tilora-corpus.zip`** (~654.4 MB) — searchable index of a 90M-word living Uzbek language corpus slice (`corpus.sqlite`).

**How to install:**
1. **Via App UI (Recommended):** Open `⚙ Settings → Knowledge (data packs) → Add pack (.zip)…` and select `tilora-dicts.zip`, then `tilora-corpus.zip`. No restart required.
2. **Manual:** Extract `fts.sqlite`, `vec/`, and `corpus.sqlite` into `%APPDATA%\Tilora\` and restart Tilora.

---

## 30-Day Trial & Offline Ed25519 Activation

- Every installation includes a full-featured **30-day free trial** (`⏳ 30 d.` badge in the header), bound to a hardware fingerprint (**`HWID`**, e.g. `TL-XXXX-XXXX-XXXX-XXXX`) with multi-anchor integrity and anti-clock-rollback verification (HTTPS/NTP + monotonic high-water mark).
- **To activate the full version:** Copy your `HWID` from the License window and email it to **`mobil4you@gmail.com`**. You will receive an Ed25519-signed `TILORA-...` license key that activates **100% offline**.

---

## Security & BlackBox v2 Architecture

Tilora ships as a cryptographically verified **`dist/Tilora.bbx`** container (`TILBBX01` v2):
- **Ed25519 Digital Signature:** Verified on every launch against the embedded publisher public key.
- **AES-256-GCM Zero-Disk Execution:** Decrypted and mounted strictly in RAM — zero source or prompt files written to disk.
- **Local-First Privacy:** All chats, profile details, memory, calendar plans, and uploads live exclusively in `%APPDATA%\Tilora`.

---

## Frequently Asked Questions (FAQ)

<details>
<summary><b>1. Can an English speaker with zero Uzbek background start from scratch?</b></summary>

Yes! Choose **English** on the first screen. Tilora will communicate in fluent, natural English, guide you step-by-step from the 2026 Uzbek alphabet and basic greetings to real-world conversation, and explain the cultural traditions behind every phrase.
</details>

<details>
<summary><b>2. Does Tilora work completely offline?</b></summary>

Yes! In **Local (Ollama)** mode with `gemma4:e4b`, tutoring, photo analysis, dictionaries, corpus lookup, memory, and calendar work 100% offline after the initial model download.
</details>

<details>
<summary><b>3. Can I use Tilora on a regular laptop without a dedicated GPU?</b></summary>

Absolutely. The Hardware Configurator will guide you to the **☁ External API** tab, where you can plug in a free **Google AI Studio (Gemini)**, **OpenRouter**, or **FreeLLMAPI** key in under two minutes.
</details>

<details>
<summary><b>4. Why does Tilora use ö, ğ, ş, ç in Uzbek words?</b></summary>

Those letters reflect the official **2026 Uzbek Latin Alphabet Reform** (Law № ЗРУ-1184). You can type in 2026 Latin, legacy 1995 Latin (`o', g', sh, ch`), or Cyrillic — Tilora understands all three and teaches the current standard.
</details>

<details>
<summary><b>5. How do I reschedule a planned lesson?</b></summary>

Open the Calendar (`📅`) or Settings drawer (`⚙`) and click **`✎`** next to any lesson to change its date, time, duration, or topic, then click **`💾`**.
</details>

---

## Acknowledgments, Data Sources & Copyright Notice

> **Important Third-Party Copyright Disclaimer:**  
> All copyrights and intellectual property rights to the Uzbek Language Corpus and all 17 reference dictionaries **do NOT belong to the Tilora project** — they belong solely to their respective authors, publishers, and rights holders.  
> Tilora **does not sell** these dictionaries or corpus and does not bundle them into the application binary. The optional search-index packs are distributed separately and free of charge strictly for educational and reference purposes with full attribution and license compliance (including **ODC-By** for the corpus). Upon any rights-holder request to **`mobil4you@gmail.com`**, any material will be removed immediately.

We extend our deep gratitude to:
- **Ministry of Digital Technologies of the Republic of Uzbekistan** — for publishing the open **[Uzbek Language Corpus (`Digitaluz/uzbek-language-corpus`)](https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus)** (v1.4, ODC-By; 5.63M documents, 6.06B words).
- **[ZiyoUZ.com](https://n.ziyouz.com/) Digital Library** and the distinguished lexicographers behind the 17 dictionaries: **Z. M. Maʼrufov**, **S. Akobirov**, **A. Xöjaxonov**, **M. Qöşjonov**, **Ş. Rahmatullayev**, **A. Hojiyev**, **M. Sodiqova**, **Ş. Bötayev**, **A. Irisqulov**, **William Dirks**, **Nicholas Awde**, **Umida Hikmatullaeva**, **A. Tixonov**, **N. Xatamov**, **S. Yemelyanova**, **M. Tixonova**, **V. Krasnyh**, **S. Gayupov**, **O. Azizov**, **Z. Rizayeva**, **D. Ziyadullayeva**, **N. Nefedova**.
- **Open-Source Ecosystem:** Ollama, Google Gemma 4/3, FastAPI, Uvicorn, pywebview, Tesseract OCR, FFmpeg, Microsoft Edge Neural TTS, Cryptography.

---

## Contact
- **Author & Licensing:** **mobil4you@gmail.com**
- **Repository:** https://github.com/TrueImmortal82/Tilora
- **Releases & Knowledge Packs:** https://github.com/TrueImmortal82/Tilora/releases
- **License:** [LICENSE.md](LICENSE.md)
