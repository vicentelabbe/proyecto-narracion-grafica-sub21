from pathlib import Path
import pandas as pd
import numpy as np
P=Path(__file__).resolve().parents[2]/"base_datos"/"cohortes_reconstruidas"
r=pd.read_csv(P/'base_maestra_2015_2024_provisional.csv',dtype={'id_provisional':str})
assert len(r)==5969
r['periodo']=r.torneo.replace({'2015-2016':'2015','2016-2017':'2016','2017-Transición':'2017'}).astype(int)
r['edad_indice']=r.periodo-r.nacimiento
r['historico']=r.periodo.lt(2018)
r['vinculado']=r.id_provisional.str.startswith('API-')
assert r.groupby('id_provisional').nacimiento.nunique().max()==1
s=r.groupby(['id_provisional','periodo']).agg(nombre=('nombre','first'),nacimiento=('nacimiento','first'),edad_indice=('edad_indice','first'),torneo=('torneo','first'),clubes=('club',lambda x:' / '.join(sorted(set(x.dropna())))),filas=('minutos','size'),minutos_conocidos=('minutos','count'),minutos=('minutos',lambda x:x.sum(min_count=len(x))),partidos=('partidos',lambda x:x.sum(min_count=len(x))),estado_cruce=('estado_cruce',lambda x:' / '.join(sorted(set(x.dropna()))))).reset_index()
s['estado']=np.select([s.minutos.isna(),s.minutos.eq(0)],['minutos_desconocidos','cero_minutos'],default='minutos_positivos')
s['minutos_por_30_jornadas_historico']=np.where(s.periodo.lt(2018),s.minutos*np.where(s.periodo.eq(2017),2,1),np.nan)
c=s[s.edad_indice.eq(21)&s.periodo.between(2015,2021)][['id_provisional','nombre','nacimiento','periodo','estado_cruce']].rename(columns={'periodo':'cohorte','estado_cruce':'cruce_entrada'})
assert c.id_provisional.is_unique
p=c.loc[c.index.repeat(4)].reset_index(drop=True);p['edad']=np.tile([21,22,23,24],len(c));p['periodo']=p.cohorte+p.edad-21
p=p.merge(s.drop(columns=['nombre','nacimiento','edad_indice']),on=['id_provisional','periodo'],how='left',validate='one_to_one')
p['estado']=p.estado.fillna('sin_registro');p['identidad_pendiente']=~p.id_provisional.str.startswith('API-');p['estado_detallado']=np.where(p.estado.eq('sin_registro') & p.periodo.ge(2018)&p.identidad_pendiente,'sin_vinculo_api',p.estado)
cols=['minutos_positivos','cero_minutos','minutos_desconocidos','sin_registro']
def resumen(x,keys=['edad']):
 t=x.groupby(keys+['estado']).size().unstack(fill_value=0).reindex(columns=cols,fill_value=0);t['total']=t.sum(axis=1);t['pct_sin_registro']=100*t.sin_registro/t.total;return t
for name,x in [('ampliado',p),('original',p[p.cohorte.ge(2018)]),('historico',p[p.cohorte.lt(2018)]),('historico_vinculado',p[p.cohorte.lt(2018)&~p.identidad_pendiente]),('entrada_positiva',p[p.id_provisional.isin(p.loc[p.edad.eq(21)&p.estado.eq('minutos_positivos'),'id_provisional'])])]:
 t=resumen(x);t.to_csv(P/f'resumen_{name}.csv');print(name,'\n',t.to_string())
resumen(p,['cohorte','edad']).to_csv(P/'resumen_por_cohorte.csv');p.groupby(['edad','estado_detallado']).size().unstack(fill_value=0).to_csv(P/'resumen_identidad.csv');c.groupby('cohorte').size().to_csv(P/'tamano_cohortes.csv',header=['jugadores']);print('cohortes',c.groupby('cohorte').size().to_dict());print('detalle',p.groupby(['edad','estado_detallado']).size().unstack(fill_value=0));print('historicos pendientes',c[c.cohorte.lt(2018)].id_provisional.str.startswith('API-').value_counts());assert len(p)==4*len(c);assert len(c[c.cohorte.ge(2018)])==199
s.to_csv(P/'jugador_periodo.csv',index=False);c.to_csv(P/'cohortes.csv',index=False);p.to_csv(P/'panel_21_24_ampliado.csv',index=False)
