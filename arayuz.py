import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import json
import os
import main 

son_okunan_veri_sayisi = 0
LOG_DOSYASI = "analiz_gecmisi.json"

def dosya_sec_ve_analiz_et():
    dosya_yolu = filedialog.askopenfilename(
        title="Mail dosyasını seç",
        filetypes=[("Metin Dosyası", "*.txt")]
    )
    if dosya_yolu:
        entry_dosya.delete(0, tk.END)
        entry_dosya.insert(0, dosya_yolu)
        icerik, _, _ = main.dosya_oku(dosya_yolu)
        main.motor_calistir(icerik, kaynak_ismi=os.path.basename(dosya_yolu))
        verileri_guncelle()
        messagebox.showinfo("Başarılı", "Dosya analiz edildi.")

def ekrani_temizle():
    cevap = messagebox.askyesno("Temizle", "Geçmiş silinsin mi?")
    if cevap:
        with open(LOG_DOSYASI, "w", encoding="utf-8") as f: json.dump([], f)
        text_sonuc.delete(1.0, tk.END)
        global son_okunan_veri_sayisi
        son_okunan_veri_sayisi = 0
        lbl_durum.config(text="Geçmiş temizlendi.", fg="#bdc3c7")

def verileri_guncelle():
    global son_okunan_veri_sayisi
    if not os.path.exists(LOG_DOSYASI): return

    try:
        with open(LOG_DOSYASI, "r", encoding="utf-8") as f:
            veriler = json.load(f)
        
        if len(veriler) > son_okunan_veri_sayisi:
            text_sonuc.delete(1.0, tk.END)
            
            for veri in veriler:
                ikon = "🔴" if "Yüksek" in veri['risk_seviyesi'] or "KRİTİK" in veri['risk_seviyesi'] else "🟡" if "Orta" in veri['risk_seviyesi'] else "🟢"
                
                text_sonuc.insert(tk.END, f"{ikon} [{veri['tarih']}] - {veri['kaynak']}\n")
                text_sonuc.insert(tk.END, f"   DURUM: {veri['risk_seviyesi']} (Puan: {veri['risk_puani']})\n")
                
                if veri.get('vt_sonuclari'): 
                    text_sonuc.insert(tk.END, "   🦠 VIRUSTOTAL ANALİZİ:\n")
                    for vt in veri['vt_sonuclari']:
                         text_sonuc.insert(tk.END, f"      -> {vt}\n")
                # ------------------------------------
                
                if veri['bulunan_kelimeler']:
                    text_sonuc.insert(tk.END, f"   Tespitler: {', '.join(veri['bulunan_kelimeler'])}\n")
                
                text_sonuc.insert(tk.END, "-"*60 + "\n")
            
            if son_okunan_veri_sayisi != 0:
                lbl_durum.config(text=f"⚠️ Yeni Analiz: {veriler[0]['kaynak']}", fg="orange")
            
            son_okunan_veri_sayisi = len(veriler)

    except Exception as e:
        print(f"Hata: {e}")

    pencere.after(2000, verileri_guncelle)

pencere = tk.Tk()
pencere.title("🛡️ SOC Analiz Paneli v2.0")
pencere.geometry("750x650")
pencere.configure(bg="#f0f0f0")

baslik_frame = tk.Frame(pencere, bg="#2c3e50", pady=15)
baslik_frame.pack(fill="x")
tk.Label(baslik_frame, text="Siber Güvenlik Mail Analiz Sistemi", font=("Segoe UI", 16, "bold"), fg="white", bg="#2c3e50").pack()
lbl_durum = tk.Label(baslik_frame, text="Sistem Dinleniyor...", font=("Segoe UI", 10), fg="#bdc3c7", bg="#2c3e50")
lbl_durum.pack()
tk.Button(baslik_frame, text="🗑️ Temizle", command=ekrani_temizle, bg="#e74c3c", fg="white", bd=0, padx=10).place(relx=0.95, rely=0.5, anchor="e")

frame_manuel = tk.Frame(pencere, bg="#dfe6e9", pady=10)
frame_manuel.pack(fill="x", pady=5)
entry_dosya = tk.Entry(frame_manuel, width=40)
entry_dosya.pack(side=tk.LEFT, padx=10)
tk.Button(frame_manuel, text="📂 Dosya Seç & Analiz Et", command=dosya_sec_ve_analiz_et, bg="#3498db", fg="white").pack(side=tk.LEFT, padx=5)

frame_akis = tk.Frame(pencere, bg="#f0f0f0", padx=10)
frame_akis.pack(fill="both", expand=True)
text_sonuc = scrolledtext.ScrolledText(frame_akis, width=80, height=25, font=("Consolas", 10))
text_sonuc.pack(fill="both", expand=True, pady=5)

verileri_guncelle()
pencere.mainloop()