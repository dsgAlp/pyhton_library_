import json
import os
from datetime import datetime, timedelta

MEMBER_FILE = "member.json"
TAKIP_FILE = "takip.json"

def uyeleri_yukle():
    if not os.path.exists(MEMBER_FILE) or os.stat(MEMBER_FILE).st_size == 0:
        return []
    with open(MEMBER_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def takip_yukle():
    if not os.path.exists(TAKIP_FILE) or os.stat(TAKIP_FILE).st_size == 0:
        return []
    with open(TAKIP_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def kaydet(dosya, veri):
    with open(dosya, "w", encoding="utf-8") as f:
        json.dump(veri, f, indent=4, ensure_ascii=False)


def uyeleri_listele():
    uyeler = uyeleri_yukle()
    for u in uyeler: print(f"- {u['name']}")

def uye_ekle():
    uyeler = uyeleri_yukle()
    
    
    uye_id = input("Üye ID / Barkod: ")
    isim = input("Üye Adı Soyadı: ")
    tel = input("Telefon: ")
    adres = input("Adres: ")
    
    
    uyeler.append({
        "id": uye_id,
        "name": isim,
        "phone": tel,
        "address": adres
    })
    
    kaydet(MEMBER_FILE, uyeler)
    print(f"{isim} (ID: {uye_id}) başarıyla eklendi.")

def uye_ara():
    uyeler = uyeleri_yukle()
    isim = input("Aranacak isim: ")
    for u in uyeler:
        if isim.lower() in u['name'].lower(): print(f"Bulundu: {u['name']}")

def uye_sil():
    uyeler = uyeleri_yukle()
    silinecek_id = input("Silinecek Üye ID / Barkod: ").strip()
    
    
    yeni_liste = [u for u in uyeler if u.get('id') != silinecek_id]
    
    if len(yeni_liste) == len(uyeler):
        print("Hata: Bu ID'ye sahip bir üye bulunamadı.")
    else:
        kaydet(MEMBER_FILE, yeni_liste)
        print(f"ID: {silinecek_id} olan üye başarıyla silindi.")

def kitap_odunc_ver():
    takip = takip_yukle()
    kitap = input("Kitap Adı: ")
    
    
    if any(t['kitap'] == kitap for t in takip):
        print(f"Hata: '{kitap}' zaten ödünç verilmiş!")
        return

    uye = input("Üye Adı: ")
    _now_ = datetime.now() 
    tarih = _now_.strftime("%Y-%m-%d")
    iade = (_now_ + timedelta(days=14)).strftime("%Y-%m-%d") 
    
    takip.append({"uye": uye, "kitap": kitap, "verilis": tarih, "iade": iade})
    kaydet(TAKIP_FILE, takip)
    print(f"Alinan tarih: {tarih}. Son iade: {iade}")

def kitap_iade():
    takip = takip_yukle()
    kitap = input("İade edilen kitap adı: ").strip().lower() 
    
    
    yeni = [t for t in takip if t['kitap'].strip().lower() != kitap]
    
    if len(yeni) < len(takip):
        kaydet(TAKIP_FILE, yeni)
        print("İade alındı.")
    else:
        print("Kitap bulunamadı, yazımı kontrol edin.")
def kitap_takibi():
    takip = takip_yukle()
    for t in takip:
        print(f"{t['uye']} | {t['kitap']} | Son Tarih: {t['iade']}")

def member_menu():
    while True:
       while True:
        print("\n" + "-"*50)
        print(f"{'UYELER':<20} = 1   {'KITAP ODUNC VERME':<20} = 5")
        print(f"{'UYE EKLEME':<20} = 2   {'KITAP IADE':<20} = 6")
        print(f"{'UYE ARA':<20} = 3   {'KITAP TAKIBI':<20} = 7")
        print(f"{'UYE SIL':<20} = 4   {'CIKIS':<20} = 0")
        print("-"*50)
        secim = input("Seçim: ")
        if secim == "1": uyeleri_listele()
        elif secim == "2": uye_ekle()
        elif secim == "3": uye_ara()
        elif secim == "4": uye_sil()
        elif secim == "5": kitap_odunc_ver()
        elif secim == "6": kitap_iade()
        elif secim == "7": kitap_takibi()
        elif secim == "0": return