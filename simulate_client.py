import requests
import json
import time

# 1. API ADRESİ
API_URL = "http://localhost:8000/predict"

# 2. HAYALİ VERİ SETİ (Gerçek hayatta bu bir CSV dosyası olurdu)
patient_reports = [
    "I have been taking 500mg of Metformin for my diabetes but I feel constant nausea.",
    "After the vaccination, the patient reported high fever and muscle pain.",
    "Aspirin helps with the pain but causes me severe stomach bleeding.",
    "No side effects were observed after administering the placebo.",
    "Doctor, the Ibuprofen works great, no dizziness at all."
]

def analyze_reports():
    print(f"--- Rapor Analizi Başlıyor ({len(patient_reports)} kayıt) ---\n")
    
    successful = 0
    failed = 0
    
    start_time = time.time()

    for i, text in enumerate(patient_reports):
        print(f"Rapor #{i+1} işleniyor...", end=" ")
        
        try:
            # API'ye İstek At (POST Request)
            payload = {"text": text}
            response = requests.post(API_URL, json=payload)
            
            if response.status_code == 200:
                data = response.json()
                entities = data.get("entities", [])
                
                print("✅ BAŞARILI")
                # Detayları yazdır
                if entities:
                    for entity in entities:
                        print(f"   -> Tespit: {entity['word']} ({entity['entity_group']}) - %{entity['score']*100:.1f}")
                else:
                    print("   -> (Herhangi bir ilaç veya yan etki bulunamadı)")
                
                successful += 1
            else:
                print(f"❌ HATA: {response.status_code}")
                failed += 1
                
        except Exception as e:
            print(f"❌ BAĞLANTI HATASI: {e}")
            failed += 1
            
        print("-" * 30)

    duration = time.time() - start_time
    print(f"\n--- Analiz Tamamlandı ---")
    print(f"Süre: {duration:.2f} saniye")
    print(f"Başarılı: {successful} | Hatalı: {failed}")

if __name__ == "__main__":
    # Script çalışmadan önce API ayakta mı diye bekleyelim (Health Check Mantığı)
    try:
        requests.get("http://localhost:8000/docs")
        analyze_reports()
    except:
        print("UYARI: API (Docker Container) ayakta değil gibi görünüyor. Lütfen 'docker compose up' yapın.")