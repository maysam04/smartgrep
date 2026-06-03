🔍 SmartGrep v2

SmartGrep v2, geleneksel metin arama araçlarının ötesine geçerek anlamsal (semantic), bulanık (fuzzy) ve regex tabanlı aramayı tek bir modern web arayüzünde birleştiren gelişmiş bir kod ve metin analiz aracıdır.

Python ve Streamlit ile geliştirilmiş olup, çoklu iş parçacığı (multithreading) mimarisi sayesinde büyük kod tabanlarında yüksek performanslı arama sağlar.

🚀 Özellikler
📁 Çift Modlu Çalışma
Yerel Klasör Tarama: Tüm proje dizinlerini derinlemesine analiz eder.
Tek Dosya Yükleme: Dosyayı yükleyerek RAM üzerinde anlık arama yapar.
🧠 Hibrit Arama Motoru
Semantic (Anlamsal) Arama
Eş anlamlıları yakalayabilir (signin → login)
Fuzzy (Bulanık) Arama
Yazım hatalarını tolere eder (loginn, autentication)
Regex Arama
Gelişmiş desen eşleştirme (def .*\\(.*\\): vb.)
⚡ Performans
concurrent.futures ile paralel dosya işleme
Büyük projelerde hızlı tarama (multi-threaded scanning)
🖥️ Modern Web Arayüzü
Streamlit tabanlı UI
Dark mode destekli arayüz
Dosya uzantısı filtreleme
İnteraktif sonuç kartları
🛠️ Teknoloji Yığını
Dil: Python 3.9+
Arayüz: Streamlit
Paralel İşleme: concurrent.futures (ThreadPoolExecutor)
Regex Motoru: re
Arama Algoritmaları: Semantic + Fuzzy matching
📦 Kurulum
1. Repository’yi Klonla
git clone https://github.com/KULLANICI_ADIN/smartgrep.git
cd smartgrep
2. Virtual Environment Oluştur
python -m venv venv

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate
3. Bağımlılıkları Yükle
pip install -r requirements.txt
4. Uygulamayı Çalıştır
streamlit run app.py
📂 Proje Yapısı
smartgrep/
│
├── app.py              # Streamlit web arayüzü ve tab yönetimi
├── search_engine.py    # Çoklu iş parçacıklı arama motoru çekirdeği
├── semantic_search.py  # Anlamsal eşleştirme sistemi
├── formatter.py        # Log formatlayıcı (v1 kalıntısı)
├── .gitignore
└── requirements.txt
⚙️ Çalışma Mantığı

SmartGrep v2 üç farklı arama stratejisini birleştirir

---

## 🧪 Test Senaryoları ve Örnek Aramalar

Uygulamanın tüm yeteneklerini (Fuzzy, Semantic, Regex ve Dosya Yükleme) test etmek için aşağıdaki örnek senaryoları panel üzerinde deneyebilirsiniz:

### 1. Bulanık Arama (Fuzzy Mode) Testi
Kullanıcı hatalı yazsa bile akıllı skorlama algoritmasının nasıl çalıştığını görün.
* **Arama Tipi:** `Anlamsal & Bulanık`
* **Aranacak Kelime:** `loginn` veya `autentication`
* **Beklenen Sonuç:** Sistem bu hataları tolere eder, orijinal `login` veya `auth` satırlarını mavi **FUZZY** rozetiyle ve `%80+` skorla listeler.

### 2. Anlamsal Arama (Semantic Mode) Testi
Kelimeler arasındaki bağlamsal ilişkiyi test edin.
* **Arama Tipi:** `Anlamsal & Bulanık`
* **Aranacak Kelime:** `signin`
* **Beklenen Sonuç:** Kod tabanında doğrudan `signin` kelimesi geçmese bile, `semantic_search.py` içindeki haritalama sayesinde içinde `login` geçen tüm satırlar **SEMANTIC** etiketiyle listelenir.

### 3. Düzenli İfade (Regex Mode) Testi
Gelişmiş kalıp eşleştirme motorunu test edin.
* **Arama Tipi:** `Düzenli İfade (Regex)`
* **Aranacak Kelime:** `def .*\(.*\):`
* **Beklenen Sonuç:** Projedeki tüm `if` veya `for` gürültüleri temizlenir; ekrana yeşil **REGEX** rozetiyle sadece ve sadece gerçek Python fonksiyon tanımlamaları dökülür.

### 4. Harici Dosya Analizi Testi
* **Sekme:** `📤 Tek Dosya Yükle & Ara`
* **Aksiyon:** Bilgisayarınızdan herhangi bir harici `.txt`, `.log` veya `.py` dosyasını sürükleyip bırakın ve yukarıdaki kelimelerle arama yapın.
* **Beklenen Sonuç:** Yüklenen dosya diske kaydedilmeden doğrudan RAM üzerinde saliseler içinde taranır.

Semantic Layer: Kelimeler arası anlam ilişkisini yakalar
Fuzzy Layer: Yazım hatalarını normalize eder
Regex Layer: Kesin desen eşleşmesi sağlar

Sonuçlar skorlanır ve en alakalı eşleşmeler üstte gösterilir.
