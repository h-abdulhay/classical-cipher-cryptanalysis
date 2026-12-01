"""
Klassik shifrlar kriptotahlil dasturi
Muallif: Abdulxay Xakimov
TATU - Toshkent axborot texnologiyalari universiteti

Dastur ikkita asosiy bo'limdan iborat:
  1. Shifrlash - tanlangan shifr bilan matnni kalit yordamida yopish
  2. Kriptotahlil - kalitni bilmagan holda shifrlangan matnni ochish
  3. Asboblar - Base64, Morse, Hex, Reverse va boshqa yordamchi vositalar
  4. Ma'lumot - dastur haqida ma'lumot va muallif

Splash ekrani: dastur ishga tushganda "TATU" yozuvi 3 soniya ko'rinadi.
"""
import os
import sys
import threading
import time

import customtkinter as ctk
from tkinter import filedialog, messagebox

# --- Shifrlar ---
from ciphers.caesar import caesar_encrypt, caesar_decrypt, caesar_crack
from ciphers.atbash import atbash
from ciphers.rot13 import rot13
from ciphers.rot47 import rot47
from ciphers.vigenere import vigenere_encrypt, vigenere_decrypt, vigenere_crack
from ciphers.beaufort import beaufort_encrypt, beaufort_decrypt
from ciphers.affine import affine_encrypt, affine_decrypt, affine_crack, VALID_A
from ciphers.xor import xor_encrypt, xor_decrypt
from ciphers.railfence import railfence_encrypt, railfence_decrypt, railfence_crack
from ciphers.columnar import columnar_encrypt, columnar_decrypt, columnar_crack
from ciphers.substitution import substitution_encrypt, substitution_crack
from ciphers.polybius import polybius_encrypt, polybius_decrypt
from ciphers.playfair import playfair_encrypt, playfair_decrypt
from ciphers.morse import morse_encode, morse_decode
from ciphers.bacon import bacon_encode, bacon_decode
from ciphers.reverse import reverse_text, reverse_words, reverse_each_word
from ciphers.base64_codec import (
    base64_encode, base64_decode, base32_encode, base32_decode,
    hex_encode, hex_decode,
)

from utils.scoring import chi_squared


# === DASTUR HAQIDA MA'LUMOT ===
PROGRAM_INFO = (
    "KLASSIK SHIFRLAR KRIPTOTAHLIL DASTURI\n"
    "=========================================\n\n"
    "Muallif: Abdulxay Xakimov\n"
    "Universitet: TATU\n"
    "Yil: 2025\n\n"
    "DASTUR MAQSADI:\n"
    "  Bu dastur klassik shifrlash usullari bilan ishlash uchun mo'ljallangan.\n"
    "  U uchta asosiy imkoniyatga ega:\n\n"
    "  1. SHIFRLASH - tanlangan shifr va kalit yordamida matnni yopish.\n"
    "  2. KRIPTOTAHLIL - kalitni BILMASDAN shifrlangan matnni ochish.\n"
    "     Qo'llaniladigan usullar:\n"
    "       * Brute force (to'liq saralash)\n"
    "       * Chastota tahlili (chi-kvadrat)\n"
    "       * Fridman indeksi (Vijener kalit uzunligi)\n"
    "       * Hill climbing + quadgram (Substitution uchun)\n"
    "       * Kasiski usuli\n"
    "  3. ASBOBLAR - Base64, Base32, Hex, Morse, Reverse va h.k.\n\n"
    "QO'LLAB-QUVVATLANADIGAN SHIFRLAR (17 ta):\n"
    "  - Sezar shifri (Caesar)\n"
    "  - Atbash shifri\n"
    "  - ROT13 / ROT47\n"
    "  - Vijener shifri (Vigenere)\n"
    "  - Beaufort shifri\n"
    "  - Affine shifri\n"
    "  - XOR shifri\n"
    "  - Rail Fence (rel mashi) transpozitsiyasi\n"
    "  - Columnar (ustunli) transpozitsiya\n"
    "  - Oddiy almashtirish (Substitution)\n"
    "  - Polybius kvadrati\n"
    "  - Playfair shifri\n"
    "  - Morse kodi\n"
    "  - Bacon shifri\n"
    "  - Reverse (teskari)\n"
    "  - Base64 / Base32 / Hex\n\n"
    "ESLATMALAR:\n"
    "  * Kriptotahlil faqat ingliz tilidagi matnlar uchun to'liq ishlaydi,\n"
    "    chunki chastota jadvallari ingliz tiliga moslangan.\n"
    "  * Qisqa matnda (50 harfdan kam) chastota tahlili noto'g'ri natija\n"
    "    berishi mumkin - bu normal holat.\n"
    "  * Substitution shifrini ochish ~15 soniya vaqt oladi.\n\n"
    "  Muallif: Abdulxay Xakimov  |  TATU  |  2025"
)


# === SHIFR METAMA'LUMOTLARI ===
# Shifr turi -> (kalit kerakmi?, kalit turi: 'none'/'int'/'text'/'affine'/'sub')
ENCRYPTION_CIPHERS = [
    "Sezar",
    "Atbash",
    "ROT13",
    "ROT47",
    "Vijener",
    "Beaufort",
    "Affine",
    "XOR",
    "Rail Fence",
    "Ustunli transpozitsiya",
    "Almashtirish (Substitution)",
    "Polybius",
    "Playfair",
]

CIPHER_KEY_TYPE = {
    "Sezar": "int",
    "Atbash": "none",
    "ROT13": "none",
    "ROT47": "none",
    "Vijener": "text",
    "Beaufort": "text",
    "Affine": "affine",
    "XOR": "text",
    "Rail Fence": "int",
    "Ustunli transpozitsiya": "text",
    "Almashtirish (Substitution)": "sub",
    "Polybius": "text_opt",
    "Playfair": "text",
}

CRACK_CIPHERS = [
    "Avtomatik",
    "Sezar",
    "Atbash",
    "ROT13",
    "ROT47",
    "Vijener",
    "Affine",
    "Rail Fence",
    "Ustunli transpozitsiya",
    "Almashtirish (Substitution)",
]


# =====================================================================
# SPLASH EKRANI - dastur ishga tushganda "TATU" ko'rinadi
# =====================================================================
class SplashScreen(ctk.CTkToplevel):
    """Dastur ishga tushganda 3 soniya ko'rinadigan splash ekrani."""

    def __init__(self, parent):
        super().__init__(parent)
        self.overrideredirect(True)
        self.configure(fg_color="#1a1a2e")

        # O'lchami va markazlash
        w, h = 520, 320
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

        # Chiroyli ramka
        frame = ctk.CTkFrame(self, fg_color="#16213e", corner_radius=20, border_width=2,
                             border_color="#0f3460")
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        # TATU yozuvi - katta va chiroyli
        ctk.CTkLabel(
            frame, text="TATU",
            font=ctk.CTkFont(size=72, weight="bold"),
            text_color="#e94560",
        ).pack(pady=(50, 5))

        ctk.CTkLabel(
            frame, text="Toshkent axborot texnologiyalari universiteti",
            font=ctk.CTkFont(size=13),
            text_color="#a0a0c0",
        ).pack(pady=(0, 20))

        ctk.CTkLabel(
            frame, text="Klassik shifrlar kriptotahlil dasturi",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#e94560",
        ).pack(pady=(0, 5))

        # Progress bar
        self.progress = ctk.CTkProgressBar(frame, width=300, progress_color="#e94560")
        self.progress.pack(pady=(20, 5))
        self.progress.set(0)

        ctk.CTkLabel(
            frame, text="Yuklanmoqda...",
            font=ctk.CTkFont(size=11),
            text_color="#707090",
        ).pack()

        # Animatsiya holati
        self._alive = True
        self._step = 0

        # Animatsiyani boshlaymiz (after bilan - thread emas!)
        self.after(50, self._animate_progress)

        # 3 soniyadan keyin yopamiz (avval flag, keyin destroy)
        self.after(3000, self._close)

    def _animate_progress(self):
        """Progress barning silliq surilishi - after() bilan (tkinter oqim-xavfsiz)."""
        if not self._alive or not self.winfo_exists():
            return
        self._step = min(self._step + 2, 100)
        try:
            self.progress.set(self._step / 100)
        except Exception:
            return
        if self._step < 100:
            self.after(50, self._animate_progress)

    def _close(self):
        """Splashni toza yopish - animatsiyani to'xtatib, keyin destroy."""
        self._alive = False
        try:
            self.destroy()
        except Exception:
            pass


# =====================================================================
# ASOSIY DASTUR OYNASI
# =====================================================================
class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Klassik shifrlar kriptotahlil dasturi  |  TATU")
        self.geometry("1000x720")
        self.minsize(900, 650)

        # Dastur ikonkasi (ixtiyoriy)
        try:
            self.iconbitmap(default="")
        except Exception:
            pass

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # Sarlavha
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=(15, 5))
        ctk.CTkLabel(
            header,
            text="Klassik shifrlar kriptotahlil dasturi",
            font=ctk.CTkFont(size=22, weight="bold"),
        ).pack(side="left")
        self.mode_switch = ctk.CTkSwitch(
            header, text="Qorong'i rejim", command=self.toggle_mode
        )
        self.mode_switch.select()
        self.mode_switch.pack(side="right", padx=10)
        ctk.CTkButton(
            header, text="Ma'lumot", width=100,
            fg_color="#e94560", hover_color="#c73650",
            command=self.show_info,
        ).pack(side="right")

        # Tablar
        self.tabs = ctk.CTkTabview(self)
        self.tabs.pack(fill="both", expand=True, padx=20, pady=(5, 15))
        self.tabs.add("Shifrlash")
        self.tabs.add("Kriptotahlil")
        self.tabs.add("Asboblar")
        self.tabs.add("Ma'lumot")

        self._build_encryption_tab()
        self._build_cryptanalysis_tab()
        self._build_tools_tab()
        self._build_info_tab()

    # ---------- SHIFRLASH TABI ----------
    def _build_encryption_tab(self):
        tab = self.tabs.tab("Shifrlash")

        # Yuqori panel: shifr turi
        top = ctk.CTkFrame(tab)
        top.pack(fill="x", padx=10, pady=(10, 5))

        ctk.CTkLabel(top, text="Shifr turi:").pack(side="left", padx=(10, 5), pady=10)
        self.enc_cipher_var = ctk.StringVar(value="Sezar")
        self.enc_cipher_menu = ctk.CTkOptionMenu(
            top, variable=self.enc_cipher_var,
            values=ENCRYPTION_CIPHERS, width=240,
            command=self._on_enc_cipher_change,
        )
        self.enc_cipher_menu.pack(side="left", padx=5, pady=10)

        # Dinamik kalit maydoni - har bir kalit turi alohida frame da
        self.key_holder = ctk.CTkFrame(tab, fg_color="transparent")
        self.key_holder.pack(fill="x", padx=10, pady=(0, 5))

        # 1) Sezar kaliti (1-25)
        self.f_caesar = ctk.CTkFrame(self.key_holder, fg_color="transparent")
        ctk.CTkLabel(self.f_caesar, text="Kalit (1-25):").pack(side="left", padx=(0, 5))
        self.caesar_key = ctk.CTkEntry(self.f_caesar, width=60)
        self.caesar_key.insert(0, "3")
        self.caesar_key.pack(side="left")

        # 2) Matnli kalit (Vijener, Beaufort, XOR, Columnar, Polybius, Playfair)
        self.f_text = ctk.CTkFrame(self.key_holder, fg_color="transparent")
        ctk.CTkLabel(self.f_text, text="Kalit so'z:").pack(side="left", padx=(0, 5))
        self.text_key = ctk.CTkEntry(self.f_text, width=240)
        self.text_key.insert(0, "LEMON")
        self.text_key.pack(side="left")

        # 3) Affine kalit (a, b)
        self.f_affine = ctk.CTkFrame(self.key_holder, fg_color="transparent")
        ctk.CTkLabel(self.f_affine, text="Affine a (1,3,5,7,9,11,15,17,19,21,23,25):").pack(side="left", padx=(0, 5))
        self.affine_a = ctk.CTkEntry(self.f_affine, width=60)
        self.affine_a.insert(0, "5")
        self.affine_a.pack(side="left", padx=(0, 10))
        ctk.CTkLabel(self.f_affine, text="b:").pack(side="left", padx=(0, 5))
        self.affine_b = ctk.CTkEntry(self.f_affine, width=60)
        self.affine_b.insert(0, "8")
        self.affine_b.pack(side="left")

        # 4) Rail Fence kalit (qatorlar soni)
        self.f_rail = ctk.CTkFrame(self.key_holder, fg_color="transparent")
        ctk.CTkLabel(self.f_rail, text="Qatorlar soni (>=2):").pack(side="left", padx=(0, 5))
        self.rail_key = ctk.CTkEntry(self.f_rail, width=60)
        self.rail_key.insert(0, "3")
        self.rail_key.pack(side="left")

        # 5) Substitution kalit (26 harfli)
        self.f_sub = ctk.CTkFrame(self.key_holder, fg_color="transparent")
        ctk.CTkLabel(self.f_sub, text="26 harfli kalit:").pack(side="left", padx=(0, 5))
        self.sub_key = ctk.CTkEntry(self.f_sub, width=360)
        self.sub_key.insert(0, "QWERTYUIOPLKJHGFDSAZXCVBNM")
        self.sub_key.pack(side="left")

        # 6) Kalit yo'q (Atbash, ROT13, ROT47)
        self.f_none = ctk.CTkFrame(self.key_holder, fg_color="transparent")
        ctk.CTkLabel(self.f_none, text="Bu shifrda kalit yo'q - shifrlash va ochish bir xil amal.").pack(side="left")

        self._on_enc_cipher_change()

        # Kiritish maydoni
        ctk.CTkLabel(tab, text="Matn (shifrlash uchun):", anchor="w").pack(fill="x", padx=12, pady=(10, 0))
        self.enc_input = ctk.CTkTextbox(tab, height=120)
        self.enc_input.pack(fill="x", padx=10, pady=(0, 5))
        self.enc_input.insert("1.0", "Hello World This Is A Test Of The Encryption System")

        # Tugmalar
        btns = ctk.CTkFrame(tab, fg_color="transparent")
        btns.pack(fill="x", padx=10)
        ctk.CTkButton(btns, text="Shifrlash", width=140, command=self.encrypt_text).pack(side="left", padx=(0, 10))
        ctk.CTkButton(btns, text="Ochish (kalit bilan)", width=160, command=self.decrypt_text).pack(side="left", padx=10)
        ctk.CTkButton(btns, text="Fayldan yuklash", width=140, command=lambda: self._load_file(self.enc_input)).pack(side="left", padx=10)
        ctk.CTkButton(btns, text="Tozalash", width=100, fg_color="gray40", hover_color="gray30",
                       command=lambda: self._clear_box(self.enc_input, self.enc_output)).pack(side="right")

        # Natija
        ctk.CTkLabel(tab, text="Natija:", anchor="w").pack(fill="x", padx=12, pady=(10, 0))
        self.enc_output = ctk.CTkTextbox(tab, height=140)
        self.enc_output.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def _on_enc_cipher_change(self, *args):
        """Shifr turi o'zgarganda kerakli kalit maydonlarini ko'rsatadi."""
        choice = self.enc_cipher_var.get()
        ktype = CIPHER_KEY_TYPE.get(choice, "none")

        # Avval hammasini yashiramiz
        for w in self.key_holder.winfo_children():
            w.pack_forget()

        # Faqat kerakligini ko'rsatamiz
        if ktype == "int":
            if choice == "Sezar":
                self.f_caesar.pack(fill="x", padx=5, pady=5)
            elif choice == "Rail Fence":
                self.f_rail.pack(fill="x", padx=5, pady=5)
        elif ktype in ("text", "text_opt"):
            self.f_text.pack(fill="x", padx=5, pady=5)
        elif ktype == "affine":
            self.f_affine.pack(fill="x", padx=5, pady=5)
        elif ktype == "sub":
            self.f_sub.pack(fill="x", padx=5, pady=5)
        elif ktype == "none":
            self.f_none.pack(fill="x", padx=5, pady=5)

    def encrypt_text(self):
        """Shifrlash."""
        text = self.enc_input.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Diqqat", "Avval matnni kiriting.")
            return
        choice = self.enc_cipher_var.get()
        try:
            result = self._do_encrypt(text, choice)
            self._show_in(self.enc_output, result)
        except Exception as e:
            messagebox.showerror("Xato", f"Shifrlashda xatolik:\n{e}")

    def decrypt_text(self):
        """Kalit bilan ochish (kriptotahlil emas)."""
        text = self.enc_input.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Diqqat", "Avval matnni kiriting.")
            return
        choice = self.enc_cipher_var.get()
        try:
            result = self._do_decrypt(text, choice)
            self._show_in(self.enc_output, result)
        except Exception as e:
            messagebox.showerror("Xato", f"Ochishda xatolik:\n{e}")

    def _do_encrypt(self, text, choice):
        if choice == "Sezar":
            k = int(self.caesar_key.get())
            return caesar_encrypt(text, k)
        if choice == "Atbash":
            return atbash(text)
        if choice == "ROT13":
            return rot13(text)
        if choice == "ROT47":
            return rot47(text)
        if choice == "Vijener":
            return vigenere_encrypt(text, self.text_key.get())
        if choice == "Beaufort":
            return beaufort_encrypt(text, self.text_key.get())
        if choice == "Affine":
            a = int(self.affine_a.get())
            b = int(self.affine_b.get())
            return affine_encrypt(text, a, b)
        if choice == "XOR":
            return xor_encrypt(text, self.text_key.get())
        if choice == "Rail Fence":
            r = int(self.rail_key.get())
            return railfence_encrypt(text, r)
        if choice == "Ustunli transpozitsiya":
            return columnar_encrypt(text, self.text_key.get())
        if choice == "Almashtirish (Substitution)":
            k = self.sub_key.get().upper()
            if len(k) != 26 or not k.isalpha():
                raise ValueError("Substitution kaliti 26 ta harfdan iborat bo'lishi kerak.")
            return substitution_encrypt(text, k)
        if choice == "Polybius":
            return polybius_encrypt(text, self.text_key.get())
        if choice == "Playfair":
            return playfair_encrypt(text, self.text_key.get())
        raise ValueError(f"Shifr turi noma'lum: {choice}")

    def _do_decrypt(self, text, choice):
        if choice == "Sezar":
            k = int(self.caesar_key.get())
            return caesar_decrypt(text, k)
        if choice == "Atbash":
            return atbash(text)
        if choice == "ROT13":
            return rot13(text)
        if choice == "ROT47":
            return rot47(text)
        if choice == "Vijener":
            return vigenere_decrypt(text, self.text_key.get())
        if choice == "Beaufort":
            return beaufort_decrypt(text, self.text_key.get())
        if choice == "Affine":
            a = int(self.affine_a.get())
            b = int(self.affine_b.get())
            return affine_decrypt(text, a, b)
        if choice == "XOR":
            return xor_decrypt(text, self.text_key.get())
        if choice == "Rail Fence":
            r = int(self.rail_key.get())
            return railfence_decrypt(text, r)
        if choice == "Ustunli transpozitsiya":
            return columnar_decrypt(text, self.text_key.get())
        if choice == "Almashtirish (Substitution)":
            k = self.sub_key.get().upper()
            if len(k) != 26 or not k.isalpha():
                raise ValueError("Substitution kaliti 26 ta harfdan iborat bo'lishi kerak.")
            return substitution_encrypt(text, k)  # substitution_encrypt teskari amalga yaramaydi
        if choice == "Polybius":
            return polybius_decrypt(text, self.text_key.get())
        if choice == "Playfair":
            return playfair_decrypt(text, self.text_key.get())
        raise ValueError(f"Shifr turi noma'lum: {choice}")

    # ---------- KRIPTOTAHLIL TABI ----------
    def _build_cryptanalysis_tab(self):
        tab = self.tabs.tab("Kriptotahlil")

        # Yuqori panel
        top = ctk.CTkFrame(tab)
        top.pack(fill="x", padx=10, pady=(10, 5))

        ctk.CTkLabel(top, text="Shifr turi:").pack(side="left", padx=(10, 5), pady=10)
        self.crack_cipher_var = ctk.StringVar(value="Avtomatik")
        ctk.CTkOptionMenu(
            top, variable=self.crack_cipher_var,
            values=CRACK_CIPHERS, width=260,
        ).pack(side="left", padx=5)

        # Kiritish maydoni
        ctk.CTkLabel(tab, text="Shifrlangan matn:", anchor="w").pack(fill="x", padx=12, pady=(10, 0))
        self.crack_input = ctk.CTkTextbox(tab, height=120)
        self.crack_input.pack(fill="x", padx=10, pady=(0, 5))

        # Tugmalar
        btns = ctk.CTkFrame(tab, fg_color="transparent")
        btns.pack(fill="x", padx=10)
        ctk.CTkButton(btns, text="Ochish (kalitsiz)", width=160, command=self.crack).pack(side="left", padx=(0, 10))
        ctk.CTkButton(btns, text="Fayldan yuklash", width=140, command=lambda: self._load_file(self.crack_input)).pack(side="left", padx=10)
        ctk.CTkButton(btns, text="Natijani saqlash", width=140, command=lambda: self._save_file(self.crack_output)).pack(side="left", padx=10)
        ctk.CTkButton(btns, text="Tozalash", width=100, fg_color="gray40", hover_color="gray30",
                       command=lambda: self._clear_box(self.crack_input, self.crack_output)).pack(side="right")

        # Natija
        ctk.CTkLabel(tab, text="Natija:", anchor="w").pack(fill="x", padx=12, pady=(10, 0))
        self.crack_output = ctk.CTkTextbox(tab, height=220)
        self.crack_output.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def crack(self):
        """Kriptotahlilni alohida oqimda ishga tushiradi."""
        text = self.crack_input.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Diqqat", "Avval shifrlangan matnni kiriting.")
            return

        letters = sum(ch.isalpha() for ch in text)
        choice = self.crack_cipher_var.get()
        if letters < 50 and choice not in ("Atbash", "ROT13", "ROT47"):
            messagebox.showwarning(
                "Diqqat",
                f"Matn juda qisqa ({letters} harf). Chastota tahlili uchun "
                "kamida 50-100 harf kerak, aks holda natija noto'g'ri bo'lishi mumkin."
            )

        self._show_in(self.crack_output, "Hisoblanmoqda... (almashtirish shifri uchun ~15 soniya)")

        def work():
            try:
                result = self._do_crack(text, choice)
                self.after(0, lambda: self._show_in(self.crack_output, result))
            except Exception as e:
                err = str(e)
                self.after(0, lambda: messagebox.showerror("Xato", f"Xatolik yuz berdi:\n{err}"))

        threading.Thread(target=work, daemon=True).start()

    def _do_crack(self, text, choice):
        if choice == "Sezar":
            out = ["=== SEZAR (eng yaxshi 3 ta variant) ===\n"]
            for score, key, plain in caesar_crack(text, top=3):
                out.append(f"Kalit: {key} | Ball: {score:.2f}\n{plain}\n")
            return "\n".join(out)
        if choice == "Atbash":
            return "=== ATBASH ===\n\n" + atbash(text)
        if choice == "ROT13":
            return "=== ROT13 ===\n\n" + rot13(text)
        if choice == "ROT47":
            return "=== ROT47 ===\n\n" + rot47(text)
        if choice == "Vijener":
            key, plain = vigenere_crack(text)
            return f"=== VIJENER ===\nTopilgan kalit: {key}\n\n{plain}"
        if choice == "Affine":
            out = ["=== AFFINE (eng yaxshi 3 ta variant) ===\n"]
            for score, a, b, plain in affine_crack(text, top=3):
                out.append(f"a={a}, b={b} | Ball: {score:.2f}\n{plain}\n")
            return "\n".join(out)
        if choice == "Rail Fence":
            out = ["=== RAIL FENCE (eng yaxshi 5 ta variant) ===\n"]
            for score, rails, plain in railfence_crack(text):
                out.append(f"Qatorlar: {rails} | Ball: {score:.2f}\n{plain}\n")
            return "\n".join(out)
        if choice == "Ustunli transpozitsiya":
            out = ["=== USTUNLI TRANSPOZITSIYA ===\n"]
            results = columnar_crack(text)
            if not results:
                return "=== USTUNLI TRANSPOZITSIYA ===\n\nHech qanday mos ustun soni topilmadi.\nEslatma: bu shifr uchun kalit ham kerak."
            for score, cols, plain in results:
                out.append(f"Ustunlar: {cols} | Ball: {score:.2f}\n{plain}\n")
            return "\n".join(out)
        if choice.startswith("Almashtirish"):
            key, plain, score = substitution_crack(text)
            return (f"=== ALMASHTIRISH (SUBSTITUTION) ===\n"
                    f"Topilgan kalit (A..Z ga mos): {key}\n"
                    f"Quadgram bali: {score:.1f}\n\n{plain}")
        # Avtomatik
        return self._auto_crack(text)

    def _auto_crack(self, text):
        """Hamma shifrni sinaydi, eng tabiiy natijani tanlaydi."""
        candidates = []

        # Sezar
        score, key, plain = caesar_crack(text, top=1)[0]
        candidates.append((score, "Sezar", f"Kalit: {key}", plain))

        # Atbash
        plain = atbash(text)
        candidates.append((chi_squared(plain), "Atbash", "Kalit yo'q", plain))

        # ROT13
        plain = rot13(text)
        candidates.append((chi_squared(plain), "ROT13", "Kalit yo'q", plain))

        # ROT47 (chi-kvadrat ishlamaydi, lekin sinab ko'ramiz)
        plain = rot47(text)
        candidates.append((chi_squared(plain), "ROT47", "Kalit yo'q", plain))

        # Vijener
        try:
            key, plain = vigenere_crack(text)
            candidates.append((chi_squared(plain), "Vijener", f"Kalit: {key}", plain))
        except Exception:
            pass

        # Affine
        try:
            best_affine = affine_crack(text, top=1)[0]
            candidates.append((best_affine[0], "Affine", f"a={best_affine[1]} b={best_affine[2]}", best_affine[3]))
        except Exception:
            pass

        # Rail Fence
        try:
            best_rf = railfence_crack(text)[0]
            candidates.append((best_rf[0], "Rail Fence", f"Qatorlar: {best_rf[1]}", best_rf[2]))
        except Exception:
            pass

        # Agar hech biri yaxshi mos kelmasa, substitution sinab ko'ramiz
        if min(c[0] for c in candidates) > 60:
            try:
                key, plain, score = substitution_crack(text)
                return ("=== AVTOMATIK ANIQLASH ===\n\n"
                        "Sezar, Atbash, ROT13, ROT47, Vijener, Affine, Rail Fence mos kelmadi.\n"
                        "Almashtirish (Substitution) shifri sinab ko'rildi:\n\n"
                        f"Topilgan kalit: {key}\nQuadgram bali: {score:.1f}\n\n{plain}")
            except Exception:
                pass

        candidates.sort(key=lambda x: x[0])
        out = ["=== AVTOMATIK ANIQLASH ===\n"]
        best = candidates[0]
        out.append(f"Eng ehtimolli shifr: {best[1]} ({best[2]}, ball {best[0]:.2f})\n")
        out.append(best[3])
        out.append("\n--- Boshqa variantlar ---")
        for score, name, info, plain in candidates[1:]:
            out.append(f"\n{name} ({info}, ball {score:.2f}):\n{plain[:150]}")
        return "\n".join(out)

    # ---------- ASBOBLAR TABI ----------
    def _build_tools_tab(self):
        tab = self.tabs.tab("Asboblar")

        # Yuqori panel
        top = ctk.CTkFrame(tab)
        top.pack(fill="x", padx=10, pady=(10, 5))

        ctk.CTkLabel(top, text="Vosita:").pack(side="left", padx=(10, 5), pady=10)
        self.tool_var = ctk.StringVar(value="Base64 - kodlash")
        ctk.CTkOptionMenu(
            top, variable=self.tool_var,
            values=[
                "Base64 - kodlash",
                "Base64 - ochish",
                "Base32 - kodlash",
                "Base32 - ochish",
                "Hex - kodlash",
                "Hex - ochish",
                "Morse - kodlash",
                "Morse - ochish",
                "Bacon - kodlash",
                "Bacon - ochish",
                "Reverse - to'liq",
                "Reverse - so'zlar",
                "Reverse - har so'z",
                "Polybius - kodlash",
                "Polybius - ochish",
            ],
            width=240,
        ).pack(side="left", padx=5)

        # Kiritish maydoni
        ctk.CTkLabel(tab, text="Matn:", anchor="w").pack(fill="x", padx=12, pady=(10, 0))
        self.tool_input = ctk.CTkTextbox(tab, height=120)
        self.tool_input.pack(fill="x", padx=10, pady=(0, 5))
        self.tool_input.insert("1.0", "Hello World 123")

        # Tugmalar
        btns = ctk.CTkFrame(tab, fg_color="transparent")
        btns.pack(fill="x", padx=10)
        ctk.CTkButton(btns, text="Bajarish", width=140, command=self.run_tool).pack(side="left", padx=(0, 10))
        ctk.CTkButton(btns, text="Fayldan yuklash", width=140, command=lambda: self._load_file(self.tool_input)).pack(side="left", padx=10)
        ctk.CTkButton(btns, text="Tozalash", width=100, fg_color="gray40", hover_color="gray30",
                       command=lambda: self._clear_box(self.tool_input, self.tool_output)).pack(side="right")

        # Natija
        ctk.CTkLabel(tab, text="Natija:", anchor="w").pack(fill="x", padx=12, pady=(10, 0))
        self.tool_output = ctk.CTkTextbox(tab, height=220)
        self.tool_output.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    def run_tool(self):
        text = self.tool_input.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Diqqat", "Avval matnni kiriting.")
            return
        choice = self.tool_var.get()
        try:
            if choice == "Base64 - kodlash":
                result = base64_encode(text)
            elif choice == "Base64 - ochish":
                result = base64_decode(text)
            elif choice == "Base32 - kodlash":
                result = base32_encode(text)
            elif choice == "Base32 - ochish":
                result = base32_decode(text)
            elif choice == "Hex - kodlash":
                result = hex_encode(text)
            elif choice == "Hex - ochish":
                result = hex_decode(text)
            elif choice == "Morse - kodlash":
                result = morse_encode(text)
            elif choice == "Morse - ochish":
                result = morse_decode(text)
            elif choice == "Bacon - kodlash":
                result = bacon_encode(text)
            elif choice == "Bacon - ochish":
                result = bacon_decode(text)
            elif choice == "Reverse - to'liq":
                result = reverse_text(text)
            elif choice == "Reverse - so'zlar":
                result = reverse_words(text)
            elif choice == "Reverse - har so'z":
                result = reverse_each_word(text)
            elif choice == "Polybius - kodlash":
                result = polybius_encrypt(text)
            elif choice == "Polybius - ochish":
                result = polybius_decrypt(text)
            else:
                result = "Noma'lum vosita."
            self._show_in(self.tool_output, result)
        except Exception as e:
            messagebox.showerror("Xato", f"Xatolik:\n{e}")

    # ---------- MA'LUMOT TABI ----------
    def _build_info_tab(self):
        tab = self.tabs.tab("Ma'lumot")
        ctk.CTkTextbox(tab, wrap="word").pack(fill="both", expand=True, padx=10, pady=10)
        # Ushbu tab ichidagi textboxga ma'lumotni joylaymiz
        # (oxirgi widget CTkTextbox - unga access olish uchun winfo_children ishlatamiz)
        info_box = tab.winfo_children()[-1]
        info_box.insert("1.0", PROGRAM_INFO)
        info_box.configure(state="disabled")

    def show_info(self):
        """Info tugmasi bosilganda Ma'lumot tabiga o'tadi."""
        self.tabs.set("Ma'lumot")

    # ---------- UMUMIY YORDAMCHI FUNKSIYALAR ----------
    def toggle_mode(self):
        ctk.set_appearance_mode("dark" if self.mode_switch.get() else "light")

    def _show_in(self, box, text):
        box.delete("1.0", "end")
        box.insert("1.0", text)

    def _load_file(self, box):
        path = filedialog.askopenfilename(
            filetypes=[("Matn fayllari", "*.txt"), ("Hammasi", "*.*")])
        if path:
            with open(path, "r", encoding="utf-8") as f:
                box.delete("1.0", "end")
                box.insert("1.0", f.read())

    def _save_file(self, box):
        content = box.get("1.0", "end").strip()
        if not content:
            messagebox.showinfo("Bo'sh", "Saqlash uchun natija yo'q.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".txt", filetypes=[("Matn fayli", "*.txt")])
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            messagebox.showinfo("Saqlandi", "Natija saqlandi.")

    def _clear_box(self, *boxes):
        for b in boxes:
            b.delete("1.0", "end")


# =====================================================================
# DASTURNi ISHGA TUSHIRISH
# =====================================================================
def main():
    app = App()
    app.withdraw()  # Asosiy oynani vaqtinchalik yashiramiz

    splash = SplashScreen(app)

    def show_main():
        try:
            app.deiconify()
        except Exception:
            pass

    # 3 soniyadan keyin splashni yopamiz va asosiy oynani ko'rsatamiz
    app.after(3000, show_main)

    app.mainloop()


if __name__ == "__main__":
    main()
