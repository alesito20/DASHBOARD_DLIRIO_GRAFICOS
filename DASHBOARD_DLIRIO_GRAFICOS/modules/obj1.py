import streamlit as st
import pandas as pd
import plotly.express as px
from utils.charts import heading, metric_row, compare_bar, show_source_sheet

def show_obj1():
    heading("Objetivo 1 · Trabajo estandarizado",
            "Herramienta: trabajo estandarizado en la confección de brasieres.",
            "Lectura: se registra un lote piloto de 10 días. Los resultados To-Be se muestran como datos de piloto del archivo; validar los registros de planta.")
    metric_row([
        ("Tiempo por lote","774 → 706 min","−68 min"),
        ("Prendas defectuosas","5.00% → 3.43%","−1.57 pp"),
        ("Elástico bien colocado","98.48%","+3.48 pp vs meta 95%"),
        ("Cumplimiento del plan","93.71%","Meta: 95%")
    ])
    st.subheader("1. Tiempo total del proceso por lote")
    df=pd.DataFrame({"Etapa":["As-Is","Lote piloto To-Be"],"Minutos":[774,706]})
    fig=px.bar(df,x="Etapa",y="Minutos",color="Etapa",text="Minutos",
               color_discrete_map={"As-Is":"#3977B8","Lote piloto To-Be":"#159A8C"},
               title="Comparación del tiempo de proceso")
    fig.update_layout(template="plotly_white",showlegend=False,height=350,yaxis_title="Minutos")
    st.plotly_chart(fig,use_container_width=True)
    st.subheader("2. Indicadores de calidad y cumplimiento")
    df2=pd.DataFrame({
        "Indicador":["Prendas defectuosas","Elástico bien colocado","Cumplimiento del plan"],
        "Resultado piloto":[3.429878,98.47561,93.714286],
        "Meta (%)":[4,95,95],
    })
    fig2=px.bar(df2,x="Indicador",y="Resultado piloto",text_auto=".2f",
                color="Indicador",title="Resultado del piloto frente a metas")
    fig2.add_scatter(x=df2["Indicador"],y=df2["Meta (%)"],mode="markers",
                     marker=dict(color="#C65353",size=13,symbol="line-ew"),name="Meta")
    fig2.update_layout(template="plotly_white",height=400,yaxis_title="Porcentaje (%)",xaxis_title="")
    st.plotly_chart(fig2,use_container_width=True)
    st.subheader("3. Cumplimiento de controles preoperacionales")
    c1,c2=st.columns(2)
    c1.metric("Controles conformes", "10 de 10")
    c2.metric("Cumplimiento", "100%")
    st.progress(1.0)
    st.caption("El archivo registra 10 controles conformes de 10 controles preoperacionales.")
    show_source_sheet("Indicadores_Objetivo1.xlsx","Indicadores","Matriz KPI y datos de origen")
