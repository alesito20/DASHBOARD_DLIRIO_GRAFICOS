import streamlit as st
import pandas as pd
import plotly.express as px
from utils.charts import heading, metric_row, show_source_sheet

def show_obj4():
    heading("Objetivo 4 · Six Sigma y Poka-Yoke",
            "Herramientas: DMAIC y sistema de guía física regulable para controlar la alineación.",
            "El archivo registra un piloto de 1,000 prendas y 30 mediciones de desviación. La validación física y la extrapolación anual deben sustentarse por separado.")
    metric_row([
        ("Defectos de alineación","15.0% → 4.1%","−10.9 pp"),
        ("Prendas defectuosas","150 → 41","−109"),
        ("Desviación promedio","1.987 → 0.850 mm","Meta alcanzada"),
        ("Desviación estándar","0.847 → 0.400 mm","Meta alcanzada")
    ])
    st.subheader("1. Porcentaje y cantidad de defectos")
    d=pd.DataFrame({"Escenario":["As-Is","Meta proyectada","Resultado piloto"],
                    "Defectos (%)":[15,4.5,4.1],"Cantidad":[150,45,41]})
    fig=px.bar(d,x="Escenario",y="Defectos (%)",text="Defectos (%)",color="Escenario",
               color_discrete_map={"As-Is":"#3977B8","Meta proyectada":"#E39A3B","Resultado piloto":"#159A8C"},
               title="Defectos de alineación: antes, meta y piloto")
    fig.update_layout(template="plotly_white",height=380,showlegend=False,yaxis_title="Defectos (%)")
    st.plotly_chart(fig,use_container_width=True)
    fig2=px.bar(d,x="Escenario",y="Cantidad",text="Cantidad",color="Escenario",
                color_discrete_map={"As-Is":"#3977B8","Meta proyectada":"#E39A3B","Resultado piloto":"#159A8C"},
                title="Cantidad de prendas con defectos de alineación")
    fig2.update_layout(template="plotly_white",height=360,showlegend=False,yaxis_title="Prendas")
    st.plotly_chart(fig2,use_container_width=True)
    st.subheader("2. Variabilidad de alineación")
    dv=pd.DataFrame({"Medida":["Desviación promedio (mm)","Desviación estándar (mm)"],
                     "Antes":[1.987,0.847],"Piloto":[0.850,0.400],"Meta":[0.850,0.400]})
    fig3=px.bar(dv.melt(id_vars="Medida",value_vars=["Antes","Piloto"],var_name="Escenario",value_name="mm"),
                x="Medida",y="mm",color="Escenario",barmode="group",text_auto=".3f",
                color_discrete_map={"Antes":"#3977B8","Piloto":"#159A8C"},
                title="Reducción de desviación de alineación")
    fig3.add_scatter(x=dv["Medida"],y=dv["Meta"],mode="markers",name="Meta",
                     marker=dict(color="#C65353",size=13,symbol="line-ew"))
    fig3.update_layout(template="plotly_white",height=390,yaxis_title="Milímetros",xaxis_title="")
    st.plotly_chart(fig3,use_container_width=True)
    st.subheader("3. Reducción relativa de defectos")
    st.metric("Reducción calculada", "72.67%", "Meta: ≥70%")
    st.progress(0.7267)
    st.warning("Los datos de antes y piloto corresponden a 1,000 prendas evaluadas. El propio archivo indica que no deben extrapolarse automáticamente a las 6,709 prendas anuales.")
    show_source_sheet("Indicadores_Objetivo4.xlsx","KPI Objetivo 4","Matriz de cinco KPI")
    show_source_sheet("Indicadores_Objetivo4.xlsx","Datos de origen","Base, meta y resultado piloto")
