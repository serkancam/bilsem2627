"""
================================================================================
PYTHON DOSYA İŞLEMLERİ - SINIF LİSTESİ ÖĞRENCİ ÇALIŞMASI (7. SINIF)
================================================================================

Merhaba! Bu çalışma dosyasında, daha önce öğrendiğin değişkenler, listeler,
sözlükler, koşullar, döngüler ve fonksiyonlar bilgilerini "dosya işlemleri" ile
birleştirerek gerçek hayata yönelik bir Sınıf Listesi Programı geliştireceksin.

BU ÇALIŞMANIN SONUNDA PROGRAMIN NELER YAPABİLECEK?
  - Öğrencinin adını, soyadını ve okul numarasını kaydedebilecek,
  - Tüm öğrenci bilgilerini "sinif.txt" adlı metin dosyasında saklayabilecek,
  - Dosyadaki kayıtlı öğrencileri listeleyebilecek,
  - Yeni öğrenci kaydı ekleyebilecek (aynı numarayla ikinci kaydı önleyecek),
  - Okul numarasına göre öğrenci kaydı silebilecek,
  - Program kapatılıp tekrar açıldığında kayıtları kaybetmeyecek,
  - Kullanıcının isteğiyle programdan çıkabilecek.

  (Not: Bu programda kayıt güncelleme özelliği bulunmayacaktır. Yalnızca
  listeleme, ekleme, silme ve çıkış işlemleri yapılacaktır.)

NASIL ÇALIŞMALISIN?
  1. Önce Hazırlık Bölümü'ndeki problem tanımını, planlama bilgisini ve
     sözde kodu dikkatlice oku; hiçbir kod yazmadan önce mantığı anla.
  2. Bölüm 1'den Bölüm 8'e kadar sırayla ilerle. Her bölümdeki konu anlatımını
     ("... ") okuduktan sonra "# Görev ..." satırlarının hemen altındaki boş
     alanlara kendi Python kodunu yaz.
  3. Kodlarını yazdıktan sonra dosyayı çalıştır ve sonucu "# Beklenen çıktı:"
     veya "# Beklenen davranış:" açıklamalarıyla karşılaştır.
  4. Bölüm 4–7 arasında deneme amaçlı yazdığın küçük parçaları bir sonraki
     bölüme geçerken "#" ile yorum satırına alabilirsin; böylece Bölüm 8'de
     bütün parçaları fonksiyonlarla düzenli biçimde birleştirip çalıştırırken
     eski denemeler araya girmez.
================================================================================
"""


# ==============================================================================
# HAZIRLIK BÖLÜMÜ: PROBLEM TANIMI, PLANLAMA VE SÖZDE KOD
# ==============================================================================

"""
1. PROBLEMİ ANLAYALIM

Bir sınıftaki öğrencilerin adını, soyadını ve okul numarasını bilgisayarda
saklamak istiyoruz. Bunun için bir sınıf listesi hazırlayacağız. Hazırladığımız
listeyi istediğimiz zaman görüntüleyebileceğiz. Yeni öğrenciler ekleyebileceğiz
ve artık listede bulunmasını istemediğimiz öğrencileri okul numaralarını
kullanarak silebileceğiz. Programı kapattığımızda bilgiler kaybolmayacak, bir
metin dosyasında saklanacak.
"""

"""
2. PLANLAMA NEDEN ÖNEMLİDİR?

Günlük Hayattan Benzetme – Okul Gezisi Planı:
  Sınıfça bir geziye çıkacağınızı düşün. Yola çıkmadan önce nereye gidileceği,
  saat kaçta hareket edileceği, hangi müzelerin sırayla gezileceği ve dönüş
  saati önceden planlanır. Eğer hiç plan yapmadan otobüse binilirse yol
  karışır, zaman kaybı yaşanır ve gidilmek istenen yerler unutulabilir.

Programlama yaparken de aynı kural geçerlidir:
  - Bir program yazmaya başlamadan önce ne yapacağımızı adım adım düşünmemiz
    gerekir.
  - Problemi tam anlamadan doğrudan kod yazmaya başlamak hatalara ve
    karışıklığa yol açar.
  - Programı önceden planlamak işlerimizi kolaylaştırır; neyi hangi sırayla
    kodlayacağımızı netleştirir.
  - "Sözde kod" (pseudocode), programın nasıl çalışacağını daha tek satır kod
    yazmadan önce görmemizi sağlar.
  - Sözde kod herhangi bir programlama diline (Python, C++, Java vb.) bağlı
    değildir.
  - Sözde kod bilgisayara doğrudan çalıştırılabilir komutlar vermez; yalnızca
    programın çalışma mantığını herkesin anlayacağı günlük dille anlatır.
"""

"""
3. PROGRAMIN SÖZDE KODU (17 ADIM)

Aşağıdaki adımlar sınıf listesi programımızın çalışma planını gösterir.
Burada hiçbir programlama dili komutu yoktur; yalnızca günlük Türkçe vardır.
Sonraki tüm Python bölümlerinde buradaki adım numaralarını kullanacağız!

  1. Programı başlat.
  2. Öğrenci bilgilerinin saklanacağı sinif.txt dosyasını kontrol et.
  3. Dosya yoksa yeni bir dosya oluştur.
  4. Dosya varsa içindeki öğrenci bilgilerini koru.
  5. Kullanıcıya yapmak istediği işlemleri göster.
  6. Kullanıcının seçimini al.
  7. Kullanıcı öğrenci listesini görmek istiyorsa dosyadaki kayıtları oku ve
     ekranda göster.
  8. Kullanıcı yeni öğrenci eklemek istiyorsa adını, soyadını ve okul
     numarasını sor.
  9. Girilen okul numarasının daha önce kullanılıp kullanılmadığını kontrol et.
 10. Numara kullanılmamışsa öğrencinin bilgilerini dosyanın sonuna ekle.
 11. Kullanıcı öğrenci silmek istiyorsa silinecek öğrencinin okul numarasını sor.
 12. Dosyadaki öğrenci kayıtlarını kontrol et.
 13. Silinmek istenen öğrenciyi bul ve diğer öğrencilerin bilgilerini koru.
 14. Silinmek istenen öğrenci dışındaki kayıtları dosyaya yeniden yaz.
 15. Yapılan işlemin sonucunu kullanıcıya bildir.
 16. Kullanıcı çıkış seçeneğini seçmediyse menüyü tekrar göster.
 17. Kullanıcı çıkış seçeneğini seçtiyse programı bitir.
"""

# Planlama Kontrolü (Kod yazmadan önce düşün!):
# 1) Yeni öğrenci eklemek isteyen bir kullanıcı için yukarıdaki sözde kodun
#    hangi adım numaraları sırayla çalışır? (Yanıtını buraya # ile not alabilirsin)
#    Cevabım:
#
# 2) Öğrenci silmek isteyen bir kullanıcı için hangi adım numaraları çalışır?
#    Cevabım:
#


# ==============================================================================
# BÖLÜM 1: METİN DOSYALARINI TANIYALIM
# (Sözde Kod Adımları 2, 3 ve 4 için temel bilgi)
# ==============================================================================

"""
BÖLÜM 1: Metin (.txt) Dosyaları ve Dosya Kipleri

Şimdiye kadar oluşturduğun değişkenler, listeler ve sözlükler bilgisayarın
geçici belleğinde (RAM) tutuluyordu. Programı kapattığında bu verilerin tamamı
silinir. Bilgilerin program kapandıktan sonra da kaybolmaması için onları
sabit diskteki bir dosyaya kaydetmemiz gerekir.

".txt" uzantılı dosyalar içinde yalnızca düz yazı (metin) saklayan dosyalardır.
Not Defteri ile açıp okuyabileceğin sade ve kullanışlı dosyalardır.

Python'da Dosya Açma ve Kapatma:
  1) open() ve close():
     dosya = open("notlar.txt", "r", encoding="utf-8")
     icerik = dosya.read()
     dosya.close()   # İşimiz bitince dosyayı kapatmayı unutmamalıyız!

  2) with open(...) Kullanımı (Önerilen Yöntem):
     with open("notlar.txt", "r", encoding="utf-8") as dosya:
         icerik = dosya.read()
     # "with" bloğundan çıkınca dosya Python tarafından OTOMATİK kapatılır.
     # encoding="utf-8" ise Türkçe karakterlerin (ç, ğ, ı, İ, ö, ş, ü)
     # hem Windows hem Ubuntu'da bozulmadan kaydedilmesini sağlar.

Üç Temel Dosya Kipi:
  - "r" (Read / Okuma): Var olan dosyayı okumak için açar. Dosya yoksa hata verir.
  - "w" (Write / Yazma): Dosyaya sıfırdan yazmak için açar. Dosya yoksa oluşturur.
    DİKKAT! Dosya zaten varsa içindeki TÜM ESKİ BİLGİLERİ SİLER ve üzerine yazar!
  - "a" (Append / Ekleme): Mevcut dosyanın SONUNA yeni satır eklemek için açar.
    Dosya yoksa oluşturur; varsa eski bilgileri KORUR ve sonuna ekleme yapar.
"""

# Görev 1:
# Henüz sinif.txt dosyası açmadan önce öğrendiklerini pekiştir:
# Üç dosya kipinin ("r", "w", "a") ne işe yaradığını kendi cümlelerinle
# print() kullanarak ekrana 3 satır halinde yazdır.
# (Özellikle "w" kipinin eski verileri sildiğini belirtmeyi unutma!)





# Beklenen çıktı (örnek):
# r kipi: Dosyayı okumak için açar.
# w kipi: Dosyayı yazmak için açar (eski içeriği siler!).
# a kipi: Eski bilgileri koruyarak dosyanın sonuna ekleme yapar.


# ==============================================================================
# BÖLÜM 2: DOSYANIN VAR OLUP OLMADIĞINI KONTROL ETME
# (SÖZDE KOD ADIMLARI 1, 2, 3, 4)
# ==============================================================================

"""
SÖZDE KOD ADIMLARI 1, 2, 3, 4:
  1. Programı başlat.
  2. Öğrenci bilgilerinin saklanacağı sinif.txt dosyasını kontrol et.
  3. Dosya yoksa yeni bir dosya oluştur.
  4. Dosya varsa içindeki öğrenci bilgilerini koru.

Konu Anlatımı:
  Programımız hangi klasörden çalıştırılırsa çalıştırılsın, her zaman bu Python
  dosyasının bulunduğu "temeller" klasöründeki "sinif.txt" dosyasını kullanmalıdır.
  Bunun için Python'un hazır "pathlib" kütüphanesindeki "Path" aracını kullanırız:

      from pathlib import Path
      ORNEK_YOL = Path(__file__).parent / "kitaplar.txt"

  Buradaki "__file__" bu Python dosyasının yolunu, ".parent" ise içinde
  bulunduğu klasörü ("temeller" klasörünü) verir.

  Dosyanın var olup olmadığını kontrol etmek için ".exists()" kullanılır:
      if not ORNEK_YOL.exists():
          with open(ORNEK_YOL, "w", encoding="utf-8") as dosya:
              pass   # Dosyayı boş olarak oluşturur ve kapatır.
          print("Dosya oluşturuldu.")
      else:
          print("Dosya zaten var, mevcut kayıtlar korundu.")

  Dikkat: "w" kipini YALNIZCA dosya yoksa çalıştırıyoruz! Dosya zaten varsa
  "else" çalışacağı için eski öğrenci kayıtları kesinlikle silinmez.
"""

# Görev 1 (Sözde Kod Adımı 1 & 2 için hazırlık):
# pathlib modülünden Path sınıfını içe aktar (from pathlib import Path).
# Bu dosyanın bulunduğu klasörde "sinif.txt" adresini tutan DOSYA_YOLU
# değişkenini oluştur.





# Görev 2 (Sözde Kod Adımı 2 & 3):
# DOSYA_YOLU.exists() ile sinif.txt dosyasının var olup olmadığını kontrol et.
# Eğer dosya yoksa ("if not DOSYA_YOLU.exists():"):
#   - with open(...) kullanarak dosyayı "w" kipi ve encoding="utf-8" ile
#     boş şekilde oluştur (bloğun içine "pass" yazabilirsin).
#   - Ekrana "sinif.txt dosyası oluşturuldu." yazdır.





# Görev 3 (Sözde Kod Adımı 4):
# Yukarıdaki if yapısının "else:" kısmını yaz.
# Dosya zaten mevcutsa içeriğine dokunma ve ekrana
# "sinif.txt zaten mevcut, mevcut kayıtlar korundu." yazdır.





# Beklenen davranış:
# - Dosyayı ilk kez çalıştırdığında temeller/sinif.txt oluşur ve
#   "sinif.txt dosyası oluşturuldu." yazar.
# - İkinci kez çalıştırdığında "sinif.txt zaten mevcut, mevcut kayıtlar korundu."
#   yazar ve içindeki veriler korunur.


# ==============================================================================
# BÖLÜM 3: ÖĞRENCİ BİLGİLERİNİ TANIYALIM
# (Sözde Kod Adımları 7, 8, 10 ve 12 için veri yapısı hazırlığı)
# ==============================================================================

"""
BÖLÜM 3: Sözlük (dict) Yapısı ve Dosya Satır Biçimi

Programımızda her öğrenci için 3 bilgi saklayacağız:
  1) Okul numarası ("numara")
  2) Ad ("ad")
  3) Soyad ("soyad")

Sözlük Hatırlatması:
  Python'da bir nesneye ait birden fazla bilgiyi etiketleriyle birlikte
  saklamak için sözlük (dict) kullanırız:
      kitap = {"kod": "K01", "ad": "Küçük Prens"}
      print(kitap["ad"])   # Küçük Prens

Metin Dosyasına Kayıt Biçimi:
  sinif.txt dosyasında her öğrenciyi bir satıra yazacağız ve üç bilgiyi
  birbirinden virgülle (",") ayıracağız:
      1001,Ahmet,Yılmaz

Dosyadan Okurken Ayrıştırma:
  Dosyadan okunan bir satırın sonunda görünmez bir alt satıra geçme karakteri
  ("\n") bulunur. Önce ".strip()" ile baştaki/sondaki boşluk ve "\n"
  karakterlerini temizler, sonra ".split(",")" ile virgülden böleriz:
      satir = "K01,Küçük Prens\n"
      parcalar = satir.strip().split(",")   # ["K01", "Küçük Prens"]
      kod, kitap_adi = parcalar[0], parcalar[1]
"""

# Görev 1:
# Anahtarları "numara", "ad" ve "soyad" olan "ornek_ogrenci" adlı bir sözlük
# oluştur (değerler: "1001", "Ahmet", "Yılmaz") ve print() ile ekrana yazdır.





# Görev 2:
# "ornek_ogrenci" sözlüğündeki bilgileri kullanarak "1001,Ahmet,Yılmaz"
# biçiminde tek bir metin satırı ("kayit_satiri") oluştur ve print() ile yazdır.





# Görev 3:
# Elimizde dosyadan okunmuş gibi duran şu metin olsun:
#   okunan_satir = "1002,Zeynep,Kaya\n"
# Bu satırı .strip() ve .split(",") kullanarak parçala; ardından ekrana
# şu bilgileri print() ile yazdır:
#   Numara: 1002
#   Ad: Zeynep
#   Soyad: Kaya





# Beklenen çıktı:
# {'numara': '1001', 'ad': 'Ahmet', 'soyad': 'Yılmaz'}
# 1001,Ahmet,Yılmaz
# Numara: 1002
# Ad: Zeynep
# Soyad: Kaya


# ==============================================================================
# BÖLÜM 4: MENÜ OLUŞTURMA
# (SÖZDE KOD ADIMLARI 5, 6, 16, 17)
# ==============================================================================

"""
SÖZDE KOD ADIMLARI 5, 6, 16, 17:
  5. Kullanıcıya yapmak istediği işlemleri göster.
  6. Kullanıcının seçimini al.
 16. Kullanıcı çıkış seçeneğini seçmediyse menüyü tekrar göster.
 17. Kullanıcı çıkış seçeneğini seçtiyse programı bitir.

Konu Anlatımı:
  Kullanıcıya programda neler yapabileceğini göstermek için bir menü yazarız.
  Menümüz şu 4 seçenekten oluşacak (güncelleme seçeneği YOKTUR):
    1. Öğrenci listesini görüntüle
    2. Yeni öğrenci ekle
    3. Öğrenci sil
    4. Programdan çık

  Kullanıcı "4" seçeneğini seçmediği sürece menünün tekrar ekrana gelmesi
  için "while True:" sonsuz döngüsü kullanırız. Kullanıcı "4" yazdığında ise
  "break" komutuyla döngüyü sonlandırıp programdan çıkarız.
"""

# Görev 1 (Sözde Kod Adımı 5):
# Aşağıdaki menü başlığını ve 4 seçeneği print() ile ekrana yazdıran kodları
# bir "while True:" döngüsünün içine yerleştir:
#   --- SINIF LİSTESİ MENÜSÜ ---
#   1. Öğrenci listesini görüntüle
#   2. Yeni öğrenci ekle
#   3. Öğrenci sil
#   4. Programdan çık





# Görev 2 (Sözde Kod Adımları 6, 16, 17):
# Döngünün içinde input() ile kullanıcıdan seçim al (örn: secim = input("Seçiminiz (1-4): ").strip()).
# if / elif / else kullanarak:
#   - "1" ise şimdilik "Listeleme seçildi." yazdır.
#   - "2" ise şimdilik "Ekleme seçildi." yazdır.
#   - "3" ise şimdilik "Silme seçildi." yazdır.
#   - "4" ise "Programdan çıkılıyor. Görüşmek üzere!" yazdır ve break ile çık.
#   - Diğer tüm girişlerde "Geçersiz seçim! Lütfen 1-4 arasında bir değer girin." yazdır.





# Beklenen davranış:
# Program 1, 2 veya 3 seçildiğinde ilgili mesajı yazıp menüyü tekrar gösterir.
# 4 seçildiğinde veda mesajı yazıp döngüyü bitirir.
# (İpucu: Bölüm 5'e geçmeden önce bu deneme döngüsünü "#" ile kapatabilirsin.)


# ==============================================================================
# BÖLÜM 5: ÖĞRENCİ LİSTELEME
# (SÖZDE KOD ADIMI 7)
# ==============================================================================

"""
SÖZDE KOD ADIMI 7:
  7. Kullanıcı öğrenci listesini görmek istiyorsa dosyadaki kayıtları oku ve
     ekranda göster.

Konu Anlatımı:
  Bu adımda bilgisayar sinif.txt dosyasını "r" (okuma) kipiyle açacak ve
  içindeki satırları okuyacaktır.

  Dikkat Edilmesi Gerekenler:
    - Dosyada hiç kayıt yoksa (veya yalnızca boş satırlar varsa) kullanıcıya
      "Henüz kayıtlı öğrenci bulunmamaktadır." şeklinde bilgi vermeliyiz.
    - Satırları okurken "satir.strip()" ile boşlukları temizlemeli, boş
      satır varsa "if not temiz_satir: continue" diyerek atlamalıyız.
    - Geçerli her satırı virgül ile parçalayıp numara, ad ve soyadı düzenli
      biçimde ekrana yazdırmalıyız (örneğin: "1001 - Ahmet Yılmaz").
"""

# Görev 1:
# DOSYA_YOLU içindeki sinif.txt dosyasını "r" kipi ve encoding="utf-8" ile aç.
# Dosyadaki satırları "satirlar = dosya.readlines()" ile bir listeye oku.





# Görev 2:
# Okunan satırları bir döngü ile gezerek boş olmayan satırları temizle (.strip())
# ve virgülle (.split(",")) parçalara ayır.
# Her öğrenciyi "numara - ad soyad" biçiminde print() ile ekrana yazdır ve
# kaç öğrenci yazdırıldığını bir sayaçta (örneğin "kayit_sayisi") tut.





# Görev 3:
# Eğer döngü bittiğinde "kayit_sayisi == 0" ise ekrana
# "Henüz kayıtlı öğrenci bulunmamaktadır." mesajını yazdır.





# Beklenen davranış:
# - Dosyada kayıt varsa tüm öğrenciler alt alta düzenli biçimde listelenir.
# - Dosya boşsa kullanıcıya kayıt bulunmadığı bildirilir.


# ==============================================================================
# BÖLÜM 6: ÖĞRENCİ EKLEME
# (SÖZDE KOD ADIMLARI 8, 9, 10, 15)
# ==============================================================================

"""
SÖZDE KOD ADIMLARI 8, 9, 10, 15:
  8. Kullanıcı yeni öğrenci eklemek istiyorsa adını, soyadını ve okul
     numarasını sor.
  9. Girilen okul numarasının daha önce kullanılıp kullanılmadığını kontrol et.
 10. Numara kullanılmamışsa öğrencinin bilgilerini dosyanın sonuna ekle.
 15. Yapılan işlemin sonucunu kullanıcıya bildir.

Konu Anlatımı:
  Yeni öğrenci eklerken iki çok önemli kuralımız vardır:
    1) Aynı okul numarası ile ikinci bir öğrenci kaydedilmemelidir!
       Bu yüzden önce dosyadaki kayıtları okuyup girilen numaranın listede
       olup olmadığını kontrol ederiz.
    2) Mevcut kayıtların silinmemesi için dosyayı kesinlikle "w" ile DEĞİL,
       "a" (ekleme) kipiyle açmalıyız! Böylece eski öğrenciler korunur ve yeni
       öğrenci dosyanın sonuna eklenir.

  Satır sonuna "\n" koymayı unutma; aksi halde bir sonraki öğrenci aynı satıra
  yapışır! Örnek: f"{ogrenci['numara']},{ogrenci['ad']},{ogrenci['soyad']}\n"
"""

# Görev 1 (Sözde Kod Adımı 8):
# Kullanıcıdan input() ile okul numarası, ad ve soyad bilgilerini al
# (başındaki/sonundaki fazla boşluklar için .strip() kullan).
# Bu bilgileri "numara", "ad", "soyad" anahtarlarıyla "yeni_ogrenci" sözlüğüne kaydet.





# Görev 2 (Sözde Kod Adımı 9):
# DOSYA_YOLU dosyasını "r" kipiyle açıp mevcut satırları kontrol et.
# Satırları parçalayarak "yeni_ogrenci['numara']" değerinin dosyada zaten
# var olup olmadığını bir mantıksal değişkende (örneğin "numara_var = False") tut.





# Görev 3 (Sözde Kod Adımı 9 & 15):
# Eğer "numara_var" True ise kullanıcıya
# "Bu okul numarasına sahip bir öğrenci zaten kayıtlı! Ekleme yapılmadı."
# mesajını yazdır ve dosyaya hiçbir şey ekleme.





# Görev 4 (Sözde Kod Adımı 10 & 15):
# Eğer "numara_var" False ise ("else:"):
#   - Dosyayı "a" kipi ve encoding="utf-8" ile aç.
#   - Yeni öğrencinin bilgilerini "numara,ad,soyad\n" biçiminde dosyaya yaz.
#   - Kullanıcıya öğrencinin başarıyla eklendiğini print() ile bildir.





# Beklenen davranış:
# - Kullanılmamış bir okul numarası girildiğinde öğrenci sinif.txt sonuna
#   eklenir, eski kayıtlar bozulmaz.
# - Var olan bir okul numarası girildiğinde uyarı verilir ve ikinci kayıt
#   oluşturulmaz.


# ==============================================================================
# BÖLÜM 7: ÖĞRENCİ SİLME
# (SÖZDE KOD ADIMLARI 11, 12, 13, 14, 15)
# ==============================================================================

"""
SÖZDE KOD ADIMLARI 11, 12, 13, 14, 15:
 11. Kullanıcı öğrenci silmek istiyorsa silinecek öğrencinin okul numarasını sor.
 12. Dosyadaki öğrenci kayıtlarını kontrol et.
 13. Silinmek istenen öğrenciyi bul ve diğer öğrencilerin bilgilerini koru.
 14. Silinmek istenen öğrenci dışındaki kayıtları dosyaya yeniden yaz.
 15. Yapılan işlemin sonucunu kullanıcıya bildir.

Konu Anlatımı – Metin Dosyasından Güvenli Silme Mantığı:
  Bir metin dosyasının ortasındaki tek bir satırı doğrudan "sil" komutuyla
  çıkaramayız. Üstelik dosyayı "w" kipiyle açtığımız anda içindeki TÜM eski
  kayıtlar silinir! Bu nedenle silme işlemini mutlaka şu 5 adımlı güvenli
  sırayla yapmalıyız:

    1. Önce dosyadaki bütün öğrenci kayıtlarını oku.
    2. Silinmeyecek öğrencileri geçici bir listede tut (örn: kalan_ogrenciler = []).
    3. Silinmesi istenen numaraya sahip öğrenciyi bu listeye EKLEME; onun
       yerine bulunduğunu göstermek için "bulundu = True" yap.
    4. Eğer öğrenci bulunduysa, dosyayı "w" kipiyle yeniden aç ve yalnızca
       kalan_ogrenciler listesindeki kayıtları dosyaya yaz.
    5. İşlem sonucunu kullanıcıya bildir (silindi veya öğrenci bulunamadı).
"""

# Görev 1 (Sözde Kod Adımı 11):
# Kullanıcıdan silinmesini istediği öğrencinin okul numarasını input().strip()
# ile "silinecek_numara" değişkenine al.





# Görev 2 & 3 (Sözde Kod Adımları 12, 13):
# Boş bir "kalan_ogrenciler = []" listesi ve "bulundu = False" değişkeni oluştur.
# DOSYA_YOLU dosyasını "r" kipiyle açıp tüm satırları oku:
#   - Boş satırları atla.
#   - Satırdaki okul numarasını ayır.
#   - Eğer satırdaki numara silinecek_numara ile AYNI ise:
#       "bulundu = True" yap ve bu satırı kalan_ogrenciler listesine EKLEME.
#   - Farklı ise:
#       Bu satırı kalan_ogrenciler listesine ekle (böylece diğer öğrenciler korunur).





# Görev 4 (Sözde Kod Adımları 14, 15):
# Eğer "bulundu" True ise:
#   - Dosyayı "w" kipi ve encoding="utf-8" ile aç.
#   - kalan_ogrenciler listesindeki her kaydı dosyaya yaz (satır sonu "\n" unutma).
#   - Kullanıcıya öğrencinin silindiğini print() ile bildir.





# Görev 5 (Sözde Kod Adımı 15):
# Eğer "bulundu" False ise ("else:"):
#   - Dosyaya dokunma ve ekrana "Bu okul numarasına sahip öğrenci bulunamadı."
#     mesajını yazdır.





# Beklenen davranış:
# - Yalnızca girilen okul numarasına sahip öğrenci dosyadan çıkarılır,
#   diğer öğrencilerin bilgileri aynen kalır.
# - Girilen numara dosyada yoksa hiçbir kayıt silinmez ve kullanıcı bilgilendirilir.


# ==============================================================================
# BÖLÜM 8: FONKSİYONLARA AYIRMA VE PROGRAMI TAMAMLAMA
# (TÜM SÖZDE KOD ADIMLARININ BİRLEŞTİRİLMESİ: ADIM 1–17)
# ==============================================================================

"""
BÖLÜM 8: Büyük Programı Fonksiyonlarla Düzenleme

Şimdiye kadar sınıf listesi programımızın her parçasını ayrı ayrı öğrendik.
Ancak bütün kodları alt alta tek bir yere yığarsak program uzar ve okuması
zorlaşır. Her işi ayrı bir fonksiyona bölersek kodumuz temiz, düzenli ve
kolay anlaşılır olur!

Oluşturacağımız Fonksiyonlar ve Sözde Kod Karşılıkları:
  1) dosya_kontrol(dosya_yolu)   -> Adımlar 2, 3, 4 (Dosya yoksa oluştur, varsa koru)
  2) kayitlari_oku(dosya_yolu)   -> Yardımcı fonksiyon (Dosyadaki satırları okuyup
                                    her öğrenciyi {"numara": ..., "ad": ..., "soyad": ...}
                                    sözlüğü olarak bir listede geri döndürür)
  3) menu_goster()               -> Adım 5 (4 seçenekli menüyü ekrana yazar)
  4) ogrenci_listele(dosya_yolu) -> Adım 7 (Kayıtları listeler veya boşsa uyarır)
  5) ogrenci_ekle(dosya_yolu)    -> Adımlar 8, 9, 10, 15 (Numara kontrolü + ekleme)
  6) ogrenci_sil(dosya_yolu)     -> Adımlar 11, 12, 13, 14, 15 (Güvenli silme)

Önemli Not:
  Bu bölümü tamamladıktan sonra programı baştan sona test etmek için
  Bölüm 1–7 arasında yazdığın deneme kodlarını "#" ile yorum satırına almayı
  unutma. Böylece yalnızca aşağıdaki düzenli fonksiyonların çalışacaktır.
"""

# Görev 8.1 (Sözde Kod Adımları 2, 3, 4):
# "dosya_yolu" parametresi alan "dosya_kontrol" isimli fonksiyonu tanımla.
# Dosya yoksa "w" kipiyle boş olarak oluştursun ve bilgi versin;
# dosya zaten varsa içeriğini korusun.





# Görev 8.2 (Yardımcı Fonksiyon - Adımlar 7, 9, 12 için ortak kullanım):
# "dosya_yolu" parametresi alan "kayitlari_oku" fonksiyonunu tanımla.
# Fonksiyon boş bir "ogrenciler = []" listesi oluştursun, dosyayı "r" ile
# okuyup boş olmayan her satırı virgülle ayırsın ve her öğrenciyi
# {"numara": ..., "ad": ..., "soyad": ...} sözlüğü olarak listeye eklesin.
# Sonunda "return ogrenciler" ile listeyi geri döndürsün.





# Görev 8.3 (Sözde Kod Adımı 5):
# Parametre almayan "menu_goster" fonksiyonunu tanımla.
# Fonksiyon 4 seçenekli menüyü (1. Listele, 2. Ekle, 3. Sil, 4. Çık) ekrana
# print() ile yazdırsın. (Güncelleme seçeneği ekleme!)





# Görev 8.4 (Sözde Kod Adımı 7):
# "dosya_yolu" parametresi alan "ogrenci_listele" fonksiyonunu tanımla.
# İçeride "ogrenciler = kayitlari_oku(dosya_yolu)" çağrısını yap.
# Liste boşsa kullanıcıyı bilgilendir; doluysa her öğrenciyi düzenli biçimde
# ekrana yazdır.





# Görev 8.5 (Sözde Kod Adımları 8, 9, 10, 15):
# "dosya_yolu" parametresi alan "ogrenci_ekle" fonksiyonunu tanımla.
# Kullanıcıdan numara, ad, soyad alıp sözlükte tut; "kayitlari_oku(dosya_yolu)"
# ile aynı numaranın daha önce kullanılıp kullanılmadığını kontrol et.
# Kullanılmışsa uyarı ver; kullanılmamışsa "a" kipiyle dosyanın sonuna ekle
# ve kullanıcıyı bilgilendir.





# Görev 8.6 (Sözde Kod Adımları 11, 12, 13, 14, 15):
# "dosya_yolu" parametresi alan "ogrenci_sil" fonksiyonunu tanımla.
# Silinecek okul numarasını sor; "kayitlari_oku(dosya_yolu)" ile kayıtları al;
# silinmeyecek öğrencileri "kalanlar" listesinde topla. Öğrenci bulunduysa
# dosyayı "w" kipiyle açıp yalnızca kalanları yaz ve bilgi ver; bulunamadıysa
# kullanıcıyı uyar.





# Görev 8.7 (Programı Birleştirme ve Çalıştırma - Sözde Kod Adımları 1, 5, 6, 16, 17):
# 1) "from pathlib import Path" ve "DOSYA_YOLU = Path(__file__).parent / 'sinif.txt'"
#    tanımlarının burada hazır olduğundan emin ol.
# 2) Program başlarken "dosya_kontrol(DOSYA_YOLU)" fonksiyonunu çağır.
# 3) "while True:" döngüsü kur:
#      - "menu_goster()" fonksiyonunu çağır.
#      - input() ile kullanıcının seçimini al.
#      - Seçim "1" ise "ogrenci_listele(DOSYA_YOLU)" çağır.
#      - Seçim "2" ise "ogrenci_ekle(DOSYA_YOLU)" çağır.
#      - Seçim "3" ise "ogrenci_sil(DOSYA_YOLU)" çağır.
#      - Seçim "4" ise veda mesajı yazdırıp break ile programı bitir.
#      - Başka bir değer girilirse geçersiz seçim uyarısı ver.





"""
================================================================================
SON KONTROL LİSTESİ (Programını tamamladıktan sonra mutlaka test et!)
================================================================================
  [ ] Program ilk çalıştırıldığında temeller/sinif.txt otomatik oluştu mu?
  [ ] 2. seçenekle öğrenci eklendiğinde kayıt sinif.txt içine yazıldı mı?
  [ ] Aynı okul numarası tekrar girildiğinde ekleme engellendi mi?
  [ ] 1. seçenekle kayıtlı tüm öğrenciler düzenli listelendi mi?
  [ ] 3. seçenekle yalnızca silinmek istenen öğrenci silinip diğerleri korundu mu?
  [ ] 4. seçenekle çıkıp programı yeniden açınca eski öğrenciler korundu mu?
  [ ] Menüde güncelleme seçeneğinin bulunmadığından emin oldun mu?
================================================================================
"""
