import streamlit as st
from read_pandas import read_my_csv
from read_pandas import make_plot
from read_pandas import read_activity_csv
from read_pandas import make_power_hr_plot
from read_pandas import add_zones
from read_pandas import time_in_zones


# Wo startet sie Zeitreihe
# Wo endet sich
# Was ist die Maximale und Minimale Spannung
# Grafik
tab1, tab2 = st.tabs(["EKG-Data", "Power-Data"])

with tab1:
    st.header("EKG-Data")
    st.write("# My Plot")

    df = read_my_csv()
    fig = make_plot(df)

    st.plotly_chart(fig)

with tab2:
    st.header("HR- und Power-Daten")
    df1 = read_activity_csv()
    HR_max = int(st.text_input("Maximale Herzfrequenz", value=200))
    df1 = add_zones(df1, HR_max)
    fig1 = make_power_hr_plot(df1, HR_max)
    st.plotly_chart(fig1, use_container_width=True)
    df1_zones = time_in_zones(df1)
    st.table(df1_zones)