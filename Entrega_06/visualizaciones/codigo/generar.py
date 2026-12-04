from pathlib import Path
import pandas as pd,json
root=Path(__file__).resolve().parents[3]; base=root/'Entrega_06/visualizaciones/base_datos'; docs=root/'docs'
p=pd.read_csv(base/'panel_21_24_ampliado.csv'); ages=[21,22,23,24]; states=['minutos_positivos','cero_minutos','minutos_desconocidos','sin_registro']; labels=['Minutos positivos','Cero minutos','Minutos desconocidos','Sin registro vinculado']; colors=['#C6FF36','#E2B65B','#9BA5B0','#555555']
assert len(p)==1140 and p.id_provisional.nunique()==285 and not p.duplicated(['id_provisional','edad']).any()
w=p.pivot(index='id_provisional',columns='edad',values='estado'); orig=p[p.cohorte>=2018]; entry=w.index[w[21]==states[0]]; sub=p[p.id_provisional.isin(entry)]; counts=p.groupby('cohorte').id_provisional.nunique(); tab=pd.crosstab(p.edad,p.estado).reindex(index=ages,columns=states,fill_value=0); trans=pd.crosstab(w[23],w[24]).reindex(index=states,columns=states,fill_value=0); by=p[p.edad==24].groupby('cohorte').estado.agg(lambda x:(x==states[3]).mean()*100); mean=pd.read_csv(base/'minutos_completos_originales.csv').media.tolist()
old=json.loads((base/'trayectorias_originales.json').read_text()); trajectories=old
for name,season,club,mins,mp in [('Branco Provoste','2016–2017','Colo-Colo',182,4),('Branco Provoste','Transición 2017','Colo-Colo',0,0),('Nicolás Guerra','Transición 2017','Universidad de Chile',306,4)]:
 trajectories.append(dict(jugador=name,temporada=season,club=club,competicion='Primera División · FBref histórico',minutos_original=None,minutos_externos=mins,estado='historico',partidos_externos=mp))
trajectories.sort(key=lambda r:(r['jugador'],str(r['temporada']).replace('Transición 2017','2017')))
def absent(x):return [float((x[x.edad==a].estado==states[3]).mean()*100) for a in ages]
d=dict(ages=ages,states=[dict(label=l,color=c,values=tab[s].tolist()) for s,l,c in zip(states,labels,colors)],full=absent(p),sub=absent(sub),original=absent(orig),means=mean,cohorts=dict(years=counts.index.astype(str).tolist(),counts=counts.tolist(),absence=by.tolist()),trajectories=trajectories,transition=trans.values.tolist(),labels=labels)
(docs/'graficos_datos.js').write_text('window.GRAFICOS = '+json.dumps(d,ensure_ascii=False,allow_nan=False)+';\n')
tab.to_csv(base/'estados_grafico.csv');trans.to_csv(base/'transicion_grafico.csv');print(tab,trans, d['sub'])
