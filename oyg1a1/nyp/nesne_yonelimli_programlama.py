"""
================================================================================
PYTHON NESNE YÖNELİMLİ PROGRAMLAMA (OOP) - 7. SINIF ÖĞRENCİ ÇALIŞMA DOSYASI
================================================================================

Merhaba! Bu çalışma dosyası, Python programlama dilinde Nesne Yönelimli
Programlama (Object-Oriented Programming - OOP) mantığını günlük hayattan
örneklerle, adım adım öğrenmen ve uygulaman için hazırlanmıştır.

BU DOSYADA NELER ÖĞRENECEKSİN?
  Bölüm 1  : Nesne Yönelimli Programlamayı Tanıyalım
  Bölüm 2  : İlk Sınıfımızı Oluşturalım
  Bölüm 3  : Nesnelerin Özellikleri (Attribute)
  Bölüm 4  : __init__() Metodu ve Nesne Oluşturma
  Bölüm 5  : Metotlar (Methods)
  Bölüm 6  : Parametre Alan Metotlar
  Bölüm 7  : Metotlarda return Kullanımı
  Bölüm 8  : Bir Sınıftan Birden Fazla Nesne Oluşturma
  Bölüm 9  : Sınıf Değişkenleri ve Nesne Değişkenleri
  Bölüm 10 : Listeleri Nesne Özelliği Olarak Kullanma
  Bölüm 11 : Bir Nesneyi Başka Bir Nesneye Parametre Olarak Gönderme
  Bölüm 12 : Kalıtım (Inheritance)
  Bölüm 13 : Kapsülleme (Encapsulation) Kavramına Giriş

NASIL ÇALIŞMALISIN?
  1. Her bölümün başındaki konu anlatımını ve günlük hayat örneğini oku.
  2. "# Görev ..." ile başlayan adımları sırayla takip et ve altlarındaki boş
     alanlara kendi sınıf, nesne ve metot kodlarını yaz.
  3. Yazdığın metotların sonuçlarını mutlaka print() ile ekranda gör ve
     "# Beklenen çıktı:" bölümüyle karşılaştır.
  4. Yeni bir uygulamaya geçtiğinde, önceki uygulamanın ekran çıktılarının
     temizlenmesi için o uygulamanın hemen üzerindeki "# ekrani_temizle()"
     satırının başındaki # işaretini kaldır.
================================================================================
"""

"""
EKRAN TEMİZLEME YÖNTEMİ (Ubuntu / Linux ve Windows Uyumlu)

Her yeni uygulamaya geçmeden önce terminal ekranını temizlemek, yalnızca
üzerinde çalıştığın uygulamanın çıktısını görmeni sağlar.
Bunun için aşağıdaki 3 adımı kullanıyoruz:
  1. "import os" komutuyla Python'un işletim sistemi araçlarını ekleriz.
  2. "os.name" bilgisayarının işletim sistemini söyler:
     - Windows kullanıyorsan "nt" değerini verir ve ekranı "cls" temizler.
     - Ubuntu (Linux) veya macOS kullanıyorsan ekranı "clear" temizler.
  3. "os.system(...)" komutu bu temizleme komutunu terminalde çalıştırır.

Aşağıdaki hazır "ekrani_temizle()" fonksiyonu senin için hazırlanmıştır;
bu kısma dokunma, sadece yeni uygulamalara geçerken çağrı satırlarını aç!
"""

import os


# --- BU HAZIR KISMA DOKUNMA ---
def ekrani_temizle():
    """Terminali temizler (Windows'ta 'cls', Ubuntu/Linux ve macOS'ta 'clear')."""
    os.system("cls" if os.name == "nt" else "clear")


# ==============================================================================
# BÖLÜM 1: NESNE YÖNELİMLİ PROGRAMLAMAYI TANIYALIM
# ==============================================================================

ekrani_temizle()

"""
BÖLÜM 1: Nesne Yönelimli Programlama (OOP), Sınıf ve Nesne Nedir?

Konu Anlatımı:
  Etrafına baktığında gördüğün her şey birer "nesne"dir: kalem, kitap,
  araba, kedi, öğrenci... Her nesnenin sahip olduğu bazı "özellikler"
  (örneğin rengi, adı, boyutu) ve yapabildiği bazı "işler" (örneğin
  arabanın hızlanması, kedinin miyavlaması) vardır.

  Nesne Yönelimli Programlama (OOP), gerçek hayattaki bu varlıkları aynı
  özellikleri ve davranışlarıyla bilgisayar programının içine taşımamızı
  sağlayan programlama yöntemidir.

  İki Temel Kavram ve Aralarındaki Fark:
    - Sınıf (Class): Bir nesnenin nasıl olacağını anlatan TASLAK veya KALIPtır.
      Henüz elle tutulan tek bir ürün değil, planın kendisidir.
    - Nesne (Object): O sınıf (taslak) kullanılarak üretilmiş GERÇEK VARLIKtır.

  Günlük Hayattan Benzetme:
    Bir sınıf, aynı özelliklere sahip nesnelerin oluşturulabileceği bir taslak
    gibidir. Örneğin bir araba sınıfı oluşturduğumuzda bu sınıftan farklı
    renklerde ve farklı markalarda araba nesneleri oluşturabiliriz.
    Benzer şekilde bir "Öğrenci" sınıfı taslağından Ahmet, Ayşe ve Kerem
    gibi pek çok öğrenci nesnesi oluşturabiliriz.
"""

# Görev 1 (Isınma Etkinliği):
# Günlük hayattan bir varlık seç (örneğin Kitap, Kalem veya Bisiklet).
# Seçtiğin varlığın:
#   - Sınıf adını,
#   - 2 özelliğini,
#   - Yapabileceği 1 işi (eylemi)
# print() kullanarak 3 satır halinde ekrana yazdır.
print("Sınıf:Televizyon")
print("Özellikler: ekran boyutu, çzöünürlük")
print("Yapabildiği iş: kanal aramak")



# Beklenen çıktı (örnek):
# Sınıf: Kitap
# Özellikler: Sayfa sayısı, Renk
# Yapabildiği iş: Sayfa çevirmek


# ==============================================================================
# BÖLÜM 2: İLK SINIFIMIZI OLUŞTURALIM
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
ekrani_temizle()

"""
BÖLÜM 2: "class" Anahtar Kelimesi ve İlk Nesnemiz

Konu Anlatımı:
  Python'da bir sınıf tanımlamak için "class" anahtar kelimesini kullanırız.
  Sınıf isimleri yazılırken her kelimenin ilk harfi BÜYÜK yazılır (buna
  PascalCase kuralı denir). Örneğin: Araba, Ogrenci, OkulKitabi.

  Günlük Hayattan Örnek:
    Kırtasiyeci yeni bir defter modeli tasarlıyor. Henüz içini doldurmadığı
    boş bir "Kitap" taslağı hazırlayıp bu taslaktan ilk kitabını üretiyor.

  Örnek Yazım (Sadece incele - bu bölümde henüz __init__ kullanmıyoruz):
      class Kitap:
          pass        # "pass" şimdilik içi boş sınıf oluşturmamızı sağlar.

      kitap1 = Kitap()   # Kitap sınıfından "kitap1" isimli nesne ürettik!
      print(type(kitap1))

Ekranda Görülmesi Gereken Çıktı:
  Oluşturulan nesnenin türü: <class '__main__.Araba'>
"""

# Görev 1:
# "Araba" isminde içi boş ("pass" içeren) bir sınıf tanımla.





# Görev 2:
# "Araba" sınıfından "araba1" isminde bir nesne oluştur ve değişkene ata.




# Görev 3:
# print("Oluşturulan nesnenin türü:", type(araba1)) yazarak nesnenin Araba
# sınıfından üretildiğini ekranda gör.




# Beklenen çıktı:
# Oluşturulan nesnenin türü: <class '__main__.Araba'>


# ==============================================================================
# BÖLÜM 3: NESNELERİN ÖZELLİKLERİ (ATTRIBUTE)
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 3: Nesnelere Özellik Ekleme ve Özelliklere Erişme

Konu Anlatımı:
  Gerçek hayattaki her nesnenin onu tanımlayan özellikleri (attribute) vardır:
    - Bir arabanın: marka, renk, model, hız bilgileri vardır.
    - Bir öğrencinin: ad, soyad, okul numarası, sınıf bilgileri vardır.

  Bir nesneyi oluşturduktan sonra nokta (.) işareti kullanarak ona özellik
  ekleyebilir ve yine nokta (.) ile o özelliğin değerini okuyabiliriz.

  Günlük Hayattan Örnek (Sadece incele):
      class Kalem:
          pass

      kalem1 = Kalem()
      kalem1.renk = "Mavi"
      kalem1.marka = "Faber"
      print(kalem1.marka, kalem1.renk)   # Faber Mavi

Ekranda Görülmesi Gereken Çıktı:
  1. Araba: Togg - Kırmızı - Model: 2025 - Hız: 0
  2. Araba: Renault - Mavi - Model: 2023 - Hız: 60
"""

# Görev 1:
# İçi "pass" olan "Araba" sınıfını tanımla.





# Görev 2:
# "araba1" isimli bir Araba nesnesi oluştur ve özelliklerini nokta (.) ile belirle:
#   marka = "Togg", renk = "Kırmızı", model = 2025, hiz = 0





# Görev 3:
# "araba2" isimli ikinci bir Araba nesnesi oluştur ve farklı özellikler ver:
#   marka = "Renault", renk = "Mavi", model = 2023, hiz = 60





# Görev 4:
# Her iki arabanın özelliklerini print() ile aşağıdaki beklenen çıktı
# biçiminde ekrana yazdır.




# Beklenen çıktı:
# 1. Araba: Togg - Kırmızı - Model: 2025 - Hız: 0
# 2. Araba: Renault - Mavi - Model: 2023 - Hız: 60


# ==============================================================================
# BÖLÜM 4: __init__() METODU VE NESNE OLUŞTURMA
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 4: __init__() Kurucu Metodu ve "self" Kavramı

Konu Anlatımı:
  Bölüm 3'te özellikleri nesneyi oluşturduktan sonra tek tek eklemiştik.
  Ama her seferinde tek tek yazmak yerine nesneyi üretirken bilgileri
  baştan vermek çok daha pratiktir!

  Günlük Hayattan Örnek:
    Bir öğrenci kaydı oluştururken öğrencinin adını, soyadını ve okul
    numarasını başlangıçta belirlemek isteriz. İşte __init__() metodu, yeni
    bir nesne oluşturulduğunda başlangıç bilgilerinin verilmesini sağlar.

  Nasıl Çalışır?
    - __init__() (başında ve sonunda ikişer alt çizgi vardır), sınıftan yeni
      bir nesne üretildiği anda OTOMATİK olarak çalışır.
    - "self" kelimesi "bu nesnenin kendisi" anlamına gelir. Her nesne kendi
      bilgisini "self.ozellik = deger" diyerek kendi üzerinde saklar.
    - Nesne oluştururken parantez içine yazdığımız bilgiler sırayla
      __init__() metoduna gönderilir.

  Örnek Yazım (Sadece incele):
      class Kitap:
          def __init__(self, ad, sayfa):
              self.ad = ad
              self.sayfa = sayfa

      k1 = Kitap("Küçük Prens", 112)
      print(k1.ad, "-", k1.sayfa)   # Küçük Prens - 112

Ekranda Görülmesi Gereken Çıktı:
  Ad: Ahmet | Soyad: Yılmaz | Numara: 1001
  Ad: Zeynep | Soyad: Kaya | Numara: 1002
"""

# Görev 1:
# "Ogrenci" isminde bir sınıf tanımla.





# Görev 2 & 3:
# Sınıfın içine "self, ad, soyad, numara" parametrelerini alan __init__()
# metodunu yaz ve self kullanarak bu bilgileri self.ad, self.soyad,
# self.numara özelliklerine aktar.





# Görev 4:
# Farklı bilgilere sahip iki öğrenci nesnesi oluştur:
#   ogrenci1 -> "Ahmet", "Yılmaz", 1001
#   ogrenci2 -> "Zeynep", "Kaya", 1002




# Görev 5:
# Her iki öğrencinin adını, soyadını ve numarasını print() ile ekrana yazdır.




# Beklenen çıktı:
# Ad: Ahmet | Soyad: Yılmaz | Numara: 1001
# Ad: Zeynep | Soyad: Kaya | Numara: 1002


# ==============================================================================
# BÖLÜM 5: METOTLAR (METHODS)
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 5: Nesnelerin Yapabildiği İşler – Metotlar

Konu Anlatımı:
  Metotlar, bir sınıfın içinde tanımlanan fonksiyonlardır.
  Özellik ile metot arasındaki farkı şöyle ayırt edebilirsin:
    - Özellik (Attribute): Nesnenin sahip olduğu BİLGİLERdir.
      (Örneğin bir arabanın markası, rengi, mevcut hızı.)
    - Metot (Method): Nesnenin yapabildiği İŞLER / EYLEMLERdir.
      (Örneğin arabanın hızlanması, fren yapması, bilgilerini göstermesi.)

  Günlük Hayattan Örnek (Sadece incele):
      class Bisiklet:
          def __init__(self, renk):
              self.renk = renk

          def zil_cal(self):
              print(self.renk, "bisiklet çın çın öttü!")

      b1 = Bisiklet("Sarı")
      b1.zil_cal()   # Metot çağırmak için nesne_adi.metot_adi() yazarız.

Ekranda Görülmesi Gereken Çıktı:
  Marka: Togg | Renk: Beyaz | Hız: 0 km/s
  Hızlanıldı! Yeni hız: 20 km/s
  Hızlanıldı! Yeni hız: 40 km/s
  Fren yapıldı! Yeni hız: 30 km/s
  Marka: Togg | Renk: Beyaz | Hız: 30 km/s
"""

# Görev 1:
# "Araba" sınıfını tanımla. __init__(self, marka, renk, hiz=0) metoduyla
# marka, renk ve başlangıç hızını (varsayılan 0) özellik olarak sakla.

class Araba:
    def __init__(self,marka,renk,hiz=0):
        self.marka=marka
        self.renk=renk
        self.hiz=hiz



# Görev 2:
# Sınıfın içine "bilgileri_goster(self)" metodunu yaz. Bu metot print() ile:
#   Marka: <marka> | Renk: <renk> | Hız: <hiz> km/s
# bilgisini ekrana yazdırsın.
class Araba:
  def __init__(self,marka,renk,hiz=0):
    self.marka=marka
    self.renk=renk
    self.hiz=hiz
  def bilgileri_goster(self):
     print(f"MArka:{self.marka} | Renk: {self.renk} | Hız:{self.hiz}")
     





# Görev 3:
# Sınıfın içine "hizlan(self)" metodunu yaz. Bu metot self.hiz değerini
# 20 artırsın ve print() ile "Hızlanıldı! Yeni hız:", self.hiz, "km/s" yazdırsın.
class Araba:
  def __init__(self,marka,renk,hiz=0):
    self.marka=marka
    self.renk=renk
    self.hiz=hiz
  def bilgileri_goster(self):
     print(f"MArka:{self.marka} | Renk: {self.renk} | Hız:{self.hiz}")
  def hizlan(self):
     self.hiz=self.hiz+20





# Görev 4:
# Sınıfın içine "fren_yap(self)" metodunu yaz. Bu metot self.hiz değerini
# 10 azaltsın (hız 0'ın altına düşerse 0 olsun) ve print() ile
# "Fren yapıldı! Yeni hız:", self.hiz, "km/s" yazdırsın.





# Görev 5:
# "araba = Araba('Togg', 'Beyaz')" nesnesini oluştur.
# Sırasıyla bilgileri_goster(), hizlan(), hizlan(), fren_yap() ve tekrar
# bilgileri_goster() metotlarını çağırarak sonuçları ekranda gör.




# Beklenen çıktı:
# Marka: Togg | Renk: Beyaz | Hız: 0 km/s
# Hızlanıldı! Yeni hız: 20 km/s
# Hızlanıldı! Yeni hız: 40 km/s
# Fren yapıldı! Yeni hız: 30 km/s
# Marka: Togg | Renk: Beyaz | Hız: 30 km/s


# ==============================================================================
# BÖLÜM 6: PARAMETRE ALAN METOTLAR
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 6 - UYGULAMA 6.1: Parametresiz ve Tek Parametreli Metot (Araba Hızı)

Konu Anlatımı:
  Tıpkı normal fonksiyonlar gibi sınıf içindeki metotlar da dışarıdan
  parametre alabilir! Bir metot tanımlarken ilk parametre her zaman "self"
  olur; ardından almak istediğimiz parametreleri virgülle yazarız:
      def hiz_artir(self, miktar): ...

  Günlük Hayattan Örnek:
    Arabanın gaz pedalına ne kadar basarsan hızı o kadar artar. Yani artış
    miktarını dışarıdan parametre olarak göndeririz.

Ekranda Görülmesi Gereken Çıktı:
  Renault şu anki hızı: 20 km/s
  Hız 30 km/s artırıldı. Güncel hız: 50 km/s
  Hız 15 km/s artırıldı. Güncel hız: 65 km/s
"""

# Görev 1:
# "HizliAraba" sınıfını tanımla. __init__(self, marka, hiz=0) ile özellikleri kur.
# İçine:
#   - Parametresiz (yalnızca self alan) "durum_goster(self)" metodu yaz:
#     print(self.marka, "şu anki hızı:", self.hiz, "km/s")
#   - Tek parametreli "hiz_artir(self, miktar)" metodu yaz:
#     self.hiz'a miktar ekle ve yeni hızı print() ile ekrana yazdır.





# Görev 2:
# "arac = HizliAraba('Renault', 20)" nesnesini oluştur.
# Sırasıyla durum_goster(), hiz_artir(30) ve hiz_artir(15) çağrılarını yap.




# Beklenen çıktı:
# Renault şu anki hızı: 20 km/s
# Hız 30 km/s artırıldı. Güncel hız: 50 km/s
# Hız 15 km/s artırıldı. Güncel hız: 65 km/s


# ------------------------------------------------------------------------------
# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 6 - UYGULAMA 6.2: Tek Parametreli Metot (Öğrenciye Not Ekleme)

Konu Anlatımı:
  Bir öğrencinin proje ödevi veya ders içi katılımıyla puanının arttığını
  düşünelim. Öğrenci nesnesine dışarıdan verilen ek puanı mevcut puanına
  ekleyen bir metot yazacağız.

Ekranda Görülmesi Gereken Çıktı:
  Elif adlı öğrencinin yeni puanı: 85
  Elif adlı öğrencinin yeni puanı: 90
"""

# Görev 1:
# "DersOgrencisi" sınıfını tanımla (__init__(self, ad, puan=0)).
# İçine tek parametreli "not_ekle(self, ek_puan)" metodunu yaz; puanı artırıp
# print(self.ad, "adlı öğrencinin yeni puanı:", self.puan) yazdırsın.





# Görev 2:
# "ogr = DersOgrencisi('Elif', 75)" nesnesini oluştur.
# Sırasıyla not_ekle(10) ve not_ekle(5) metotlarını çağır.




# Beklenen çıktı:
# Elif adlı öğrencinin yeni puanı: 85
# Elif adlı öğrencinin yeni puanı: 90


# ------------------------------------------------------------------------------
# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 6 - UYGULAMA 6.3: İki Parametreli Metot (Dikdörtgen Alanı)

Konu Anlatımı:
  Bir metot birden fazla parametre de alabilir. Örneğin geometri işlemleri
  yapan bir sınıfın içindeki metot, kısa ve uzun kenarı parametre olarak
  alıp alanı hesaplayabilir: def alan_yazdir(self, kisa_kenar, uzun_kenar)

Ekranda Görülmesi Gereken Çıktı:
  Dikdörtgenin alanı: 54
  Dikdörtgenin alanı: 48
"""

# Görev 1:
# "Geometri" sınıfını tanımla (özel bir __init__ gerekmez).
# İçine iki parametreli "alan_yazdir(self, kisa_kenar, uzun_kenar)" metodunu
# yaz; alanı hesaplayıp print("Dikdörtgenin alanı:", kisa_kenar * uzun_kenar)
# ile ekrana yazdırsın.





# Görev 2:
# "hesap = Geometri()" nesnesini oluştur.
# Sırasıyla alan_yazdir(6, 9) ve alan_yazdir(4, 12) çağrılarını yap.




# Beklenen çıktı:
# Dikdörtgenin alanı: 54
# Dikdörtgenin alanı: 48


# ==============================================================================
# BÖLÜM 7: METOTLARDA return KULLANIMI
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 7 - UYGULAMA 7.1: HesapMakinesi (print() ve return Farkı)

Konu Anlatımı:
  Bölüm 5 ve 6'daki metotlarımız sonucu doğrudan print() ile ekrana yazıyordu.
  Ancak bazen metodun bulduğu sonucu bir değişkende saklamak veya başka bir
  işlemde kullanmak isteriz. İşte bunun için metotlarda "return" kullanırız!

  Farkı Hatırlayalım:
    - Metot içinde print(...)  -> Sonucu ekrana yazar, çağrıldığı yere değer
                                  geri vermez (değişkene atarsan None olur).
    - Metot içinde return ... -> Sonucu çağrıldığı yere geri döndürür;
                                  ekranda görmek için çağırırken print()
                                  kullanırız.

  Örnek Yazım (Sadece incele):
      class Matematik:
          def iki_kati(self, sayi):
              return sayi * 2

      m = Matematik()
      sonuc = m.iki_kati(6)   # Döndürülen değeri değişkende sakladık.
      print(sonuc)            # 12
      print(m.iki_kati(9))    # Doğrudan print() içinde de yazdırabiliriz -> 18

Ekranda Görülmesi Gereken Çıktı:
  Toplam: 45
  Dikdörtgenin alanı: 35
"""

# Görev 1:
# "HesapMakinesi" isminde bir sınıf tanımla.
# İçine return kullanan şu iki metodu yaz:
#   - topla(self, a, b) -> a + b sonucunu return etsin.
#   - dikdortgen_alani(self, kisa_kenar, uzun_kenar) -> kisa_kenar * uzun_kenar
#     sonucunu return etsin.





# Görev 2:
# "makine = HesapMakinesi()" nesnesini oluştur.
# makine.topla(18, 27) sonucunu "toplam" değişkeninde sakla ve
# print("Toplam:", toplam) ile ekrana yazdır.




# Görev 3:
# makine.dikdortgen_alani(7, 5) sonucunu değişkene atamadan doğrudan
# print("Dikdörtgenin alanı:", ...) içinde ekrana yazdır.




# Beklenen çıktı:
# Toplam: 45
# Dikdörtgenin alanı: 35


# ------------------------------------------------------------------------------
# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 7 - UYGULAMA 7.2: İki Sınav Notunun Ortalamasını Döndürme

Konu Anlatımı:
  Şimdi bir öğrencinin iki sınav notunu nesne üzerinde saklayıp, ortalamasını
  return ile geri döndüren bir metot yazacağız.

Ekranda Görülmesi Gereken Çıktı:
  Kerem ortalaması: 85.0
  Merve ortalaması: 80.0
"""

# Görev 1:
# "SinavOgrencisi" sınıfını tanımla.
# __init__(self, ad, not1, not2) metoduyla özellikleri kaydet.
# İçine "ortalama_hesapla(self)" metodunu yaz; (self.not1 + self.not2) / 2
# işleminin sonucunu return ile geri döndürsün.





# Görev 2:
# İki öğrenci nesnesi oluştur:
#   ogrenci1 = SinavOgrencisi("Kerem", 80, 90)
#   ogrenci2 = SinavOgrencisi("Merve", 75, 85)
# ogrenci1'in ortalamasını "ort" değişkenine kaydet ve
# print(ogrenci1.ad, "ortalaması:", ort) ile ekrana yazdır.
# ogrenci2'nin ortalamasını ise doğrudan print() içinde yazdır.





# Beklenen çıktı:
# Kerem ortalaması: 85.0
# Merve ortalaması: 80.0


# ==============================================================================
# BÖLÜM 8: BİR SINIFTAN BİRDEN FAZLA NESNE OLUŞTURMA
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 8: Her Nesne Kendi Özelliklerine Sahiptir

Konu Anlatımı:
  Aynı sınıftan istediğimiz kadar nesne oluşturabiliriz. Her nesne bellekte
  kendi bilgilerini bağımsız olarak tutar. Yani Ahmet nesnesinin puanını
  değiştirdiğimizde Ayşe veya Mehmet nesnelerinin puanı bundan etkilenmez!

  Günlük Hayattan Örnek:
    Sınıftaki tüm öğrenciler aynı okul kurallarına tabidir ama herkesin kendi
    notu ve sınıf bilgisi birbirinden bağımsızdır.

Ekranda Görülmesi Gereken Çıktı:
  Ahmet (7-A) - Puan: 85
  Ayşe (7-A) - Puan: 85
  Mehmet (7-B) - Puan: 60
"""

# Görev 1:
# "SinifOgrencisi" sınıfını tanımla:
#   - __init__(self, ad, sinif, puan) ile bilgileri kaydet.
#   - puan_artir(self, miktar) metodu self.puan'ı miktar kadar artırsın ve
#     yeni puanı return etsin.
#   - ozet(self) metodu f"{self.ad} ({self.sinif}) - Puan: {self.puan}"
#     metnini return etsin.





# Görev 2:
# Aynı sınıftan üç farklı öğrenci nesnesi oluştur:
#   ahmet = SinifOgrencisi("Ahmet", "7-A", 70)
#   ayse = SinifOgrencisi("Ayşe", "7-A", 85)
#   mehmet = SinifOgrencisi("Mehmet", "7-B", 60)




# Görev 3:
# Yalnızca "ahmet.puan_artir(15)" çağrısını yap.
# Ardından üç öğrencinin de ozet() sonucunu print() ile ekrana yazdır ve
# Ayşe ile Mehmet'in puanlarının değişmediğini gözlemle.




# Beklenen çıktı:
# Ahmet (7-A) - Puan: 85
# Ayşe (7-A) - Puan: 85
# Mehmet (7-B) - Puan: 60


# ==============================================================================
# BÖLÜM 9: SINIF DEĞİŞKENLERİ VE NESNE DEĞİŞKENLERİ
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 9: Ortak Bilgi (Sınıf Değişkeni) ve Kişisel Bilgi (Nesne Değişkeni)

Konu Anlatımı:
  Bir okuldaki bütün öğrencilerin "okul adı" aynıdır, ancak her öğrencinin
  "adı" ve "numarası" farklıdır. Python'da bu iki durumu şöyle ayırırız:
    - Sınıf Değişkeni: Doğrudan "class" bloğunun altında (metotların dışında)
      tanımlanır. O sınıftan üretilen TÜM nesneler tarafından ortak paylaşılır.
    - Nesne Değişkeni: __init__() içinde "self." ile tanımlanır. Her nesneye
      özeldir.

  Örnek Yazım (Sadece incele):
      class KutuphaneKitabi:
          kutuphane_adi = "Merkez Kütüphane"   # Sınıf değişkeni (ortak)

          def __init__(self, kitap_adi):
              self.kitap_adi = kitap_adi       # Nesne değişkeni (kişisel)

Ekranda Görülmesi Gereken Çıktı:
  Atatürk Ortaokulu | No: 201 | Ad: Ece
  Atatürk Ortaokulu | No: 202 | Ad: Can
  Cumhuriyet Ortaokulu | No: 201 | Ad: Ece
  Cumhuriyet Ortaokulu | No: 202 | Ad: Can
"""

# Görev 1:
# "OkulOgrencisi" sınıfını tanımla:
#   - Sınıf değişkeni olarak: okul_adi = "Atatürk Ortaokulu"
#   - __init__(self, ad, numara) ile nesne değişkenlerini tanımla.
#   - kimlik_bilgisi(self) metodu
#     f"{self.okul_adi} | No: {self.numara} | Ad: {self.ad}" metnini return etsin.





# Görev 2:
# "ogr1 = OkulOgrencisi('Ece', 201)" ve "ogr2 = OkulOgrencisi('Can', 202)"
# nesnelerini oluştur; ikisinin kimlik_bilgisi() sonucunu print() ile yazdır.




# Görev 3:
# Şimdi sınıf adını kullanarak ortak okul adını değiştir:
#   OkulOgrencisi.okul_adi = "Cumhuriyet Ortaokulu"
# Tekrar her iki öğrencinin kimlik_bilgisi() sonucunu print() ile yazdır ve
# ortak bilginin iki nesnede birden güncellendiğini gör!




# Beklenen çıktı:
# Atatürk Ortaokulu | No: 201 | Ad: Ece
# Atatürk Ortaokulu | No: 202 | Ad: Can
# Cumhuriyet Ortaokulu | No: 201 | Ad: Ece
# Cumhuriyet Ortaokulu | No: 202 | Ad: Can


# ==============================================================================
# BÖLÜM 10: LİSTELERİ NESNE ÖZELLİĞİ OLARAK KULLANMA
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 10: Nesne İçinde Liste Tutma (Öğrencinin Not Listesi)

Konu Anlatımı:
  Bir nesnenin özelliği yalnızca tek bir sayı veya metin olmak zorunda
  değildir; bir LİSTE de olabilir! Örneğin bir öğrencinin dönem boyunca
  aldığı tüm sınav notlarını "self.notlar = []" şeklinde bir listede
  tutabiliriz.

  Günlük Hayattan Örnek:
    Öğretmenin not defterinde her öğrencinin karşısında tek bir not yerine
    aldığı bütün sınav notlarının listesi bulunur.

Ekranda Görülmesi Gereken Çıktı:
  Defne notları: [80, 90, 100]
  Not toplamı: 270
  Not ortalaması: 90.0
"""

# Görev 1:
# "NotluOgrenci" sınıfını tanımla:
#   - __init__(self, ad) içinde "self.ad = ad" ve boş liste "self.notlar = []"
#     özelliklerini oluştur.
#   - not_ekle(self, yeni_not) metodu "self.notlar.append(yeni_not)" ile
#     listeye not eklesin ve güncel listeyi return etsin.
#   - not_toplami(self) metodu döngüyle (veya sum() ile) self.notlar'ın
#     toplamını hesaplayıp return etsin.
#   - not_ortalamasi(self) metodu liste boşsa 0, değilse toplam / len(self.notlar)
#     sonucunu return etsin.





# Görev 2:
# "ogrenci = NotluOgrenci('Defne')" nesnesini oluştur.
# not_ekle() metoduyla sırasıyla 80, 90 ve 100 notlarını ekle.




# Görev 3:
# Öğrencinin not listesini, not toplamını ve not ortalamasını metotları
# çağırarak print() ile ekrana yazdır.




# Beklenen çıktı:
# Defne notları: [80, 90, 100]
# Not toplamı: 270
# Not ortalaması: 90.0


# ==============================================================================
# BÖLÜM 11: BİR NESNEYİ BAŞKA BİR NESNEYE PARAMETRE OLARAK GÖNDERME
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 11: Nesnelerin Birbiriyle İletişim Kurması

Konu Anlatımı:
  Metotlara sayı veya metin gönderebildiğimiz gibi, başka bir NESNEyi de
  parametre olarak gönderebiliriz! Böylece iki nesne birbirinin özelliklerini
  karşılaştırabilir.

  Günlük Hayattan Örnek:
    İki arkadaş sınav sonuçlarını karşılaştırıyor: Yusuf kendi ortalamasıyla
    Beren'in ortalamasını kıyaslayarak hangisinin daha yüksek olduğunu söylüyor.

  Örnek Yazım (Sadece incele):
      def daha_uzun_mu(self, diger_kitap):
          return self.sayfa > diger_kitap.sayfa

Ekranda Görülmesi Gereken Çıktı:
  Beren daha yüksek ortalamaya sahip.
"""

# Görev 1:
# "YarismaciOgrenci" sınıfını tanımla:
#   - __init__(self, ad, ortalama) ile ad ve ortalama özelliklerini kaydet.
#   - karsilastir(self, diger_ogrenci) metodu self.ortalama ile
#     diger_ogrenci.ortalama değerlerini karşılaştırsın:
#       * self.ortalama > diger_ogrenci.ortalama ise
#         f"{self.ad} daha yüksek ortalamaya sahip." döndürsün.
#       * diger_ogrenci.ortalama > self.ortalama ise
#         f"{diger_ogrenci.ad} daha yüksek ortalamaya sahip." döndürsün.
#       * Eşitse "İki öğrencinin ortalaması eşittir." döndürsün.





# Görev 2:
# İki nesne oluştur:
#   ogr1 = YarismaciOgrenci("Yusuf", 88)
#   ogr2 = YarismaciOgrenci("Beren", 92)




# Görev 3:
# "print(ogr1.karsilastir(ogr2))" çağrısı ile ogr2 nesnesini ogr1'in metoduna
# parametre olarak gönder ve sonucu ekranda gör.




# Beklenen çıktı:
# Beren daha yüksek ortalamaya sahip.


# ==============================================================================
# BÖLÜM 12: KALITIM (INHERITANCE)
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 12: Üst Sınıf, Alt Sınıf ve super() Kavramı

Konu Anlatımı:
  Kalıtım, bir sınıfın başka bir sınıfın özelliklerini ve metotlarını miras
  almasıdır. Tıpkı canlılar dünyasında tüm hayvanların yemek yemesi ama kedi
  ve köpeklerin kendilerine özgü sesler çıkarması gibi!

  Temel Terimler:
    - Üst Sınıf (Parent Class): Ortak özellik ve metotları tutan ana sınıf
      (örneğin: Hayvan).
    - Alt Sınıf (Child Class): Üst sınıftan miras alan, kendi özel özellik
      ve metotlarını da ekleyebilen sınıf (örneğin: Kedi, Kopek).
    - Türetme Yazımı: class Kedi(Hayvan): -> Kedi, Hayvan'dan türetilir.
    - super(): Alt sınıfın __init__() metodu içinden üst sınıfın __init__()
      metodunu çağırmamızı sağlar: super().__init__(ad)

  Örnek Yazım (Sadece incele):
      class Tasit:
          def __init__(self, marka):
              self.marka = marka
          def hareket_et(self):
              return f"{self.marka} hareket ediyor."

      class Bisiklet(Tasit):
          def __init__(self, marka, vites):
              super().__init__(marka)
              self.vites = vites

Ekranda Görülmesi Gereken Çıktı:
  Pamuk yemek yiyor.
  Pamuk: Miyav!
  Karabaş yemek yiyor.
  Karabaş: Hav hav!
"""

# Görev 1 (Üst Sınıf - Parent Class):
# "Hayvan" sınıfını tanımla:
#   - __init__(self, ad) ile self.ad özelliğini tanımla.
#   - yemek_ye(self) metodu f"{self.ad} yemek yiyor." metnini return etsin.





# Görev 2 (Alt Sınıf 1 - Child Class):
# Hayvan sınıfından türetilen "Kedi(Hayvan)" sınıfını tanımla:
#   - __init__(self, ad, tuy_rengi) içinde super().__init__(ad) çağır ve
#     self.tuy_rengi = tuy_rengi özelliğini ekle.
#   - ses_cikar(self) metodu f"{self.ad}: Miyav!" metnini return etsin.





# Görev 3 (Alt Sınıf 2 - Child Class):
# Hayvan sınıfından türetilen "Kopek(Hayvan)" sınıfını tanımla:
#   - __init__(self, ad, irk) içinde super().__init__(ad) çağır ve
#     self.irk = irk özelliğini ekle.
#   - ses_cikar(self) metodu f"{self.ad}: Hav hav!" metnini return etsin.





# Görev 4:
# Nesneleri oluştur:
#   kedi = Kedi("Pamuk", "Beyaz")
#   kopek = Kopek("Karabaş", "Kangal")
# Her iki nesne için hem üst sınıftan gelen yemek_ye() metodunu hem de
# kendi ses_cikar() metotlarını çağırıp sonuçları print() ile ekrana yazdır.




# Beklenen çıktı:
# Pamuk yemek yiyor.
# Pamuk: Miyav!
# Karabaş yemek yiyor.
# Karabaş: Hav hav!


# ==============================================================================
# BÖLÜM 13: KAPSÜLLEME (ENCAPSULATION) KAVRAMINA GİRİŞ
# ==============================================================================

# Bu uygulamaya geçtiğinde önceki uygulamanın çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 13: Bilgileri Düzenli Koruma – Kapsülleme Kavramı

Konu Anlatımı:
  Günlük Hayattan Benzetme – Televizyon Kumandası:
    Televizyonu kullanırken içindeki kablolara ve devrelere dokunmayız;
    bunun yerine kumandadaki ses açma/kapama tuşlarını kullanırız. Kumanda,
    sesin 0'ın altına düşmesini veya 100'ü geçmesini kontrol altında tutar.
    İşte nesnenin içindeki verileri doğrudan değiştirmek yerine metotlar
    üzerinden kontrollü yönetmeye "kapsülleme" (encapsulation) denir.

  Python'da Alt Çizgi (_ ve __) Geleneği:
    - Tek alt çizgi (_ozellik): "Bu bilgi sınıf içi kullanım içindir, dışarıdan
      doğrudan değiştirme" anlamında bir uyarı işaretidir.
    - Çift alt çizgi (__ozellik): Python bu ismin dışarıdan yanlışlıkla
      değiştirilmesini zorlaştırmak için arka planda ismini gizler (name mangling).

  Önemli Doğru Bilgi:
    Python'da _ veya __ kullanımı tek başına mutlak bir güvenlik kilidi
    değildir; daha çok kodu yazanlara "bu veriye doğrudan dokunma, bunun için
    hazırlanan metotları kullan" mesajı veren koruyucu bir düzendir.

Ekranda Görülmesi Gereken Çıktı:
  Vestel TV ses seviyesi: 10
  25
  Vestel TV ses seviyesi: 0
"""

# Görev 1:
# "Televizyon" sınıfını tanımla:
#   - __init__(self, marka) içinde self.marka = marka ve
#     self.__ses = 10 özelliklerini tanımla.
#   - ses_artir(self, miktar) metodu self.__ses'i artırsın (en fazla 100 olsun)
#     ve güncel self.__ses değerini return etsin.
#   - ses_azalt(self, miktar) metodu self.__ses'i azaltsın (0'ın altına
#     düşerse 0 olsun) ve güncel self.__ses değerini return etsin.
#   - sesi_goster(self) metodu f"{self.marka} TV ses seviyesi: {self.__ses}"
#     metnini return etsin.





# Görev 2:
# "tv = Televizyon('Vestel')" nesnesini oluştur.
# 1) print(tv.sesi_goster()) ile başlangıç sesini gör.
# 2) print(tv.ses_artir(15)) ile sesin 25'e çıktığını ekranda gör.
# 3) tv.ses_azalt(30) çağrısını yap (0'ın altına düşmemeli) ve
#    print(tv.sesi_goster()) ile son ses seviyesini ekranda gör.




# Beklenen çıktı:
# Vestel TV ses seviyesi: 10
# 25
# Vestel TV ses seviyesi: 0
