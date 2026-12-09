# Relevamiento ecofiscal — pendientes

Segunda pasada sobre `relevamiento.json`. Lo tachado está resuelto; debajo de
cada bloque queda lo que sigue abierto y por qué.

**Una aclaración sobre los archivos.** La consigna de esta pasada hablaba de
un `relevamiento-ecofiscal-2026-10-14.csv` y de este mismo archivo de
pendientes. Ninguno de los dos existe en el repositorio ni en su historial. La
base real es `relevamiento.json`, en la raíz, y el CSV es la exportación que
genera la propia landing: `SearchAndFilters.tsx` arma las columnas `id,
jurisdiccion, nivel, municipio, norma, titulo, tipo, estado, verificacion,
descripcion, nota, fuente`, que son exactamente las doce de la consigna. Se
trabajó sobre el JSON, que es lo que `src/data/relevamiento.ts` declara como
fuente única.

## Niveles de verificación

Se agregó un tercer nivel, más fuerte que los dos que había:

- **`texto oficial leído`** — se leyó el articulado en el boletín, el digesto
  o el repositorio oficial, y la ficha refleja lo que dice.
- **`fuente oficial`** — el dato viene de un sitio oficial (una noticia de
  gobierno, una ficha de programa), pero nadie leyó la norma.
- **`fuente secundaria`** — prensa, doctrina o estudios privados.

La distinción importaba: había fichas marcadas «fuente oficial» cuya fuente
era un diario, y otras cuyo contenido sí salía del articulado sin que se
pudiera distinguir una cosa de la otra.

---

## Santa Fe

### Leyes provinciales a leer

- ~~**Ley 14.019, arts. 14, 20 y 35** (sf-02, sf-03, sf-04). Se apoyaban en un
  newsletter de estudio jurídico y no declaraban verificación.~~ Leídas en el
  Boletín Oficial. Corregido: el art. 20 **obliga** («deberán») y alcanza a
  municipios y comunas, no sólo a la Provincia; la ficha decía que «prevé
  incorporar» criterios.
- ~~**Decreto 959/2026 y el Plan Provincial** (sf-05).~~ Leídos el decreto y
  su Anexo I, de 285 páginas. Corregido el horizonte —es el Plan 2025, no
  «hacia 2030»— y agregado su art. 5: el decreto no implica erogación
  presupuestaria adicional. De paso quedaron confirmados el crédito AFD de
  65.000.000 de euros (sf-29) y el convenio CFI por $1.000.000.000 (sf-12).
- ~~**Ley 12.692, arts. 5 a 12** (sf-07, sf-08, sf-09).~~ Leído el texto
  actualizado. La ficha sf-07 omitía las Tasas Retributivas de Servicios, que
  el art. 7 sí enumera entre los tributos alcanzados.
- ~~**Ley 14.259** (sf-11), que estaba tomada de un diario pero marcada
  «fuente oficial».~~ Leído el texto oficial: el contenido era correcto y
  ahora están el número, la sanción, el decreto de promulgación y la
  publicación.

Siguen abiertas:

- **Ley 12.503** (sf-06). Sin verificación. El PDF está publicado en la
  página de descargas de la EPE; falta leerlo.
- **Ley 12.691** (sf-13). Fuente secundaria. No se consiguió el texto
  oficial. La ficha razona que la adhesión quedó sin objeto tras la derogación
  de la Ley 26.093 por la Ley 27.640, y eso conviene verificarlo con el texto
  a la vista.
- **Ley 13.781, art. 4** (sf-19). Fuente secundaria.
- **Ley 10.552, arts. 43 a 47 y Decreto 2149/2018** (sf-21), Fondo Provincial
  de Conservación y Manejo de Suelos. «A verificar»: falta saber si el fondo
  está operativo.
- **Ley 11.111, arts. 3, 7, 8 y 13** (sf-25), Plan Forestal y Fondo Forestal.
  «A verificar» por el mismo motivo.

### Presupuesto 2026

- ~~Confirmar que la Legislatura no cambió los cupos del art. 7 respecto del
  proyecto (sf-26).~~ Leída la Ley 14.424 sancionada, 327 páginas: los cinco
  cupos coinciden peso por peso. Se agregaron los dos que faltaban en la
  descripción (leyes 10.554 y 8.225) y el presupuesto 2026 del Ministerio de
  Ambiente y Cambio Climático, $19.605.653.000.
- ~~Cotejar la numeración del art. 42 de endeudamiento en el texto sancionado
  (sf-28).~~ Se mantuvo. Se agregó una advertencia de lectura: no es una
  autorización de deuda verde, es una autorización general que menciona los
  proyectos verdes entre los destinos posibles, sin cupo propio.

Sigue abierto:

- **Anexo de gasto climático 2026** (sf-27). El articulado sancionado no lo
  trae, pero eso no cierra la pregunta: el Anexo VII acompaña el mensaje del
  Ejecutivo, no la ley. **Pendiente manual**: pedirlo a la Dirección General
  de Presupuesto.
- **Cupos del Presupuesto 2025** (Ley 14.385) y grado de uso efectivo del cupo
  de la Ley 12.692.

### Prosumidores

- ~~Valor actual del cargo del art. 11 de la Ley 12.692 (sf-08).~~ La EPE lo
  publica mes a mes: $230,81 mensuales para todos los usuarios en octubre de
  2026, contra los $0,20 de 2006 y los $0,43 del Decreto 2949/2014.
- ~~Verificar que el mecanismo de actualización del incentivo funcione
  (sf-10).~~ Funciona: los $20 y $12 por kWh del Decreto 0889/2024 son hoy
  $52,50 (Productivos) y $31,44 (No Productivos).

Sigue abierta:

- **Prórroga del programa más allá del 30/06/2026** (sf-32). La página oficial
  de descargas sólo publica las tres normas de 2025 —Decretos 0336 y 2958 y
  Resolución 1860—, ninguna de 2026. El programa opera igual: los valores
  mensuales llegan hasta octubre de 2026. **Pendiente manual**: pedir la norma
  de prórroga a la Secretaría de Energía; puede existir sin estar publicada
  ahí.

### Rosario

Hecho. Se consultó el buscador oficial de normativa de la Municipalidad
(`rosario.gob.ar/normativa`), que está al día: contiene ordenanzas sancionadas
hasta noviembre de 2026.

- ~~**sf-17**, «tasa de antenas» citada como Ordenanza 9.506/2015, sin
  fuente.~~ Era un error de cita: esa ordenanza es «Precios básicos de la
  tierra». El régimen de antenas era la Ordenanza 8.367/2008, derogada por la
  **10.741/2024**, que es la vigente.
- ~~**sf-m01**: año de la Ordenanza 8.784.~~ Es **2011**. Vigente.
- ~~**sf-m02**: Ordenanza 9.237/2014.~~ Número, año y asunto correctos.
- ~~**sf-m03**: año de la Ordenanza 8.335 «Basura Cero».~~ Es **2008**.
  Vigente, y relacionada con las Ordenanzas 10.277/2021, 10.355/2022 y
  10.526/2023.
- ~~**sf-m05**: número de la ordenanza del Presupuesto Participativo.~~ Es la
  **7.326/2002**. Vigente, modificada tres veces y suspendida durante 2020.

Siguen abiertas:

- **sf-m06**, la ordenanza de arbolado que la prensa ubicó en diciembre de
  2025: **no está en el digesto**, y no es un retraso de carga. Las
  sancionadas ese mes son las 10.882 a 10.891 y ninguna es de la materia.
  **Pendiente manual**: consultarlo en el Concejo Municipal.
- **sf-m04**, el canje de reciclables: no se localizó ordenanza. Puede
  apoyarse en la de Basura Cero.
- **El articulado de todas ellas.** Las normas de Rosario están publicadas
  como imagen escaneada: lo verificado es el registro oficial —número, año,
  asunto, fechas, estado y relaciones—, no el texto de los artículos. Para
  sf-m03 queda confirmar que los arts. 29 y 30 son los de compras públicas, y
  para sf-17 el artículo del Código Tributario que fija la tasa.

### Rafaela

- ~~**sf-m17**: «Ordenanzas 4.449 y 4.847 (años a confirmar)».~~ Leída la
  Ordenanza 4.757 en el sitio del Concejo Municipal, que reconstruye la
  cadena: la 4.449 autorizó el aporte de fortalecimiento institucional a las
  cooperativas del Relleno Sanitario, la **4.620 del 18/10/2013** modificó los
  montos y la **4.757 del 03/09/2015** los redefinió. Los considerandos
  cuantifican el servicio en unas 120 toneladas mensuales que no ingresan a la
  celda. El año de la 4.449 queda acotado a antes de octubre de 2013.

Sigue abierto:

- El Instituto para el Desarrollo Sustentable publica una lista de 16
  ordenanzas ambientales y **9 no están en el relevamiento**: 2.992 (Crecer
  Juntos), 3.243 (condiciones de empresas), 4.392 (creación del Arboretum),
  4.433 (monumento al suelo), 4.439 (reglamentación de aceite vegetal usado),
  4.452 y 4.467 (parque tecnológico), 5.057 (estacionamientos de bicicletas) y
  5.096 (bicicletas eléctricas). No se agregaron como fichas porque sólo se
  conoce su título: habría que leerlas para saber si tienen contenido fiscal y
  de qué tipo. **Pendiente manual**: el servidor del IDSR responde con una
  pantalla de verificación antibot y no permite descargar los PDF.

### Municipios y comunas sin relevar

Santa Fe tiene 365 municipios y comunas; el relevamiento cubre nueve:
Esperanza, Pérez, Rafaela, Rosario, San Lorenzo, Santa Fe, Santo Tomé,
Sunchales y Venado Tuerto.

**Villa Gobernador Gálvez** es el primer candidato y quedó a medias: su
Ordenanza Tributaria 3.209/2025 está publicada como PDF oficial en
`vggmunicipalidad.gov.ar`, pero son 36 páginas escaneadas sin texto
extraíble. **Pendiente manual**: leerla con OCR o pedir la versión digital.

Otros candidatos por tamaño, todos con concejo deliberante propio:
Reconquista, Funes, Granadero Baigorria, Casilda, Cañada de Gómez, Firmat,
Rufino, San Jorge, Las Parejas, Arroyo Seco.

### Programas municipales sin norma identificada

Cinco fichas describen programas que funcionan pero a los que no se les
encontró ordenanza: sf-m19 (San Lorenzo, «Tu casa, 2 árboles»), sf-m20 (Santo
Tomé, Eco Canje), sf-m21 (Esperanza, Plan de Acción Climática), sf-m22 (Pérez,
Fondo de Juventudes y Acción Climática) y sf-m23 (Sunchales, EcoEstación
Reaquila). Conviene decidir una regla: si tras buscar en el digesto respectivo
no aparece norma, la ficha debería decir «sin norma identificada» en lugar de
quedar «a verificar» indefinidamente, que sugiere que falta trabajo cuando lo
que falta puede ser la norma misma.

### Otros de Santa Fe

- **sf-35**: transferencias a consorcios regionales de residuos (GIRSU), sin
  norma general identificada.
- **sf-m19, sf-m20, sf-m22, sf-m23**: programas municipales sin ordenanza ni
  norma identificada. Puede que no la tengan, y entonces corresponde decirlo
  en la ficha en vez de dejarla «a verificar».

---

## Resto de las jurisdicciones

Todavía sin tocar en esta pasada. Las de cobertura más débil, por cantidad de
fichas:

| Fichas | Jurisdicción |
|---|---|
| 2 | San Juan |
| 2 | San Luis |
| 3 | La Pampa |
| 3 | Chaco |
| 3 | Formosa |
| 6 | Tucumán |
| 6 | Catamarca |
| 7 | Santiago del Estero |
| 7 | Chubut |
| 8 | La Rioja |

Conviene no leer la tabla como un ranking de ambición ecofiscal: puede
reflejar sólo cuánto se buscó en cada provincia.

---

## Pendientes manuales

Lo que no se pudo resolver por web y requiere pedirlo:

1. Anexo de gasto climático del Presupuesto 2026 de Santa Fe — Dirección
   General de Presupuesto.
2. Norma de prórroga del Programa Prosumidores 4.0 — Secretaría de Energía.
3. Ley provincial que autoriza el endeudamiento del crédito AFD de 65 millones
   de euros (sf-29): no aparece en ninguna fuente consultada.
