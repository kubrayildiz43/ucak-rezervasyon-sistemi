# Uçuş Rezervasyon Sistemi

Bu proje, terminal tabanlı çalışan ve Nesne Yönelimli Programlama (OOP) prensiplerini temel alarak geliştirilmiş bir *Uçuş Rezervasyon Sistemi* uygulamasıdır. Proje; yolcu, uçuş ve bilet yönetimi süreçlerini simüle ederken aynı zamanda verilerin kalıcı olarak saklanmasını sağlar.

---

##  Projenin Amacı

Projenin temel amacı, havayolu taşımacılığındaki biletleme ve koltuk yönetim süreçlerini yazılımsal olarak modellemektir. Bu doğrultuda:
* Kullanıcıların dinamik olarak yolcu ve uçuş tanımlayabilmesi,
* Uçuşlara ait koltuk doluluk durumlarının anlık takibinin yapılması,
* Nesne yönelimli programlama mimarisinin gerçekçi senaryolar üzerinde uygulanması hedeflenmiştir.

---

##  Kullanılan Teknolojiler

* Programlama Dili:* Python 
* Geliştirme Ortamı (IDE): Visual Studio Code
* Veri Depolama Formatı: JSON (Dosya tabanlı kalıcı veri yönetimi için)
* Yerleşik Kütüphaneler: json, abc (Abstract Base Classes)

---

##  Kullanılan OOP Yapıları

Proje, Nesne Yönelimli Programlamanın (OOP) temel direklerini ve tasarım desenlerini aktif biçimde kullanmaktadır:

1.  *Soyutlama (Abstraction): Kisi sınıfı ABC (Abstract Base Class) kullanılarak soyut bir yapıya dönüştürülmüştür. Bu sınıftan doğrudan bir nesne üretilemez, yalnızca kalıtım yoluyla alt sınıflara şablon oluşturur.
2.  *Kapsülleme (Encapsulation): Kisi sınıfı içerisindeki TC Kimlik Numarası (__tc) gibi hassas veriler çift alt çizgi kullanılarak dış erişime kapatılmış (private/protected) ve bu verilere erişim get_tc() metodu üzerinden güvenli hale getirilmiştir.
3.  *Çok Biçimlilik (Polymorphism): Kisi sınıfındaki abstract @abstractmethod olarak tanımlanan bilgi_goster() metodu, alt sınıflar (örn. Yolcu) tarafından ezilerek (override) kendi yapısına uygun olarak çalıştırılmıştır.
4.  *Kalıtım (Inheritance): Yolcu sınıfı, Kisi sınıfından türetilmiştir (class Yolcu(Kisi):). Böylelikle ortak özellikler üst sınıftan miras alınmış ve kod tekrarı önlenmiştir.
5.  *Bileşim (Composition): Bilet sınıfı, kendi içinde bağımsız Yolcu ve Ucus nesnelerini barındırarak yapısal bir ilişki kurar.
6.  *Nesne Havuzu (Object Management): RezervasyonSistemi ana kontrolcü sınıfı; yolcuları, uçuşları ve biletleri nesne listeleri ([]) halinde dinamik birer havuzda yönetir.

---

##  Proje Özellikleri

Uygulama, terminal üzerinden interaktif bir menü ile şu yetenekleri sunmaktadır:

* *Yolcu ve Uçuş Yönetimi: Yeni yolcular (Ad, Soyad, TC, Yolcu No) ve yeni uçuşlar (Kod, Kalkış, Varış, Tarih, Güzergah) sisteme eklenebilir.
* *Koltuk Yönetimi: Her uçuş için otomatik olarak 10 adet koltuk tanımlanır. Koltukların anlık olarak BOŞ mu yoksa hangi yolcu tarafından DOLU mu olduğu görüntülenebilir.
* *Rezervasyon ve İptal: Yolcu numarası ve uçuş koduyla koltuk seçimi yapılarak bilet kesilebilir veya mevcut rezervasyonlar iptal edilerek koltuklar yeniden boşa çıkarılabilir.
* *Detaylı Listeleme: Aktif uçuş listesi incelenebilir, yolcu numarasına göre bilet sorgulanabilir veya belirli bir uçuş koduna ait yolcu listesi dökülebilir.
* *Veri Yönetimi (Kalıcılık): Kaydet: Bellekteki tüm verileri ucus_verileri.json dosyasına yazar.
    * *Yükle: Daha önce kaydedilmiş JSON verilerini tekrar belleğe yükler.
    * *Temizle: Hem JSON dosyasındaki verileri hem de o anki program hafızasını tamamen sıfırlar.

---

##  Kurulum ve Çalıştırma

Projeyi Visual Studio Code ortamında yerel bilgisayarınızda çalıştırmak için aşağıdaki adımları takip edebilirsiniz:


Bilgisayarınızda Python 3'ün kurulu olduğundan emin olun. Kurulu değilse [python.org](https://www.python.org/) adresinden indirebilirsiniz.

 Visual Studio Code programını açın.

Proje klasöründeki ana kod dosyasını (örneğin ucussistemi.py) açın.
Terminal ekranına aşağıdaki komutu yazarak programı başlatın:

```bash
python ucussistemi.py

##Geliştiren
*Ad Soyad: Kübra YILDIZ
*Öğrenci No: 2519181031
*Ders: Programlama2