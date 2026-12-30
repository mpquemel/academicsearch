# Academic Search Explorer — Kullanıcı Kılavuzu

**Sürüm 1.0.0** · Yazar: **Melhym Quemel** — <mpquemel@gmail.com> · [Proje sayfası](https://github.com/mpquemel/academicsearch)

## 1. Açıklama

**Academic Search Explorer** (`academicsearch`), bir arama terimini doğrudan varsayılan web tarayıcınızdaki parametreli web servislerine göndererek akademik, hukuki ve bilimsel araştırmaları hızlandıran bir NVDA eklentisidir.

**6 kategori** ve **55 servis** içeren bir arama iletişim kutusu sunar — yapay zeka asistanları, bilimsel veri tabanları, hukuk kaynakları, istatistik ve sağlık verileri, gelişmiş arama (dorks) ve üretkenlik araçları — ve terimi önceden kodlanmış olarak doğru arama sayfasında açar; böylece aynı terimi tekrar yazmanıza gerek kalmaz.

Tek bir kısayolla şunları yapabilirsiniz:

- Arama iletişim kutusunu açıp bir kategori seçin (örneğin *Hukuk ve Mevzuat*).
- Bir servis seçin (örneğin *STF İçtihatları* veya *Google Akademik*) ve **Enter** tuşuna basın — tarayıcı, teriminizle birlikte sonuç sayfasını açar.
- URL içinde arama terimi kabul etmeyen servislerde (örneğin *ChatGPT* veya *ZeroGPT*), terim alanı zorunlu olmadan servisin ana sayfasını açın.

## 2. Gereksinimler

- **NVDA 2026.1 veya üzeri** (Python 3.13, 64-bit).
- **Windows 10 veya üzeri**.
- Windows'ta tanımlı bir **varsayılan web tarayıcısı** (servis sayfası bu tarayıcıda açılır).
- Sayfanın tarayıcıda yüklenmesi için **internet bağlantısı** (eklentinin kendisi hiçbir ağ isteği yapmaz).

## 3. Kurulum

1. `academicSearch-1.0.0.nvda-addon` paketini indirin.
2. Dosyayı doğrudan açın veya **NVDA menüsü → Araçlar → Eklenti Mağazası → Harici kaynaktan yükle** yolunu izleyin ve indirdiğiniz dosyayı seçin.
3. Kurulum onay penceresini onaylayın ve istendiğinde NVDA'yı yeniden başlatın.
4. Arama iletişim kutusunu açmak için **NVDA+Shift+P** tuşlarına basın.

Daha sonra kaldırmak için: **NVDA menüsü → Araçlar → Eklenti Mağazası → Yüklü eklentiler → Academic Search Explorer → Kaldır**.

## 4. Komutlar ve Klavye Kısayolları

| Kısayol | Kategori | Eylem |
|---|---|---|
| **NVDA+Shift+P** | Akademik Arama | **Academic Search Explorer** iletişim kutusunu açar. |

İletişim kutusu içinde:

| Kısayol | Denetim |
|---|---|
| **Alt+T** | Arama terimi alanı |
| **Alt+C** | Kategori açılır listesi |
| **Alt+S** | Kullanılabilir servisler listesi |
| **Alt+P** | Ara düğmesi |
| **Alt+O** | Kapat düğmesi |
| **Enter** | Terim alanında aramayı başlatır; listede çift tıklama (Enter) seçili servisi açar |
| **Escape** | İletişim kutusunu kapatır |

Genel girdi hareketini **NVDA menüsü → Tercihler → Girdi Hareketleri → Akademik Arama** bölümünden değiştirebilirsiniz.

## 5. Adım adım kullanım

1. **NVDA+Shift+P** tuşlarına basın. İletişim kutusu, odak arama terimi alanında olacak şekilde açılır.
2. Arama terimini yazın, örneğin `responsabilidade civil inteligência artificial`.
3. **Alt+C** tuşlarına basın ve bir kategori seçin, örneğin *Hukuk ve Mevzuat*.
4. **Alt+S** tuşlarına basın ve ok tuşlarıyla servise gidin, örneğin *STF İçtihatları*.
5. **Enter** (veya **Alt+P**) tuşuna basın. Tarayıcı, terim önceden kodlanmış olarak sonuç sayfasını açar.

> **İpucu.** Servisler listesinde gezinirken NVDA her servisin adını okur. URL içinde arama terimi kabul etmeyen servisler **"ana sayfayı açar"** olarak işaretlenir; bunlar için bir terim yazmanız gerekmez — servisin ana sayfası açılır.

> **Not.** Enter tuşuna bastıktan sonra iletişim kutusu kapanır ve NVDA hangi servisin açıldığını duyurur; örneğin `STF İçtihatları için arama açılıyor`.

### 5.1 Örnek: bir hukuki tezi üç veri tabanında arama

1. **NVDA+Shift+P** → `dano moral arbitramento` yazın → *Hukuk ve Mevzuat* kategorisi → *STF İçtihatları* servisi → **Enter**.
2. Tekrar **NVDA+Shift+P** tuşlarına basın → terim hâlâ orada mı? Yeniden yazın → *Bilimsel Veri Tabanları ve Depolar* kategorisi → *SciELO (Bilimsel Makaleler)* servisi → **Enter**.
3. *Google Akademik* için tekrarlayın.

> **İpucu.** Terim gerektiren bir serviste boş terimle arama başlatırsanız eklenti `Aramadan önce bir arama terimi yazın.` der ve hiçbir sayfa açmaz.

### 5.2 Doğrudan arama desteklemeyen servisler

55 servisten 10 tanesi URL içinde arama terimi kabul etmez: bunlar **"ana sayfayı açar"** şeklinde listelenir ve doğrudan servis sayfasını açar (terim alanı zorunlu değildir):

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (Yapay Zeka Dedektörü), Writer Yapay Zeka Dedektörü, Ahrefs Yapay Zeka İnsancıllaştırıcı, OCR Görüntüden Metne, Grafiati (ABNT Kaynakça Oluşturucu)

## 6. Kategoriler ve Servisler (55 servis)

### Akademik Yapay Zeka (10 servis)

Perplexity AI, Consensus AI, SciSpace (Konular), SciSpace (Yeniden İfade Etme), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Bilimsel Veri Tabanları ve Depolar (18 servis)

Google Akademik, SciELO (Bilimsel Makaleler), SciELO (Derleme Makaleler), SciELO Kitaplar, CAPES Dergiler Portalı, Brezilya Dijital Kütüphanesi (BDTD), USP Dergileri, UniCesumar Dergileri, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Research, OpenAIRE Europe, WorldCat.

### Hukuk ve Mevzuat (5 servis)

Jusbrasil / Jus IA, STF İçtihatları, LexML Brezilya, Federal Mevzuat, JusDh (İnsan Hakları).

### İstatistik ve Sağlık Verileri (9 servis)

IBGE Genel, IBGE Kütüphanesi, IPEA Portalı, PubMed, JAMA Network, BVS Sağlık, BVS Sağlık Ekonomisi, CDC Wonder / VAERS, MeSH Tanımlayıcıları.

### Gelişmiş Arama ve Dorks (7 servis)

Google Drive Akademik Dork, Google PDF Dork, FilePursuit E-Kitaplar, Google Akademik Sınavlar, Docero (PDF Veri Tabanı), Internet Archive, Project Gutenberg.

### Üretkenlik Araçları (6 servis)

ZeroGPT (Yapay Zeka Dedektörü), Writer Yapay Zeka Dedektörü, Ahrefs Yapay Zeka İnsancıllaştırıcı, OCR Görüntüden Metne, Grafiati (ABNT Kaynakça Oluşturucu), Brezilya ISBN Ajansı.

## 7. Yapılandırma

Ayarlar paneli yoktur: eklenti yerleşik katalogla çalışır. Genel kısayol **NVDA menüsü → Tercihler → Girdi Hareketleri → Akademik Arama** bölümünden değiştirilebilir. Kategoriler ve servisler NVDA'nızın dilinde gösterilir (katalog 17 dilde çeviri içerir).

## 8. Gizlilik

Eklentinin kendisi **hiçbir ağ isteği yapmaz**. Yazdığınız terimi okur, seçilen servisin URL'sini oluşturur ve bunu varsayılan tarayıcınıza iletir. Bundan sonrası, tıpkı aramayı doğrudan oraya yazmışsınız gibi, tarayıcı ile servis sayfası arasındadır.

## 9. Sorun Giderme

- **"Hata: akademik servisler veri tabanı kullanılamıyor."** — yerleşik katalog dosyası eksik veya geçersiz; eklentiyi yeniden yükleyin.
- **"Geçerli bir arama servisi seçin."** — listede hiçbir servis seçili değil; ok tuşlarıyla hareket edin ve tekrar deneyin.
- **"Aramadan önce bir arama terimi yazın."** — servis bir terim gerektiriyor; terimi yazın veya "ana sayfayı açar" olarak işaretlenmiş bir servis seçin.
- **"Seçilen servisin URL'si geçersiz."** — katalog girdisi bozuk; eklentiyi yeniden yükleyin.
- **"Tarayıcı açılamadı."** — Windows'ta yapılandırılmış bir varsayılan tarayıcı yok veya tarayıcı açılamadı; bir varsayılan tarayıcı belirleyip tekrar deneyin.
- **İletişim kutusu açılmıyor** — eklentinin etkin olduğunu ve kapanmayı bekleyen başka bir iletişim kutusu olmadığını kontrol edin.

## 10. Sürüm Geçmişi

### 1.0.0

- 6 kategori ve 55 servis ile ilk sürüm.
- Terim, kategori ve servis seçimi içeren arama iletişim kutusu; aramak için Enter.
- Doğrudan URL araması desteklemeyen servisler işaretlenir ve ana sayfayı açar.
- Arayüz ve kılavuz 17 dile çevrildi.

## 11. Lisans

GPL v2 — NVDA ile aynı lisans.

## 12. Katkıda Bulunanlar

- Yazar: Melhym Quemel — <mpquemel@gmail.com>
