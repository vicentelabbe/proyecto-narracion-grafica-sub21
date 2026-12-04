import pandas as pd
import numpy as np
from pathlib import Path
import sys
out=Path(__file__).resolve().parents[1]/"base_datos"
raw=pd.read_csv(sys.argv[1] if len(sys.argv)>1 else out/'jugadores_2018_2024_con_fechas.csv')
raw['nacimiento']=pd.to_datetime(raw.fecha_nacimiento,errors='coerce')
assert raw.groupby('playerId').nacimiento.nunique().max()==1
raw['nacimiento']=raw.groupby('playerId').nacimiento.transform('max')
raw['edad']=raw.season-raw.nacimiento.dt.year
assert not raw.duplicated(['playerId','season','teamId']).any()
# Sum only when all club rows have known minutes; preserve unknowns.
p=raw.groupby(['playerId','season']).agg(nombre=('name','first'),nacimiento=('nacimiento','first'),edad=('edad','first'),clubes=('teamName',lambda x:' / '.join(sorted(set(x.dropna())))),filas=('minutes','size'),minutos_conocidos=('minutes','count'),minutos=('minutes',lambda x:x.sum(min_count=len(x))),partidos=('appearances',lambda x:x.sum(min_count=len(x)))).reset_index()
p['estado']=np.select([p.minutos.isna(),p.minutos.eq(0)],['minutos_desconocidos','cero_minutos'],default='minutos_positivos')
# Fixed entry: any recorded player at calendar age 21, irrespective of later records.
c=p[p.edad.eq(21)&p.season.between(2018,2021)].copy()
c=c.rename(columns={'season':'cohorte'})[['playerId','nombre','nacimiento','cohorte']]
assert c.playerId.is_unique
panel=c.loc[c.index.repeat(4)].reset_index(drop=True);panel['edad']=np.tile([21,22,23,24],len(c));panel['season']=panel.cohorte+panel.edad-21
panel=panel.merge(p[['playerId','season','clubes','filas','minutos_conocidos','minutos','partidos','estado']],how='left',on=['playerId','season'],validate='one_to_one');panel.estado=panel.estado.fillna('sin_registro')
summary=panel.groupby(['edad','estado']).size().unstack(fill_value=0).reindex(columns=['minutos_positivos','cero_minutos','minutos_desconocidos','sin_registro'],fill_value=0);summary['total']=summary.sum(axis=1);summary['registro']=summary.total-summary.sin_registro
wide=panel.pivot(index='playerId',columns='edad',values='minutos'); complete=wide.notna().all(axis=1); base=wide[21].notna(); pair=wide[21].notna()&wide[24].notna();
print('cohortes',c.cohorte.value_counts().sort_index().to_dict());print(summary);print('complete',complete.sum(),'pair',pair.sum(),'baseline known',base.sum()); print('means complete',wide[complete].mean().to_dict());print('pair delta', (wide.loc[pair,24]-wide.loc[pair,21]).mean());print('coverage',raw.groupby('season').minutes.agg(['size','count']));
p.to_csv(out/'jugador_temporada.csv',index=False);panel.to_csv(out/'panel_21_24.csv',index=False);summary.to_csv(out/'resumen_edades.csv');c.to_csv(out/'cohortes.csv',index=False)
# sensitivity: only confirmed positive minutes at entry, but no later exclusion
ids=panel.loc[panel.edad.eq(21)&panel.estado.eq('minutos_positivos'),'playerId'];s=panel[panel.playerId.isin(ids)].groupby(['edad','estado']).size().unstack(fill_value=0);s.to_csv(out/'sensibilidad_entrada_positiva.csv');print('positive entry',len(ids));print(s)
