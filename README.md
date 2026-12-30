# Arduino ve ESP32 için MCP · Türkçe kurulum rehberi

Projenizin dosyasına göre başlayın. İki sunucuyu aynı istemciye ekleyebilir veya yalnızca ihtiyacınız olanı kurabilirsiniz.

| Elimde ne var? | Sunucu | İlk kontrol |
|---|---|---|
| Arduino Uno için `.ino` | [Arduino IDE MCP 0.24.1](#kurulum) | `check_sketch` ile derleyin, [yerel testte](#yerel-test) `UNO_OK` arayın. |
| Klasik ESP32 için `.ino` | [Aynı Arduino MCP ve ESP32 çekirdeği](rehber/ESP32_MCP.md#arduino-ile-esp32) | [Esp32Seri](ornekler/Esp32Seri/Esp32Seri.ino) örneğini `esp32:esp32:esp32` için derleyin. |
| ESP-IDF projesi, `CMakeLists.txt` ve `main/` | [Espressif ESP-IDF MCP v6.1.1](rehber/ESP32_MCP.md#esp-idf-kurulumu) | Geçici bir proje oluşturup `build_project` ile derleyin. |

**[İki sunucuyu aynı istemciye ekleyin](rehber/ESP32_MCP.md#ortak-kurulum)** · [ESP32 testleri ve sınırları](rehber/ESP32_MCP.md#testler)

Bu depoda Arduino sunucusunun kaynak kodu bulunur. ESP-IDF sunucusu Espressif’in kendi SDK’sı ile ayrıca kurulur. Aşağıdaki başlangıç adımları Uno içindir.

## Arduino Uno ile ilk deneme

Bir Uno programını yapay zekâya derletin, pinleri kontrol edin ve kartınız yoksa çıktıyı bilgisayarınızda sınayın. İlk örnekte kartın üzerindeki LED üç kez yanıp sönüyor ve seri bağlantıdan `UNO_OK` geliyor. Harici devre gerekmiyor.

Bu depo [PhamAnhHoangg tarafından geliştirilen Arduino IDE MCP](https://github.com/PhamAnhHoangg/Arduino-IDE-MCP) projesinin bağımsız Türkçe uyarlamasıdır. [Özgün İngilizce belge](README.en.md) · [MIT lisansı](LICENSE) · [Ölçümler ve kaynaklar](rehber/DOGRULAMA.md)

| Ne yapmak istiyorum? | Nereden başlamalıyım? |
|---|---|
| Kodumu denetlemek ve derlemek | [Ana MCP kurulumu](#kurulum) |
| Kartsız, çevrimdışı bir örnek çalıştırmak | [İki örneğin yerel testi](#yerel-test) |
| Sanal girişleri, LCD veya OLED ekranını yönetmek | [Duino Ride](#duino-ride) |
| Devreyi tarayıcıda görmek veya bulutta sınamak | [Wokwi](#wokwi) |
| Kendi kartımda seri yanıt almak | [Fiziksel kart](#fiziksel-kart) |

Ana sunucu için Duino Ride veya Wokwi kurmanız gerekmez. Yerel denemelerde yapay zekâ hesabı da gerekmez. Seçtiğiniz yapay zekâ istemcisinin kendi ücretleri olabilir.

## Kurulum

Python 3.10 veya üzeri, Git ve [Arduino CLI](https://arduino.github.io/arduino-cli/latest/installation/) kurun. İlk indirmeler internet gerektirir. Terminalde şu komutları çalıştırın.

```sh
git clone https://github.com/ufukefekaya-tr/Arduino-MCP.git
cd Arduino-MCP
arduino-cli version
arduino-cli core update-index
arduino-cli core install arduino:avr@1.8.8
```

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe rehber/ayar.py
```

**Linux ve macOS**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python rehber/ayar.py
```

Ayar betiği bilgisayarınızdaki gerçek dosya yollarını bulur ve yapılandırmayı ekrana yazdırır. Mevcut ayar dosyalarınızı değiştirmez. Depoyu taşırsanız betiği tekrar çalıştırın.

- **Claude Desktop** için [yerel sunucu ayarlarında](https://modelcontextprotocol.io/docs/develop/connect-local-servers) mevcut `mcpServers` nesnesine `arduino-uno` girdisini ekleyin. Dosya boşsa çıktının tamamını kullanın. Uygulamayı tamamen kapatıp açın. Bu JSON tüm araçları sunar. Kart işlemlerinin her birinde onay isteyin.
- **Codex** için işletim sisteminize ait son komutun sonuna ` --codex` ekleyin. Çıkan TOML bölümünü [Codex ayar dosyasına](https://developers.openai.com/codex/mcp/) bir kez ekleyin. Başlangıçta yalnızca `check_sketch`, `pin_check` ve `size` açıktır. Bulut simülasyonu ve fiziksel yükleme bu listede yoktur. [Araç izinleri](https://developers.openai.com/codex/config-reference/).
- **Claude Code** için özgün eklentiyi kullanmak isterseniz [geliştiricinin kurulumunu](README.en.md#quick-start) izleyin. Aynı sunucuyu iki kez eklemeyin. Bu rehberdeki Uno ayarının aksine özgün sunucunun varsayılan kartı Nano 33 IoT’dir.

### İlk talimat

İstemcide depo klasörünü açın. İstemci klasörü göremiyorsa örneğin tam dosya yolunu verin.

> ornekler/IlkDeneme/IlkDeneme.ino dosyasını arduino:avr:uno için check_sketch ile derle. pin_check ve size ile pinleri ve bellek kullanımını denetle. Derleyicinin sonuç satırını ve varsa hatalı satırı göster. Kart arama, karta yükleme, seri port açma veya buluta gönderme.

Başarı için `COMPILE OK` satırını arayın. Hata oluştuğunda araç yanıtının `isError` alanı tek başına güvenilir olmayabilir. Derleme kartta çalışmayı doğrulamaz. Kartta veya benzetimde seri yanıtı ayrıca kontrol edin.

## Yerel test

Bu yol için MCP istemcisi, fiziksel kart ve bulut anahtarı gerekmez. Yukarıdaki Arduino CLI adımlarından sonra [Node.js](https://nodejs.org/) 20.19 veya üzerini kurun. Depo kökünden çalıştırın.

```sh
npm --prefix dogrulama ci --ignore-scripts --no-audit --no-fund
arduino-cli compile --fqbn arduino:avr:uno --output-dir derleme/led ornekler/IlkDeneme
node dogrulama/kontrol.cjs led derleme/led/IlkDeneme.ino.hex
arduino-cli compile --fqbn arduino:avr:uno --output-dir derleme/eksen ornekler/EksenTesti
node dogrulama/kontrol.cjs eksen derleme/eksen/EksenTesti.ino.hex
```

| Örnek | [AVR8js](https://github.com/wokwi/avr8js) ile ölçülen koşul |
|---|---|
| [İlk deneme](ornekler/IlkDeneme/IlkDeneme.ino) | D13’te üç açma ve üç kapama, seri hatta bir kez `UNO_OK` |
| [Eksen testi](ornekler/EksenTesti/EksenTesti.ino) | D2’de 2.500 ileri ve 2.500 geri darbe, D3’te yön değişimi, D4’te bitiş |

200 tam adım/devir ve 8 mm/devir ilerleyen bir vida varsayarsak 2.500 darbe teorik olarak 100 mm eder. Burada yalnızca mikrodenetleyicinin çıkışları ölçülür. Eksen örneğinde limit anahtarı, hız rampası ve mekanik koruma yoktur. Gerçek makineye bağlamayın.

## Duino Ride

Windows üzerinde yerel AVR simülasyonu için [Duino Ride v0.4.0](https://github.com/Therecalloftheonion/Duino-Ride/releases/tag/v0.4.0) sayfasından `DuinoRide-Setup.exe` dosyasını indirin. İsterseniz taşınabilir paketi kullanın. Kurulumda mevcut Arduino IDE’nizi koruyabilirsiniz. Dosyanın SHA-256 değerini sürümdeki `SHA256SUMS.txt` ile karşılaştırın.

1. Standart kurulumdan sonra PowerShell’de aşağıdaki komutu çalıştırın.
2. Yazdırılan sunucu girdisini mevcut MCP ayarınıza ekleyin. Taşınabilir sürümde `DuinoRide-MCP.exe` yanına `arduino-cli.exe` koyun veya CLI yolunu `--cli` ile belirtin.
3. İstemciyi yeniden açın. `duino_ride_info` ile derleyiciyi kontrol edin. Codex için [geliştiricinin TOML örneği](https://github.com/Therecalloftheonion/Duino-Ride/blob/v0.4.0/docs/mcp.md#quick-start) kullanılabilir.

```powershell
& "$env:LOCALAPPDATA\Programs\Duino Ride\duino-ride-mcp.exe" --print-config
```

> Duino Ride sunucusunda sim_start ile ornekler/IlkDeneme klasörünün tam yolunu kullan. Oturum adı deneme, fqbn arduino:avr:uno olsun. sim_run ile 2500 ms ilerlet. sim_get_serial ile UNO_OK metnini kontrol et. sim_get_state ile D13 değişimlerini göster ve sim_stop ile oturumu kapat.

Bu sürüm Uno, Nano, Mega ve belirli AVR kartlarını destekler. ESP32 için [Wokwi seri monitör örneğini](rehber/ESP32_MCP.md#wokwi) inceleyin. [Duino Ride araçları ve sınırları](https://github.com/Therecalloftheonion/Duino-Ride/blob/v0.4.0/docs/mcp.md).

## Wokwi

**Tarayıcıyla başlamak için** [Wokwi Uno editöründe](https://wokwi.com/projects/new/arduino-uno) yeni proje açın. [İlk deneme kodunu](ornekler/IlkDeneme/IlkDeneme.ino) `sketch.ino` içine ve [devre tanımını](ornekler/IlkDeneme/diagram.json) `diagram.json` içine kopyalayın. Simülasyonu başlatın. Dahili L LED’ini ve seri monitörde `UNO_OK` satırını izleyin.

**Ana MCP üzerinden otomatik denemek için** [Wokwi CLI](https://docs.wokwi.com/wokwi-ci/cli-installation) kurun. [Wokwi CI panelinden](https://wokwi.com/dashboard/ci) aldığınız anahtarı istemcinin güvenli ortamında `WOKWI_CLI_TOKEN` olarak tanımlayın. Anahtarı sohbete, projeye veya Git’e koymayın. Yalnızca buluta yüklenmesine izin verilen örnekleri kullanın. Codex’te bu yolu seçerseniz `enabled_tools` dizisine `"simulate"` ekleyin ve ana sunucu tablosunda, `.env` bölümünden önce `env_vars = ["WOKWI_CLI_TOKEN"]` tanımlayın.

> simulate aracını ornekler/IlkDeneme/IlkDeneme.ino için çağır. diagram.json aynı klasörde. fqbn arduino:avr:uno, expect ["UNO_OK"], seconds 5 olsun. Sonuçta PASS veya FAIL satırını ve seri çıktıyı göster. Fiziksel karta yükleme yapma.

`NOT SIMULATED` görürseniz yalnızca devre dosyası kontrol edilmiştir. Wokwi CLI ve erişim anahtarının sunucuya ulaştığını doğrulayın.

**Alternatif olarak** [Wokwi’nin kendi deneysel MCP sunucusu](https://docs.wokwi.com/wokwi-ci/mcp-support) ayrı bir stdio girdisi olarak eklenebilir. Komut `wokwi-cli`, bağımsız değişkenler `["mcp"]` ve gizli ortam değişkeni `WOKWI_CLI_TOKEN`. Ana MCP’nin `simulate` aracı için ikinci sunucu gerekmez.

[Ücretsiz CI planı](https://docs.wokwi.com/wokwi-ci/getting-started) ayda 50 dakika ve çalıştırma başına 5 dakika sağlar. [Tarayıcı planları](https://wokwi.com/pricing) ayrı değerlendirilir.

## Fiziksel kart

Önce kart modelini ve USB portunu `arduino-cli board list` ile doğrulayın. Çalışan programın yedeği yoksa üzerine yazmayın. `test_on_board` yükleme yapabilir. Kartı, portu ve yüklenecek dosyayı kontrol ederek ayrıca onay verin. İlk test için yalnızca harici devre bağlı olmayan bir Uno ve LED örneğini kullanın. Seri monitör hızı 9600 baud olmalıdır. Tek seferlik mesajı kaçırırsanız monitör açıkken kartı sıfırlayın.

[23 aracın Türkçe özeti ve sorun giderme](rehber/ARACLAR.md) · [Geliştirici testleri ve yerel bulgular](rehber/DOGRULAMA.md)

## Kaynak ve lisans

Özgün yazılım © 2026 PhamAnhHoangg. Kaynak sürüm [0.24.1](https://github.com/PhamAnhHoangg/Arduino-IDE-MCP/tree/841bc582c74d9d869f30125f34980424870d4eaa). Türkçe belgeler, yeni örnekler ve test yardımcıları Ufuk Efe Kaya tarafından sunulur ve aynı [MIT lisansı](LICENSE) kapsamındadır. Özgün sunucu, araç adları ve eklenti dili korunmuştur.

[Duino Ride](https://github.com/Therecalloftheonion/Duino-Ride) AGPL-3.0-or-later, [Wokwi CLI](https://github.com/wokwi/wokwi-cli) MIT lisanslı ayrı projelerdir. Kodları bu depoya dahil edilmemiştir. Wokwi hizmet koşulları ayrıca geçerlidir.

[ESP-IDF MCP](https://github.com/espressif/esp-idf/blob/v6.1.1/tools/idf_py_actions/mcp_ext.py) Espressif Systems tarafından Apache-2.0 lisansıyla sunulur. [ESP32 kaynakları ve lisans ayrımı](rehber/ESP32_MCP.md#kaynaklar). ESP-IDF ve Arduino-ESP32 bu depoda dağıtılmaz.

Arduino® bir Arduino S.r.l. ticari markasıdır. Bu bağımsız rehber Arduino, Espressif, Duino Ride veya Wokwi tarafından yayımlanmamıştır ve bu kuruluşların onayı anlamına gelmez. [Arduino marka kuralları](https://www.arduino.cc/en/trademark/).
