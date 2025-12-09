import re
import json
import os
import requests
import base64
from datetime import datetime

# --- AYARLAR ---
VT_API_KEY = "BURAYA_KENDI_API_KEYINIZI_YAZIN"  

def dosya_oku(dosya_yolu):
    with open(dosya_yolu, "r", encoding="utf-8") as dosya:
        icerik = dosya.read()
    kelime_sayisi = len(icerik.split())
    satir_sayisi = icerik.count("\n")
    return icerik, kelime_sayisi, satir_sayisi

def metin_analiz_et(icerik):
    kelime_sayisi = len(icerik.split())
    satir_sayisi = icerik.count("\n")
    return icerik, kelime_sayisi, satir_sayisi

def supheli_kelimeler_listesi():
    supheli_kelimeler_tr = ["giriş", "kullanıcı", "parola", "şifre", "hesap", "onayla", "doğrula",
        "güncelle", "güncelleme", "hesabınızı", "hesabiniz", "ödeme", "ödeme_yap",
        "fatura", "ödeme bilgileri", "banka", "hesap numarası", "iban", "kart",
        "kart numarası", "cvv", "şüpheli", "acil", "harekete geç", "hesabınız kilitlendi",
        "kilitlendi", "hesap onayı", "kimlik", "kimlik doğrulama", "gizli", "sorgula",
        "gözden geçir", "yetkilendirme", "hesap güvenliği", "parolanızı sıfırla",
        "sıfırla", "şifrenizi", "oturum aç", "oturum", "hesap doğrulama",
        "ödeme doğrulama", "transfer", "para gönder", "ödeme talebi", "ödeme uyarısı",
        "kredi kartı", "limit aşımı", "soru-cevap", "gizlilik", "bildirimi görüntüle",
        "önemli", "uyarı", "yanıt ver", "hesaba erişim", "başarısız giriş", "yönlendir",
        "doğrulama kodu", "sms kodu", "kod", "onay kodu", "tıklayın", "tıklayın buraya",
        "şimdi yap", "bir an önce", "süresi doldu", "yeniden etkinleştir",
        "yetki", "temsilci", "müşteri hizmetleri", "müşteri desteği", "müşteri"
        ]
    
    supheli_kelimeler_en = ["login", "sign in", "password", "account", "verify", "confirmation", "secure",
        "update", "urgent", "reset", "billing", "payment", "credit card", "cvv",
        "bank", "transfer", "suspend", "locked", "alert", "important",
        "click", "redirect", "authenticate", "validate", "expired", "reactivate",
        "phish", "scam", "fraud", "malware", "virus", "compromised",
        "unauthorized access", "security update", "new device", "failed login",
        "otp", "2fa", "verify now", "download", "attachment", "secure link"]

    kisaltma_linkler = ["bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd", "buff.ly",
        "adf.ly", "bitly.com", "shorturl.at", "rebrand.ly", "tiny.cc", "rb.gy"]

    return supheli_kelimeler_tr + supheli_kelimeler_en + kisaltma_linkler, kisaltma_linkler

# --- DETAYLI VIRUSTOTAL KONTROLÜ ---
def virustotal_kontrol(link):
    print(f"🕵️‍♂️ [DEBUG] VirusTotal Fonksiyonuna Girdi: {link}")
        
    url_id = base64.urlsafe_b64encode(link.encode()).decode().strip("=")
    headers = {
        "accept": "application/json", 
        "x-apikey": VT_API_KEY.strip()
    }

    try:
        print(f"🌍 [DEBUG] {link} için istek atılıyor...")
        response = requests.get(f"https://www.virustotal.com/api/v3/urls/{url_id}", headers=headers)
        
        print(f"📡 [DEBUG] API Yanıt Kodu: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            stats = data['data']['attributes']['last_analysis_stats']
            kotu_sonuc = stats['malicious']
            print(f"✅ [SONUÇ] Zararlı Sayısı: {kotu_sonuc}")
            
            if kotu_sonuc > 0:
                return f"⚠️ TEHLİKELİ! ({kotu_sonuc} motor buldu)"
            else:
                return "✅ Temiz (VirusTotal)"
        elif response.status_code == 404:
            print("❔ [SONUÇ] Link VirusTotal'de kayıtlı değil.")
            return "❔ Bilinmeyen Link"
        elif response.status_code == 401:
            return "❌ API Key Hatası (Yetkisiz Erişim)"
        else:
            print(f"❌ [HATA] Beklenmedik Kod: {response.status_code}")
            return f"Hata: {response.status_code}"
            
    except Exception as e:
        print(f"💥 [HATA] Bağlantı Sorunu: {e}")
        return f"Bağlantı Hatası: {str(e)}"
    

def supheli_kelime_kontrol(icerik, riskli_kelimeler):
    bulunan = []
    risk_puani = 0
    for kelime in riskli_kelimeler:
        if kelime.lower() in icerik.lower():
            if kelime not in bulunan:
                bulunan.append(kelime)
                risk_puani += 10
    return bulunan, risk_puani

def link_analiz(icerik, kisaltma_linkler):
    linkler = re.findall(r'https?://\S+', icerik)
    print(f"🔗 [DEBUG] Mail içinde bulunan linkler: {linkler}")
    
    supheli_linkler = []
    vt_sonuclari = []

    for link in linkler:
        if any(k in link for k in kisaltma_linkler):
            supheli_linkler.append(link)
        
        if len(vt_sonuclari) < 3:
            sonuc = virustotal_kontrol(link)
            vt_sonuclari.append(f"{link} -> {sonuc}")
            if "TEHLİKELİ" in sonuc:
                supheli_linkler.append(link)

    return linkler, supheli_linkler, vt_sonuclari

def risk_seviyesi_hesapla(risk_puani, vt_sonuclari):
    for sonuc in vt_sonuclari:
        if "TEHLİKELİ" in sonuc:
            return 100, "KRİTİK RİSK (VirusTotal Onaylı)"
    
    if risk_puani >= 70: return risk_puani, "Yüksek Risk"
    elif risk_puani >= 40: return risk_puani, "Orta Risk"
    elif risk_puani > 0: return risk_puani, "Düşük Risk"
    else: return risk_puani, "Temiz"

def sonuclari_kaydet(kaynak, kelime_sayisi, risk_puani, risk_seviyesi, bulunan, linkler, vt_sonuclari):
    log_dosyasi = "analiz_gecmisi.json"
    yeni_veri = {
        "tarih": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "kaynak": kaynak,
        "kelime_sayisi": kelime_sayisi,
        "risk_puani": risk_puani,
        "risk_seviyesi": risk_seviyesi,
        "bulunan_kelimeler": bulunan,
        "linkler": linkler,
        "vt_sonuclari": vt_sonuclari
    }

    veriler = []
    if os.path.exists(log_dosyasi):
        try:
            with open(log_dosyasi, "r", encoding="utf-8") as f: veriler = json.load(f)
        except: veriler = []
    
    veriler.insert(0, yeni_veri)
    with open(log_dosyasi, "w", encoding="utf-8") as f:
        json.dump(veriler, f, indent=4, ensure_ascii=False)
    return yeni_veri

def motor_calistir(icerik, kaynak_ismi="Bilinmeyen"):
    riskli_kelimeler, kisaltma_linkler = supheli_kelimeler_listesi()
    bulunan, risk_puani = supheli_kelime_kontrol(icerik, riskli_kelimeler)
    linkler, supheli_linkler, vt_sonuclari = link_analiz(icerik, kisaltma_linkler)
    risk_puani, risk_seviyesi = risk_seviyesi_hesapla(risk_puani, vt_sonuclari)
    sonuclari_kaydet(kaynak_ismi, len(icerik.split()), risk_puani, risk_seviyesi, bulunan, linkler, vt_sonuclari)
    return risk_puani, risk_seviyesi