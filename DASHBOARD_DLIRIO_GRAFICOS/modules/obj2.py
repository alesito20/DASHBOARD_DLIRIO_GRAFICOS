import streamlit as st
import pandas as pd
import plotly.express as px
from utils.charts import heading, metric_row, show_source_sheet

def show_obj2():
    heading("Objetivo 2 · Inspección de calidad",
            "Herramientas: SOP-CAL-02 y catálogo visual de defectos.",
            "El archivo documenta capacitación, checklist y un lote piloto de 1,500 prendas. Se recomienda conservar la distinción entre piloto registrado y despliegue sostenido.")
    metric_row([
        ("Eficacia de inspección","73.43% → 96.08%","+22.65 pp"),
        ("Defectos escapados","76 → 2","−74"),
        ("Adherencia al SOP","0% → 100%","+100 pp"),
        ("Efectividad inspectores","70% → 96.67%","+26.67 pp")
    ])
    st.subheader("1. Eficacia de inspección de calidad (EIC)")
    d=pd.DataFrame({"Escenario":["As-Is","Lote piloto"],"EIC":[73.4266,96.0784],"Meta":[95.1,95.1]})
    fig=px.bar(d,x="Escenario",y="EIC",text="EIC",color="Escenario",
               color_discrete_map={"As-Is":"#3977B8","Lote piloto":"#159A8C"},
               title="La eficacia del piloto supera la meta de 95.10%")
    fig.add_hline(y=95.1,line_dash="dash",line_color="#C65353",annotation_text="Meta 95.10%")
    fig.update_traces(texttemplate="%{y:.2f}%",textposition="outside")
    fig.update_layout(template="plotly_white",height=380,showlegend=False,yaxis_title="EIC (%)")
    st.plotly_chart(fig,use_container_width=True)
    st.subheader("2. Defectos detectados y escapados")
    d2=pd.DataFrame({"Tipo":["Detectados en planta","Escapados a mercado"],
                     "As-Is":[210,76],"Piloto":[49,2]})
    fig2=px.bar(d2.melt(id_vars="Tipo",var_name="Escenario",value_name="Cantidad"),
                x="Tipo",y="Cantidad",color="Escenario",barmode="group",text_auto=True,
                color_discrete_map={"As-Is":"#3977B8","Piloto":"#159A8C"},
                title="Comparación de defectos")
    fig2.update_layout(template="plotly_white",height=390,yaxis_title="Cantidad de defectos",xaxis_title="")
    st.plotly_chart(fig2,use_container_width=True)
    st.subheader("3. Adherencia al SOP y efectividad de inspectores")
    d3=pd.DataFrame({"Indicador":["Adherencia SOP","Efectividad inspectores"],
                     "Antes":[0,70],"Piloto":[100,96.6667],"Meta":[100,95]})
    fig3=px.bar(d3.melt(id_vars="Indicador",value_vars=["Antes","Piloto"],var_name="Escenario",value_name="Porcentaje"),
                x="Indicador",y="Porcentaje",color="Escenario",barmode="group",text_auto=".1f",
                color_discrete_map={"Antes":"#3977B8","Piloto":"#159A8C"})
    fig3.add_scatter(x=d3["Indicador"],y=d3["Meta"],mode="markers",name="Meta",
                     marker=dict(color="#C65353",size=13,symbol="line-ew"))
    fig3.update_layout(template="plotly_white",height=390,yaxis_title="Porcentaje (%)",xaxis_title="")
    st.plotly_chart(fig3,use_container_width=True)
    st.warning("El indicador de defectos escapados mejora de 76 a 2, pero la meta verde es cero; por ello, aún no alcanza el nivel verde.")
    show_source_sheet("Indicadores_Objetivo2.xlsx","Indicadores","Matriz KPI, indicadores económicos y datos de origen")
