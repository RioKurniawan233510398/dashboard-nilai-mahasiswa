import streamlit as st
import pandas as pd
import plotly.express as px

# Judul Dashboard
st.title("📊 Dashboard Nilai & Kehadiran Mahasiswa")

# Contoh data mahasiswa
data = {
    "Nama": ["Andi", "Budi", "Citra", "Dewi", "Eka", "Fajar", "Gina", "Heri"],
    "Kelas": ["A", "A", "B", "B", "C", "C", "A", "B"],
    "Nilai UTS": [80, 75, 65, 90, 85, 70, 95, 60],
    "Nilai UAS": [85, 80, 70, 88, 90, 75, 92, 65],
    "Kehadiran (%)": [90, 88, 80, 95, 98, 85, 100, 70]
}

df = pd.DataFrame(data)

# Sidebar Filter
st.sidebar.header("🔍 Filter Data")
kelas = st.sidebar.multiselect("Pilih Kelas", options=df["Kelas"].unique(), default=df["Kelas"].unique())

# Filter berdasarkan kelas
df_filtered = df[df["Kelas"].isin(kelas)]

# Grafik: Perbandingan Nilai UTS vs UAS
st.subheader("📈 Grafik Perbandingan Nilai UTS dan UAS")
fig1 = px.bar(
    df_filtered,
    x="Nama",
    y=["Nilai UTS", "Nilai UAS"],
    barmode="group",
    title="Perbandingan Nilai UTS dan UAS",
    text_auto=True
)
st.plotly_chart(fig1)

# Grafik Kehadiran
st.subheader("📊 Grafik Kehadiran Mahasiswa (%)")
fig2 = px.line(
    df_filtered,
    x="Nama",
    y="Kehadiran (%)",
    markers=True,
    title="Tingkat Kehadiran Mahasiswa"
)
st.plotly_chart(fig2)

# Tabel Data
st.subheader("📋 Tabel Data Mahasiswa")
st.dataframe(df_filtered)

# Statistik Ringkas
st.subheader("📌 Statistik Ringkas")
st.write(df_filtered.describe())
