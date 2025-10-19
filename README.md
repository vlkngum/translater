# 🎤 Sistem Sesleri Çeviri Uygulaması

Gerçek sistem seslerini yakalayıp Whisper AI ile çeviren Python uygulaması.

## ✨ Özellikler

- **🎵 Gerçek Sistem Sesleri**: YouTube, müzik, video seslerini yakalar
- **🤖 Whisper AI**: OpenAI'nin güçlü ses tanıma modeli
- **🌐 Çok Dilli Çeviri**: 100+ dil desteği
- **⚡ Gerçek Zamanlı**: Canlı çeviri
- **🎧 Ses Cihazı Seçimi**: Farklı mikrofon ve ses cihazları

## 🚀 Kurulum

### 1. Gereksinimleri Yükleyin

```bash
pip install -r requirements.txt
```

### 2. Sistem Seslerini Yakalamak İçin (Windows)

**Stereo Mix** özelliğini etkinleştirin:
1. Ses simgesine sağ tıklayın
2. "Ses ayarlarını aç" seçin
3. "Ses kontrol paneli" → "Kayıt" sekmesi
4. Boş alana sağ tıklayın → "Devre dışı bırakılmış cihazları göster"
5. "Stereo Mix" öğesine sağ tıklayın → "Etkinleştir"

## 📖 Kullanım

### Temel Kullanım

```bash
python system_audio_translator.py
```

### Gelişmiş Seçenekler

```bash
# Model boyutunu belirt
python system_audio_translator.py --model large

# Dilleri belirt
python system_audio_translator.py --source-lang en --target-lang tr

# Ses cihazını seç
python system_audio_translator.py --device 1

# Mevcut cihazları listele
python system_audio_translator.py --list-devices
```

### Komut Satırı Parametreleri

| Parametre | Açıklama | Varsayılan |
|-----------|----------|------------|
| `--model` | Whisper model boyutu (tiny/base/small/medium/large) | base |
| `--source-lang` | Kaynak dil kodu | auto |
| `--target-lang` | Hedef dil kodu | tr |
| `--device` | Ses cihazı ID'si | None |
| `--list-devices` | Cihazları listele | False |
| `--sample-rate` | Örnekleme hızı (Hz) | 16000 |
| `--chunk-duration` | Chunk süresi (saniye) | 5 |

## 🎵 Desteklenen Diller

### Kaynak Diller (Whisper)
- İngilizce (en)
- Türkçe (tr)
- Almanca (de)
- Fransızca (fr)
- İspanyolca (es)
- İtalyanca (it)
- Japonca (ja)
- Korece (ko)
- Çince (zh)
- Arapça (ar)
- Ve daha fazlası...

### Hedef Diller (Google Translate)
100+ dil desteği

## 🔧 Model Boyutları

| Model | Boyut | Hız | Doğruluk |
|-------|-------|-----|----------|
| tiny | ~39 MB | En Hızlı | Düşük |
| base | ~74 MB | Hızlı | Orta |
| small | ~244 MB | Orta | İyi |
| medium | ~769 MB | Yavaş | Çok İyi |
| large | ~1550 MB | En Yavaş | En İyi |

## 💡 Kullanım Senaryoları

### 1. YouTube Videoları
```bash
python system_audio_translator.py --source-lang en --target-lang tr
```

### 2. Müzik Sözleri
```bash
python system_audio_translator.py --source-lang auto --target-lang tr
```

### 3. Podcast'ler
```bash
python system_audio_translator.py --model small --source-lang en --target-lang tr
```

### 4. Canlı Yayınlar
```bash
python system_audio_translator.py --chunk-duration 3 --model base
```

## 🛠️ Sorun Giderme

### Ses Cihazı Bulunamıyor
```bash
python system_audio_translator.py --list-devices
```

### Düşük Performans
- Daha küçük model kullanın: `--model tiny`
- Chunk süresini artırın: `--chunk-duration 10`

### Çeviri Kalitesi Düşük
- Daha büyük model kullanın: `--model large`
- Kaynak dili belirtin: `--source-lang en`

## 📁 Proje Yapısı

```
📁 translate/
├── 📄 system_audio_translator.py  # Ana uygulama
├── 📄 requirements.txt            # Python bağımlılıkları
├── 📄 README.md                   # Bu dosya
├── 📄 index.html                  # Web transkript sayfası
├── 📄 translate.html              # Web çeviri sayfası
├── 📄 system-audio.html           # Web sistem sesleri sayfası
└── 📄 layout.js                   # Web layout
```

## 🌐 Web Arayüzü

Proje aynı zamanda web arayüzü de içerir:
- **Transkript**: Mikrofon seslerini metne çevirir
- **Çeviri**: Konuşmaları farklı dillere çevirir
- **Sistem Sesleri**: Mikrofon üzerinden sistem seslerini dinler

Web arayüzünü kullanmak için `index.html` dosyasını tarayıcıda açın.

## ⚠️ Önemli Notlar

1. **İlk Çalıştırma**: Whisper modeli ilk kez indirileceği için internet bağlantısı gereklidir
2. **Sistem Sesleri**: Stereo Mix veya benzeri özellik gerekebilir
3. **Performans**: Büyük modeller daha fazla RAM kullanır
4. **Dil Desteği**: Bazı diller daha iyi tanınabilir

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/AmazingFeature`)
3. Commit yapın (`git commit -m 'Add some AmazingFeature'`)
4. Push yapın (`git push origin feature/AmazingFeature`)
5. Pull Request oluşturun

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 🙏 Teşekkürler

- [OpenAI Whisper](https://github.com/openai/whisper) - Ses tanıma
- [Google Translate](https://translate.google.com/) - Çeviri API'si
- [SoundDevice](https://github.com/spatialaudio/python-sounddevice) - Ses yakalama
