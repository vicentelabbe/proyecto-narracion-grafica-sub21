from pathlib import Path
import pandas as pd
import altair as alt
root=Path(__file__).resolve().parents[3]
p=pd.read_csv(root/'Entrega_06/visualizaciones/base_datos/panel_21_24_ampliado.csv')
d=p.groupby(['edad','estado']).size().reset_index(name='n')
labels={'minutos_positivos':'Minutos positivos','cero_minutos':'Cero minutos','minutos_desconocidos':'Minutos desconocidos','sin_registro':'Sin registro vinculado'}
d['estado']=d.estado.map(labels)
chart=alt.Chart(d).mark_bar().encode(x=alt.X('edad:O',title='Edad índice'),y=alt.Y('n:Q',title='Identidades',stack='zero'),color=alt.Color('estado:N',scale=alt.Scale(domain=list(labels.values()),range=['#C6FF36','#E2B65B','#9BA5B0','#555555'])),tooltip=['edad:O','estado:N','n:Q']).properties(width='container',height=350,title='285 identidades · seguimiento provisional').configure(background='#111111').configure_view(stroke=None).configure_axis(labelColor='#F5F5F0',titleColor='#F5F5F0',gridColor='#333333').configure_legend(labelColor='#F5F5F0',titleColor='#F5F5F0').configure_title(color='#F5F5F0')
chart.save(root/'docs/altair_estados.html')
