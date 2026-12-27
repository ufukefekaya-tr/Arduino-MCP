# Neyi doğruladık?

[Kuruluma dön](../README.md) · [Testi yeniden çalıştır](../README.md#yerel-test)

## Yerel ölçüm · 27 Aralık 2026

Linux üzerinde [0.24.1 kaynak sürümünü](https://github.com/PhamAnhHoangg/Arduino-IDE-MCP/commit/841bc582c74d9d869f30125f34980424870d4eaa) stdio üzerinden gerçek MCP istemcisiyle açtık. Sunucu 23 araç bildirdi. İki programı `check_sketch` ile derledik ve `size` ile ölçtük. Arduino CLI 1.6.1, arduino:avr 1.8.8 ve klasik Uno kullandık. Bağımsız CLI derlemesi de aynı HEX dosyalarını verdi.

| Örnek | Flash | RAM | Yerel yürütme |
|---|---:|---:|---|
| IlkDeneme | 1.964 bayt | 194 bayt | D13’te 3 açma ve 3 kapama, tek bir UNO_OK satırı |
| EksenTesti | 858 bayt | 9 bayt | D2’de 2.500 + 2.500 yükselen kenar, D3 yön değişimi, D4 bitiş |

[Denetleyici](../dogrulama/kontrol.cjs) HEX dosyasını açık kaynak [AVR8js 0.21.2](https://github.com/wokwi/avr8js) ile 16 MHz modelinde çalıştırır. Kasıtlı olarak her yönde bir eksik darbe üreten sürüm derlendi fakat davranış kontrolünde reddedildi. Bu testi yinelemek için eksen örneğinin bir kopyasında döngü sınırını 2499 yapın. Yeni HEX dosyasını aynı denetleyiciye verin. Sıfırdan farklı çıkış kodu beklenir.

SHA-256 değerleri bu derlemelere aittir. Farklı derleyici sürümleri farklı dosyalar üretebilir.

```text
b79ac8e6cfffe22cec41000432e747e36327958a6b86ce59dc4402bf8ae9826c  IlkDeneme.ino.hex
219dab5ff0f36783f03a5e0eb92676e4e8632832123f6965f64719ccf17d5646  EksenTesti.ino.hex
```

## Diğer kanıtların kapsamı

- **Gerçek kart.** Geliştirici [Nano 33 IoT yüklemesini ve Mega 2560 denemesini](https://github.com/PhamAnhHoangg/Arduino-IDE-MCP/blob/841bc582c74d9d869f30125f34980424870d4eaa/README.md#L536-L577) belgeliyor. [Fan projesinin kaynak ve gösterimleri](https://github.com/PhamAnhHoangg/ELEGOO-2560-fan-OpenCV) ayrı depoda. Biz fiziksel karta yükleme yapmadık.
- **Duino Ride.** [0.4.0 sürüm kaydı](https://github.com/Therecalloftheonion/Duino-Ride/blob/3e5b28780ec63aea9b5577cb29ced17158b426db/docs/release-notes-v0.4.0.md#L60-L65) yerel simülatörün MCP üzerinden test edildiğini bildiriyor. Windows uygulamasını bu denemede çalıştırmadık.
- **Wokwi.** Ana sunucunun `simulate` aracına IlkDeneme dosyasını verdik. Çevrimdışı devre kontrolü eşleşti. Yanıt `NOT SIMULATED` oldu. Buluta dosya göndermedik. [Wokwi CLI proje testleri](https://github.com/wokwi/wokwi-cli/actions/runs/50490246375) kendi örneklerine aittir.
- **Sınır.** Bu sonuçlar fiziksel hareket, yüklü motor davranışı, kablolama güvenliği veya üç sunucunun birlikte uçtan uca çalışmasını doğrulamaz.
