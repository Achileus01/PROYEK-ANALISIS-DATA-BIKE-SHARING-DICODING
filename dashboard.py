import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================
# LOAD DATA
# =====================

day_df = pd.read_csv("day.csv")
hour_df = pd.read_csv("hour.csv")

# Convert date
day_df["dteday"] = pd.to_datetime(day_df["dteday"])

# Mapping season
season_map = {
    1: "Spring",
    2: "Summer",
    3: "Fall",
    4: "Winter"
}

weather_map = {
    1: "Clear",
    2: "Mist",
    3: "Light Rain/Snow",
    4: "Heavy Rain/Snow"
}

day_df["season"] = day_df["season"].map(season_map)
day_df["weathersit"] = day_df["weathersit"].map(weather_map)

# =====================
# TITLE
# =====================

st.title("Bike Sharing Dashboard")

# =====================
# SIDEBAR FILTER
# =====================

st.sidebar.header("Filter Data")

start_date = st.sidebar.date_input(
    "Start Date",
    day_df["dteday"].min()
)

end_date = st.sidebar.date_input(
    "End Date",
    day_df["dteday"].max()
)

selected_season = st.sidebar.multiselect(
    "Select Season",
    options=day_df["season"].unique(),
    default=day_df["season"].unique()
)

selected_weather = st.sidebar.multiselect(
    "Select Weather",
    options=day_df["weathersit"].unique(),
    default=day_df["weathersit"].unique()
)

# Apply filter
filtered_df = day_df[
    (day_df["dteday"] >= pd.to_datetime(start_date)) &
    (day_df["dteday"] <= pd.to_datetime(end_date)) &
    (day_df["season"].isin(selected_season)) &
    (day_df["weathersit"].isin(selected_weather))
]

# =====================
# METRIC SUMMARY (FIXED)
# =====================

st.subheader("Summary Metrics")

if filtered_df.empty:

    st.warning("Tidak ada data yang sesuai dengan filter yang dipilih.")

else:

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Rentals", int(filtered_df["cnt"].sum()))
    col2.metric("Average Rentals", int(filtered_df["cnt"].mean()))
    col3.metric("Max Rentals", int(filtered_df["cnt"].max()))

# =====================
# VISUALIZATION 1 (FIXED)
# =====================

st.subheader("Average Rentals by Season")

if filtered_df.empty:

    st.info("Tidak ada data untuk visualisasi.")

else:

    season_df = filtered_df.groupby("season")["cnt"].mean()

    fig, ax = plt.subplots()
    season_df.plot(kind="bar", ax=ax)

    ax.set_ylabel("Average Rentals")

    st.pyplot(fig)

# =====================
# VISUALIZATION 2 (FIXED)
# =====================

st.subheader("Average Rentals by Weather")

if filtered_df.empty:

    st.info("Tidak ada data untuk visualisasi.")

else:

    weather_df = filtered_df.groupby("weathersit")["cnt"].mean()

    fig2, ax2 = plt.subplots()
    weather_df.plot(kind="bar", ax=ax2)

    ax2.set_ylabel("Average Rentals")

    st.pyplot(fig2)

# =====================
# VISUALIZATION 3 (FIXED)
# =====================

st.subheader("Rental Trend Over Time")

if filtered_df.empty:

    st.info("Tidak ada data untuk visualisasi.")

else:

    trend_df = filtered_df.groupby("dteday")["cnt"].mean()

    fig3, ax3 = plt.subplots()
    trend_df.plot(ax=ax3)

    ax3.set_ylabel("Rentals")

    st.pyplot(fig3)