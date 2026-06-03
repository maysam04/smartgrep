import streamlit as st
import os
import time
import re
from search_engine import scan_directory, calculate_score, detect_match_type
from semantic_search import expand_query

# Sayfa Ayarları
st.set_page_config(
    page_title="SmartGrep v2",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Başlık
st.title("🔍 SMARTGREP v2")
st.markdown("### *Gelişmiş Anlamsal, Bulanık ve Regex Arama Motoru*")
st.write("---")

# Yan Menü (Sidebar) Ayarları
st.sidebar.header("🛠️ Genel Ayarlar")

# Arama Modu Seçimi (Regex mi, Normal mi?)
search_type = st.sidebar.radio(
    "Arama Tipi:",
    ["Anlamsal & Bulanık (Semantic/Fuzzy)", "Düzenli İfade (Regex)"]
)
regex_mode = True if search_type == "Düzenli İfade (Regex)" else False

# ANA EKRAN: Sekme Tasarımı (Klasör Arama vs Dosya Yükleme)
tab1, tab2 = st.tabs(["📁 Yerel Klasör Tarama", "📤 Tek Dosya Yükle & Ara"])

results = []
elapsed_time = 0.0
query = ""

# ------------------ SEKMELERİN İÇERİĞİ ------------------

with tab1:
    st.subheader("Bilgisayardaki Bir Klasörü Tara")
    target_path = st.text_input("Taranacak Dizin (Path):", value=".", key="folder_path")
    file_type = st.text_input("Dosya Türü Filtresi (Örn: py, txt):", value="", key="folder_filter").strip().lower()
    folder_query = st.text_input("Aranacak Kelime / Regex:", placeholder="Örn: auth, login", key="folder_q")
    
    if st.button("Klasörü Tarar", type="primary", key="btn_folder"):
        query = folder_query
        if not query:
            st.warning("⚠️ Lütfen bir arama terimi girin!")
        else:
            with st.spinner("Klasör taranıyor..."):
                start_time = time.time()
                results = scan_directory(target_path, query, regex_mode=regex_mode)
                if file_type:
                    results = [r for r in results if r["file"].lower().endswith(f".{file_type}")]
                elapsed_time = time.time() - start_time

with tab2:
    st.subheader("Dışarıdan Dosya Yükle ve İçinde Ara")
    uploaded_file = st.file_uploader("Aranacak dosyayı sürükleyin veya seçin", type=["txt", "py", "json", "log", "md"])
    file_query = st.text_input("Aranacak Kelime / Regex:", placeholder="Örn: auth, login", key="file_q")
    
    if st.button("Yüklenen Dosyada Ara", type="primary", key="btn_file"):
        query = file_query
        if not uploaded_file:
            st.error("❌ Lütfen önce bir dosya yükleyin!")
        elif not query:
            st.warning("⚠️ Lütfen bir arama terimi girin!")
        else:
            with st.spinner("Dosya içeriği analiz ediliyor..."):
                start_time = time.time()
                
                # Yüklenen dosyayı satır satır oku
                bytes_data = uploaded_file.read()
                lines = bytes_data.decode("utf-8").splitlines()
                
                # Sorguyu genişlet veya regex olarak koru
                query_words = [query] if regex_mode else expand_query(query)
                
                # Dosya içi arama döngüsü
                for line_num, line in enumerate(lines, start=1):
                    clean_line = line.strip()
                    matched = False
                    match_type = ""
                    score = 0.0
                    
                    if regex_mode:
                        if re.search(query, clean_line, re.IGNORECASE):
                            matched = True
                            match_type = "REGEX"
                            score = 100.0
                    else:
                        # Tam veya Anlamsal Eşleşme kontrolü
                        for word in query_words:
                            if word.lower() in clean_line.lower():
                                matched = True
                                match_type = detect_match_type(word, clean_line)
                                score = 100.0
                                break
                        # Bulanık (Fuzzy) kontrolü
                        if not matched:
                            for word in query_words:
                                s = calculate_score(word, clean_line)
                                if s >= 85:  # Belirlediğimiz yeni baraj değeri
                                    matched = True
                                    match_type = "FUZZY"
                                    score = s
                                    break
                                    
                    if matched:
                        results.append({
                            "file": uploaded_file.name,
                            "line_num": line_num,
                            "line": line,
                            "type": match_type,
                            "score": score
                        })
                elapsed_time = time.time() - start_time

# ------------------ SONUÇLARI GÖSTERME ALANI ------------------
st.write("---")
if query:  # Eğer bir arama tetiklendiyse
    if results:
        st.success(f"🎯 {len(results)} sonuç {elapsed_time:.4f} saniyede başarıyla bulundu!")
        
        for res in results:
            with st.container():
                col_info, col_code, col_score = st.columns([3, 7, 2])
                
                with col_info:
                    st.markdown(f"📁 **Dosya:** `{res['file']}`")
                    st.markdown(f"🔢 **Satır:** `{res['line_num']}`")
                    
                with col_code:
                    st.code(res['line'].strip(), language="python" if res['file'].endswith('.py') else None)
                    
                with col_score:
                    badge_color = "🟢" if res['type'] in ["EXACT", "REGEX"] else "🔵"
                    st.markdown(f"{badge_color} **{res['type']}**")
                    st.markdown(f"📊 Skor: `{res['score']:.1f}`")
            st.write("---")
    else:
        st.info("🔍 Eşleşen herhangi bir satır bulunamadı.")