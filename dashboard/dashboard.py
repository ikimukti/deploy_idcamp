from pathlib import Path

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DATA_PATH = Path(__file__).resolve().parent / "main_data.csv"
SEASON_LABELS = {1: "Spring", 2: "Summer", 3: "Fall", 4: "Winter"}


@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH)
    data["season_label"] = data["season_hourly"].map(SEASON_LABELS)
    # temp ternormalisasi: nilai asli dibagi 41 (lihat data/Readme.txt)
    data["temp_celsius"] = data["temp_hourly"] * 41
    return data


main_data = load_data()

# Set the page title and description
st.set_page_config(page_title="Bike Sharing Dashboard", page_icon="🚴‍♂️")
st.title("Bike Sharing Data Analysis")

# Sidebar for user inputs
st.sidebar.header("User Inputs")
selected_question = st.sidebar.selectbox("Pilih Pertanyaan Bisnis:", ["Pertanyaan 1", "Pertanyaan 2"])

# Define functions for data visualization based on user selection
def plot_seasonal_pattern():
    st.subheader("Pertanyaan 1: Bagaimana pola sewa sepeda berubah berdasarkan musim?")
    
    # Visualisasi jumlah sewa sepeda per musim
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.boxplot(x='season_label', y='cnt_hourly', data=main_data, order=list(SEASON_LABELS.values()), ax=ax)
    ax.set_title('Distribusi Jumlah Sewa Sepeda per Musim')
    ax.set_xlabel('Musim')
    ax.set_ylabel('Jumlah Sewa Sepeda per Jam')
    st.pyplot(fig)
    plt.close(fig)

def plot_temperature_effect():
    st.subheader("Pertanyaan 2: Bagaimana pengaruh suhu (temperature) terhadap jumlah sewa sepeda?")
    
    # Visualisasi pengaruh suhu terhadap jumlah sewa sepeda
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(main_data['temp_celsius'], main_data['cnt_hourly'], alpha=0.5, s=4)
    ax.set_title('Pengaruh Suhu terhadap Jumlah Sewa Sepeda')
    ax.set_xlabel('Suhu (°C)')
    ax.set_ylabel('Jumlah Sewa Sepeda per Jam')
    st.pyplot(fig)
    plt.close(fig)

# Based on user selection, call the appropriate function
if selected_question == "Pertanyaan 1":
    plot_seasonal_pattern()
elif selected_question == "Pertanyaan 2":
    plot_temperature_effect()
