import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.charts import heading, metric_row, show_source_sheet

def show_obj5():
    heading("Objetivo 5 · Jidoka y Gestión Visual",
            "Evaluación de defectos, pérdidas económicas y desempeño financiero.",
            "Los resultados To-Be de este archivo son proyecciones del modelo, no resultados históricos observados. Se conservan como proyección en todas las gráficas.")
    metric_row([
        ("Defectos anuales","1,028 → 694","334 menos proyectados"),
        ("Tasa de defectos","15.32% → 10.34%","Proyección"),
        ("Pérdida económica","S/ 2,103.84 → 1,395.94","Ahorro bruto S/ 707.90"),
        ("Reducción de pérdidas","33.65%","Proyectada")
    ])
    st.subheader("1. Defectos por producto: antes y después proyectado")
    d=pd.DataFrame({"Producto":["Brasieres","Tangas","Conjuntos"],
                    "Antes":[275,329,424],"Después proyectado":[188,236,270]})
    fig=px.bar(d.melt(id_vars="Producto",var_name="Escenario",value_name="Prendas defectuosas"),
               x="Producto",y="Prendas defectuosas",color="Escenario",barmode="group",text_auto=True,
               color_discrete_map={"Antes":"#3977B8","Después proyectado":"#159A8C"},
               title="Comparación anual de defectos por producto")
    fig.update_layout(template="plotly_white",height=390,yaxis_title="Prendas",xaxis_title="")
    st.plotly_chart(fig,use_container_width=True)
    st.subheader("2. Composición de pérdidas económicas")
    loss=pd.DataFrame({
        "Tipo de pérdida":["Reprocesos","Prendas irrecuperables"],
        "Antes":[1270.7534,833.0874],
        "Después proyectado":[843.7899,552.1548]
    })
    fig2=px.bar(loss.melt(id_vars="Tipo de pérdida",var_name="Escenario",value_name="Soles"),
                x="Escenario",y="Soles",color="Tipo de pérdida",barmode="stack",text_auto=".2f",
                color_discrete_sequence=["#3977B8","#E39A3B"],
                title="Pérdida económica anual por tipo")
    fig2.update_layout(template="plotly_white",height=390,yaxis_title="S/ por año",xaxis_title="")
    st.plotly_chart(fig2,use_container_width=True)
    st.subheader("3. Comparación de los siete KPI")
    kpis=pd.DataFrame([
        ["Porcentaje de prendas defectuosas",15.3227,10.3443,"%"],
        ["Cantidad anual de prendas defectuosas",1028,694,"prendas"],
        ["Pérdida económica anual total",2103.8408,1395.9447,"S/"],
        ["Pérdida anual por reprocesos",1270.7534,843.7899,"S/"],
        ["Pérdida anual por irrecuperables",833.0874,552.1548,"S/"],
        ["Reducción relativa de defectos",0,32.4903,"%"],
        ["Reducción de pérdidas económicas",0,33.6478,"%"],
    ],columns=["KPI","As-Is","To-Be proyectado","Unidad"])
    selected=st.selectbox("Selecciona el KPI para comparar",kpis["KPI"].tolist())
    row=kpis[kpis["KPI"]==selected].iloc[0]
    col1,col2=st.columns(2)
    col1.metric("Línea base",f'{row["As-Is"]:,.2f} {row["Unidad"]}')
    col2.metric("Proyección To-Be",f'{row["To-Be proyectado"]:,.2f} {row["Unidad"]}')
    selected_df=pd.DataFrame({"Escenario":["As-Is","To-Be proyectado"],"Valor":[row["As-Is"],row["To-Be proyectado"]]})
    fig3=px.bar(selected_df,x="Escenario",y="Valor",color="Escenario",text_auto=".2f",
                color_discrete_map={"As-Is":"#3977B8","To-Be proyectado":"#159A8C"},
                title=selected)
    fig3.update_layout(template="plotly_white",height=330,showlegend=False)
    st.plotly_chart(fig3,use_container_width=True)
    st.subheader("4. Indicadores financieros")
    metric_row([
        ("Inversión inicial","S/ 600"),
        ("VAN (5 años)","S/ 1,418.29"),
        ("TIR","94.46%"),
        ("PRI","12.25 meses"),
        ("B/C","2.40")
    ])
    show_source_sheet("Indicadores_Objetivo5.xlsx","Indicadores Objetivo 5","Siete KPI e indicadores financieros")
    show_source_sheet("Indicadores_Objetivo5.xlsx","Antes y despues","Defectos y pérdidas por producto")
