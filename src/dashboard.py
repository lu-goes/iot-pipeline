import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

st.set_page_config(page_title="Dashboard IoT", layout="wide")

st.title("🌡️ Dashboard IoT")

try:
    engine = create_engine(
        "postgresql://postgres:123456@localhost:5432/iotdb"
    )

    # View 1
    df1 = pd.read_sql("SELECT * FROM avg_temp_por_dispositivo", engine)
    st.subheader("Média por Dispositivo")
    fig1 = px.bar(df1, x="device_id", y="avg_temp")
    st.plotly_chart(fig1, use_container_width=True)

    # View 2
    df2 = pd.read_sql("SELECT * FROM leituras_por_hora", engine)
    st.subheader("Leituras por Hora")
    fig2 = px.line(df2, x="hora", y="contagem")
    st.plotly_chart(fig2, use_container_width=True)

    # View 3
    df3 = pd.read_sql("SELECT * FROM temp_max_min_por_dia", engine)
    st.subheader("Temperaturas Máximas e Mínimas")
    fig3 = px.line(df3, x="data", y=["temp_max", "temp_min"])
    st.plotly_chart(fig3, use_container_width=True)

except Exception as e:
    st.error(f"Erro: {e}")