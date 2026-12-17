import json,collections,csv,sys
R=sys.argv[1]
d=json.load(open(R+'/relevamiento.json'))
import os
C={r['localidad']:r for r in csv.DictReader(open(R+'/contactos-santa-fe.csv'))} if os.path.exists(R+'/contactos-santa-fe.csv') else {}
def contacto(k):
    c=C.get(k)
    if not c: return ''
    return c['correo'] or ('tel. '+c['telefono'] if c['telefono'] else '')

L=[i for i in d['instrumentos'] if i['jurisdiccion']=='Santa Fe' and i['estado']=='a verificar']
ESP={
'sf-13':'Texto oficial de la Ley 12.691, si el régimen sigue vigente y qué empresas lo usaron.',
'sf-41':'¿Sigue el programa? Localidades alcanzadas y monto invertido o financiado en 2025 y 2026.',
'sf-42':'Lista de convenios de arbolado firmados, monto transferido a cada localidad y rendiciones presentadas.',
'sf-m60':'¿Se cobra la tasa por neumáticos fuera de uso de la Ordenanza 970/24? Pedir lo recaudado en 2025 y 2026.',
'sf-m61':'Texto de la Ordenanza 852/21 (no está publicada) y si la exención de un año por instalar energía solar sigue vigente; beneficiarios desde 2022.',
'sf-m28':'Ordenanza Tributaria 160/2025 (2026) completa: el sitio comunal no responde. Confirmar el art. 14 (tasa ambiental) y su alícuota.',
'sf-m29':'En la misma Tributaria 160/2025: art. 16 (control de aplicaciones fitosanitarias) y sus valores.',
'sf-m30':'En la misma Tributaria 160/2025: art. 17 (excavaciones y cavas) y sus valores.',
'sf-m225':'Texto oficial de la Ordenanza 1.913/2025 (no está en el sitio municipal) y lo recaudado por el cargo de disposición final en 2026.',
'sf-m70':'Número y texto de la ordenanza de 2024 sobre neumáticos fuera de uso, y si la tasa se cobra.',
'sf-m162':'Número y texto de la ordenanza aprobada el 24/8/2026 que destina la mitad del Fondo de Obras Menores a desagües; ejecución.',
}
def q(i):
    if i['id'] in ESP: return ESP[i['id']]
    n,t=i['norma'],i['tipo']; pre=''
    if i['verificacion']=='fuente secundaria' and 'sin norma' not in n:
        pre=f'Texto oficial de la {n}. '
    if 'sin norma' in n or 'sin ordenanza' in n:
        return 'Norma que creó el programa y lo gastado en 2025 y 2026.'
    if t=='tributario': return pre+'¿Sigue vigente y se cobra? Tributaria vigente y lo recaudado en 2025 y 2026.'
    if t=='beneficio': return pre+'¿Se aplica? Cantidad de beneficiarios y monto eximido o descontado en 2025 y 2026.'
    if t=='fondo': return pre+'¿Existe la cuenta o partida? Ingresos y gastos de 2025 y 2026.'
    if t=='presupuestario': return pre+'Ejecución de esas partidas en 2025.'
    if t=='mercado': return pre+'¿Se aplica y se controla hoy?'
    if t=='gasto':
        if 'icitaci' in n or 'oncurso' in n: return pre+'¿Se adjudicó y se ejecutó? Monto final y estado de la obra o compra.'
        if 'onvenio' in n: return pre+'¿Se recibieron los fondos y en qué se usaron?'
        return pre+'¿Sigue funcionando? Lo gastado en 2025 y 2026.'
    return pre+'¿Sigue vigente?'
PROV={'sf-13':'Secretaría de Energía de la Provincia','sf-41':'Empresa Provincial de la Energía (EPE)','sf-42':'Ministerio de Ambiente y Cambio Climático de la Provincia'}
g=collections.defaultdict(list)
for i in L:
    dest=PROV.get(i['id']) or i['municipio']
    g[dest].append(i)
muni=sorted([k for k in g if k not in PROV.values()],key=lambda s:s.replace('Á','A'))
prov=[k for k in g if k in PROV.values()]
fito=sum(1 for i in L if 'itosanit' in i['titulo'] or 'fumig' in i['titulo'].lower())
out=[]
out.append(f'''# Pedidos de información: fichas de Santa Fe «a verificar»

Generado el 15/12/2026 desde `relevamiento.json`. Son {len(L)} fichas: {len(L)-len(prov) if False else sum(len(g[k]) for k in muni)} municipales, repartidas en {len(muni)} localidades, y {sum(len(g[k]) for k in prov)} provinciales. {fito} son aranceles o fondos de fitosanitarios.

Un pedido por destinatario, con todas sus fichas juntas. La versión en planilla, para combinar correspondencia, está en `pedidos-santa-fe.csv`. Para regenerar las dos: `python3 scripts/pedidos.py .`

## Cómo usarla

- Mandar una sola nota por municipio o comuna, con las preguntas de su bloque numeradas.
- Citar la norma tal como figura acá: así se ubica rápido en el archivo comunal.
- Cuando llegue la respuesta, anotar en la ficha la fecha, quién respondió y qué dijo. Si la respuesta trae el texto oficial, la ficha puede cambiar de estado.
- Los correos y teléfonos salen de `contactos-santa-fe.csv`, con la fuente de cada uno. Los de fuente vieja o dudosa tienen una nota: conviene confirmarlos por teléfono.

## Nota modelo

> Me dirijo a usted en el marco de un relevamiento académico de instrumentos fiscales ambientales de la provincia de Santa Fe, que lleva adelante la Universidad del Centro Educativo Latinoamericano (UCEL). Solicito, si es posible por correo electrónico, la siguiente información pública:
>
> [preguntas del bloque]
>
> La información se usará sólo con fines de investigación y se citará la fuente. Quedo a disposición para cualquier aclaración.
>
> [Nombre, cargo en el equipo, correo y teléfono]

## Municipios y comunas
''')
rows=[]
for k in muni:
    out.append(f'\n### {k} ({len(g[k])})\n')
    c=C.get(k)
    if c: out.append(f"{c['categoria']}. Correo: {c['correo'] or 'no publicado'}. Teléfono: {c['telefono'] or 'sin dato'}."+(f" {c['nota']}" if c['nota'] else '')+'\n')
    for n,i in enumerate(sorted(g[k],key=lambda x:x['id']),1):
        out.append(f"{n}. **{i['titulo']}** ({i['norma']}). {q(i)} — `{i['id']}`")
        rows.append([k,'municipio o comuna',i['id'],i['titulo'],i['norma'],q(i),i['fuente'],contacto(k)])
out.append('\n## Provincia\n')
for k in prov:
    for i in g[k]:
        out.append(f"- **{k}**: {i['titulo']} ({i['norma']}). {q(i)} — `{i['id']}`")
        rows.append([k,'provincia',i['id'],i['titulo'],i['norma'],q(i),i['fuente'],''])
open(R+'/pedidos-santa-fe.md','w').write('\n'.join(out)+'\n')
with open(R+'/pedidos-santa-fe.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['destinatario','nivel','ficha','titulo','norma','pregunta','fuente_actual','contacto']); w.writerows(rows)
print(len(L),len(muni),len(rows),fito)
