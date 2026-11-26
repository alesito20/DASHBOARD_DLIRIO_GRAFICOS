import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

NAVY = "#17243A"
TEAL = "#159A8C"
BLUE = "#3977B8"
ORANGE = "#E39A3B"
RED = "#C65353"
GREEN = "#27966F"
GREY = "#94A3B8"

def heading(title, subtitle, status=None):
    st.header(title)
    st.caption(subtitle)
    if status:
        st.info(status)

def metric_row(items):
    cols = st.columns(len(items))
    for col, item in zip(cols, items):
        with col:
            col.metric(item[0], item[1], item[2] if len(item)>2 else None)

def compare_bar(labels, before, after, title, y_title="", percent=False):
    df = pd.DataFrame({
        "Indicador": labels*2,
        "Escenario": ["Antes (As-Is)"]*len(labels)+["Después (To-Be)"]*len(labels),
        "Valor": before+after
    })
    fig = px.bar(df, x="Indicador", y="Valor", color="Escenario", barmode="group",
                 color_discrete_map={"Antes (As-Is)":BLUE,"Después (To-Be)":TEAL},
                 title=title, text_auto=".2f")
    fig.update_layout(template="plotly_white", height=420, yaxis_title=y_title,
                      xaxis_title="", legend_title="", margin=dict(l=15,r=15,t=60,b=20))
    if percent:
        fig.update_yaxes(tickformat=".0%")
    return fig

def target_bars(labels, values, targets, title, lower_is_better=True, suffix=""):
    colors=[]
    for v,t in zip(values,targets):
        ok = v <= t if lower_is_better else v >= t
        colors.append(GREEN if ok else ORANGE)
    fig=go.Figure()
    fig.add_trace(go.Bar(name="Resultado",x=labels,y=values,marker_color=colors,
                         text=[f"{v:g}{suffix}" for v in values],textposition="outside"))
    fig.add_trace(go.Scatter(name="Meta",x=labels,y=targets,mode="markers",
                             marker=dict(color=RED,size=12,symbol="line-ew"),))
    fig.update_layout(title=title,template="plotly_white",height=400,
                      yaxis_title=suffix or "Valor",xaxis_title="",legend_title="",
                      margin=dict(l=15,r=15,t=60,b=20))
    return fig

def show_source_sheet(filename, sheet_name, label):
    from pathlib import Path
    import pandas as pd
    path=Path(__file__).resolve().parents[1]/"data"/filename
    with st.expander(f"Consultar datos fuente · {label}", expanded=False):
        try:
            df=pd.read_excel(path,sheet_name=sheet_name)
            st.dataframe(df,use_container_width=True,hide_index=True)
        except Exception as e:
            st.warning(f"No se pudo abrir la hoja fuente: {e}")

def finance_cards(values):
    cols=st.columns(len(values))
    for c,(name,val) in zip(cols,values):
        c.metric(name,val)
