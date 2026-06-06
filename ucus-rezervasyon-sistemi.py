import json
from abc import ABC, abstractmethod

# 1. SOYUTLAMA (Abstraction): Kisi sınıfı ABC kullanılarak soyutlanmıştır. 
# Bu sınıftan doğrudan nesne üretilemez, sadece kalıtım için kullanılır.
class Kisi(ABC):
    def __init__(self, ad, soyad, tc):
        # 2. KAPSÜLLEME (Encapsulation): Değişkenlerin başına _ eklenerek 
        # doğrudan erişim kısıtlanmış (protected), alt sınıflara açılmıştır.
        self.ad = ad
        self.soyad = soyad
        self.__tc = tc #KAPSÜLLEME
    # TC'ye güvenli erişim (ZORUNLU)
    def get_tc(self):
        return self.__tc

    # 3. ÇOK BİÇİMLİLİK (Polymorphism): abstractmethod ile her alt sınıfın 
    # kendi 'bilgi_goster' metodunu yazması zorunlu kılınmıştır.
    @abstractmethod
    def bilgi_goster(self):
        pass

# 4. KALITIM (Inheritance): Yolcu sınıfı Kisi sınıfından türetilmiştir.
class Yolcu(Kisi):
    def __init__(self, ad, soyad, tc, yolcu_no):
        super().__init__(ad, soyad, tc)
        self.yolcu_no = yolcu_no

    # Çok biçimliliğin uygulanması:
    def bilgi_goster(self):
        print(f"No: {self.yolcu_no} | Yolcu: {self.ad} {self.soyad} | TC: {self.get_tc()}")

class Ucus:
    
    def __init__(self, kod, kalkis, varis, tarih, guzergah):
        self.kod = str(kod).strip()
        self.kalkis = kalkis
        self.varis = varis
        self.tarih = tarih
        self.guzergah = guzergah

        # Her uçuşun kendine ait 10 koltuğu vardır
        self.koltuklar = {str(i): None for i in range(1, 11)}
class Bilet:
    def __init__(self, yolcu, ucus, koltuk_no):
        # 5. BİLEŞİM (Composition): Bilet sınıfı, Yolcu ve Ucus nesnelerini içinde barındırır.
        self.yolcu = yolcu
        self.ucus = ucus
        self.koltuk_no = koltuk_no

class RezervasyonSistemi:
    def __init__(self):
        # 6. NESNE (Object): Sistem başladığında listeler boş nesne havuzlarıdır.
        self.yolcular = []
        self.ucuslar = []
        self.biletler = []

    def yolcu_ekle(self):
        print("\n--- YOLCU EKLE ---")
        ad = input("Ad: "); soyad = input("Soyad: "); tc = input("TC: "); y_no = input("Yolcu No: ")
        self.yolcular.append(Yolcu(ad, soyad, tc, y_no))
        print("Yolcu sisteme eklendi.")

    def ucus_ekle(self):
        print("\n--- UÇUŞ EKLE ---")
        kod = input("Uçuş Kodu: "); kalkis = input("Kalkış: "); varis = input("Varış: "); tarih = input("Tarih: "); guzergah = input("Güzergah: ")
        self.ucuslar.append(Ucus(kod, kalkis, varis, tarih, guzergah))
        print("Uçuş sisteme eklendi.")

    def ucus_listele(self):
        print("\n--- UÇUŞ LİSTESİ ---")
        if not self.ucuslar: print("Kayıtlı uçuş yok.")
        for u in self.ucuslar:
            print(f"Kod: {u.kod} | {u.kalkis} -> {u.varis} | Tarih: {u.tarih} | Güzergah: {u.guzergah}")

    def koltuk_goruntule(self):
        u_kod = input("Uçuş Kodu: ").strip()

        ucus = next(
        (u for u in self.ucuslar if str(u.kod).strip() == u_kod),
        None
    )

        if ucus:
            print(f"\n{u_kod} Uçuşu Koltuk Durumu:")
            for k, v in ucus.koltuklar.items():
                durum = "BOŞ" if v is None else f"DOLU (Yolcu No: {v})"
                print(f"Koltuk {k}: {durum}")
        else:
            print("Uçuş bulunamadı.")

    def bilet_rezervasyonu(self):
        y_no = input("Yolcu No: "); u_kod = input("Uçuş Kodu: "); k_no = input("Koltuk Seçimi (1-10): ")
        yolcu = next((y for y in self.yolcular if y.yolcu_no == y_no), None)
        ucus = next((u for u in self.ucuslar if u.kod == u_kod), None)

        if yolcu and ucus:

    # Geçerli koltuk kontrolü
            if k_no not in ucus.koltuklar:
                print("Geçersiz koltuk numarası!")
                return

    # Koltuk dolu mu kontrolü
            if ucus.koltuklar.get(k_no) is None:
                ucus.koltuklar[k_no] = yolcu.yolcu_no

                self.biletler.append(
                    Bilet(yolcu, ucus, k_no)
        )

                print(f"Rezervasyon Başarılı! {yolcu.ad} için {k_no} numaralı koltuk ayrıldı.")

            else:
                print("Hata: Koltuk zaten dolu!")

        else:
            print("Yolcu veya Uçuş bulunamadı.")

    def rezervasyon_iptal(self):
        y_no = input("İptal için Yolcu No: "); u_kod = input("Uçuş Kodu: ")
        ucus = next((u for u in self.ucuslar if u.kod == u_kod), None)
        if ucus:
            for k, v in ucus.koltuklar.items():
                if v == y_no:
                    ucus.koltuklar[k] = None
                    self.biletler = [b for b in self.biletler if not (b.yolcu.yolcu_no == y_no and b.ucus.kod == u_kod)]
                    print("Rezervasyon iptal edildi, koltuk boşaltıldı.")
                    return
        print("Rezervasyon bulunamadı.")

    def yolcu_biletlerini_gor(self):
        y_no = input("Yolcu No: ")
        yolcu_biletleri = [b for b in self.biletler if b.yolcu.yolcu_no == y_no]

        if yolcu_biletleri:
            for b in yolcu_biletleri:
                b.yolcu.bilgi_goster()
        else:
            print("Bu yolcuya ait bilet bulunamadı.")
    
    def ucusa_gore_liste(self):
        u_kod = input("Uçuş Kodu: ").strip()

        ucus = next((u for u in self.ucuslar if u.kod == u_kod), None)

        if ucus:
            print(f"\n{u_kod} Uçuşundaki Yolcular:")

            yolcular = [b.yolcu for b in self.biletler if b.ucus.kod == u_kod]

            if yolcular:
                for y in yolcular:
                    y.bilgi_goster()
            else:
                print("Bu uçuşta yolcu yok.")
        else:
            print("Uçuş bulunamadı.")

    def verileri_kaydet(self):
        data = {
            "yolcular": [
            {
                "ad": y.ad,
                "soyad": y.soyad,
                "tc": y.get_tc(),
                "yolcu_no": y.yolcu_no
            }
            for y in self.yolcular
        ],
            "ucuslar": [
            {
                "kod": u.kod,
                "kalkis": u.kalkis,
                "varis": u.varis,
                "tarih": u.tarih,
                "guzergah": u.guzergah,
                "koltuklar": u.koltuklar
            }
            for u in self.ucuslar
        ],
            "biletler": [
            {
                "yolcu_no": b.yolcu.yolcu_no,
                "ucus_kod": b.ucus.kod,
                "koltuk_no": b.koltuk_no
            }
            for b in self.biletler
        ]
    }

        with open("ucus_verileri.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print("Veriler kaydedildi.")

    def verileri_yukle(self):
        try:
           with open("ucus_verileri.json", "r", encoding="utf-8") as f:
            data = json.load(f)

            # Yolcuları yükle
            self.yolcular = [
                Yolcu(y['ad'], y['soyad'], y['tc'], y['yolcu_no'])
                for y in data['yolcular']
]
            # Uçuşları yükle
            self.ucuslar = []
            for u in data['ucuslar']:
                yeni_ucus = Ucus(
                    u['kod'],
                    u['kalkis'],
                    u['varis'],
                    u['tarih'],
                    u.get('guzergah',"")
                )

                yeni_ucus.koltuklar = u['koltuklar']
                self.ucuslar.append(yeni_ucus)

            # Biletleri yükle
            self.biletler = []

            for b in data['biletler']:
                yolcu = next(
                    (y for y in self.yolcular if y.yolcu_no == b['yolcu_no']),
                    None
                )

                ucus = next(
                    (u for u in self.ucuslar if u.kod == b['ucus_kod']),
                    None
                )

                if yolcu and ucus:
                    self.biletler.append(
                        Bilet(yolcu, ucus, b['koltuk_no'])
                    )

            print("Veriler başarıyla yüklendi.")

        except FileNotFoundError:
            print("Kayıtlı veri bulunamadı.")
    
    def verileri_temizle(self):
        # 1. Dosyanın içini tamamen boşalt (sıfırla)
        with open("ucus_verileri.json", "w",encoding="utf-8") as f:
         f.write('{"yolcular": [],  "ucuslar": [], "biletler": []}')
        
        # 2. Programın o anki hafızasını (listeleri) temizle
        sistem.yolcular = []
        sistem.ucuslar = []
        sistem.biletler = []
        
        print("Sistem başarıyla sıfırlandı. Tüm veriler silindi.") 

# --- ANA MENÜ (TERMINAL) ---
if __name__ == "__main__":
    sistem = RezervasyonSistemi()
    while True:
        print("\n" + "="*30)
        print("   UÇUŞ REZERVASYON SİSTEMİ")
        print("="*30)
        print("1- Yolcu Ekle\n2- Uçuş Ekle\n3- Uçuşları Listele\n4- Koltuk Durumu Görüntüle")
        print("5- Bilet Rezervasyonu Yap\n6- Rezervasyonu İptal Et\n7- Yolcu Biletlerini Görüntüle")
        print("8- Uçuşa Göre Yolcu Listele\n9- Verileri Kaydet\n10- Verileri Yükle\n11- Verileri Temizle\n0- Çıkış")
        
        secim = input("\nSeçiminiz: ")

        if secim == "1": sistem.yolcu_ekle()
        elif secim == "2": sistem.ucus_ekle()
        elif secim == "3": sistem.ucus_listele()
        elif secim == "4": sistem.koltuk_goruntule()
        elif secim == "5": sistem.bilet_rezervasyonu()
        elif secim == "6": sistem.rezervasyon_iptal()
        elif secim == "7": sistem.yolcu_biletlerini_gor()
        elif secim == "8": sistem.ucusa_gore_liste()
        elif secim == "9": sistem.verileri_kaydet()
        elif secim == "10": sistem.verileri_yukle()
        elif secim == "11": sistem.verileri_temizle()
        elif secim == "0": break
        else: print("Geçersiz seçim!")