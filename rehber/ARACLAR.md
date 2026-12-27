# Araçlar ve sorun giderme

[Kuruluma dön](../README.md#kurulum)

Aşağıdaki adlar 0.24.1 sürümünün MCP üzerinden bildirdiği 23 araçtır. Uygulama adları ve yanıtları özgün dilinde kalır. İstemcinizdeki izinler görünür listeyi daraltabilir. Özellikle yükleme, hareket ve dış hizmetleri kullanan araçlara tek tek izin verin.

| İş | Araç | Ne yapar? |
|---|---|---|
| Kod | `check_sketch` | Programı derler. Hatanın satırını ve olası sebebini gösterir. |
| Kod | `pin_check` | Çakışan pinleri ve PWM uyumsuzluklarını arar. Varsa devre dosyasını da inceler. |
| Kod | `size` | Flash, RAM ve fazla yer kaplayan işlevleri raporlar. |
| Kod | `explain` | Kod dizini çıkarır ve işlevleri açıklar. |
| Proje | `project` | Proje iskeleti oluşturur ve bağlantıları denetler. |
| Proje | `snippets` | Yeniden kullanılacak kod parçalarını saklar veya arar. |
| Proje | `library` | Kütüphane arar, kurulu sürümün işlevlerini bulur ve bağımlılıkları listeler. |
| Proje | `install` | Kart paketini veya kütüphaneyi kurar. |
| Proje | `ide` | Desteklenen Windows kurulumunda editörü yönetir. |
| Devre | `wiring_steps` | Bağlantıları adım adım üç boyutlu gösterir. |
| Devre | `simulate` | Wokwi CLI ve anahtarla programı çalıştırır. Bunlar olmadan yalnızca devre tanımını kontrol eder. |
| Devre | `falstad` | Devreyi Falstad ile incelemek için bağlantı oluşturur. |
| Devre | `ltspice` | Şema ve SPICE dosyaları üretir. Uygun simülatör kuruluysa devreyi sınar. |
| Kart | `boards` | Kartları, portları ve model kimliklerini listeler. |
| Kart | `selftest` | Kart ve araç zincirini denetler. Yükleme seçeneği kartı değiştirebilir. |
| Kart | `test_on_board` | Derleme, yükleme ve beklenen seri yanıtı kontrol etme adımlarını birleştirir. |
| Kart | `serial` | Seri porttan okur veya komut gönderir. |
| Kart | `calibrate` | Servo veya motor kalibrasyonu yapabilir. Bağlı düzeneği hareket ettirebilir. |
| Veri | `log` | Seri veriyi belirli bir süre kaydeder. |
| Veri | `plot` | Seri ölçümleri grafiğe aktarır. |
| Veri | `ros2` | ROS 2 köprüsü için kurulum ve veri akışı araçları sunar. |
| Görüntü | `show_page` | Oluşturulan proje sayfasını desteklenen istemcide gösterir. |
| Görüntü | `page_html` | Görünüm için sayfanın HTML içeriğini döndürür. |

## Sık karşılaşılan durumlar

- **İstemci sunucuyu bulamıyor.** Terminalde `arduino-cli version` çalıştırın. Sanal ortamdaki Python ile `rehber/ayar.py` betiğini yeniden çalıştırın. Mevcut sunucu girdisini güncelleyin ve istemciyi yeniden açın.
- **Yanlış kart seçiliyor.** Bu örnekler klasik Uno R3 ve `arduino:avr:uno` içindir. Uno R4 başka bir işlemci kullanır. Kart kimliğinizi `arduino-cli board listall` ile kontrol edin.
- **Derleme hatası var ama araç başarılı görünüyor.** Metindeki `COMPILE FAILED` sonucunu öncelikli sayın. Önceki derlemeden kalan bir HEX dosyasını yeni çıktı sanmayın.
- **D2’de PWM uyarısı var.** Klasik Uno’da donanımsal PWM için D3, D5, D6, D9, D10 veya D11 kullanın. Eksen örneği D2’de dijital darbe ürettiği için bu sınırlamadan etkilenmez.
- **Wokwi yalnızca dosyayı kontrol ediyor.** CLI ve anahtarın sunucunun çalıştığı ortamda bulunduğunu doğrulayın. Gizli anahtarı tanılama mesajlarında paylaşmayın.
- **Port meşgul.** Aynı porta bağlı başka bir seri monitörü kapatın. Kartı ve yükleme hedefini tekrar doğrulayın.
