#!/usr/bin/env python3
"""Comprueba las noticias del día antes de publicarlas.
Uso: python3 noticias/comprueba.py            (todas)
     python3 noticias/comprueba.py 2027-01-05 (una; además abre las páginas del blog enlazadas)"""
import json,re,sys,glob,os,urllib.request,datetime
os.chdir(os.path.dirname(os.path.abspath(__file__)))
mal=[]
VETO=r'fase (luminosa|oscura)|light phase|dark phase|Colegio El Prado|IJSO'
def mira(n,x,web):
    e=lambda t:mal.append(n+': '+t)
    if x.get('tipo') not in('noticia','hito'):e('tipo')
    if not 1<=len(x.get('icono',''))<=4:e('icono')
    f=x.get('fuentes') or []
    if not f:e('sin fuentes')
    if x.get('tipo')=='noticia' and len(f)<2:e('una noticia lleva al menos dos fuentes')
    if x.get('tipo')=='noticia' and not any(y.get('original') for y in f):e('falta marcar el artículo original')
    for y in f:
        if not y.get('nombre') or not y.get('url','').startswith('https://'):e('fuente mal escrita')
        if 'wikipedia' in y.get('url',''):e('Wikipedia no vale como fuente')
    for i in('es','en'):
        t=x.get(i) or {}
        for k,a,b in(('cuando',4,30),('gancho',20,95),('texto',180,520),('clase',25,170)):
            v=t.get(k,'')
            if not a<=len(v)<=b:e(f'{i}.{k} tiene {len(v)} caracteres (entre {a} y {b})')
            if '<' in v or '—' in v:e(f'{i}.{k}: sin HTML ni rayas largas')
            if re.search(VETO,v,re.I):e(f'{i}.{k}: término vetado')
        if not t.get('temas'):e(i+': sin tema del blog')
        for z in t.get('temas') or []:
            if len(z)!=2 or not z[1].startswith('https://biologyto.blogspot.com/p/') or '#' not in z[1]:e(f'{i}: enlace de tema {z}');continue
            if web:
                u,h=z[1].split('#')
                try:
                    if f'id="{h}"' not in urllib.request.urlopen(u,timeout=40).read().decode():e(f'el blog no tiene {z[1]}')
                except Exception as r:e(f'no se pudo abrir {u}: {r}')
vistos={}
for a in sorted(glob.glob('20??-??-??.json')):
    d=a[:-5];x=json.load(open(a));datetime.date.fromisoformat(d)
    if x.get('fecha')!=d:mal.append(a+': la fecha no coincide con el nombre')
    mira(a,x,d in sys.argv[1:])
    for y in x['fuentes']:
        if y['url'] in vistos:mal.append(f'{a}: fuente ya usada en {vistos[y["url"]]}')
        vistos[y['url']]=a
for d in sys.argv[1:]:
    if d!='reserva' and not os.path.exists(d+'.json'):mal.append('falta '+d+'.json')
for n,x in enumerate(json.load(open('reserva.json'))):mira(f'reserva {n}',x,'reserva' in sys.argv[1:])
print('\n'.join(mal) or 'Todo bien');sys.exit(bool(mal))
