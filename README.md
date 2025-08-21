# OceanLine - Gemi Lojistiği Tanıtım Sitesi

Bu proje, gemi lojistiği (deniz taşımacılığı) için modern ve mobil uyumlu bir tanıtım sayfasıdır. Statik dosyalardan oluşur; ek kurulum gerektirmez.

## Dosyalar
- index.html — Sayfa yapısı
- styles.css — Stil dosyası
- script.js — Basit etkileşimler (takip simülasyonu, iletişim formu bildirimi)

## Çalıştırma
1. Klasörü açın: C:\\Users\\yilma\\Desktop\\ship_Cursor
2. index.html dosyasını tarayıcıda açın.

İsterseniz bir geliştirme sunucusu ile de çalıştırabilirsiniz:
```bash
npx --yes live-server --open=index.html
```

## Özellikler
- Hero, hizmetler, takip, hakkımızda ve iletişim bölümleri
- Konteyner numarası doğrulaması (örnek: ABCD1234567)
- Koyu tema ve responsive tasarım

## Özelleştirme
- Renkler için styles.css içindeki :root değişkenlerini düzenleyin.
- Metin içeriklerini index.html üzerinden güncelleyin.
- Gerçek takip için script.js içindeki mockTracking fonksiyonunu API çağrılarıyla değiştirin.

Telif © OceanLine. Tüm hakları saklıdır.
