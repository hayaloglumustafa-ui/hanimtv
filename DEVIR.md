# HanımTV — devir notu

**Son durum (29.10.2026):** Sürüm 1.0.33, kanal listesi sürüm 38, 341 kanal.

**Yapılanlar:**
- Klasik kanal değiştirme, sabit sıra (1..271), kanal listesi (orta tuş), rakamla kanal seçimi
- Soldan açılan menü (sol tuş): Son izlenenler, Favoriler, Kategoriler, Tüm kanallar, Tema, Güncellemeler, Ayarlar
- 4 tema: Bordo-altın (varsayılan), Lacivert-altın, Siyah-beyaz, Zümrüt yeşili
- Geri tuşu: önceki kanala dönüş; sağ tuş: kanal bilgisi
- Yayın akışı: `araclar/epg.py` 6 saatte bir `epg.json` üretir (80 kanal); stick 3 saatte bir indirir
- Ayarlar: kanal testi, şeffaflık, yazı boyutu, açılışta başla, açılmayanları gizle, uyku zamanlayıcısı, görüntü (orijinal/doldur/uzat), kumanda rehberi
- Kendi kendine güncelleme: kanal listesi Wi-Fi ile kendiliğinden, uygulama "Yeni sürümü kur" ile

**29.10 eklenenler:** Yayın akışı ekranı (menü) + program hatırlatıcı (5 dk önce, OK ile geç). Reklam kaçışı: izlenen kanalın HLS listesinde son 3 parça "_era"/"/crea/" ise önceki kanala geçer, son 2 parça normal olunca döner (en fazla 12 dk). Ayarlar'dan kapatılabilir. 29.10 NOW sitesinde canlı inceleme: NOW listesi reklamı EXTINF başlığında ADV-IN / ADV-OUT ile işaretliyor, "_era" parçaları; kuşak arada ~60 sn kanal tanıtımıyla bölünüyor. Bu yüzden kaçış oynatıcı gecikmesi kadar (currentLiveOffset) bekleyip giriyor, dönüş için listenin sonunda en az 70 sn kesintisiz program arıyor. NOW sitesi reklam arasında kararma üstüne Google IMA ile kendi internet reklamını gösteriyor; bunu taklit etmiyoruz (izinsiz reklam isteği). Test (araclar/reklam_izle.py): NOW "_era.ts", Kanal D ve Show TV "/crea/" parçaları + DATERANGE X-DAION işaretleri kullanıyor; Star TV'de 25 dk'da işaret görülmedi.

**Deneme (29.10):** Ayarlar'da "NOW'u sitesinin oynatıcısıyla aç" (varsayılan kapalı). JSON'da `siteOynatici` alanı olan kanal WebView'da açılır, SITE_JS oynatıcıyı tam ekran yapıp gerisini gizler; sadece o alan adına gidilir; bu modda reklam kaçışı devre dışı. Stick'te ilk deneme (1.0.32): site reklamı oynadı ama reklamdan sonra yayın durdu (gri oynat resmi). 1.0.33'te düzeltildi (reklam modunda değilse her 3 sn play, varsayılan poster gizli) ama denenmedi; sahibi 29.10'da "şimdilik dursun" dedi.

**Özbekistan (29.10):** 272-305, kategori "Özbekistan"; kaynak iptv-org uz listesi. Çoğu cinerama.uz (Özbek OTT platformu) üzerinden, BIZ TV ve Milliy kendi sunucuları önde. Türkiye'den açılıp açılmadığı stick'teki kanal testiyle görülecek (bölge kısıtı olabilir).

**Kazakistan ve Kırgızistan (29.10):** 306-334. Sadece kanalların/devlet kurumlarının kendi sunucuları (qazcdn, kaztrk bölge kanalları, ktk.kz, adapto, kendi alan adları) alındı; uplink.kz, mcquack, mediabay, gohoski, 120.70.60.179 gibi aracı/yeniden yayın kaynakları alınmadı. 13 kaztrk.kz bölge kanalı Türkiye'den 403 verdi (bölge kısıtı), çıkarıldı. Khabar, 24KZ, Astana TV, 7 Kanal'ın resmi açık linki bulunamadı. Kırgızistan'daki 3 kanal (TV1 KG, 312 Kino, 312 TV) stick'te açılmadı, çıkarıldı. NOW sayfasında YouTube tanıtım videosu bulunup YouTube açılıyordu: sabit linki olan kanalda sayfadan gelen YouTube yok sayılıyor (1.0.34).

**Türkmenistan (29.10):** 319-326, devletin resmi tv.online.tm sunucusu (406p, her zaman yayında olmayabilir).

31 Kanal, MuzzOne, Qonaev Media açılmadı, çıkarıldı (sonraki numaralar 3 kaydı: Türkmenistan 316-323, Kore 324-339, Yunanistan 340-363).

**Güney Kore ve Yunanistan (29.10):** 327-366 (Kore 327-342, Yunanistan 343-366). Sadece kanalların/kurumların kendi sunucuları; alışveriş kanalları, aracı/IP yeniden yayınları (cinerama, YTN IP, KBS World IP) ve bölge kısıtlı olanlar (ANT1, One, Channel A, MBC Drama) alınmadı. KBS/MBC/SBS ana kanallarının açık resmi yayını yok.

**29.10 test:** Futbol TV, MBC Gwangju, MBC Busan, SBS KNN, ERT3, Ecclesia TV açılmadı, çıkarıldı. Türk yerel kanalları Er TV, Kanal 33, Kanal Hayat, Agro TV, Dim TV, Kardelen TV, Viyana TV açılmıyor (404/403) ama sıra bozulmasın diye listede tutuldu; yeni link bulunamadı, ileride tekrar bakılacak.

**15.11:** Cinerama.uz dış kullanımı kapattı (yayın yerine "Cinerama uygulamasını indirin" reklam ekranı veriyor; Sport ve Zo'r 'blocked'a yönleniyor). Özbekistan kategorisinin tamamı çıkarıldı; BIZ'in kendi sunucusu da cevap vermiyordu. Sonraki ülkeler 33 numara yukarı kaydı.

**Ana Ekran (15.11, yeni uygulama `anaekran/`, paket tr.hayaloglu.hanimev):** Google TV ana ekranının yerine geçen sade ekran. Tasarım sahibiyle seçildi (D+E): solda saat/tarih/hava (Open-Meteo, İstanbul varsayılan), altın "Kaldığınız yer" kartı (HanımTV'yi açar), YouTube, beIN Connect, Play Store, Uygulamalar (Ayarlar en başta); sağda aile fotoğrafı. Fotoğraf depoya KONMAZ (depo herkese açık): stick'te /sdcard/Android/data/tr.hayaloglu.hanimev/files/aile.jpg (adb push). Kaldığınız yer bilgisi HanımTV'nin DurumSaglayici'sinden (content://tr.hayaloglu.hanimtv.durum, signature izni). Kendi güncellemesi: surum-anaekran.json + release'teki AnaEkran.apk. Stick'te ADB: 192.168.1.30 (DHCP, değişebilir). Ev tuşu: launcherx'i devre dışı bırakmak (pm disable-user) stick'i açılışta SİYAH EKRANDA bıraktı, geri alındı; KULLANMAYIN. Yerine EvTusu erişilebilirlik hizmeti: Ev tuşunu yakalar, Google TV ana ekranı öne gelirse Ana Ekran'a geçer (adb: settings put secure enabled_accessibility_services ...). 15.11: stick'te çalışıyor; Ev tuşu ve yeniden başlatma testleri başarılı. Kurulum dosyaları sahibinin bilgisayarında anahtarlar\HanimTV\kurulum (1_kur, 2_ev_tusu, 3_GERI_AL .bat). Kurulumdan sonra MiTV Adb debugging ve USB hata ayıklama kapatılacak. **17.11 SORUN:** Ana Ekran kendini güncelleyince (paket yükleyiciyle, bilinmeyen kaynak) Android 14 'kısıtlanmış ayar' kilidi taktı; erişilebilirlik anahtarı açılmıyor, Ev tuşu Google TV'ye döndü. Çözüm: `adb shell appops set tr.hayaloglu.hanimev ACCESS_RESTRICTED_SETTINGS allow` + settings put (4_ev_tusu_kilidini_ac.bat). Çalıştı. YAPILACAK: kendi güncellemesi bu kilidi her seferinde yeniden takabilir; kalıcı çözüm eklenene kadar sahibine 'yeni sürümü yükleme' dendi.

**Arjantin ve Uruguay (15.11):** 325-341. Sadece kanalların kendi/resmi CDN'leri, GitHub'dan 200 dönenler. A24, Telefe, TN, TV Pública, Canal 10 Córdoba/MdP, Canal Luz, TV Universidad, Telesol ve Uruguay'ın 4/10/12 kanalları ya IP yeniden yayını ya da bölge kısıtlı olduğu için alınmadı.

**Bekleyen işler:** Yok. İsteğe bağlı: Avrupa ve yerel kanallar için yayın akışı kaynağı.

**Dikkat:**
- İmza dosyası ve şifresinin yedeği sahibinin bilgisayarında, anahtarlar\HanimTV klasöründe. Şifre GitHub'da `HANIMTV_IMZA_SIFRESI` gizli ayarında. Bu ayar değiştirilmemeli.
- Kanal ekleme ya da düzeltme sadece `app/src/main/assets/kanallar.json` ile yapılır ve yeni sürüm gerektirmez. "no" sırası bozulmamalı.
- Ücretli, korsan ya da şifreli kanal eklenmez. Üçüncü kişilerin yeniden yayın linkleri (freeott, iptvperu, smartplaytv, onrender, github raw vb.) 29.10'da temizlendi; reklamda kesilmeyen yayınlar bu tür linkler olduğu için eklenmez.
- Donma bekçisi: görüntü 8 sn ilerlemezse sonraki linke geçer.
- TRT Belgesel donması 1.0.22 ile düzeldi (sahibi onayladı): resmi düz link önde, DAI link yedek.
- NOW, Star, Kanal D'nin resmi uygulamaları sadece telefon/tablet içindir, Android TV sürümü yok (29.10 araştırıldı).
- `araclar/akis_testi.sh` + `Akis testi` iş akışı: GitHub ABD'de olduğu için TRT gibi Türkiye'ye kısıtlı yayınları test edemez.
- NOW ve Star kanallarındaki reklam ekranı kanalın kendi yayınından geliyor, çözülemez.

**18.12 kanal taraması:** `araclar/kanal_saglik.py` + "Kanal saglik" iş akışı her linki derin dener (liste → parça → 12 sn sonra liste ilerliyor mu = donma). Rapor test-sonucu dalında kanal_rapor.txt. Elle aday link denemek için: iş akışını `liste=araclar/aday_linkler.txt` ile çalıştır (satır: ad | url | referer). Sonuç (ABD'den): 274/341 çalışıyor. TRT 2/Spor/Belgesel ve Azerbaycan 403 = yurt dışı kısıtı. TLC/DMAX ABD'den "bitmiş liste" veriyor (Türkiye'de açılıyordu). Kapanmış (404, yeni resmi link bulunamadı): TV 24, TRT 3, TGRT Haber/Belgesel, DHA, TR24, Kanal 3, Haber61, Number One Türk, Bursa On6, Erzurum Web TV, Kanal Hayat, Türkmeneli, ERT News, Vergina. Donuk: Ekol TV, Ekol Sports, TJK, Star Channel. Düzeltilen: 360 ve TV4 (lg.mncdn.com turkmedya), Star International HD. Agro TV'nin bulunan linki kişisel alan adında, eklenmedi. apk.yml artık araclar/ ve DEVIR.md değişikliklerinde derleme başlatmıyor; Ana Ekran surum-anaekran.json 37'de sabit (güncelleme Ev tuşunu bozuyor, kalıcı çözüm bekliyor).
