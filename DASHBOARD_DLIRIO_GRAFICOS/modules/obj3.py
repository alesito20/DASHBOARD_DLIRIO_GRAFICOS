import streamlit as st
import pandas as pd
import plotly.express as px
from utils.charts import heading, metric_row, show_source_sheet

def show_obj3():
    heading("Objetivo 3 · SMED",
            "Herramienta: reducción del tiempo de set up para brasier, tanga y conjunto.",
            "El archivo distingue la Fase 1 (solo actividades externas) y el escenario SMED completo. Los 125.8 minutos son el escenario completo modelado y requieren validación cronometrada.")
    metric_row([
        ("Set up inicial","347 min"),
        ("Fase 1","258 min","−89 min"),
        ("SMED completo","125.8 min","−221.2 min"),
        ("Reducción modelada","63.75%")
    ])
    st.subheader("1. Reducción del tiempo de set up")
    d=pd.DataFrame({"Escenario":["As-Is","Fase 1","SMED completo"],"Minutos":[347,258,125.8]})
    fig=px.bar(d,x="Escenario",y="Minutos",text="Minutos",color="Escenario",
               color_discrete_map={"As-Is":"#3977B8","Fase 1":"#E39A3B","SMED completo":"#159A8C"},
               title="Tiempo de set up por ciclo")
    fig.update_layout(template="plotly_white",height=380,showlegend=False,yaxis_title="Minutos")
    st.plotly_chart(fig,use_container_width=True)
    st.subheader("2. Actividades externas realizadas con máquina parada")
    d2=pd.DataFrame({"Escenario":["As-Is","Fase 1","SMED completo"],"Minutos":[95,6,0]})
    fig2=px.bar(d2,x="Escenario",y="Minutos",text="Minutos",color="Escenario",
                color_discrete_map={"As-Is":"#3977B8","Fase 1":"#E39A3B","SMED completo":"#159A8C"},
                title="Tiempo de actividades externas durante el paro")
    fig2.update_layout(template="plotly_white",height=360,showlegend=False,yaxis_title="Minutos")
    st.plotly_chart(fig2,use_container_width=True)
    st.subheader("3. Preparación del kit previo al paro")
    c1,c2=st.columns(2)
    c1.metric("Kit inicial","6 / 31 ítems","19.35%")
    c2.metric("Kit SMED completo","31 / 31 ítems","100%")
    fig3=px.pie(pd.DataFrame({"Estado":["Listos inicialmente","Pendientes inicialmente"],"Ítems":[6,25]}),
                names="Estado",values="Ítems",hole=.55,title="Situación inicial del kit")
    fig3.update_layout(template="plotly_white",height=350)
    st.plotly_chart(fig3,use_container_width=True)
    st.subheader("4. Tareas de alto impacto (≥12 min)")
    st.bar_chart(pd.DataFrame({"Tareas":[10,0]},index=["As-Is","SMED completo"]),height=250)
    st.warning("No presentar 125.8 min como tiempo medido posterior hasta contar con una corrida de validación SMED.")
    show_source_sheet("Indicadores_Objetivo3.xlsx","Indicadores","Matriz KPI, escenarios y datos de origen")
