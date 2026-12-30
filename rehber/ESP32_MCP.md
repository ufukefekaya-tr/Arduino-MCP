# ESP32 için hangi MCP sunucusunu kurmalıyım?

[Ortak rehbere dön](../README.md) · [İki sunucuyu bağla](#ortak-kurulum) · [Test sonuçları](#testler)

- **`setup()` ve `loop()` içeren bir `.ino` dosyanız varsa** [Arduino yolunu](#arduino-ile-esp32) seçin. Uno ile aynı MCP sunucusunu kullanırsınız. ESP-IDF kurmanız gerekmez.
- **`app_main()`, `main/` ve proje kökünde `CMakeLists.txt` varsa** [ESP-IDF yolunu](#esp-idf-kurulumu) seçin. Espressif’in kendi MCP sunucusu SDK ile gelir. Arduino çekirdeği gerekmez.

İlk denemelerde USB bağlantısı gerekmiyor. Aşağıdaki örnekler klasik ESP32 içindir. ESP32-S3 veya C3 için kendi kartınızın hedef adını seçin.

## Arduino ile ESP32

[Arduino MCP kurulumundaki](../README.md#kurulum) Git, Python, Arduino CLI ve `rehber/ayar.py` adımlarını tamamlayın. Yalnız ESP32 kullanıyorsanız `arduino:avr` kurulumunu atlayabilirsiniz. Kurulu çekirdeği değiştirmeden önce `arduino-cli core list` ile mevcut sürümü kontrol edin. Terminalde `Arduino-MCP` dizininden çalıştırın.

```sh
arduino-cli core update-index --additional-urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli core install esp32:esp32@2.0.17 --additional-urls https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli core list
arduino-cli compile --fqbn esp32:esp32:esp32 --output-dir derleme/esp32 ornekler/Esp32Seri
```

Burada `2.0.17` örneği tekrarlamak için sabitlenen çekirdek sürümüdür. Derleme sonunda `derleme/esp32/Esp32Seri.ino.bin` dosyasını arayın. Linux’ta `No module named serial` hatası alırsanız derleyicinin kullandığı Python ortamına `pyserial` kurun.

`ayar.py` çıktısında sunucunun adı `arduino-uno`, varsayılan kartı Uno’dur. Bu ayarı değiştirmeden her ESP32 çağrısında `fqbn` belirtin. Örnek talimat şöyle olabilir.

> arduino-uno sunucusunda ornekler/Esp32Seri/Esp32Seri.ino dosyasını check_sketch ile derle. fqbn olarak esp32:esp32:esp32 kullan. Sonuçta kart adını ve COMPILE OK veya hata satırını göster. Seri port açma, yükleme yapma.

### Wokwi

[Wokwi ESP32 editöründe](https://wokwi.com/projects/new/esp32) [Esp32Seri.ino](../ornekler/Esp32Seri/Esp32Seri.ino) içeriğini `sketch.ino` sekmesine, [diagram.json](../ornekler/Esp32Seri/diagram.json) içeriğini aynı adlı sekmeye kopyalayın. Simülasyonu başlatın. Beklenen çıktı seri monitörde saniyede bir `ESP32_OK` satırıdır. Örnek 115200 baud kullanır. Yalnızca paylaşılabilir dosyaları tarayıcıya aktarın.

[Uno için yerel AVR testi](../README.md#yerel-test) ESP32 kodunu çalıştırmaz. Arduino MCP’nin `simulate` yanıtında `NOT SIMULATED` varsa yalnızca çevrimdışı devre denetimi yapılmıştır.

## ESP-IDF kurulumu

**Windows, Linux ve macOS için EIM yolu.** [Espressif Installation Manager](https://docs.espressif.com/projects/idf-im-ui/en/latest/) 0.8.1 veya üzerini kurun. Yeni bir kurulumda v6.1.1 ve `mcp` özelliğini seçin. Komut satırı karşılığı aşağıdadır.

```sh
eim install -i v6.1.1 --idf-features=mcp
eim run "idf.py --version"
eim run "idf.py mcp-server --help"
```

Sürüm çıktısının v6.1.1 olduğunu kontrol edin. `eim run` EIM ile yönetilen bir kurulum gerektirir. Birden fazla SDK varsa EIM’de kullandığınız sürümü kontrol edin.

**Linux’ta kaynak koddan kurulum.** EIM kullanmıyorsanız Git, Python 3.12 ve venv, CMake ve Ninja bulunan ayrı bir terminal açın. Arduino sanal ortamını kullanmayın. SDK’yı `Arduino-MCP` deposunun dışında kurun.

```sh
mkdir -p "$HOME/esp"
cd "$HOME/esp"
git clone --branch v6.1.1 --depth 1 https://github.com/espressif/esp-idf.git
cd esp-idf
git submodule update --init --recursive --depth 1
./install.sh esp32 --enable-mcp
. ./export.sh
idf.py --version
idf.py mcp-server --help
```

Yeni terminalde önce `. "$HOME/esp/esp-idf/export.sh"` çalıştırın. `MCP dependencies not available` hatasında doğru SDK sürümünü ve kurulumda `mcp` özelliğini seçtiğinizi kontrol edin. `idf.py mcp-server` tek başına çalıştırıldığında stdio üzerinden istemci mesajı bekler.

### Kartsız kontrol

Etkin ESP-IDF terminalinde `Arduino-MCP` dizinine dönün. İlk komut araçları ve kaynakları listeler, geçici bir proje oluşturur. İkincisi aynı testi yeni bir dizinde tekrarlayıp projeyi derler. İlk derleme test makinesinde yaklaşık 16 dakika sürdü.

```sh
python rehber/esp32_kontrol.py
python rehber/esp32_kontrol.py --build
```

[Kontrol betiği](esp32_kontrol.py) proje dosyalarını ve derlemede boş olmayan `ilk_deneme.bin` çıktısını arar. Geçici dizin çıkışta silinir. Başarı halinde `create_project OK` ve derleme seçiliyse `build_project OK` görünür. Port aranmaz ve karta yazılmaz.

## Ortak kurulum

[Arduino ayar betiğinin](ayar.py) ürettiği `arduino-uno` girdisini koruyun. EIM ile kurduysanız aşağıdaki **tek** `esp-idf` girdisini kullandığınız istemciye ekleyin. İstemci `eim` komutunu bulamazsa tam çalıştırılabilir dosya yolunu yazın.

**Codex** için `config.toml` dosyasına yeni bir tablo ekleyin. Bu örnek yalnızca proje oluşturma ve derlemeye izin verir.

```toml
[mcp_servers.esp-idf]
command = "eim"
args = ["run", "idf.py mcp-server"]
enabled_tools = ["create_project", "build_project"]
startup_timeout_sec = 60
tool_timeout_sec = 1800
```

**Claude Desktop** için aşağıdaki `esp-idf` anahtarını mevcut `mcpServers` nesnesinin içine, `arduino-uno` girdisinden sonra virgülle ayırarak ekleyin. Bu örnekte beş araç da sunulur. Her değişiklik için istemcide onay isteyin.

```json
{
  "mcpServers": {
    "esp-idf": {
      "command": "eim",
      "args": ["run", "idf.py mcp-server"]
    }
  }
}
```

**Kaynak koddan kurduysanız** istemciyi etkin ESP-IDF terminalinden başlatın. Yukarıdaki girdide komutu `idf.py`, argümanları `["mcp-server"]` yapın. Belirli bir projeyi başlangıçta seçmek için `["-C", "/tam/yol/projem", "mcp-server"]` kullanın. Masaüstünden açılan uygulama terminalin ortamını devralmayabilir.

İstemciyi yeniden başlatın. Önce `arduino-uno` altında `check_sketch`, ardından `esp-idf` altında `build_project` göründüğünü kontrol edin. Yeni ve boş bir çalışma klasörüyle başlayın.

> esp-idf sunucusunda create_project ile ilk_deneme projesini oluştur. path olarak seçtiğim mevcut üst klasörün tam yolunu kullan. Sonra build_project çağrısında project_dir olarak oluşan ilk_deneme klasörünün tam yolunu ver. Derleme sonucunu göster. Cihaz arama, hedef değiştirme veya flash işlemi yapma.

`No valid ESP-IDF project directory` hatasında `project_dir` değerinin doğrudan kök `CMakeLists.txt` dosyasını içeren klasörü gösterdiğini kontrol edin.

## Testler

30 Aralık 2026 tarihinde Linux’ta stdio üzerinden yapılan kontroller aşağıdadır.

| Deneme | Ölçülen sonuç |
|---|---|
| Arduino IDE MCP 0.24.1 | 23 araç listelendi. `check_sketch`, Esp32Seri için `COMPILE OK` döndürdü. |
| Arduino CLI 1.6.1, çekirdek 2.0.17 | `esp32:esp32:esp32` hedefi için 262.129 bayt program alanı, 21.400 bayt RAM kullanımı bildirildi. |
| Arduino MCP ve Wokwi | `simulate` devre dosyasını çevrimdışı kontrol etti. Sonuç `NOT SIMULATED`. |
| ESP-IDF v6.1.1, Python 3.12.3, mcp 1.30.0 | 5 araç ve 3 kaynak listelendi. Geçici projede `create_project` ve `build_project` çalıştı. `ilk_deneme.bin` boyutu 142.112 bayttı. |

**Kapanış hatası.** İstemci bağlantısı kapandığında `idf.py` son `Done` mesajını yazarken `ValueError: I/O operation on closed file` verdi. Araç yanıtlarını ve dosyaları kapanıştan önce doğruladık. Bu sürüm birleşiminde sunucu temiz kapanmadı. Bir hatayı değerlendirirken önce ilgili `OK` satırını ve derleme sonucunu kontrol edin.

| ESP-IDF aracı | İşlevi | Bu testte |
|---|---|---|
| `create_project` | Mevcut üst dizinde yeni proje oluşturur. | Çağrıldı |
| `build_project` | Projeyi derler. | Çağrıldı |
| `set_target` | Derleme hedefini değiştirir, önceki derlemeyi etkileyebilir. | Yalnızca listelendi |
| `clean_project` | Derleme çıktılarını temizler. | Yalnızca listelendi |
| `flash_project` | Fiziksel karta yazar. | Yalnızca listelendi |

Kaynak listesinde `project://config`, `project://status` ve `project://devices` görüldü. Cihaz kaynağı okunmadı. Fiziksel kart, seri çıktı, flash, bulut simülasyonu, EIM kurulumu ve masaüstü istemcilerinde birlikte çalışma test edilmedi.

## Kaynaklar

- [Espressif ESP-IDF v6.1.1](https://github.com/espressif/esp-idf/releases/tag/v6.1.1) · [MCP sunucusunun kaynak kodu](https://github.com/espressif/esp-idf/blob/051e4c4eb20346e043cdd47bc388fde75ff8af63/tools/idf_py_actions/mcp_ext.py) · [Apache-2.0](https://github.com/espressif/esp-idf/blob/v6.1.1/LICENSE). Sunucu © 2024–2026 Espressif Systems (Shanghai) CO LTD. SDK içindeki üçüncü taraf bileşenlerin lisansları ayrıca geçerlidir.
- [ESP-IDF MCP kullanımı](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/tools/idf-py.html#esp-idf-mcp-server) · [EIM özellik seçimi](https://docs.espressif.com/projects/idf-im-ui/en/latest/cli_configuration.html) · [Kaynak kurulumunda MCP](https://github.com/espressif/esp-idf/blob/v6.1.1/tools/requirements/requirements.mcp.txt)
- [Arduino-ESP32 kurulumu](https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html) · [Çekirdek 2.0.17 lisansı, LGPL-2.1](https://github.com/espressif/arduino-esp32/blob/2.0.17/LICENSE.md) · [Wokwi ESP32 belgeleri](https://docs.wokwi.com/guides/esp32)
- [Arduino IDE MCP 0.24.1](https://github.com/PhamAnhHoangg/Arduino-IDE-MCP/tree/841bc582c74d9d869f30125f34980424870d4eaa) ve bu depodaki Türkçe örnekler [MIT](../LICENSE) kapsamındadır. Harici SDK ve çekirdek kendi kaynaklarından kurulur.
