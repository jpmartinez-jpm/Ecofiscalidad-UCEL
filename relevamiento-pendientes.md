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

### Rosario y municipios

Sin empezar. Rosario tiene siete fichas con fuente secundaria (sf-m01 a
sf-m07) y hay municipios santafesinos sin relevar. Fuentes a usar: el Digesto
Municipal de Rosario y los concejos deliberantes.

Municipios santafesinos ya relevados: Esperanza, Pérez, Rafaela, Rosario, San
Lorenzo, Santa Fe, Santo Tomé, Sunchales y Venado Tuerto.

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
