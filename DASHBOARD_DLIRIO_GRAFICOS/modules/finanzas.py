import streamlit as st
import pandas as pd
import plotly.express as px
from utils.charts import metric_row, show_source_sheet

def show_finanzas():
    st.header("Impacto económico")
    st.caption("Resumen de los valores financieros disponibles en los cinco archivos. No todos los objetivos usan el mismo horizonte ni los mismos supuestos.")
    d=pd.DataFrame([
        ["Objetivo 1",1153.80,2595.60,None,None,None],
        ["Objetivo 2",1850.00,2590.00,7968.14,138.17,8.57],
        ["Objetivo 3",1282.00,2711.36,7691.68,210.76,5.67],
        ["Objetivo 4",1400.00,None,None,None,None],
        ["Objetivo 5",600.00,587.90,1418.29,94.46,12.25],
    ],columns=["Objetivo","Inversión (S/)","Beneficio / ahorro anual (S/)","VAN (S/)","TIR (%)","PRI (meses)"])
    st.subheader("Indicadores financieros disponibles")
    st.dataframe(d,use_container_width=True,hide_index=True)
    fig=px.bar(d.dropna(subset=["Inversión (S/)"]),x="Objetivo",y="Inversión (S/)",text_auto=".2f",
               title="Inversión inicial por objetivo",color="Objetivo")
    fig.update_layout(template="plotly_white",height=350,showlegend=False)
    st.plotly_chart(fig,use_container_width=True)
    st.warning("Objetivo 4: el archivo contiene celdas económicas con fórmulas/valores pendientes de completar. No se inventan VAN, TIR ni ahorro anual. Objetivos 1–5 tienen bases, periodos y supuestos distintos; no sumar los beneficios sin homologarlos.")
    st.subheader("Flujo de caja de Objetivo 5")
    years=["Año 0","Año 1","Año 2","Año 3","Año 4","Año 5"]
    flow=[-600,587.8961,587.8961,587.8961,587.8961,587.8961]
    f=pd.DataFrame({"Periodo":years,"Flujo neto (S/)":flow})
    fig2=px.bar(f,x="Periodo",y="Flujo neto (S/)",color="Flujo neto (S/)",
                color_continuous_scale=["#C65353","#159A8C"],text_auto=".2f",
                title="Flujo neto proyectado – Objetivo 5")
    fig2.update_layout(template="plotly_white",height=370,showlegend=False)
    st.plotly_chart(fig2,use_container_width=True)
    st.caption("El flujo de Objetivo 5 es proyectado y simplificado antes de impuestos, con ahorros y costos operativos constantes durante cinco años.")
