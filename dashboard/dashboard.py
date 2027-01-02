from pathlib import Path

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Dasbor Berbagi Sepeda", page_icon="🚴‍♂️")

DATA_PATH = Path(__file__).resolve().parent / "main_data.csv"
SEASON_LABELS = {1: "Musim Semi", 2: "Musim Panas", 3: "Musim Gugur", 4: "Musim Dingin"}
# temp ternormalisasi: nilai asli dibagi 41 (data/Readme.txt baris 79)
TEMP_NORMALIZATION_SCALE = 41
REQUIRED_COLUMNS = ("season_hourly", "cnt_hourly", "temp_hourly")


@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)
    missing = [c for c in REQUIRED_COLUMNS if c not in data.columns]
    if missing:
        raise ValueError(
            "Kolom wajib tidak ditemukan di main_data.csv: "
            + ", ".join(missing)
            + ". Kolom yang ada: " + ", ".join(map(str, data.columns))
        )
    invalid_season = int((~data["season_hourly"].isin(SEASON_LABELS)).sum())
    invalid_temp = int(
        (data["temp_hourly"].isna() | (data["temp_hourly"] < 0) | (data["temp_hourly"] > 1)).sum()
    )
    invalid_cnt = int((data["cnt_hourly"].isna() | (data["cnt_hourly"] < 0)).sum())
    if invalid_season or invalid_temp or invalid_cnt:
        raise ValueError(
            "Data tidak valid di main_data.csv: "
            f"season_hourly di luar 1-4 sebanyak {invalid_season} baris, "
            f"temp_hourly kosong/di luar 0-1 sebanyak {invalid_temp} baris, "
            f"cnt_hourly kosong/negatif sebanyak {invalid_cnt} baris. "
            "Baris tidak dibuang diam-diam; perbaiki datanya dulu."
        )
    data["season_label"] = data["season_hourly"].map(SEASON_LABELS)
    data["temp_celsius"] = data["temp_hourly"] * TEMP_NORMALIZATION_SCALE
    return data


try:
    main_data = load_data()
except FileNotFoundError:
    st.error("File data dashboard/main_data.csv tidak ditemukan. Dashboard tidak bisa ditampilkan.")
    st.stop()
except ValueError as exc:
    st.error(str(exc))
    st.stop()

st.title("Analisis Data Berbagi Sepeda")
st.caption(
    "Data publik Capital Bikeshare (Washington D.C., 2011-2012), agregat per jam "
    f"({len(main_data):,} baris), disiapkan oleh Hadi Fanaee-T (LIAAD, University of Porto). "
    "Atribusi dan kewajiban sitasi: data/Readme.txt di repo."
)

QUESTIONS = {
    "Pertanyaan 1: pola sewa per musim": "Pertanyaan 1",
    "Pertanyaan 2: pengaruh suhu terhadap sewa": "Pertanyaan 2",
}
st.sidebar.header("Masukan Pengguna")
selected_label = st.sidebar.selectbox("Pilih Pertanyaan Bisnis:", list(QUESTIONS))
selected_question = QUESTIONS[selected_label]
musim_pilih = st.sidebar.multiselect(
    "Filter musim:", list(SEASON_LABELS.values()), default=list(SEASON_LABELS.values())
)
suhu_min, suhu_max = st.sidebar.slider(
    "Filter suhu (°C):", 0.0, 41.0, (0.0, 41.0), step=1.0
)
filtered = main_data[
    main_data["season_label"].isin(musim_pilih)
    & main_data["temp_celsius"].between(suhu_min, suhu_max)
]
st.caption(f"Menampilkan {len(filtered):,} dari {len(main_data):,} baris sesudah filter.")
if filtered.empty:
    st.warning("Tidak ada data untuk filter ini. Longgarkan filter musim/suhu.")
    st.stop()


def plot_seasonal_pattern():
    st.subheader("Pertanyaan 1: Bagaimana pola sewa sepeda berubah berdasarkan musim?")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.boxplot(x='season_label', y='cnt_hourly', data=filtered, order=list(SEASON_LABELS.values()), ax=ax)
    ax.set_title('Distribusi Jumlah Sewa Sepeda per Musim')
    ax.set_xlabel('Musim')
    ax.set_ylabel('Jumlah Sewa Sepeda per Jam')
    st.pyplot(fig)
    plt.close(fig)
    ringkas = (
        filtered.groupby("season_label")["cnt_hourly"]
        .agg(["count", "mean", "median", "max"])
        .reindex([m for m in SEASON_LABELS.values() if m in musim_pilih])
        .rename(columns={"count": "Baris (jam)", "mean": "Rata-rata sewa/jam",
                         "median": "Median sewa/jam", "max": "Maks sewa/jam"})
    )
    tertinggi = ringkas["Rata-rata sewa/jam"].idxmax()
    st.write(
        f"**Insight:** rata-rata sewa per jam tertinggi pada musim "
        f"{tertinggi} ({ringkas.loc[tertinggi, 'Rata-rata sewa/jam']:.1f}/jam). "
        "Satuan per jam (cnt_hourly), bukan total harian."
    )
    st.dataframe(ringkas.reset_index().rename(columns={"season_label": "Musim"}), hide_index=True)


def plot_temperature_effect():
    st.subheader("Pertanyaan 2: Bagaimana pengaruh suhu terhadap jumlah sewa sepeda?")
    fig, ax = plt.subplots(figsize=(10, 6))
    bin_suhu = filtered.assign(bin=(filtered['temp_celsius'] // 5 * 5)).groupby('bin')['cnt_hourly'].mean()
    ax.bar(bin_suhu.index, bin_suhu.values, width=4)
    ax.scatter(filtered['temp_celsius'], filtered['cnt_hourly'], alpha=0.15, s=4)
    ax.set_title('Pengaruh Suhu terhadap Jumlah Sewa Sepeda')
    ax.set_xlabel('Suhu (°C)')
    ax.set_ylabel('Jumlah Sewa Sepeda per Jam')
    st.pyplot(fig)
    plt.close(fig)
    korelasi = filtered["temp_celsius"].corr(filtered["cnt_hourly"])
    st.write(
        f"**Insight:** korelasi suhu–sewa per jam = {korelasi:.2f} "
        f"pada {len(filtered):,} baris terfilter; batang menunjukkan rata-rata "
        "sewa per bin suhu 5 °C, titik adalah data per jam."
    )
    tabel_bin = bin_suhu.rename_axis("Bin suhu bawah (°C)").rename("Rata-rata sewa/jam").reset_index()
    st.dataframe(tabel_bin, hide_index=True)


if selected_question == "Pertanyaan 1":
    plot_seasonal_pattern()
elif selected_question == "Pertanyaan 2":
    plot_temperature_effect()
