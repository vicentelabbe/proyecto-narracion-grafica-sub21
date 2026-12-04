import pandas as pd, unicodedata, re
from pathlib import Path
from collections import defaultdict
b=Path(__file__).resolve().parent.parent/'base_datos'
h=pd.read_csv(b/'historico_original.csv'); p=pd.read_csv(b/'jugadores_2018_2024_con_fechas.csv')
def norm(s):
 return ' '.join(re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFKD',str(s).lower()).encode('ascii','ignore').decode()).split())
p['nac']=pd.to_datetime(p.fecha_nacimiento,errors='coerce').dt.year
ix=defaultdict(set)
for r in p.dropna(subset=['nac','firstName','lastName']).itertuples():
 f=norm(r.firstName).split(); l=norm(r.lastName).split()
 if not f or not l:continue
 for a in {' '.join(f),f[0]}:
  for s in {' '.join(l),l[0]}:ix[(a+' '+s,int(r.nac))].add(int(r.playerId))
ids=[]; states=[]; candidates=[]
for r in h.itertuples():
 v=ix.get((norm(r.nombre),int(r.anio_nacimiento)),set()) if pd.notna(r.anio_nacimiento) else set()
 ids.append(next(iter(v)) if len(v)==1 else pd.NA); candidates.append('|'.join(map(str,sorted(v))))
 states.append('candidato_unico_nombre_anio' if len(v)==1 else ('ambiguo' if len(v)>1 else ('sin_anio_nacimiento' if pd.isna(r.anio_nacimiento) else 'sin_coincidencia')))
h['id_candidato']=pd.array(ids,dtype='Int64');h['estado_cruce']=states;h['ids_candidatos']=candidates
h['minutos_por_90_programados_pct']=100*h.minutos_individuales/(90*h.partidos_programados)
h.to_csv(b/'historico_cruzado.csv',index=False)
summary=h.groupby('temporada',sort=False).agg(registros=('nombre','size'),nacimiento_conocido=('anio_nacimiento','count'),minutos_conocidos=('minutos_individuales','count'),minutos_totales=('minutos_individuales','sum'),jornadas=('partidos_programados','first'),candidatos=('id_candidato','count')).reset_index();summary.to_csv(b/'historico_resumen.csv',index=False)
print(summary.to_string(index=False));print(h.estado_cruce.value_counts());print('IDs candidatos distintos',h.id_candidato.nunique())
