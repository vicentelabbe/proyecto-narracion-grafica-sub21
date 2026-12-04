from pathlib import Path
import pandas as pd, re, unicodedata, hashlib
P=Path(__file__).resolve().parents[2]/"base_datos"/"ampliacion_cohortes"
CLUB={'UE':'Unión Española','SM':'San Marcos de Arica','OH':"O'Higgins",'COB':'Cobresal','ULC':'Unión La Calera','ANT':'Antofagasta','PAL':'Palestino','UC':'Universidad Católica','HUA':'Huachipato','CC':'Colo-Colo','IQU':'Deportes Iquique','AUD':'Audax Italiano','UCH':'Universidad de Chile','UCO':'Universidad de Concepción','SW':'Santiago Wanderers','SL':'San Luis de Quillota','TEM':'Deportes Temuco','EVE':'Everton','CUR':'Curicó Unido'}
ALIASES={'San Marcos':'SM','U. Católica':'UC','U Concepción':'UCO','Univ. de Chile':'UCH','Santiago Wande':'SW','Iquique':'IQU','San Luis':'SL','CD Temuco':'TEM','Curico Unido':'CUR', 'Colo Colo':'CC'}
def norm(s):
 return ' '.join(re.findall(r'[a-z0-9]+',unicodedata.normalize('NFKD',str(s)).encode('ascii','ignore').decode().lower()))
clubnorm={norm(v):v for v in CLUB.values()};clubnorm.update({norm(k):CLUB[v] for k,v in ALIASES.items()})
def club(s): return clubnorm.get(norm(s),s)
cols=['fila','nombre','nacion','club','nacimiento','partidos','minutos']
a=pd.read_csv(P/'historico_previo.csv').drop(columns=['torneo']);a=a.rename(columns={'temporada':'torneo','fila_fbref':'fila','nationality':'nacion','anio_nacimiento':'nacimiento','appearances':'partidos','minutos_individuales':'minutos'});a['nacion']='CHI';a=a[['torneo']+cols];a=a[a.torneo!='2017'];a['procedencia']='transcripcion_previa_equipo'
b=pd.read_csv(P/'adiciones.tsv',sep='\t').rename(columns={'rango':'fila'});b=b[b.torneo!='2017'];b['procedencia']='transcripcion_chat'
frames=[a,b]
for t,f in [('2015-2016','2015_extra.txt'),('2016-2017','2016_extra.txt'),('2017','2017_completo.txt')]:
 d=pd.read_csv(P/f,sep='|',header=None,names=cols);d['torneo']=t;d['club']=d.club.map(CLUB);d['procedencia']='transcripcion_chat';frames.append(d)
h=pd.concat(frames,ignore_index=True).sort_values(['torneo','fila']);h['club_original']=h.club;h['club']=h.club.map(club);h['nacimiento']=h.nacimiento.astype('Int64');h['torneo']=h.torneo.replace({'2017':'2017-Transición'});h['fuente']='FBref, tablas aportadas por el equipo';h['estado_minutos']='positivo';h.loc[h.partidos.eq(0)&h.minutos.eq(0),'estado_minutos']='cero inferido de MP=0';h['jornadas']=h.torneo.map({'2015-2016':30,'2016-2017':30,'2017-Transición':15});h['pct_minutos_programados']=100*h.minutos/(90*h.jornadas)
for t,n in [('2015-2016',472),('2016-2017',447),('2017-Transición',436)]: assert h[h.torneo==t].fila.tolist()==list(range(1,n+1)),t
assert len(h)==1355 and not h.duplicated(['torneo','fila']).any(); assert (h.minutos>=0).all(); assert (h.partidos<=h.jornadas).all();assert (h.minutos<=h.partidos*90+30).all();assert (h.minutos<=h.jornadas*90).all()
h['clave_nombre']=h.nombre.map(norm);h['clave_historica']=h.apply(lambda r: 'H-'+hashlib.sha256((r.clave_nombre+'|'+str(r.nacimiento)+(('|'+r.club) if pd.isna(r.nacimiento) else '')).encode()).hexdigest()[:12],axis=1)
r=pd.read_csv(P/'jugadores_2018_2024_con_fechas.csv');r['nacimiento']=pd.to_datetime(r.fecha_nacimiento,errors='coerce').dt.year.astype('Int64');r['club']=r.teamName.map(club)
# Construir variantes conservadoras a partir del nombre y los apellidos originales.
lookup={}; byyear={}; people={}
for pid,g in r.groupby('playerId'):
 ys=g.nacimiento.dropna().unique();
 if len(ys)!=1: continue
 y=int(ys[0]); aliases=set(); fulls=[]
 for row in g[['name','firstName','lastName']].drop_duplicates().itertuples(index=False):
  f=norm(row.firstName if pd.notna(row.firstName) else '');l=norm(row.lastName if pd.notna(row.lastName) else '');n=norm(row.name if pd.notna(row.name) else '');
  if f and l:
   ft=f.split();lt=l.split(); fulls.append((ft,lt));aliases.add(f+' '+l)
   # Primer nombre y primer apellido; conserva de/la cuando aparece en el apellido.
   for i in range(1,len(ft)+1):
    for j in range(1,len(lt)+1): aliases.add(' '.join(ft[:i]+lt[:j]))
  if n and len(n.split()[0])>1: aliases.add(n)
 people[pid]={'nombre_api':str(g.name.iloc[0]),'nombre_completo':str(g.firstName.iloc[0])+' '+str(g.lastName.iloc[0]),'clubes_api':'; '.join(sorted(set(g.club.dropna().astype(str)))),'nacimiento_api':y,'fulls':fulls}
 for alias in aliases: lookup.setdefault((y,alias),set()).add(pid)
 byyear.setdefault(y,[]).append(pid)
def match(row):
 if pd.isna(row.nacimiento):return ('sin_anio',None,'')
 y=int(row.nacimiento);n=row.clave_nombre; candidates=lookup.get((y,n),set())
 if len(candidates)==1:return ('candidato_unico_nombre_anio',next(iter(candidates)),'')
 if len(candidates)>1:return ('ambiguo_nombre_anio',None,';'.join(map(str,sorted(candidates))))
 # Candidatos adicionales: todos los tokens deben aparecer en el nombre completo, y primero/apellido deben corresponder.
 ts=n.split(); alt=set()
 if len(ts)>=2:
  for pid in byyear.get(y,[]):
   for ft,lt in people[pid]['fulls']:
    if ts[0] in ft and set(ts[1:]).issubset(set(ft+lt)) and any(t in lt for t in ts[1:]): alt.add(pid)
 if len(alt)==1:return ('candidato_revision_tokens',None,str(next(iter(alt))))
 if alt:return ('ambiguo_tokens',None,';'.join(map(str,sorted(alt))))
 return ('sin_coincidencia',None,'')
m=pd.DataFrame([match(x) for x in h.itertuples(index=False)],columns=['estado_cruce','playerId_candidato','otros_candidatos'],index=h.index);h=pd.concat([h,m],axis=1);h.playerId_candidato=h.playerId_candidato.astype('Int64');h['nombre_api']=h.playerId_candidato.map({k:v['nombre_completo'] for k,v in people.items()});h['clubes_api']=h.playerId_candidato.map({k:v['clubes_api'] for k,v in people.items()});h['id_provisional']=h.apply(lambda x:'API-'+str(x.playerId_candidato) if pd.notna(x.playerId_candidato) else x.clave_historica,axis=1)
# Una misma identidad candidata puede tener variantes históricas; no fusionarlas sin control.
check=h.dropna(subset=['playerId_candidato']).groupby('playerId_candidato').clave_historica.nunique(); collisions=check[check>1].index;h.loc[h.playerId_candidato.isin(collisions),'estado_cruce']='candidato_colision_alias_revisar';h.loc[h.playerId_candidato.isin(collisions),'id_provisional']=h.loc[h.playerId_candidato.isin(collisions),'clave_historica']
h.to_csv(P/'historico_1355_cruzado.csv',index=False,encoding='utf-8-sig');h.drop(columns=['estado_cruce','playerId_candidato','otros_candidatos','nombre_api','clubes_api','id_provisional']).to_csv(P/'historico_1355.csv',index=False,encoding='utf-8-sig')
# Conservar granularidad jugador-club-torneo. Consolidar únicamente por clave histórica exacta.
g=h.groupby(['torneo','clave_historica'],dropna=False).agg(nombre=('nombre','first'),nacimiento=('nacimiento','first'),nacion=('nacion',lambda x:'; '.join(sorted(set(x)))),clubes=('club',lambda x:'; '.join(sorted(set(x)))),filas=('fila','size'),partidos=('partidos','sum'),minutos=('minutos','sum'),estado_cruce=('estado_cruce','first'),playerId_candidato=('playerId_candidato','first')).reset_index();g.to_csv(P/'historico_jugador_torneo.csv',index=False,encoding='utf-8-sig')
# Base maestra observacional: no confundir los campeonatos partidos con años calendario.
masterh=h[['torneo','nombre','nacion','club','nacimiento','partidos','minutos','id_provisional','estado_cruce','playerId_candidato','fuente']].copy();masterh['playerId_original']=pd.NA
masterr=r.rename(columns={'season':'torneo','name':'nombre','nationality':'nacion','appearances':'partidos','minutes':'minutos','playerId':'playerId_original'});masterr['id_provisional']='API-'+masterr.playerId_original.astype(str);masterr['estado_cruce']='identificador_original';masterr['playerId_candidato']=pd.NA;masterr['fuente']='API / base original del equipo';masterr['torneo']=masterr.torneo.astype(str);masterr['nacion']=masterr.nacion.replace({'Chile':'CHI','Panama':'PAN','Argentina':'ARG','Venezuela':'VEN','Paraguay':'PAR','Brazil':'BRA','Uruguay':'URU','Mexico':'MEX','Colombia':'COL','Ecuador':'ECU','Canada':'CAN','Bolivia':'BOL','Italy':'ITA','Palestine':'PLE','Peru':'PER','Costa Rica':'CRC','Sweden':'SWE','Honduras':'HON','Philippines':'PHI','France':'FRA','New Zealand':'NZL','Guatemala':'GUA','USA':'USA','Haiti':'HAI'});pd.concat([masterh,masterr[masterh.columns]],ignore_index=True).to_csv(P/'base_maestra_2015_2024_provisional.csv',index=False,encoding='utf-8-sig')
h.loc[h.estado_cruce!='candidato_unico_nombre_anio'].to_csv(P/'identidades_revision.csv',index=False,encoding='utf-8-sig')
res=h.groupby('torneo').agg(filas=('fila','size'),clubes=('club','nunique'),sin_nacimiento=('nacimiento',lambda s:s.isna().sum()),ceros=('minutos',lambda s:s.eq(0).sum()),minutos=('minutos','sum'),claves=('clave_historica','nunique'),candidatos=('playerId_candidato',lambda s:s.notna().sum())).reset_index();res.to_csv(P/'resumen_consolidacion.csv',index=False);print(res.to_string(index=False));print(h.estado_cruce.value_counts());print('ids candidatos distintos',h.playerId_candidato.nunique(),'claves históricas distintas',h.clave_historica.nunique(),'colisiones',len(collisions),'jugador-torneo',len(g));print('clubes por torneo',h.groupby('torneo').club.unique().to_string());print(h[h.nombre.isin(['Branco Provoste','Nicolás Guerra','Gabriel Suazo'])][['torneo','nombre','minutos','estado_cruce','playerId_candidato']].to_string(index=False))
