import streamlit as st
import plotly.express as px
import pandas as pd
from utils.charts import metric_row, show_source_sheet

def show_general():
    st.header("Resumen ejecutivo")
    st.caption("Vista consolidada de los resultados registrados en los cinco archivos.")
    metric_row([
        ("Objetivos analizados","5"),
        ("KPI identificados","27*","*incluye el registro KPI duplicado del Objetivo 1"),
        ("Archivos fuente","5"),
        ("Herramientas","5 grupos")
    ])
    st.subheader("Estado documental de los objetivos")
    df=pd.DataFrame([
        ["Objetivo 1","Trabajo estandarizado","Piloto registrado","Parcialmente documentado"],
        ["Objetivo 2","SOP + catálogo visual","Lote piloto y capacitación","Implementación documentada en el archivo"],
        ["Objetivo 3","SMED","Escenario SMED completo","Pendiente de validación física"],
        ["Objetivo 4","Six Sigma + Poka-Yoke","Resultado piloto registrado","Validación de guía física por confirmar"],
        ["Objetivo 5","Jidoka + Gestión Visual","Proyección To-Be","Proyectado; no demostrado como implementación"],
    ],columns=["Objetivo","Herramienta","Evidencia en archivo","Lectura"])
    st.dataframe(df,use_container_width=True,hide_index=True)
    st.subheader("Comparación rápida de resultados clave")
    chart=pd.DataFrame({
        "Objetivo":["O1 · Defectos","O2 · EIC","O3 · Reducción set up","O4 · Defectos alineación","O5 · Reducción defectos"],
        "Antes":[5,73.43,0,15,0],
        "Después":[3.43,96.08,63.75,4.1,32.49],
        "Unidad":["%","%","%","%","%"]
    })
    fig=px.bar(chart.melt(id_vars=["Objetivo","Unidad"],value_vars=["Antes","Después"],var_name="Escenario",value_name="Valor"),
               x="Objetivo",y="Valor",color="Escenario",barmode="group",text_auto=".2f",
               color_discrete_map={"Antes":"#3977B8","Después":"#159A8C"},
               title="Indicadores principales: comparación de escenarios")
    fig.update_layout(template="plotly_white",height=430,yaxis_title="Porcentaje (%)",xaxis_title="",legend_title="")
    st.plotly_chart(fig,use_container_width=True)
    st.warning("Nota metodológica: los porcentajes comparados no miden exactamente el mismo fenómeno. Objetivo 2 y Objetivo 3 muestran eficacia/reducción; Objetivos 1, 4 y 5 muestran defectos o reducción proyectada. Interpretar cada uno en su módulo.")
    st.subheader("Acceso a los módulos")
    st.markdown("""
    - **Objetivo 1:** tiempos de proceso, defectos, colocación de elástico y plan de producción.
    - **Objetivo 2:** eficacia de inspección, defectos escapados, adherencia al SOP y efectividad de inspectores.
    - **Objetivo 3:** reducción SMED, actividades externas, tareas de alto impacto y kit previo.
    - **Objetivo 4:** defectos de alineación, desviación promedio y desviación estándar.
    - **Objetivo 5:** defectos por producto, pérdidas económicas, reducción y flujo de caja.
    """)
