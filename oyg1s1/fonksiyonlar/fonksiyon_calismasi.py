"""
================================================================================
PYTHON FONKSİYONLAR - 7. SINIF ÖĞRENCİ ÇALIŞMA DOSYASI
================================================================================

Merhaba! Bu çalışma dosyası, Python programlama dilinde "fonksiyonlar"
konusunu adım adım, kolaydan zora doğru öğrenmen için hazırlanmıştır.

BU DOSYADA NELER ÖĞRENECEKSİN?
  Bölüm 1  : Parametresiz Fonksiyonlar
  Bölüm 2  : Tek Parametreli Fonksiyonlar
  Bölüm 3  : İki Parametreli Fonksiyonlar
  Bölüm 4  : Varsayılan Parametre Değerleri
  Bölüm 5  : Geriye Değer Döndürmeyen Fonksiyonlar
  Bölüm 6  : Geriye Değer Döndüren Fonksiyonlar ve return
  Bölüm 7  : Pozisyonel ve İsimsel Fonksiyon Çağırma
  Bölüm 8  : Listeleri Parametre Olarak Kullanma
  Bölüm 9  : Sözlükleri (dict) Parametre Olarak Kullanma
  Bölüm 10 : Özyinelemeli (Recursive) Fonksiyonlar

NASIL ÇALIŞMALISIN?
  1. Her örneğin başındaki konu anlatımını dikkatlice oku.
  2. "# Görev ..." ile başlayan yönergeleri sırayla takip et ve altındaki
     boş satırlara kendi Python kodunu yaz.
  3. Fonksiyonu tanımladıktan sonra mutlaka onu çağır ve sonucunu
     ekranda gör.
  4. Dosyayı çalıştırıp ekrandaki sonucunu "# Beklenen çıktı:" kısmıyla
     karşılaştır.
  5. Yeni bir örneğe geçtiğinde, önceki örneğin çıktılarının terminalden
     temizlenmesi için o örneğin hemen üzerindeki "# ekrani_temizle()"
     satırının başındaki # işaretini kaldır (böylece ekranda sadece
     çalıştığın son örneğin çıktısını görürsün).
  6. Takıldığın yerde bir önceki örneğe veya konu anlatımına tekrar bak!
================================================================================
"""

import os


# --- BU HAZIR KISMA DOKUNMA ---
def ekrani_temizle():
    """Terminali temizler (Windows'ta 'cls', Ubuntu/Linux ve macOS'ta 'clear')."""
    os.system("cls" if os.name == "nt" else "clear")


# ==============================================================================
# BÖLÜM 1: PARAMETRESİZ FONKSİYONLAR
# ==============================================================================

ekrani_temizle()

"""
BÖLÜM 1 - ÖRNEK 1.1: Okul Karşılama Mesajı

Ne Öğreneceksin:
  Fonksiyon kavramını, "def" anahtar kelimesiyle parametresiz bir fonksiyon
  tanımlamayı ve bu fonksiyonu çağırmayı öğreneceksin.

Konu Anlatımı:
  Fonksiyon, belirli bir işi yapmak için bir araya getirilmiş kod grubudur.
  Günlük hayattaki bir televizyon kumandasının tuşlarına veya bir yemek
  tarifine benzetebilirsin: "Aç" tuşuna bastığında televizyon her seferinde
  aynı işi yapar. Kodlarını bir kez fonksiyon olarak tanımlarsın, sonra
  istediğin kadar çağırıp çalıştırabilirsin.

  Python'da fonksiyon oluşturmak için "def" (İngilizce "define" = tanımlamak)
  anahtar kelimesi kullanılır. Parantezler "()" fonksiyonun dışarıdan bilgi
  almadığını (parametresiz olduğunu) gösterir, ":" ise fonksiyon gövdesinin
  başladığını belirtir. Fonksiyonun içindeki satırlar 4 boşluk içeriden
  yazılır (girinti).

  Örnek Yazım (Sadece incele):
      def zil_cal():
          print("Zil çaldı!")
          print("Ders başlıyor.")

      zil_cal()   # Fonksiyonu çağırmak için adını ve () işaretini yazarız.

Ekranda Görülmesi Gereken Çıktı:
  Python dersine hoş geldin!
  Bugün fonksiyonları öğreniyoruz.
"""

# Görev 1:
# Parametre almayan "hos_geldin" isimli bir fonksiyon tanımla.
# Bu fonksiyon çalıştığında print() kullanarak ekrana alt alta şu iki cümleyi yazdırsın:
#   Python dersine hoş geldin!
#   Bugün fonksiyonları öğreniyoruz.

def hos_geldin():
    print("Python dersine hoş geldin!")
    print("Bugün fonksiyonları öğreniyoruz.")



# Görev 2:
# Tanımladığın "hos_geldin" fonksiyonunu çağır (parantezleri unutma) ve
# print() çıktısını terminalde gör.
hos_geldin()



# Beklenen çıktı:
# Python dersine hoş geldin!
# Bugün fonksiyonları öğreniyoruz.


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
ekrani_temizle()

"""
BÖLÜM 1 - ÖRNEK 1.2: Kendi Tanıtım Fonksiyonun

Ne Öğreneceksin:
  Kendi parametresiz fonksiyonunu sıfırdan tasarlamayı ve bir fonksiyonu
  birden fazla kez çağırabilmeyi öğreneceksin.

Konu Anlatımı:
  Bir fonksiyonu bir kez tanımladıktan sonra programın farklı yerlerinde
  tekrar tekrar çağırabilirsin. Aynı satırları yeniden yazmana gerek kalmaz.

Ekranda Görülmesi Gereken Çıktı:
  Adın, sınıfın ve sevdiğin bir ders/hobi bilgisini içeren 3 satırlık mesaj.
"""

# Görev 1:
# Parametre almayan "kendini_tanit" isimli kendi fonksiyonunu tanımla.
# Fonksiyonun içinde 3 ayrı print() satırı ile:
#   1. satırda adını (örneğin: "Adım: Ali")
#   2. satırda sınıfını (örneğin: "Sınıfım: 7-A")
#   3. satırda en sevdiğin dersi veya hobini (örneğin: "Sevdiğim ders: Bilişim")
# ekrana yazdır.
def kendini_tanit():
    print("Adım:Ali")
    print("Sınıfım:7-A")
    print("Sevdiğim ders: Bilişim")




# Görev 2:
# "kendini_tanit" fonksiyonunu çağırarak sonucu ekranda gör.

kendini_tanit()


# Beklenen çıktı (örnek):
# Adım: Ali
# Sınıfım: 7-A
# Sevdiğim ders: Bilişim


# ==============================================================================
# BÖLÜM 2: TEK PARAMETRELİ FONKSİYONLAR
# ==============================================================================

# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
ekrani_temizle()

"""
BÖLÜM 2 - ÖRNEK 2.1: Sayının İki Katını Bulma

Ne Öğreneceksin:
  Parametrenin ne olduğunu, tek parametreli fonksiyon tanımlamayı ve
  fonksiyona dışarıdan değer göndererek çağırmayı öğreneceksin.

Konu Anlatımı:
  Parametre, fonksiyonun işini yapabilmek için dışarıdan aldığı bilgidir.
  Bunu bir meyve sıkacağına benzetebilirsin: Makinenin içine portakal
  atmazsan meyve suyu üretemez. Makineye attığın meyve "parametre"dir!
  Elma atarsan elma suyu, portakal atarsan portakal suyu alırsın.

  Parametreyi fonksiyon adından sonraki parantezin içine yazarız. Fonksiyonu
  çağırırken de parantez içine göndermek istediğimiz değeri yazarız.

  Örnek Yazım (Sadece incele):
      def selamla(isim):
          print("Merhaba", isim)

      selamla("Deniz")   # Ekrana "Merhaba Deniz" yazar.

Ekranda Görülmesi Gereken Çıktı:
  14
  30
"""

# Görev 1:
# "sayi" adında tek bir parametre alan "iki_katini_bul" isimli fonksiyonu tanımla.
# Fonksiyon, gönderilen sayının 2 katını (sayi * 2) print() ile ekrana yazdırsın.
def iki_katini_al(sayi):
    print(sayi*2)




# Görev 2:
# "iki_katini_bul" fonksiyonunu önce 7 değeri ile, sonra da 15 değeri ile çağır.
# Her iki sonucun da ekranda göründüğünü kontrol et.
iki_katini_al(7)
iki_katini_al(15)



# Beklenen çıktı:
# 14
# 30


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 2 - ÖRNEK 2.2: Sayının Karesini Hesaplama

Ne Öğreneceksin:
  Bir sayının karesini hesaplayan tek parametreli fonksiyon yazmayı ve
  farklı sayılarla test etmeyi öğreneceksin.

Konu Anlatımı:
  Bir sayının karesi, o sayının kendisiyle çarpılmasıdır. Python'da bir
  sayının karesini "sayi * sayi" veya "sayi ** 2" şeklinde hesaplayabilirsin.

Ekranda Görülmesi Gereken Çıktı:
  16
  81
"""

# Görev 1:
# "sayi" parametresi alan "kare_hesapla" isimli bir fonksiyon tanımla.
# Fonksiyon, kendisine gönderilen sayının karesini hesaplayıp print() ile
# ekrana yazdırsın.





# Görev 2:
# Fonksiyonu önce 4 değeri ile, ardından 9 değeri ile çağır ve sonuçları
# ekranda gör.




# Beklenen çıktı:
# 16
# 81


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 2 - ÖRNEK 2.3: 10 Yıl Sonraki Yaşını Hesaplama

Ne Öğreneceksin:
  Günlük yaşamdan bir yaş problemini tek parametreli fonksiyon haline
  getirmeyi öğreneceksin.

Konu Anlatımı:
  Fonksiyon içinde sadece sayı yazdırmak zorunda değiliz; açıklayıcı bir
  metinle birlikte sonucu da ekrana yazdırabiliriz. Örneğin:
  print("Sonuç:", deger)

Ekranda Görülmesi Gereken Çıktı:
  10 yıl sonraki yaşın: 23
"""

# Görev 1:
# "yas" adında tek parametre alan "on_yil_sonra" isimli bir fonksiyon tanımla.
# Fonksiyon, gelen yaşın üzerine 10 eklesin ve print() ile şu biçimde yazdırsın:
#   "10 yıl sonraki yaşın:", yas + 10





# Görev 2:
# "on_yil_sonra" fonksiyonunu 13 değeriyle çağır. (İstersen kendi yaşınla da
# ekstra bir deneme yapabilirsin.)




# Beklenen çıktı:
# 10 yıl sonraki yaşın: 23


# ==============================================================================
# BÖLÜM 3: İKİ PARAMETRELİ FONKSİYONLAR
# ==============================================================================

# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 3 - ÖRNEK 3.1: İki Sayıyı Toplama

Ne Öğreneceksin:
  Bir fonksiyonun birden fazla parametre alabileceğini ve virgül ile
  ayrılan iki parametreli fonksiyonların nasıl çağrıldığını öğreneceksin.

Konu Anlatımı:
  Bazı işler için tek bilgi yetmez. Örneğin iki sayının toplamını bulmak için
  fonksiyonun iki sayıya ihtiyacı vardır. Birden fazla parametre yazarken
  parantez içinde aralarına virgül (",") koyarız. Fonksiyonu çağırırken de
  değerleri aynı şekilde virgülle ayırarak göndeririz.

  Örnek Yazım (Sadece incele):
      def fark_bul(a, b):
          print(a - b)

      fark_bul(10, 3)   # Ekrana 7 yazar.

Ekranda Görülmesi Gereken Çıktı:
  40
  145
"""

# Görev 1:
# "sayi1" ve "sayi2" adında iki parametre alan "topla_yazdir" isimli
# fonksiyonu tanımla. Fonksiyon bu iki sayıyı toplayıp print() ile ekrana yazdırsın.





# Görev 2:
# Fonksiyonu önce (15, 25) değerleriyle, sonra (100, 45) değerleriyle çağır.




# Beklenen çıktı:
# 40
# 145


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 3 - ÖRNEK 3.2: Dikdörtgenin Alanını Hesaplama

Ne Öğreneceksin:
  Matematik dersindeki alan hesaplamasını iki parametreli bir fonksiyonla
  kodlamayı öğreneceksin.

Konu Anlatımı:
  Bir dikdörtgenin alanı "kısa kenar x uzun kenar" formülüyle bulunur.
  Parametrelere yaptıkları işi anlatan anlaşılır Türkçe isimler vermek
  (örneğin "kisa_kenar" ve "uzun_kenar") kodun okunmasını çok kolaylaştırır.

Ekranda Görülmesi Gereken Çıktı:
  Dikdörtgenin alanı: 40
"""

# Görev 1:
# "kisa_kenar" ve "uzun_kenar" parametrelerini alan "dikdortgen_alani" isimli
# fonksiyonu tanımla. Fonksiyon alanı hesaplayıp print() ile
# "Dikdörtgenin alanı:" metninin yanında ekrana yazdırsın.





# Görev 2:
# Fonksiyonu kısa kenarı 5, uzun kenarı 8 olacak şekilde çağır.




# Beklenen çıktı:
# Dikdörtgenin alanı: 40


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 3 - ÖRNEK 3.3: İki Sayıyı Karşılaştırma

Ne Öğreneceksin:
  İki parametreli bir fonksiyon içinde koşul ifadelerini (if / elif / else)
  kullanarak karar vermeyi öğreneceksin.

Konu Anlatımı:
  Fonksiyonların içinde daha önce öğrendiğin if, elif ve else yapılarını da
  kullanabilirsin. İki sayıyı karşılaştırırken üç durum vardır:
    1) İlk sayı ikinci sayıdan büyüktür (sayi1 > sayi2)
    2) İkinci sayı ilk sayıdan büyüktür (sayi2 > sayi1)
    3) İki sayı birbirine eşittir (else)

Ekranda Görülmesi Gereken Çıktı:
  Büyük sayı: 18
  Büyük sayı: 20
  İki sayı eşittir.
"""

# Görev 1:
# "sayi1" ve "sayi2" parametrelerini alan "buyuk_olani_bul" isimli fonksiyonu tanımla.
# Fonksiyon if / elif / else kullanarak büyük olan sayıyı
# "Büyük sayı:", ... biçiminde yazdırsın; iki sayı eşitse
# "İki sayı eşittir." mesajını ekrana yazdırsın.

def buyuk_olani_bul(sayi1,sayi2):
  if sayi1>sayi2:
      print("Büyük sayı:",sayi1)
  elif sayi2>sayi1:
      print("Büyük sayı:",sayi2)
  else:
      print("İki sayı eşittir.")      




# Görev 2:
# Fonksiyonu sırasıyla şu üç çift değerle çağır:
#   (18, 12), (7, 20) ve (10, 10)
buyuk_olani_bul(18,12)





# Beklenen çıktı:
# Büyük sayı: 18
# Büyük sayı: 20
# İki sayı eşittir.


# ==============================================================================
# BÖLÜM 4: VARSAYILAN PARAMETRE DEĞERLERİ
# ==============================================================================

# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 4 - ÖRNEK 4.1: Kişisel Selamlama Mesajı

Ne Öğreneceksin:
  Bir parametreye varsayılan (standart) değer atamayı, parametre gönderildiğinde
  ve gönderilmediğinde fonksiyonun nasıl davrandığını öğreneceksin.

Konu Anlatımı:
  Okul kantininden çay istediğini düşün: Eğer "2 şekerli olsun" dersen çaycı
  2 şeker koyar. Ama hiçbir şey söylemezsen standart olarak 1 şekerli çay verir.
  İşte bu "hiçbir şey söylenmediğinde kullanılan değer"e varsayılan parametre
  değeri denir.

  Fonksiyon tanımlarken parametrenin yanına "=" koyarak varsayılan değer
  veririz. Çağırırken o parametre için değer gönderirsek bizim gönderdiğimiz
  değer kullanılır; göndermezsek varsayılan değer devreye girer.

  Örnek Yazım (Sadece incele):
      def cay_hazirla(seker=1):
          print(seker, "şekerli çay hazır!")

      cay_hazirla()    # Değer gönderilmedi -> "1 şekerli çay hazır!"
      cay_hazirla(2)   # Değer gönderildi  -> "2 şekerli çay hazır!"

Ekranda Görülmesi Gereken Çıktı:
  Merhaba Öğrenci
  Merhaba Zeynep
"""

# Görev 1:
# "isim" parametresinin varsayılan değeri "Öğrenci" olacak şekilde
# "selam_ver" isimli bir fonksiyon tanımla.
# Fonksiyon print() ile ekrana "Merhaba", isim yazdırsın.




# Görev 2:
# "selam_ver" fonksiyonunu içine hiç değer yazmadan (parametresiz gibi) çağır.




# Görev 3:
# "selam_ver" fonksiyonunu bu kez "Zeynep" değerini göndererek çağır.




# Beklenen çıktı:
# Merhaba Öğrenci
# Merhaba Zeynep


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 4 - ÖRNEK 4.2: Kırtasiye Alışveriş Tutarı

Ne Öğreneceksin:
  Zorunlu bir parametre ile varsayılan değerli bir parametreyi aynı fonksiyonda
  birlikte kullanmayı öğreneceksin.

Konu Anlatımı:
  Bir fonksiyonda hem normal parametre hem de varsayılan değerli parametre
  olabilir. Önemli bir kural vardır: Varsayılan değeri olan parametreler her
  zaman en sona yazılır!

  Örneğin kırtasiyeden kalem alırken kalemin fiyatını söylemek zorunludur, ama
  kaç adet alacağını söylemezsen varsayılan olarak 1 adet hesaplanır.

Ekranda Görülmesi Gereken Çıktı:
  Toplam tutar: 20 TL
  Toplam tutar: 80 TL
"""

# Görev 1:
# İlk parametresi "birim_fiyat" (varsayılan değeri yok), ikinci parametresi
# "adet=1" olan "tutar_hesapla" isimli fonksiyonu tanımla.
# Fonksiyon birim_fiyat * adet işlemini hesaplayıp print() ile
# "Toplam tutar:", ..., "TL" biçiminde ekrana yazdırsın.





# Görev 2:
# Fonksiyonu sadece 20 değerini göndererek çağır (adet varsayılan 1 olsun).




# Görev 3:
# Fonksiyonu 20 ve 4 değerleriyle çağır (4 adet için tutarı gör).




# Beklenen çıktı:
# Toplam tutar: 20 TL
# Toplam tutar: 80 TL


# ==============================================================================
# BÖLÜM 5: GERİYE DEĞER DÖNDÜRMEYEN FONKSİYONLAR
# ==============================================================================

# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 5 - ÖRNEK 5.1: Çarpım Tablosu Yazdırma

Ne Öğreneceksin:
  Yalnızca bir işlem yapıp ekrana print() ile çıktı veren, geriye değer
  döndürmeyen fonksiyonların nasıl çalıştığını kavrayacaksın.

Konu Anlatımı:
  Şimdiye kadar yazdığımız tüm fonksiyonlar, işini yapıp sonucu doğrudan
  print() ile ekrana yazdırıyordu. Bu tür fonksiyonlara "geriye değer
  döndürmeyen fonksiyonlar" denir.

  Bunu hoparlörle anons yapmaya benzetebilirsin: Anonsu duyarsın (ekranda
  yazıyı görürsün) ama eline kullanabileceğin yazılı bir kağıt verilmez.
  Yani sonucu başka bir matematik işleminde saklayıp kullanamazsın; sadece
  ekranda görmüş olursun.

Ekranda Görülmesi Gereken Çıktı:
  3 x 1 = 3
  3 x 2 = 6
  3 x 3 = 9
  3 x 4 = 12
  3 x 5 = 15
"""

# Görev 1:
# "sayi" parametresi alan "carpim_yazdir" isimli bir fonksiyon tanımla.
# Fonksiyon içinde "for i in range(1, 6):" döngüsü kurarak
# print(sayi, "x", i, "=", sayi * i) şeklinde 1'den 5'e kadar çarpımları yazdır.





# Görev 2:
# "carpim_yazdir" fonksiyonunu 3 değeri ile çağır ve ekrandaki çıktıyı incele.




# Beklenen çıktı:
# 3 x 1 = 3
# 3 x 2 = 6
# 3 x 3 = 9
# 3 x 4 = 12
# 3 x 5 = 15


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 5 - ÖRNEK 5.2: Ekrana Yazdırma ile Değer Döndürmeme Farkı (None)

Ne Öğreneceksin:
  Sadece print() kullanan bir fonksiyonun sonucunu bir değişkene atamaya
  çalıştığında Python'un neden "None" (boş/yok) verdiğini göreceksin.

Konu Anlatımı:
  Eğer bir fonksiyonun içinde sonucu geri gönderen özel bir komut yoksa,
  fonksiyon çağrısının değeri "None" (hiçbir şey yok) olur. Fonksiyon kendi
  içindeki print() ile ekrana sayıyı yazar ama çağrıldığı yere değer bırakmaz.

Ekranda Görülmesi Gereken Çıktı:
  10
  Değişkendeki değer: None
"""

# Görev 1:
# "a" ve "b" parametrelerini alan "ekrana_topla" isimli bir fonksiyon tanımla.
# Fonksiyon sadece print(a + b) işlemini yapsın.





# Görev 2:
# "sonuc = ekrana_topla(6, 4)" satırını yazarak fonksiyonun sonucunu bir
# değişkene kaydetmeyi dene. Ardından print("Değişkendeki değer:", sonuc)
# satırıyla değişkende ne olduğunu ekrana yazdır.




# Beklenen çıktı:
# 10
# Değişkendeki değer: None


# ==============================================================================
# BÖLÜM 6: GERİYE DEĞER DÖNDÜREN FONKSİYONLAR VE return
# ==============================================================================

# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 6 - ÖRNEK 6.1: İki Sayının Toplamını Döndürme (return)

Ne Öğreneceksin:
  "return" komutunun ne işe yaradığını, print() ile return arasındaki farkı,
  döndürülen değeri değişkene atamayı ve doğrudan print() içinde kullanmayı
  öğreneceksin.

Konu Anlatımı:
  Bölüm 5'te gördüğün gibi, sadece print() kullanan fonksiyonların sonucunu
  değişkende saklayamıyorduk ("None" çıkıyordu). İşte bu sorunu "return"
  (Türkçesi: "geri döndür") komutu çözer!

  "return", fonksiyonun hesapladığı sonucu çağrıldığı yere bir not kağıdı gibi
  geri teslim eder. Artık bu sonucu:
    1) Bir değişkende saklayabilirsin: sonuc = hesapla(5)
    2) Başka bir işlemde kullanabilirsin: sonuc * 2
    3) Doğrudan print() içinde yazdırabilirsin: print(hesapla(5))

  Önemli Fark (print vs return):
    - print(...)  -> Sonucu sadece ekrana yazar, geri vermez.
    - return ...  -> Sonucu çağrıldığı yere geri verir (ekrana yazmaz;
                     ekranda görmek için çağırırken print() kullanırız).

  Örnek Yazım (Sadece incele):
      def carp(x, y):
          return x * y

      sonuc = carp(4, 5)   # carp(4, 5) geri 20 döndürdü ve sonuc = 20 oldu.
      print(sonuc)         # Ekrana 20 yazar.
      print(carp(3, 6))    # Doğrudan print() içinde de kullanılabilir -> 18

Ekranda Görülmesi Gereken Çıktı:
  40
  20
"""

# Görev 1:
# "sayi1" ve "sayi2" parametrelerini alan "topla" isimli fonksiyonu tanımla.
# Fonksiyon bu iki sayının toplamını ekrana yazdırmak yerine "return" ile
# geriye döndürsün.





# Görev 2:
# Fonksiyonu 15 ve 25 değerleriyle çağır, döndürdüğü sonucu "sonuc" isimli
# değişkene ata ve print(sonuc) ile ekrana yazdır.




# Görev 3:
# Fonksiyonu 8 ve 12 değerleriyle çağır; bu kez değişkene atamadan doğrudan
# print(...) içine yazarak sonucu ekranda gör.




# Beklenen çıktı:
# 40
# 20


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 6 - ÖRNEK 6.2: Haftalık ve Aylık Harçlık Hesaplama

Ne Öğreneceksin:
  Bir fonksiyondan return ile aldığın değeri bir değişkende saklayıp
  yeni bir matematik işleminde tekrar kullanmayı öğreneceksin.

Konu Anlatımı:
  "return" kullanmanın en büyük gücü, dönen sonucu yeni hesaplamalarda
  kullanabilmektir. Günlük harçlıktan haftalık harçlığı return ile alıp,
  sonra o değeri 4 ile çarparak aylık (4 haftalık) harçlığı bulabiliriz!

Ekranda Görülmesi Gereken Çıktı:
  1 haftalık harçlık: 350
  4 haftalık harçlık: 1400
"""

# Görev 1:
# "gunluk_harclik" parametresi alan "haftalik_harclik" fonksiyonunu tanımla.
# Fonksiyon gunluk_harclik * 7 sonucunu return ile geriye döndürsün.





# Görev 2:
# Fonksiyonu 50 değeriyle çağır ve dönen değeri "bir_hafta" değişkenine kaydet.
# Ardından print("1 haftalık harçlık:", bir_hafta) yazarak ekranda gör.




# Görev 3:
# "bir_hafta" değişkenini 4 ile çarparak 4 haftalık harçlığı hesapla ve
# print("4 haftalık harçlık:", bir_hafta * 4) ile ekrana yazdır.




# Beklenen çıktı:
# 1 haftalık harçlık: 350
# 4 haftalık harçlık: 1400


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 6 - ÖRNEK 6.3: İki Sınav Notunun Ortalaması

Ne Öğreneceksin:
  Ondalıklı sonuç döndüren bir fonksiyon yazmayı ve döndürülen değeri
  hem değişkene atayarak hem de doğrudan print() ile yazdırmayı pekiştireceksin.

Konu Anlatımı:
  İki sayının ortalamasını bulmak için sayıları toplayıp 2'ye böleriz.
  İşlem önceliği için toplamayı parantez içine almayı unutma:
  (not1 + not2) / 2

Ekranda Görülmesi Gereken Çıktı:
  Not ortalaması: 85.0
  85.0
"""

# Görev 1:
# "not1" ve "not2" parametrelerini alan "ortalama_hesapla" isimli fonksiyonu
# tanımla. Fonksiyon iki notun ortalamasını return ile geriye döndürsün.





# Görev 2:
# Fonksiyonu 80 ve 90 değerleriyle çağırıp sonucu "ort" değişkenine ata ve
# print("Not ortalaması:", ort) ile ekrana yazdır.




# Görev 3:
# Fonksiyonu 70 ve 100 değerleriyle çağırıp sonucunu doğrudan print() içinde
# ekrana yazdır.




# Beklenen çıktı:
# Not ortalaması: 85.0
# 85.0


# ==============================================================================
# BÖLÜM 7: POZİSYONEL VE İSİMSEL FONKSİYON ÇAĞIRMA
# ==============================================================================

# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 7 - ÖRNEK 7.1: Sıranın Önemi – Çıkarma İşlemi

Ne Öğreneceksin:
  Pozisyonel (sıralı) çağırma ile isimsel (keyword) çağırmanın farkını ve
  parametre sırasının sonucu nasıl değiştirebildiğini öğreneceksin.

Konu Anlatımı:
  1) Pozisyonel Çağırma: Fonksiyona değer gönderirken isim belirtmezsek,
     Python değerleri yazıldıkları sıraya (pozisyona) göre parametrelere
     yerleştirir. Bu yüzden sıra çok önemlidir! Örneğin 20 - 5 ile 5 - 20
     aynı sonucu vermez.
  2) İsimsel (Keyword) Çağırma: Fonksiyonu çağırırken "parametre_adi=deger"
     şeklinde parametrelerin adını açıkça yazabiliriz. İsimleri yazdığımız
     için sırayı değiştirsek bile Python hangi değerin nereye gideceğini bilir!

  Örnek Yazım (Sadece incele):
      def bol(bolunen, bolen):
          return bolunen / bolen

      print(bol(10, 2))                  # Pozisyonel -> 5.0
      print(bol(bolen=2, bolunen=10))    # İsimsel (sıra farklı!) -> 5.0

Ekranda Görülmesi Gereken Çıktı:
  15
  -15
  15
"""

# Görev 1:
# "ilk_sayi" ve "ikinci_sayi" parametrelerini alan "cikar" isimli bir
# fonksiyon tanımla. Fonksiyon ilk_sayi - ikinci_sayi sonucunu return etsin.





# Görev 2 (Pozisyonel Çağırma):
# Fonksiyonu sırasıyla (20, 5) ve (5, 20) pozisyonel değerleriyle çağırıp
# sonuçlarını print() ile ekrana yazdır. Sıranın sonucu nasıl değiştirdiğini gör.




# Görev 3 (İsimsel Çağırma):
# Aynı fonksiyonu bu kez parametre isimlerini yazarak ama sırasını değiştirerek
# çağır: ikinci_sayi=5, ilk_sayi=20 olsun. Sonucu print() ile ekrana yazdır.




# Beklenen çıktı:
# 15
# -15
# 15


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 7 - ÖRNEK 7.2: Öğrenci Kartı Oluşturma (Karşılaştırma)

Ne Öğreneceksin:
  Üç parametreli bir fonksiyonda pozisyonel ve isimsel çağırma yöntemlerini
  karşılaştırarak aynı çıktıyı elde etmeyi öğreneceksin.

Konu Anlatımı:
  Çok parametreli fonksiyonlarda bazen parametrelerin sırasını karıştırmak
  kolaydır. İsimsel çağırma kullandığında hem sırayı düşünmek zorunda
  kalmazsın hem de kodu okuyan kişi hangi bilginin ne olduğunu hemen anlar.

  İpucu: Metin birleştirirken "f-string" kullanabilirsin:
  f"Ad: {ad} - Sınıf: {sinif} - No: {numara}"

Ekranda Görülmesi Gereken Çıktı:
  Ad: Elif - Sınıf: 7-B - No: 142
  Ad: Elif - Sınıf: 7-B - No: 142
"""

# Görev 1:
# "ad", "sinif" ve "numara" parametrelerini alan "ogrenci_karti" isimli
# fonksiyonu tanımla. Fonksiyon şu biçimde bir metni return etsin:
#   f"Ad: {ad} - Sınıf: {sinif} - No: {numara}"





# Görev 2 (Pozisyonel Çağırma):
# Fonksiyonu sırasıyla "Elif", "7-B", 142 değerleriyle pozisyonel olarak çağır
# ve sonucu print() ile ekrana yazdır.




# Görev 3 (İsimsel Çağırma):
# Aynı fonksiyonu bu kez numara=142, ad="Elif", sinif="7-B" sırasıyla
# (isimsel olarak) çağır ve sonucu print() ile ekrana yazdır.




# Beklenen çıktı:
# Ad: Elif - Sınıf: 7-B - No: 142
# Ad: Elif - Sınıf: 7-B - No: 142


# ==============================================================================
# BÖLÜM 8: LİSTELERİ PARAMETRE OLARAK KULLANMA
# ==============================================================================

# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 8 - ÖRNEK 8.1: Liste Elemanlarını Ekrana Yazdırma

Ne Öğreneceksin:
  Bir Python listesini fonksiyona parametre olarak göndermeyi ve fonksiyon
  içinde "for" döngüsü ile liste elemanlarını yazdırmayı öğreneceksin.

Konu Anlatımı:
  Fonksiyonlara sadece tek tek sayılar veya metinler değil, içinde birden
  fazla veri tutan listeler de parametre olarak gönderilebilir! Fonksiyonun
  içinde "for eleman in liste:" döngüsü kurarak listenin tüm elemanlarını
  sırayla işleyebilirsin.

  Örnek Yazım (Sadece incele):
      def meyveleri_goster(meyve_listesi):
          for meyve in meyve_listesi:
              print("-", meyve)

      sepet = ["Elma", "Armut"]
      meyveleri_goster(sepet)

Ekranda Görülmesi Gereken Çıktı:
  Matematik
  Fen Bilimleri
  Bilişim
  Türkçe
"""

# Görev 1:
# "ders_listesi" adında bir liste parametresi alan "dersleri_yazdir" isimli
# fonksiyonu tanımla. Fonksiyon bir for döngüsü kullanarak listedeki her dersi
# alt alta print() ile ekrana yazdırsın.





# Görev 2:
# "dersler" adında şu listeyi oluştur:
#   ["Matematik", "Fen Bilimleri", "Bilişim", "Türkçe"]
# Ardından "dersleri_yazdir(dersler)" çağrısını yaparak dersleri ekranda gör.




# Beklenen çıktı:
# Matematik
# Fen Bilimleri
# Bilişim
# Türkçe


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 8 - ÖRNEK 8.2: Listedeki Sayıların Toplamını Bulma

Ne Öğreneceksin:
  Parametre olarak gelen bir sayı listesindeki tüm elemanları toplayıp
  sonucu return ile döndüren bir fonksiyon yazmayı öğreneceksin.

Konu Anlatımı:
  Bir listedeki sayıların toplamını bulmak için fonksiyonun içinde başlangıç
  değeri 0 olan bir "toplam = 0" değişkeni oluştururuz. Döngüde her sayıyı
  bu değişkenin üzerine ekleriz (toplam = toplam + sayi). Döngü bittikten
  sonra "return toplam" diyerek sonucu geri döndürürüz.

Ekranda Görülmesi Gereken Çıktı:
  100
"""

# Görev 1:
# "sayilar" adında bir liste parametresi alan "liste_toplami" isimli fonksiyonu
# tanımla. Fonksiyon listedeki tüm sayıların toplamını hesaplayıp return etsin.





# Görev 2:
# "puanlar" adında [10, 25, 15, 30, 20] listesini oluştur.
# "liste_toplami(puanlar)" fonksiyonunu çağır ve döndürdüğü sonucu print()
# ile ekrana yazdır.




# Beklenen çıktı:
# 100


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 8 - ÖRNEK 8.3: Listedeki En Büyük Sayıyı Bulma

Ne Öğreneceksin:
  Parametre olarak gönderilen bir listedeki en büyük sayıyı döngü ve koşul
  kullanarak bulan bir fonksiyon yazmayı öğreneceksin.

Konu Anlatımı:
  Listedeki en büyük sayıyı bulmak için şu yöntemi kullanabiliriz:
    1) Listenin ilk elemanını şimdilik en büyük kabul et: en_buyuk = sayilar[0]
    2) Döngüyle listedeki her sayıya tek tek bak.
    3) Eğer baktığın sayı en_buyuk'ten büyükse (sayi > en_buyuk), yeni
       en_buyuk o sayı olsun (en_buyuk = sayi).
    4) Döngü bitince en_buyuk değerini return et.

Ekranda Görülmesi Gereken Çıktı:
  En yüksek not: 92
"""

# Görev 1:
# "sayilar" listesini parametre olarak alan "en_buyuk_bul" isimli fonksiyonu
# tanımla. Fonksiyon yukarıdaki adımları izleyerek en büyük sayıyı return etsin.





# Görev 2:
# "notlar" adında [65, 92, 78, 85, 70] listesini oluştur.
# Fonksiyonu bu listeyle çağır, dönen sonucu bir değişkene kaydet veya doğrudan
# print("En yüksek not:", ...) ile ekrana yazdır.




# Beklenen çıktı:
# En yüksek not: 92


# ==============================================================================
# BÖLÜM 9: SÖZLÜKLERİ (dict) PARAMETRE OLARAK KULLANMA
# ==============================================================================

# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 9 - ÖRNEK 9.1: Öğrenci Bilgilerini Ekrana Yazdırma

Ne Öğreneceksin:
  Sözlük (dict) yapısını hatırlayacak ve bir öğrenciye ait bilgileri içeren
  sözlüğü fonksiyona parametre olarak göndermeyi öğreneceksin.

Konu Anlatımı:
  Kısa Hatırlatma: Python'da sözlükler (dict), verileri "anahtar: değer"
  çiftleri halinde süslü parantez "{ }" içinde saklar. Bir bilgiye ulaşmak
  için köşeli parantez içinde anahtar adını yazarız:
      kitap = {"ad": "Küçük Prens", "sayfa": 112}
      print(kitap["ad"])   # Ekrana "Küçük Prens" yazar.

  Listeler gibi sözlükleri de fonksiyonlara parametre olarak gönderebiliriz.
  Böylece bir öğrenciye ait ad, yaş, sınıf gibi birden çok bilgiyi tek bir
  parametreyle fonksiyona kolayca aktarabiliriz!

Ekranda Görülmesi Gereken Çıktı:
  Adı: Kerem
  Yaşı: 13
  Sınıfı: 7-A
"""

# Görev 1:
# "ogrenci" adında bir sözlük parametresi alan "ogrenci_bilgi_yazdir" isimli
# fonksiyonu tanımla. Fonksiyon sözlükteki "ad", "yas" ve "sinif" anahtarlarını
# kullanarak 3 ayrı print() satırıyla ekrana şu bilgileri yazdırsın:
#   "Adı:", ogrenci["ad"]
#   "Yaşı:", ogrenci["yas"]
#   "Sınıfı:", ogrenci["sinif"]





# Görev 2:
# "ogrenci1" adında {"ad": "Kerem", "yas": 13, "sinif": "7-A"} sözlüğünü
# oluştur ve "ogrenci_bilgi_yazdir(ogrenci1)" çağrısını yap.




# Beklenen çıktı:
# Adı: Kerem
# Yaşı: 13
# Sınıfı: 7-A


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 9 - ÖRNEK 9.2: Sözlükteki Sayısal Bilgiyle İşlem Yapma

Ne Öğreneceksin:
  Fonksiyona gönderilen bir sözlüğün içindeki sayısal bir değeri okuyup
  matematiksel işlem yapmayı ve sonucu return ile döndürmeyi öğreneceksin.

Konu Anlatımı:
  Sözlükteki "yas" gibi sayısal bir değere ogrenci["yas"] diyerek ulaştıktan
  sonra onunla toplama, çıkarma gibi normal sayı işlemleri yapabiliriz.

Ekranda Görülmesi Gereken Çıktı:
  Ayşe 5 yıl sonra 17 yaşında olacak.
"""

# Görev 1:
# "ogrenci" sözlüğünü parametre olarak alan "bes_yil_sonraki_yas" isimli
# fonksiyonu tanımla. Fonksiyon sözlükteki "yas" değerine 5 ekleyip
# sonucu return ile geriye döndürsün.





# Görev 2:
# "ogrenci2" adında {"ad": "Ayşe", "yas": 12, "sinif": "7-C"} sözlüğünü oluştur.
# Fonksiyonu ogrenci2 ile çağırıp sonucu "yeni_yas" değişkenine kaydet.
# Ardından print(ogrenci2["ad"], "5 yıl sonra", yeni_yas, "yaşında olacak.")
# satırıyla sonucu ekranda gör.




# Beklenen çıktı:
# Ayşe 5 yıl sonra 17 yaşında olacak.


# ==============================================================================
# BÖLÜM 10: ÖZYİNELEMELİ (RECURSIVE) FONKSİYONLAR
# ==============================================================================

# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 10 - ÖRNEK 10.1: Özyinelemeyi Anlama ve Geriye Sayım

Ne Öğreneceksin:
  Özyinelemenin (recursion) ne demek olduğunu, durma koşulunun (base case)
  neden hayati önem taşıdığını ve bir fonksiyonun kendisini adım adım nasıl
  çağırdığını öğreneceksin.

Konu Anlatımı:
  Özyineleme (Recursion), bir fonksiyonun kendi içinde tekrar KENDİSİNİ
  çağırmasıdır!

  Günlük Yaşam Benzetmesi – Matruşka Bebekleri:
    İç içe geçmiş ahşap Matruşka bebeklerini düşün. Bir bebeği açtığında
    içinden biraz daha küçük bir bebek çıkar. Onu da açtığında daha küçüğü
    çıkar... Ta ki içinde artık açılamayan en küçük tek parça bebeğe ulaşana
    kadar! En küçük bebeğe ulaştığında açma işlemi DURUR.

  Durma Koşulu (Base Case) Neden Gereklidir?
    Matruşka bebeklerinin en küçüğü olmasaydı sonsuza kadar bebek açmaya
    çalışırdın! Aynı şekilde özyinelemeli bir fonksiyonda da "ne zaman dur?"
    diyen bir durma koşulu (if ...) olmalıdır. Durma koşulu olmazsa fonksiyon
    kendisini sonsuza kadar çağırır ve Python bir süre sonra "RecursionError"
    (çok fazla tekrar hatası) vererek durur.

  Adım Adım Örnek İncelemesi (Sadece oku ve takip et):
      def merhaba_de(adet):
          if adet == 0:             # DURMA KOŞULU: adet 0 olunca dur!
              print("Bitti!")
              return
          print("Merhaba!")
          merhaba_de(adet - 1)      # Kendisini 1 küçük sayıyla tekrar çağırır.

      merhaba_de(3) ile çağırdığımızda adım adım neler olur?
        1. Çağrı -> merhaba_de(3): adet 0 değil -> "Merhaba!" yazar -> merhaba_de(2) çağrılır.
        2. Çağrı -> merhaba_de(2): adet 0 değil -> "Merhaba!" yazar -> merhaba_de(1) çağrılır.
        3. Çağrı -> merhaba_de(1): adet 0 değil -> "Merhaba!" yazar -> merhaba_de(0) çağrılır.
        4. Çağrı -> merhaba_de(0): adet == 0 durma koşulu sağlandı! "Bitti!" yazar ve return ile DURUR.
      Sonuç: Fonksiyon toplam 4 kez çağrıldı ve adet == 0 koşulunda durdu.

Ekranda Görülmesi Gereken Çıktı:
  5
  4
  3
  2
  1
  Başla!
"""

# Görev 1:
# "sayi" parametresi alan "geriye_say" isimli özyinelemeli fonksiyonu tanımla:
#   - Durma koşulu: Eğer sayi == 0 ise ekrana "Başla!" yazdır ve "return" ile dur.
#   - Diğer durumda: Önce print(sayi) ile sayıyı ekrana yazdır,
#     ardından fonksiyonun kendi içinden geriye_say(sayi - 1) çağrısını yap.





# Görev 2:
# "geriye_say" fonksiyonunu 5 değeriyle çağırarak sonucu ekranda gör.
# (Bu çağrıda fonksiyon 5, 4, 3, 2, 1, 0 için toplam 6 kez çalışır ve 0'da durur.)




# Beklenen çıktı:
# 5
# 4
# 3
# 2
# 1
# Başla!


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 10 - ÖRNEK 10.2: 1'den N'e Kadar Sayıların Özyinelemeli Toplamı

Ne Öğreneceksin:
  Değer döndüren (return kullanan) bir özyinelemeli fonksiyonun her adımda
  değerleri nasıl birleştirip geri getirdiğini öğreneceksin.

Konu Anlatımı:
  1'den n'e kadar olan sayıları toplamak istiyoruz. Örneğin n = 3 için:
  1 + 2 + 3 = 6 olur. Bunu özyinelemeli olarak şöyle düşünebiliriz:
    "3'e kadar toplam = 3 + (2'ye kadar toplam)"
    "2'ye kadar toplam = 2 + (1'e kadar toplam)"
    "1'e kadar toplam = 1"  <-- İşte bu bizim DURMA KOŞULUMUZ (n == 1)!

  Adım Adım Çalışma Takibi (n = 3 için):
    1. Çağrı -> toplam(3): 1 değil -> 3 + toplam(2) sonucunu bekler.
    2. Çağrı -> toplam(2): 1 değil -> 2 + toplam(1) sonucunu bekler.
    3. Çağrı -> toplam(1): n == 1 durma koşulu! Geriye 1 döndürür ve durur.
    Şimdi sonuçlar geriye doğru toplanır:
      toplam(2) -> 2 + 1 = 3 döndürür.
      toplam(3) -> 3 + 3 = 6 döndürür.
    Sonuç: Fonksiyon toplam 3 kez çağrıldı ve n == 1 koşulunda durdu.

Ekranda Görülmesi Gereken Çıktı:
  1'den 5'e kadar toplam: 15
  10
"""

# Görev 1:
# "n" parametresi alan "ozyinelemeli_toplam" isimli fonksiyonu tanımla:
#   - Durma koşulu: Eğer n <= 1 ise "return 1" ile 1 değerini döndür.
#   - Diğer durumda: "return n + ozyinelemeli_toplam(n - 1)" döndür.





# Görev 2:
# Fonksiyonu 5 değeriyle çağır, dönen değeri "sonuc" değişkeninde sakla ve
# print("1'den 5'e kadar toplam:", sonuc) ile ekrana yazdır.




# Görev 3:
# Fonksiyonu 4 değeriyle çağır ve sonucunu doğrudan print() içinde ekrana yazdır.




# Beklenen çıktı:
# 1'den 5'e kadar toplam: 15
# 10


# ------------------------------------------------------------------------------
# Bu örneğe geçtiğinde önceki örneğin çıktısını temizlemek için
# aşağıdaki satırın başındaki # işaretini kaldır:
# ekrani_temizle()

"""
BÖLÜM 10 - ÖRNEK 10.3: Son Uygulama – İkişer Geriye Sayma

Ne Öğreneceksin:
  Örnek 10.1 ve 10.2'de öğrendiklerini kullanarak kendi özyinelemeli
  fonksiyonunu bağımsız olarak yazacaksın.

Konu Anlatımı:
  Şimdi sıra sende! İkişer ikişer geriye sayan bir özyinelemeli fonksiyon
  yazacaksın. Örneğin 10'dan başlayıp her adımda sayıyı 2 azaltarak
  kendisini tekrar çağıracak: 10, 8, 6, 4, 2, 0.

  Dikkat Etmen Gereken İki Nokta:
    1) Durma koşulunu doğru kur (örneğin "if sayi <= 0:" olduğunda 0'ı
       yazdır ve return ile dur; böylece negatif sayılara inip sonsuz
       döngüye girmezsin!).
    2) Kendisini çağırırken sayıyı 2 azaltmayı unutma: (sayi - 2).

Ekranda Görülmesi Gereken Çıktı:
  10
  8
  6
  4
  2
  0
"""

# Görev 1:
# "sayi" parametresi alan "ikiser_geriye_say" isimli kendi özyinelemeli
# fonksiyonunu tanımla:
#   - Durma koşulu: sayi <= 0 olduğunda ekrana 0 yazdır ve return ile dur.
#   - Diğer durumda: print(sayi) ile sayıyı yazdır, ardından
#     ikiser_geriye_say(sayi - 2) çağrısını yap.





# Görev 2:
# "ikiser_geriye_say" fonksiyonunu 10 değeriyle çağır ve çıktıyı ekranda gör.




# Beklenen çıktı:
# 10
# 8
# 6
# 4
# 2
# 0
