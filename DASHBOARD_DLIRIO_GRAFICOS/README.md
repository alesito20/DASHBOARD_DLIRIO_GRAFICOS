# D'Lirio Dashboard – versión con gráficos por objetivo

## Qué incluye
- Dashboard general con resumen y comparación.
- Objetivo 1: gráfico de tiempo por lote, defectos, colocación de elástico y cumplimiento del plan.
- Objetivo 2: EIC, defectos detectados/escapados, adherencia al SOP y efectividad de inspectores.
- Objetivo 3: set up As-Is / Fase 1 / SMED completo, actividades externas, kit y tareas de alto impacto.
- Objetivo 4: defectos antes/meta/piloto, cantidad de prendas y variabilidad de alineación.
- Objetivo 5: defectos por producto, composición de pérdidas, selector de KPI y finanzas.
- Impacto económico: inversión por objetivo y flujo de caja de Objetivo 5.
- Los cinco Excel originales están incluidos en `data/`.

## Ejecutar desde la terminal de VS Code
1. Descomprime el ZIP.
2. Abre la carpeta `DASHBOARD_DLIRIO_GRAFICOS` en VS Code.
3. Terminal > Nueva terminal.
4. Ejecuta:
   `python -m pip install -r requirements.txt`
5. Ejecuta:
   `python -m streamlit run app.py`
6. Abre `http://localhost:8501`.

También puedes ejecutar `EJECUTAR_DASHBOARD.bat` en Windows.

## Nota de rigor
Los gráficos usan los valores de los cinco Excel entregados. El Objetivo 3 presenta el escenario SMED completo como escenario modelado; Objetivo 5 como proyección; Objetivo 4 se refiere a un piloto de 1,000 prendas. La vista general advierte que los KPI no miden todos el mismo fenómeno. El objetivo 4 no recibe métricas financieras inventadas cuando faltan valores calculados.
