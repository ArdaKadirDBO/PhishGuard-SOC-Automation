🛡️ PhishGuard: Otomatik E-Posta Tehdit Analiz ve İstihbarat Sistemi

PhishGuard, siber güvenlik operasyonlarını (SOC) otomatize etmek amacıyla geliştirilmiş, açık kaynaklı bir tehdit analiz aracıdır. Geleneksel e-posta analiz süreçlerini manuel olmaktan çıkarıp, n8n otomasyonu ve VirusTotal tehdit istihbaratı ile güçlendirilmiş hibrit bir mimari sunar.

🚀 Projenin Amacı ve Özellikleri

Bu proje, bir kurumun veya bireyin e-posta kutusuna gelen siber saldırı girişimlerini (Phishing, Spam, Zararlı Linkler) 7/24 izleyerek anlık analiz eder.

🤖 Tam Otomasyon (n8n): E-posta sunucusunu (IMAP) sürekli dinler ve yeni mailleri anında yakalar.

🧠 Hibrit Analiz Motoru: - Statik Analiz: Python NLP algoritmaları ile metin içindeki sosyal mühendislik kalıplarını (Acil, Fatura, Şifre vb.) tespit eder.

Dinamik İstihbarat: E-posta içindeki URL'leri VirusTotal API üzerinden küresel veritabanlarında sorgular.

🖥️ Canlı İzleme Paneli (Dashboard): Operatörlerin tehditleri anlık görebileceği, renk kodlu ve sesli uyarı sistemine sahip arayüz sunar.

🐳 Docker Tabanlı: n8n servisi Docker konteyner mimarisi üzerinde çalışır.

🛠️ Mimari ve Teknolojiler

Proje, Mikroservis mimarisine benzer bir yapıda çalışır:

Veri Toplama: n8n (Docker) -> Gmail IMAP üzerinden veriyi çeker.

İletişim: HTTP POST -> Veri JSON formatında Python sunucusuna aktarılır.

Analiz: Python (Flask) -> Veriyi işler, VirusTotal sorgusunu yapar ve risk puanını hesaplar.

Görselleştirme: Python (Tkinter) -> Sonuçları operatöre sunar.

⚙️ Kurulum Rehberi

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyin.

Ön Hazırlıklar

Python 3.x

Docker Desktop (n8n için)

VirusTotal API Anahtarı (Ücretsiz)

Adım 1: Depoyu Klonlayın

git clone [https://github.com/KULLANICI_ADINIZ/PhishGuard.git](https://github.com/KULLANICI_ADINIZ/PhishGuard.git)
cd PhishGuard


Adım 2: Python Kütüphanelerini Yükleyin

pip install -r requirements.txt


Adım 3: API Anahtarını Ayarlayın

main.py dosyasını açın ve VirusTotal API anahtarınızı ilgili alana yapıştırın:

VT_API_KEY = "BURAYA_VIRUSTOTAL_API_KEYINIZI_YAPISTIRIN"


Adım 4: n8n İş Akışını (Workflow) İçe Aktarın

n8n yerel sunucuda çalıştığı için iş akışını dosya olarak yüklemeniz gerekir:

Docker üzerinde n8n'i başlatın.

Tarayıcıda http://localhost:5678 adresine gidin.

Sağ üst menüden "Import from File" seçeneğine tıklayın.

Bu proje klasöründeki n8n_workflow.json dosyasını seçin.

Önemli: Email Trigger (IMAP) kutusuna tıklayarak kendi Gmail bilgilerinizi ("App Password" kullanarak) girin.

▶️ Kullanım

Sistemi ayağa kaldırmak için şu sırayı takip edin:

Sunucuyu Başlatın:

python server.py


(Terminali kapatmayın)

Arayüzü Başlatın:
Yeni bir terminalde:

python arayuz.py


n8n'i Aktif Edin:
n8n panelinde sağ üstteki "Active" anahtarını açın.

Test Edin:
Kendinize içinde link olan veya "Acil ödeme" yazan bir test maili gönderin. Sonucun arayüze düştüğünü görün.

🔮 Gelecek Planları (Roadmap)

[ ] Makine Öğrenmesi (Machine Learning) ile spam tespiti.

[ ] Telegram/Discord üzerinden mobil bildirim entegrasyonu.

[ ] Analiz sonuçlarının PDF raporu olarak çıktısının alınması.

⚠️ Yasal Uyarı

Bu proje eğitim ve araştırma amaçlı geliştirilmiştir. Sadece izin verilen sistemler üzerinde test edilmelidir.

Geliştirici: [Arda Kadir Dinibütünoğlu]

