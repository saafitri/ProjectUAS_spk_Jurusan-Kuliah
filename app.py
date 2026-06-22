import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# =========================
# CONFIG
# =========================

st.set_page_config(
    page_title="SPK Pemilihan Jurusan",
    page_icon="🎓",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

.stApp {
    background: #f8fafc;
}

h1 {
    color: white;
}

[data-testid="metric-container"] {
    background-color: white;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #4338ca, #6366f1);
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

.stDataFrame {
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================

st.markdown("""
<div style='
background: linear-gradient(to right, #4f46e5, #7c3aed);
padding: 20px;
border-radius: 20px;
color: white;
text-align: center;
margin-bottom: 30px;
box-shadow: 0 8px 20px rgba(0,0,0,0.15);
'>

<h1 style='color:white;font-size:38px;'>
Pemilihan Jurusan Kuliah Terbaik
</h1>

<p style='font-size:16px;'>
Sistem pendukung keputusan untuk membantu menentukan jurusan kuliah terbaik.
</p>

</div>
""", unsafe_allow_html=True)

# =========================
# DATA
# =========================

data = {
    "Jurusan": [
        "Teknik Informatika",
        "Sistem Informasi",
        "Teknik Industri",
        "DKV",
        "Ilmu Komunikasi",
        "Manajemen",
        "Akuntansi",
        "Pendidikan Bahasa Inggris"
    ],

    "Matematika": [95, 90, 88, 72, 70, 80, 86, 68],
    "Bahasa Inggris": [82, 88, 80, 78, 92, 85, 80, 98],
    "Minat Teknologi": [98, 92, 85, 75, 68, 72, 70, 60],
    "Kreativitas": [75, 80, 78, 98, 90, 82, 75, 85],
    "Komunikasi": [78, 82, 80, 88, 95, 90, 82, 92]
}

# =========================
# DATAFRAME
# =========================

df = pd.DataFrame(data)
if "hasil_rekomendasi" not in st.session_state:
    st.session_state.hasil_rekomendasi = None

# =========================
# MENU SIDEBAR
# =========================

menu = st.sidebar.radio(
    "📌 Pilih Menu",
    [
        "Dashboard",
        "Informasi Jurusan",
        "Tes Jurusan",
        "Bobot AHP",
        "Perhitungan SAW",
        "Tentang"
    ]
)
# =========================
# SIDEBAR BOBOT
# =========================

st.sidebar.markdown("---")

# =========================
# BOBOT HASIL AHP
# =========================

bobot = {
    "Matematika": 0.42,
    "Bahasa Inggris": 0.16,
    "Minat Teknologi": 0.26,
    "Kreativitas": 0.09,
    "Komunikasi": 0.07
}

# =========================
# NORMALISASI DATA
# =========================

normalisasi = df.copy()

kriteria = [
    "Matematika",
    "Bahasa Inggris",
    "Minat Teknologi",
    "Kreativitas",
    "Komunikasi"
]

for k in kriteria:
    normalisasi[k] = df[k] / df[k].max()

# =========================
# HITUNG NILAI AKHIR
# =========================

hasil = []

for i in range(len(df)):

    nilai = (
        normalisasi.loc[i, "Matematika"] * bobot["Matematika"] +
        normalisasi.loc[i, "Bahasa Inggris"] * bobot["Bahasa Inggris"] +
        normalisasi.loc[i, "Minat Teknologi"] * bobot["Minat Teknologi"] +
        normalisasi.loc[i, "Kreativitas"] * bobot["Kreativitas"] +
        normalisasi.loc[i, "Komunikasi"] * bobot["Komunikasi"]
    )

    hasil.append(round(nilai * 100, 2))

normalisasi["Nilai Akhir"] = hasil

# =========================
# RANKING
# =========================

ranking = normalisasi[["Jurusan", "Nilai Akhir"]]

ranking = ranking.sort_values(
    by="Nilai Akhir",
    ascending=False
)

ranking.index = np.arange(1, len(ranking) + 1)

# =========================
# MENU DASHBOARD
# =========================

if menu == "Dashboard":

    st.header("Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Jumlah Jurusan", "8")
    col2.metric("Jumlah Kriteria", "5")
    col3.metric("Metode", "AHP + SAW")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""

    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.subheader("Mulai Eksplorasi Jurusan")

    st.info("""
    Website ini dapat membantu anda memilih jurusan kuliah terbaik 
            sesuai dengan kemampuan akademik dan minat yang anda miliki. 
    """)

    st.subheader("Langkah Penggunaan")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("""
        **1. Tes Jurusan**

        Masukan nilai kemampuan dan minat yang anda miliki.
        """)

    with col2:
        st.info("""
        **2. Sistem Menghitung**

        AHP dan SAW digunakan untuk mengolah data.
        """)

    with col3:
        st.info("""
        **3. Dapatkan Rekomendasi**

        Jurusan dengan tingkat kecocokan tertinggi akan ditampilkan.
        """)


# =========================
# MENU INFORMASI JURUSAN
# =========================
elif menu == "Informasi Jurusan":

    st.subheader("📚 Informasi Jurusan")

    jurusan = st.selectbox(
        "Pilih Jurusan",
        df["Jurusan"]
    )

    info = {

        "Teknik Informatika":
        "Mempelajari pemrograman, AI, pengembangan aplikasi, dan jaringan komputer.",

        "Sistem Informasi":
        "Menggabungkan teknologi informasi dengan proses bisnis perusahaan.",

        "Teknik Industri":
        "Berfokus pada optimasi sistem produksi dan manajemen industri.",

        "DKV":
        "Mempelajari desain grafis, ilustrasi, animasi, dan media visual.",

        "Ilmu Komunikasi":
        "Mempelajari komunikasi massa, public speaking, dan media.",

        "Manajemen":
        "Mempelajari pengelolaan organisasi dan bisnis.",

        "Akuntansi":
        "Berfokus pada laporan keuangan dan audit.",

        "Pendidikan Bahasa Inggris":
        "Mempelajari bahasa Inggris dan metode pengajarannya."
    }

    st.info(info[jurusan])

elif menu == "Bobot AHP":

    st.subheader("📊 Bobot Kriteria Menggunakan AHP")

    ahp_df = pd.DataFrame({
        "Kriteria": [
            "Matematika",
            "Bahasa Inggris",
            "Minat Teknologi",
            "Kreativitas",
            "Komunikasi"
        ],
        "Bobot": [
            0.42,
            0.16,
            0.26,
            0.09,
            0.07
        ]
    })

    st.dataframe(
        ahp_df,
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("📈 Visualisasi Bobot")

    fig, ax = plt.subplots(figsize=(7,7))

    ax.pie(
        ahp_df["Bobot"],
        labels=ahp_df["Kriteria"],
        autopct="%1.1f%%"
    )

    st.pyplot(fig)

    st.markdown("---")

    st.subheader("📝 Interpretasi")

    st.write("""
    - Matematika merupakan kriteria paling penting karena menjadi dasar kemampuan analisis dan logika.
    - Minat Teknologi berada di urutan kedua karena relevan dengan perkembangan jurusan modern.
    - Bahasa Inggris mendukung pemahaman referensi akademik dan komunikasi global.
    - Kreativitas diperlukan untuk pengembangan ide dan inovasi.
    - Komunikasi tetap penting namun memiliki pengaruh yang lebih kecil dibanding kriteria lainnya.
    """)

# =========================
# MENU TES JURUSAN
# =========================

elif menu == "Tes Jurusan":

    st.subheader("🎯 Tes Minat & Kemampuan")

    st.info("""
    Masukkan nilai yang anda miliki pada setiap kriteria,
    lalu klik tombol Cari Jurusan Terbaik.
    """)

    col1, col2 = st.columns(2)

    with col1:
        mtk = st.number_input(
            "Nilai Matematika",
            min_value=0,
            max_value=100,
            value=80
        )

        ing = st.number_input(
            "Nilai Bahasa Inggris",
            min_value=0,
            max_value=100,
            value=80
        )

        tek = st.number_input(
            "Minat Teknologi",
            min_value=0,
            max_value=100,
            value=80
        )

    with col2:
        kre = st.number_input(
            "Kreativitas",
            min_value=0,
            max_value=100,
            value=80
        )

        kom = st.number_input(
            "Komunikasi",
            min_value=0,
            max_value=100,
            value=80
        )

    if st.button("🔍 Cari Jurusan Terbaik"):

        hasil_cocok = []

        for i in range(len(df)):

            skor = (
                (1 - abs(mtk - df.loc[i, "Matematika"]) / 100) * bobot["Matematika"] +
                (1 - abs(ing - df.loc[i, "Bahasa Inggris"]) / 100) * bobot["Bahasa Inggris"] +
                (1 - abs(tek - df.loc[i, "Minat Teknologi"]) / 100) * bobot["Minat Teknologi"] +
                (1 - abs(kre - df.loc[i, "Kreativitas"]) / 100) * bobot["Kreativitas"] +
                (1 - abs(kom - df.loc[i, "Komunikasi"]) / 100) * bobot["Komunikasi"]
            )

            hasil_cocok.append([
                df.loc[i, "Jurusan"],
                round(skor * 100, 2)
            ])

        hasil_df = pd.DataFrame(
            hasil_cocok,
            columns=["Jurusan", "Tingkat Kecocokan (%)"]
        )

        hasil_df = hasil_df.sort_values(
            by="Tingkat Kecocokan (%)",
            ascending=False
        )

        hasil_df = hasil_df.reset_index(drop=True)
        hasil_df.index = range(1, len(hasil_df) + 1)

        st.session_state.hasil_rekomendasi = hasil_df

        st.subheader("🏆 Hasil Rekomendasi")

        st.dataframe(
            hasil_df,
            use_container_width=True
        )

        st.success(
            f"Jurusan yang paling direkomendasikan adalah: {hasil_df.iloc[0]['Jurusan']}"
        )

# =========================
# MENU PERHITUNGAN
# =========================

elif menu == "Perhitungan SAW":

    st.subheader("📊 Proses Perhitungan SAW")

    st.info("""
    Tabel berikut menunjukkan proses normalisasi data
    dan perhitungan nilai akhir setiap jurusan. 
    Semakin tinggi nilai akhir yang diperoleh,
    maka semakin tinggi tingkat rekomendasi jurusan tersebut.
    """)

    st.dataframe(
        normalisasi,
        use_container_width=True
    )

# =========================
# MENU TENTANG
# =========================

elif menu == "Tentang":

    st.subheader("ℹ️ Tentang Aplikasi")

    st.markdown("""
<div style="
background:white;
padding:25px;
border-radius:15px;
border-left:5px solid #2563eb;
box-shadow:0 2px 8px rgba(0,0,0,0.08);
">

<p>
Sistem Pendukung Keputusan (SPK) Pemilihan Jurusan Kuliah Terbaik adalah sebuah aplikasi berbasis web 
                yang dirancang untuk membantu calon mahasiswa dalam menentukan jurusan kuliah 
                yang paling sesuai dengan kemampuan akademik, minat, dan potensi diri mereka. 
</p>

</div>
""", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.info("""
        🎯 Tujuan Aplikasi

Aplikasi ini bertujuan untuk membantu calon mahasiswa dalam mengambil keputusan
pemilihan jurusan kuliah yang tepat dan sesuai dengan potensi diri. 
Secara khusus, aplikasi ini dirancang untuk:

1. Mempermudah proses pemilihan jurusan secara sistematis dan berbasis data, bukan hanya berdasarkan perasaan atau ikut-ikutan.
2. Mengurangi risiko salah jurusan yang sering menjadi penyebab mahasiswa tidak bersemangat dan akhirnya berhenti di tengah jalan.
3. Memberikan rekomendasi yang objektif berdasarkan kriteria-kriteria penting seperti nilai akademik, minat, bakat, dan prospek karier.
4. Membantu orang tua dan siswa dalam berdiskusi dan mempertimbangkan pilihan jurusan dengan landasan yang lebih kuat dan terukur.
        """)

    with col2:
        st.info("""
        ⚙️ Metode yang Digunakan

        • AHP — Analytical Hierarchy Process
                Digunakan untuk menentukan bobot setiap kriteria penilaian melalui perbandingan berpasangan, 
                sehingga tingkat kepentingan antar kriteria dapat terukur secara objektif dan konsisten.

        • SAW (Simple Additive Weighting)
                Digunakan untuk menghitung skor setiap alternatif jurusan berdasarkan bobot dari AHP,
                kemudian menghasilkan peringkat jurusan dari yang paling sesuai hingga kurang sesuai dengan profil pengguna.

        """)

    st.markdown("---")

    st.subheader("Kriteria Penilaian")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown("""
    <div style="
    background:#ffffff;
    padding:15px;
    border-radius:12px;
    text-align:center;
    box-shadow:0 2px 8px rgba(0,0,0,0.05);
    ">
    <div style="font-size:28px;">📐</div>
    <b>Matematika</b>
    </div>
    """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
    <div style="
    background:#ffffff;
    padding:15px;
    border-radius:12px;
    text-align:center;
    box-shadow:0 2px 8px rgba(0,0,0,0.05);
    ">
    <div style="font-size:28px;">🇬🇧</div>
    <b>Bahasa Inggris</b>
    </div>
    """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
    <div style="
    background:#ffffff;
    padding:15px;
    border-radius:12px;
    text-align:center;
    box-shadow:0 2px 8px rgba(0,0,0,0.05);
    ">
    <div style="font-size:28px;">🖥️</div>
    <b>Teknologi</b>
    </div>
    """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
    <div style="
    background:#ffffff;
    padding:15px;
    border-radius:12px;
    text-align:center;
    box-shadow:0 2px 8px rgba(0,0,0,0.05);
    ">
    <div style="font-size:28px;">✏️</div>
    <b>Kreativitas</b>
    </div>
    """, unsafe_allow_html=True)

    with col5:
        st.markdown("""
    <div style="
    background:#ffffff;
    padding:15px;
    border-radius:12px;
    text-align:center;
    box-shadow:0 2px 8px rgba(0,0,0,0.05);
    ">
    <div style="font-size:28px;">👥</div>
    <b>Komunikasi</b>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("Profil Pengembang")

    st.success("""
    Nama : Nabila Anggraini & Lisa Rahma Fitri

    Mata Kuliah : Sistem Pendukung Keputusan

    Project : SPK Pemilihan Jurusan Kuliah

    Universitas : STT Terpadu Nurul Fikri
    """)

    st.markdown("---")

    st.caption("""
    © 2026 SPK Pemilihan Jurusan Kuliah.
    Dibuat sebagai implementasi metode AHP dan SAW
    dalam membantu pengambilan keputusan.
    """)