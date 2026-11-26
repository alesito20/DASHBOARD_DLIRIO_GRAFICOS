import streamlit as st
from modules.general import show_general
from modules.objetivos import show_obj1, show_obj2, show_obj3, show_obj4, show_obj5
from modules.finanzas import show_finanzas

st.set_page_config(
    page_title="D'Lirio | Dashboard de objetivos",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.block-container {padding-top:1.2rem; padding-bottom:2rem; max-width:1500px;}
[data-testid="stSidebar"] {background:#17243A;}
[data-testid="stSidebar"] * {color:#F4F7FB;}
[data-testid="stMetric"] {
  background:#F3F6FA; border:1px solid #E2E8F0;
  padding:14px 16px; border-radius:12px;
}
h1,h2,h3 {color:#17243A;}
div[data-testid="stTabs"] button {font-weight:600;}
.small-note {font-size:.85rem;color:#64748B;}
</style>
""", unsafe_allow_html=True)

PAGES = [
    "Dashboard general",
    "Objetivo 1 · Trabajo estandarizado",
    "Objetivo 2 · Inspección de calidad",
    "Objetivo 3 · SMED",
    "Objetivo 4 · Six Sigma y Poka-Yoke",
    "Objetivo 5 · Jidoka y Gestión Visual",
    "Impacto económico"
]

with st.sidebar:
    st.markdown("# D’LIRIO")
    st.caption("Panel de control de los cinco objetivos")
    st.divider()
    page = st.radio("NAVEGACIÓN", PAGES, index=0)
    st.divider()
    st.caption("Fuentes: cinco libros Excel de indicadores")
    st.caption("Los datos proyectados se identifican como proyección.")

st.title("D’LIRIO | Dashboard de indicadores")
st.caption("Visualización de desempeño, comparación As-Is / To-Be, cumplimiento de metas e impacto económico.")
st.divider()

if page == PAGES[0]:
    show_general()
elif page == PAGES[1]:
    show_obj1()
elif page == PAGES[2]:
    show_obj2()
elif page == PAGES[3]:
    show_obj3()
elif page == PAGES[4]:
    show_obj4()
elif page == PAGES[5]:
    show_obj5()
else:
    show_finanzas()
