KLASSIK SHIFRLAR KRIPTOTAHLIL DASTURI
======================================
Muallif: Abdulxay Xakimov
Universitet: TATU (Toshkent axborot texnologiyalari universiteti)
Yil: 2025

DASTUR HAQIDA
-------------
Bu dastur klassik shifrlash usullari bilan ishlash uchun mo'ljallangan.
Uchta asosiy bo'limdan iborat:

1. SHIFRLASH - tanlangan shifr va kalit yordamida matnni yopish
2. KRIPTOTAHLIL - kalitni BILMASDAN shifrlangan matnni ochish
3. ASBOBLAR - Base64, Base32, Hex, Morse, Bacon, Reverse, Polybius

Dastur ishga tushganda "TATU" yozuvi bilan splash ekrani 3 soniya ko'rinadi.
"Ma'lumot" tugmasi (yoki tab) muallif va dastur haqida to'liq ma'lumot beradi.

O'RNATISH (DASTURChI UCHUN)
---------------------------
1. Python 3.10+ ni python.org dan yuklab oling (o'rnatishda "Add Python to PATH" ni belgilang).
2. VS Code yoki PyCharm o'rnating.
3. Terminalda (CMD/PowerShell):

   pip install customtkinter pyinstaller

ISHGA TUSHIRISH
---------------
   python main.py

FAYLLAR TUZILMASI
-----------------
Kriptotahlil/
├── main.py                   Asosiy oyna (splash + tablar)
├── test_all.py               Sinov skripti
├── ciphers/
│   ├── __init__.py
│   ├── caesar.py             Sezar shifri
│   ├── atbash.py             Atbash shifri
│   ├── rot13.py              ROT13
│   ├── rot47.py              ROT47
│   ├── vigenere.py           Vijener shifri
│   ├── beaufort.py           Beaufort shifri
│   ├── affine.py             Affine shifri
│   ├── xor.py                XOR shifri (base64 chiqish)
│   ├── railfence.py          Rail Fence transpozitsiya
│   ├── columnar.py           Ustunli transpozitsiya
│   ├── substitution.py       Oddiy almashtirish (hill climbing)
│   ├── polybius.py           Polybius kvadrati
│   ├── playfair.py           Playfair shifri
│   ├── morse.py              Morse kodi
│   ├── bacon.py              Bacon shifri
│   ├── reverse.py            Teskari matn
│   └── base64_codec.py       Base64/Base32/Hex
└── utils/
    ├── __init__.py
    ├── frequency.py          Harflar chastotasi (ingliz + o'zbek)
    ├── scoring.py            Chi-kvadrat, word_score
    └── quadgrams.txt         Ingliz tili quadgram jadvali (substitution uchun)

SHIFRLAR BO'YICHA QISQA MA'LUMOT
--------------------------------
- Sezar:     E(x) = (x + k) mod 26       kalit: 1-25
- Atbash:    A<->Z, B<->Y, ...           kalit yo'q
- ROT13:     Sezar k=13 ga teng          kalit yo'q
- ROT47:     ASCII 33-126 ni 47 suraydi  kalit yo'q
- Vijener:   E(p) = (p + k) mod 26       kalit: so'z
- Beaufort:  E(p) = (k - p) mod 26       kalit: so'z
- Affine:    E(x) = (a*x + b) mod 26     kalit: a (12 ta), b (26 ta)
- XOR:       byte ^ key                  kalit: so'z
- Rail Fence: zig-zag qatorlar           kalit: qatorlar soni (>=2)
- Columnar:  ustunli transpozitsiya      kalit: so'z
- Substitution: 26! ta kalit             kalit: 26 harfli alifbo
- Polybius:  harf -> 2 xonali raqam      kalit: so'z (ixtiyoriy)
- Playfair:  5x5 kvadrat, juftlik        kalit: so'z
- Morse:     nuqta-chiziq                kalit yo'q
- Bacon:     A/B 5 ta belgi              kalit yo'q
- Base64:    RFC 4648                    kalit yo'q

KRIPTOTAHLIL USULLARI
---------------------
- Sezar:           Brute force (26 kalit) + chi-kvadrat
- Atbash/ROT13:    To'g'ridan-to'g'ri qo'llash
- Vijener:         Fridman indeksi (kalit uzunligi) + chi-kvadrat + word_score
- Affine:          Brute force (12*26 = 312 kombinatsiya) + chi-kvadrat
- Rail Fence:      Brute force (qatorlar soni) + word_score
- Columnar:        Brute force (ustunlar soni) + word_score
- Substitution:    Hill climbing + quadgram (12 000 ta)
- Avtomatik:       Hamma shifrni sinab, eng yaxshisini tanlaydi

.EXE FAYL YASASH (PyInstaller)
-----------------------------
Loyiha papkasida PowerShell oching va yozing:

   pyinstaller --onefile --windowed --name Kriptotahlil --collect-all customtkinter main.py

Eslatma:
- Anaconda o'rnatilgan bo'lsa, .exe juda katta bo'ladi (yuzlab MB).
  Buni oldini olish uchun alohida toza Python muhiti yarating:
  - python.org dan Python 3.12 ni yuklang (Anaconda emas)
  - Yangi venv:  python -m venv venv
  - Faollashtiring:  venv\Scripts\activate
  - Kutubxona:  pip install customtkinter pyinstaller
  - .exe yasash:  pyinstaller --onefile --windowed --name Kriptotahlil --collect-all customtkinter main.py

- Tayyor .exe fayl dist/Kriptotahlil.exe ichida bo'ladi.
- --onefile birinchi ishga tushishda sekinroq (~5-10 soniya).
- Antivirus ba'zan PyInstaller .exe ni shubhali deb belgilaydi - bu odatiy holat.

O'RNATUVCHI YASASH (Inno Setup - ixtiyoriy)
------------------------------------------
1. Inno Setup dasturini jrsoftware.org dan yuklang.
2. "Create a new script file using the Script Wizard" ni tanlang.
3. Application name: Kriptotahlil
4. Application executable: dist/Kriptotahlil.exe
5. Ish stoli va Start menyu yorlig'ini belgilang.
6. Compile bosing - dist/Output/Setup.exe hosil bo'ladi.

SINASH
------
1. Shifrlash tabiga kirib, "Sezar" ni tanlang, kalit=7.
   Matn: "Hello World"
   Shifrlash -> "Olssv Dvysk"
   Ochish (kalit bilan) -> "Hello World"

2. Kriptotahlil tabida "Avtomatik" ni tanlab, shu "Olssv Dvysk" ni kiriting.
   Natija: Sezar kalit=7, ochilgan matn "Hello World"

3. Substitution sinash uchun uzunroq matn kerak (200+ harf).

CHEKLOVLAR
---------
- Chastota tahlili faqat ingliz tilidagi matnlar uchun to'liq ishlaydi.
- Qisqa matnda (50 harfdan kam) natija noto'g'ri bo'lishi mumkin.
- Substitution ochish ~15 soniya vaqt oladi.
- Transpozitsiya shifrlari (Rail Fence, Columnar) kalitsiz to'liq ochilmaydi,
  faqat eng yaxshi ustun/qator soni topiladi.

Muallif: Abdulxay Xakimov  |  TATU  |  2025
