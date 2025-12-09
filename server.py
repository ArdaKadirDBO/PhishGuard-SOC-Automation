
from flask import Flask, request, jsonify
import main
import threading

app = Flask(__name__)

@app.route('/analiz-et', methods=['POST'])
def webhook():
    try:
        veri = request.json
        
        if not veri or 'text' not in veri:
            return jsonify({"hata": "Veri formatı yanlış. 'text' alanı gerekli."}), 400
        
        email_icerigi = veri.get('text', '')
        email_konusu = veri.get('subject', 'Konusuz E-posta')
        
        print(f"📥 Yeni E-posta Geldi: {email_konusu}")

        risk_puani, risk_seviyesi = main.motor_calistir(email_icerigi, email_konusu)

        return jsonify({
            "durum": "Başarılı",
            "risk_puani": risk_puani,
            "risk_seviyesi": risk_seviyesi,
            "mesaj": "Analiz tamamlandı ve arayüze kaydedildi."
        }), 200

    except Exception as e:
        return jsonify({"hata": str(e)}), 500

if __name__ == '__main__':
    print("🚀 Sunucu Başlatılıyor...")
    print("📡 n8n Dinleniyor: http://localhost:5000/analiz-et")
    app.run(host='0.0.0.0', port=5000)