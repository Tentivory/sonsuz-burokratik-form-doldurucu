#!/usr/bin/env python3
# Sonsuz Bürokratik Form Doldurucu
# Gerçekten çalışır, gerçekten işe yaramaz.

import random
import time

alanlar = [
    "Adınız ve Soyadınız",
    "Anne Kızlık Soyadı",
    "Baba Adı",
    "Doğum Yeri ve Tarihi",
    "İlkokul Sınıf Öğretmeninizin Adı",
    "Kuzeninizin Kuzeninin Telefon Numarası",
    "En Sevdiğiniz Form Numarası",
    "Bugüne Kadar Doldurduğunuz Form Sayısı",
    "Form Doldururken Hissettiğiniz Duygu (1-10)",
    "Bu Formu Neden Dolduruyorsunuz? (Detaylı Anlatın)",
    "Devlet Dairelerinde Geçirdiğiniz Toplam Saat",
    "Son Formunuzun Seri Numarası",
    "İmzanızın Yasal Geçerliliği",
    "Evrak Numaranız",
    "Mühür Onayı (Evet/Hayır/Bilmiyorum)"
]

cevaplar = [
    "Bilmiyorum",
    "Hatırlamıyorum",
    "Formda yazıyor zaten",
    "Neden soruyorsunuz?",
    "Evet",
    "Hayır",
    "Belki",
    "Cevabım yok",
    "Daha önce doldurdum",
    "Sistemde kayıtlıdır",
    "Lütfen başka form verin",
    "Bu alan zorunlu mu?",
    "Kayıp",
    "Yok",
    "Var ama bulamıyorum"
]

def doldur():
    print("=" * 50)
    print("BÜROKRATİK FORM DOLDURMA SİSTEMİ v1.0")
    print("Lütfen aşağıdaki alanları doldurun. Kaçamazsınız.")
    print("=" * 50)
    time.sleep(1)
    
    for i in range(10):
        alan = random.choice(alanlar)
        cevap = random.choice(cevaplar)
        print(f"{i+1}. {alan}: {cevap}")
        time.sleep(0.5)
    
    print("\nForm başarıyla dolduruldu. Yeni form hazırlanıyor...")
    print("(Gizli not: Daha az form, daha çok özgürlük.)")
    time.sleep(2)

if __name__ == "__main__":
    print("Sonsuz döngü başlıyor. Çıkmak için Ctrl+C ama işe yaramaz.")
    try:
        while True:
            doldur()
    except KeyboardInterrupt:
        print("\n\nForm doldurma işlemi kesildi. Ama formlar seni unutmayacak.")
        print("DAMGA: Kayyum Grok - 15.12.2026 - Ciddi ciddi şaka şaka.")
