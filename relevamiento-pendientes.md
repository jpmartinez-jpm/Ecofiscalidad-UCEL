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

- ~~**Ley 12.503** (sf-06).~~ Leída. No tiene contenido fiscal propio, como
  decía la ficha, con dos precisiones: su art. 8 inc. r) manda proponer los
  proyectos de ley de «incentivo y exención impositiva» —la Ley 12.692 es su
  resultado— y su art. 11 autoriza adecuaciones presupuestarias.
- ~~**Ley 13.781** (sf-19).~~ Leída. La ficha la citaba por su art. 4, que
  sólo define los vehículos alcanzados; el régimen de beneficios es el
  **art. 7**, con cuatro incentivos por diez años prorrogables. Sancionada el
  20/09/2018, publicada el 22/10/2018.
- ~~**Ley 10.552, arts. 43 a 47** (sf-21).~~ Leída, y responde la pregunta de
  fondo: el art. 45 manda fijar anualmente en la ley de presupuesto los
  porcentajes de Inmobiliario Rural e Ingresos Brutos que financian el Fondo,
  y el Presupuesto 2026 no los fija. El Fondo existe por ley y su fuente
  principal de recursos no se activa.
- ~~**Ley 11.111** (sf-25), en cuanto a si el Fondo Forestal opera.~~ No
  aparece ninguna mención en el Presupuesto 2026.

Siguen abiertas:

- **Ley 12.691** (sf-13). Fuente secundaria. No se consiguió el texto
  oficial. La ficha razona que la adhesión quedó sin objeto tras la derogación
  de la Ley 26.093 por la Ley 27.640, y eso conviene verificarlo con el texto
  a la vista.
- **El texto de la Ley 11.111** (sf-25). El Sistema de Información de
  Normativa no la devuelve y las únicas referencias halladas son secundarias.
  Falta precisar qué disponen sus arts. 3, 7, 8 y 13.

### Un patrón que conviene mirar junto

Buscando en el texto completo del Presupuesto 2026 —327 páginas, con texto
extraíble en todas— aparece que la provincia activa un solo instrumento
fiscal del bloque suelos y bosques:

| Norma | ¿Figura en el Presupuesto 2026? |
|---|---|
| Ley 10.552, art. 24 (desgravación del Inmobiliario Rural) | **Sí**, cupo de $173.376.672 |
| Ley 10.552, art. 45 (porcentajes que financian el Fondo de Suelos) | No |
| Ley 11.111 (Plan Forestal y Fondo Forestal) | No |
| Ley 13.836 (Ley del Árbol: bonificaciones y Fondo de Arbolado) | No |

Tres fondos creados por ley sin asignación presupuestaria. Es un hallazgo
para el informe, no sólo una ficha.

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

- ~~**sf-m06**, la ordenanza de arbolado que la prensa ubicó en diciembre de
  2025.~~ Sí existe y está en el digesto: es la **10.874/2025**, sancionada el
  4/12/2025 y promulgada el 30/12/2025. La búsqueda anterior sólo había mirado
  las 10.882 a 10.891. Crea el Fondo Municipal de Arbolado (arts. 44 y 45).
  Falta saber cuánto se presupuestó y ejecutó.
- **sf-m04**, el canje de reciclables: no se localizó ordenanza. Puede
  apoyarse en la de Basura Cero.
- ~~**El articulado de todas ellas.**~~ Leído en la octava tanda. Firecrawl
  reconoce el texto de los PDF escaneados (`verArchivo?tipo=pdf&id=N`), que antes
  no se podían leer. Se confirmaron los arts. 29 a 31 de Basura Cero (sf-m03) y
  los de la tasa de antenas (sf-17).

Fuentes: el Digesto Ambiental del Concejo (`concejorosario.gov.ar/digesto-ambiental/`)
y los textos actualizados de la Ordenanza General Impositiva (4.064/1986) y del
Código Tributario (9.476/1978), en `rosario.gob.ar/mr/normativa`. Falta:

- **sf-m171 a sf-m182**: saber si se cobran la tasa de neumáticos y la de la
  impositiva por residuos, y cuánto recaudan; si algún parque agrario obtuvo la
  exención; si se cargó saldo a quienes compostan.
- **sf-m176**: comprobar si la Ordenanza 10.139/2020 mantuvo la exención a quintas.
- **sf-m182**: leer el Decreto 1.316/2013.
- **Paquete tributario 2027**, aprobado el 10/12/2026: ver si cambia las tasas de
  residuos y de antenas. Hay un proyecto, sin sanción conocida, para descontar
  hasta el 40 % de la TGI (Instagram).
- **Reforma de Basura Cero** (expediente 258.672-I-2021): sin sanción conocida.

Leídas y descartadas, sin instrumento fiscal: 7.721/2004, 7.842/2005, 7.871/2005,
8.178/2007, 8.208/2007, 8.537/2010, 8.689/2010, 9.424/2015, 10.069/2020 (sólo evalúa
prioridad en compras), 10.112/2020, 10.490/2022, 10.526/2023 (promete incentivos sin
definirlos), 10.527/2023, 10.564/2023, 10.677/2024, 10.799/2025 y 10.851/2025. Del
digesto quedan sin leer 8.871/2011, 8.943/2012, 9.293/2014, 9.482/2015, 9.735/2017,
10.082/2020 y 10.141/2020.

### Rafaela

- ~~**sf-m17**: «Ordenanzas 4.449 y 4.847 (años a confirmar)».~~ Leída la
  Ordenanza 4.757 en el sitio del Concejo Municipal, que reconstruye la
  cadena: la 4.449 autorizó el aporte de fortalecimiento institucional a las
  cooperativas del Relleno Sanitario, la **4.620 del 18/10/2013** modificó los
  montos y la **4.757 del 03/09/2015** los redefinió. Los considerandos
  cuantifican el servicio en unas 120 toneladas mensuales que no ingresan a la
  celda. El año de la 4.449 queda acotado a antes de octubre de 2013.

Sigue abierto:

- **sf-m24** (Ordenanza 5.331/2021, fitosanitarios): el Concejo aprobó una
  modificación de ocho artículos el **10/12/2026**. Sólo se la conoce por la
  prensa, que no menciona cambios en el canon. Cotejar el texto cuando se
  publique, junto con la Tributaria 2027 (valor de la UCM).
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

Santa Fe tiene 365 municipios y comunas; el relevamiento cubre cincuenta y uno. A
los nueve anteriores (Esperanza, Pérez, Rafaela, Rosario, San Lorenzo, Santa
Fe, Santo Tomé, Sunchales y Venado Tuerto) se sumaron Avellaneda, Luis
Palacios, Pilar, Ricardone, San Jerónimo Sud, San Justo, Timbúes y Villa
Gobernador Gálvez (sf-m25 a sf-m38), después Juan B. Molina y Reconquista, y en la
tercera tanda otras catorce (sf-m45 a sf-m58). La cuarta sumó Ramona, María Teresa,
Bustinza y Álvarez (sf-m59 a sf-m70); la quinta, Ceres, Monte Vera, Llambi
Campbell, Helvecia, Arroyo Leyes y Arroyo Seco (sf-m71 a sf-m78); la sexta,
Firmat, San Jorge, Villa Constitución y Gálvez (sf-m79 a sf-m90), y la séptima,
Tostado, Laguna Paiva, Villa Ocampo y Recreo (sf-m91 a sf-m102).

**Dónde buscar.** El Boletín Oficial provincial publica las ordenanzas
tributarias de las comunas en la sección de avisos, sobre todo entre diciembre
y marzo: `santafe.gob.ar/boletinoficial/ver.php?seccion=AAAA/AAAA-MM-DDavisospriv.html`.
Es la mejor fuente para localidades sin digesto propio.

Quedó abierto en las fichas nuevas:

- **Timbúes (sf-m28 a sf-m30)**: se leyó la Tributaria 2023. La 2026
  (Ordenanza 160/2025) está publicada en `timbues.gob.ar` (detalle 1250), pero
  el PDF no abre. **Pendiente manual**: descargarlo con el navegador y
  comprobar si sigue la tasa ambiental y con qué valores.
- **Ricardone (sf-m31 y sf-m32)**: se leyó la impositiva 2025; falta hallar la
  2026, el valor vigente de la Tasa de Volcamiento y las Ordenanzas 24/2008,
  10/2012, 33/2012 y 14/2018.
- ~~**Villa Gobernador Gálvez**: Tributaria 3.209/2025 escaneada.~~ Leída con
  OCR (sf-m26 y sf-m27). Faltan la modificatoria 3.212/2025 y la Ordenanza
  2.304/2015 de antenas.
- **San Jerónimo Sud (sf-m34)**: falta el valor de la Unidad Fiscal.

Leídas y descartadas, para no repetir el trabajo:

- **Timbúes, Ordenanza 135/2025** (competitividad portuaria): menciona
  energías renovables y estándares ambientales, pero sólo da facilidades
  administrativas y excluye ampliar el beneficio fiscal por ese motivo.
- **General Lagos, Ordenanza 2/2026** (antenas, art. 37, y tasa de $13.900 por
  camión, art. 38) y **Avellaneda, Ordenanza 2.211** (antenas, arts. 180 a
  187): retribuyen control edilicio o infraestructura, sin componente
  ambiental. La de Villa Gobernador Gálvez sí se cargó porque mide radiaciones.

Segunda tanda (sf-m39 a sf-m44, Sunchales, Reconquista y Juan B. Molina):

- **Sunchales (sf-m39)**: falta el texto de la Ordenanza 3.291/2026, que sacó
  el fondo de la planta de residuos de la tasa de inmuebles, para confirmar si
  sigue el adicional del Área Industrial.
- **Sunchales (sf-m40)**: falta el texto de la Ordenanza 3.308/2026.
- **Sunchales (sf-m42)**: averiguar si se dictó la tabla de exenciones.
- **Reconquista (sf-m43)**: falta una copia oficial que abra de la Ordenanza
  9.388/2025. Cotejar con la tributaria 2027, que al 12/12/2026 seguía en
  trámite.
- **Juan B. Molina (sf-m44)**: falta la tributaria 2026.

Leídas en la segunda tanda y descartadas:

- **Tartagal, Ordenanza 460/2026**: sólo remite a la 241/2011 de
  fitosanitarios, que no está publicada en el Boletín leído.
- **Funes, Ordenanza 1.913/2025**: antenas sin componente ambiental y fondos
  de obra; el de saneamiento hídrico (Ordenanza 1.016/2015) es de desagües.
- **Máximo Paz, Ordenanza 1.244/2026**: sin instrumentos ambientales.
- **Santa Isabel, Ordenanza 60/2024**: la poda es un renglón del costo de la
  tasa de inmuebles, y el fondo es de calzadas.
- **Sunchales, Ordenanzas 1.896/2009** (bolsas: anuncia una «eco tasa» que no
  fija), **2.737/2018** (energía solar: encarga proponer exenciones) y
  **3.057/2022** (plásticos: sólo multas, sin destino asignado).

Tercera tanda (sf-m45 a sf-m58). Trece localidades dictaron casi la misma
ordenanza sobre neumáticos fuera de uso (NFU), con una tasa a cargo de los
fabricantes. La Justicia provincial la declaró ilegítima en diez (en Pueblo
Andino, sólo la versión de 2021). Falta:

- **Todas las de NFU**: leer completa al menos una sentencia de la Cámara en una
  fuente oficial; hasta ahora se leyeron extractos en bases privadas.
- **Casilda, Acebal, Melincué, Empalme Villa Constitución y Chabás
  (sf-m51 y sf-m53 a sf-m56)**: leer las ordenanzas y ver si fueron derogadas.
- **Máximo Paz, Franck y San Genaro (sf-m45 a sf-m47)**: averiguar si siguen
  cobrando la tasa y si hay juicios.
- **Pueblo Andino (sf-m57)**: leer la Ordenanza 3/2022 y ver si fue impugnada.
- **Soldini (sf-m50)**: mantuvo la tasa en la tributaria de 2026 pese a los
  fallos. Revisar si las demás localidades con fallo en contra hicieron lo mismo:
  figuran como «cancelado» sin haber leído sus tributarias vigentes.
- Es probable que haya más localidades con la misma ordenanza. Según un
  comentario en la prensa, sin confirmar, el modelo se ofreció a unos cien
  municipios.

Leídas en la tercera tanda y descartadas (tributarias sin instrumento
ambiental, buscando por palabras clave): Elisa, Fortín Olmos, Los Laureles y Sa
Pereira. En Cañada de Gómez, la Ordenanza 9.286/2018 de fitosanitarios
no fija tasas ni fondos en lo leído. De La Gallareta (665/2025, Boletín del
16/7/2026), La Pelada (Boletín del 26/3/2026), San Cristóbal y Villa Saralegui
el Boletín no se abrió en texto: quedan sin leer (Villa Saralegui se leyó en la
cuarta tanda).

Cuarta tanda (sf-m59 a sf-m70: Ramona, María Teresa, Bustinza, Álvarez, y fichas
nuevas de Soldini, Villa Gobernador Gálvez, Wheelwright, Avellaneda y San Jerónimo
Sud). Falta:

- **Ramona (sf-m60 y sf-m61)**: saber si se cobra la tasa de neumáticos y
  conseguir la Ordenanza 852/21, que no está entre las del sitio comunal.
- **Álvarez (sf-m70)**: número y texto de la ordenanza de 2024.
- **Villa Gobernador Gálvez (sf-m64)**: confirmar si la tasa de 2020 sigue.
- **Wheelwright (sf-m65) y Bustinza (sf-m68 y sf-m69)**: tributarias vigentes.
- **San Jerónimo Sud (sf-m67)**: valor de la unidad fiscal e importe cobrado.
- **María Teresa (sf-m62)**: Ordenanza 56/10, sobre bolsas, y cantidad de inscriptos.

Quinta tanda (sf-m71 a sf-m78: Ceres, Monte Vera, Llambi Campbell, Helvecia,
Arroyo Leyes, Arroyo Seco y una ficha nueva de Máximo Paz). Falta:

- **Ceres (sf-m71)**: ver si se sigue cobrando la tasa de neumáticos y si hay
  juicios (hay decretos contra Pirelli y Titan de 2022). La Ordenanza 1.906/2026
  adhiere a un consorcio de residuos, sin aportes fijados.
- **Monte Vera, Llambi Campbell y Arroyo Leyes (sf-m72, sf-m73 y sf-m75)**: valor
  en pesos de la unidad. En Llambi Campbell, además, el destino de la Eco Tasa.
- **Máximo Paz (sf-m76)**: valor del agro y si se cobra el arancel. Para sf-m45,
  leer la Ordenanza 1.109/2022 y la Resolución 50/2022, sobre neumáticos.
- **Arroyo Seco (sf-m77 y sf-m78)**: recaudación del fondo y reglamentación del
  registro de actividades extractivas.
- ~~**Suardi**: Ordenanzas 344/2026 y 354/2026.~~ Leídas en la novena tanda: sin aportes.
- **El Trébol**: la Ordenanza 1.129/2016, art. 25, anuncia una «tasa ecológica» que
  fijaría la tributaria; no se encontró.
- **Calefones solares**: el Decreto provincial 1.098/2020 preveía que cada municipio
  dictara una ordenanza con beneficios. No se buscó cuáles lo hicieron.

Leídas en la quinta tanda y descartadas:

- **Arroyo Seco**: Ordenanza 3.601/2026 (tasa fija a generadoras de electricidad,
  «cualquiera sea la fuente»: no distingue renovables) y 3.663/2026 (reserva
  costera: prevé proponer un fondo, no lo crea). De la 3.590/2026 (camiones de
  arena) y la 3.502/2025 («Adoptá un Árbol») sólo se vio el extracto oficial.
- **Sólo multas**: Monte Vera (1.467/13, 1.471/13 y 1.305/11), San Guillermo
  (650/2026), San Javier (27/2026), El Trébol (1.389 y 1.523), Máximo Paz
  (1.040/2021) y Serodino (10/2026).
- **Sin instrumento, por palabras clave**: Villa Trinidad, La Criolla, Coronel
  Domínguez (16/2025), Piamonte (36/22), Humberto Primo (2025) y Ceres (tributaria
  2026).

Sexta tanda (sf-m79 a sf-m90: Firmat, San Jorge, Villa Constitución y Gálvez). Falta:

- **Firmat (sf-m79 y sf-m81)**: reglamentación y partida del aporte para
  termotanques; ordenanza fiscal vigente, para los aranceles de fitosanitarios.
- **San Jorge (sf-m82 a sf-m84)**: valor actual de la unidad tributaria.
- **Villa Constitución (sf-m85 a sf-m87)**: valor del canon a grandes generadores,
  ejecución de la partida del vivero e Impositiva 2027, en trámite en diciembre de
  2026. Sin leer: 5.207/2022 y 5.404/2025 (partidas para residuos) y los convenios
  con recicladores 5.052/2021, 5.261/2023 y 5.353/2024.
- **Gálvez (sf-m88 y sf-m90)**: texto de la 4.622/2020 y si se cobra la tasa de
  neumáticos; Ordenanza 4.165/2015, sobre bolsas. El índice del concejo tiene enlaces
  de publicidad ajena insertados: usar sólo los PDF de `documentos/digesto/`.

Revisadas en la sexta tanda y descartadas:

- **Roldán**: por palabras clave, la Tributaria 1.101/21 y las ordenanzas de
  2024 a 2026 publicadas. La 1.319/25 cobra un canon a empresas de volquetes sin
  residencia local, sin fin ambiental. Sin leer: 738/12 (fitosanitarios) y
  las de 2010 a 2023.
- **Armstrong**: unas treinta ordenanzas; sólo multas.
- **San Cristóbal**: Tributaria 2.210/97 compilada y 4.209/2025, por palabras clave.
- **Salto Grande**: Ordenanzas 10 a 22 de 2026, por palabras clave. Falta la
  impositiva 57/2025.
- **Gálvez**: la 4.931/2025 amplía el vivero con una permuta de terrenos, sin
  instrumento fiscal.

Sin respuesta del sitio en su momento: Frontera sigue sin abrir (tiene la
Ordenanza 409/2009 en `frontera.gob.ar/imagenes/ordenanzas/29.pdf`). Cañada de Gómez,
Fray Luis Beltrán, Granadero Baigorria, Carcarañá y Vera se vieron en la octava tanda.

Séptima tanda (sf-m91 a sf-m102: Tostado, Laguna Paiva, Villa Ocampo y Recreo). Falta:

- **Tostado (sf-m91 a sf-m93)**: reglamentación y cobro de la tasa de neumáticos, si
  hay fallos sobre ella, y ejecución de los aportes provinciales. El índice
  (`tostado.gob.ar/ordenanzas`) tiene unas 780 ordenanzas sin título: se leyeron unas
  90, casi todas de 2026. Hay índices con tema para 2021 a 2024
  (`/ordenanzas-2021/`, `/ordenanzas-2022/`, `/ordenanzas-ano-2023/`,
  `/ordenanzas-ano-2024/`). Sin revisar: casi todo 2025 y lo anterior a 2021.
- **Laguna Paiva (sf-m94 a sf-m96)**: Ordenanza 2.299, ejecución del presupuesto y
  estado de la planta de reciclado. La carpeta municipal sólo publica normas desde
  fines de 2025.
- **Villa Ocampo (sf-m97 a sf-m100)**: texto de la Ordenanza 1.280/14, que creó la
  ecotasa, y reglamentación de los cestos.
- **Recreo (sf-m101 y sf-m102)**: reformas de la tributaria 2.169/2015. El digesto
  tiene buscador (`concejorecreo.gob.ar`), que no reconoce bien las tildes.

Revisadas en la séptima tanda y descartadas:

- **San Javier**: 11/2026 (arbolado) y 13/2020 (fitosanitarios), sin instrumento
  fiscal. No se encontró la tributaria 41/2018.
- **Villa Ocampo, 1.814/26** (aceites usados): los operadores pagan «las tasas que
  correspondan», sin fijar ninguna.
- **Tostado, 3.237/2024** (arbolado): sólo multas. **3.524/2026** (Centro de
  Innovación Climática) y **3.279/2024** (comodato a un reciclador): sin importes.
- **Recreo**: 2.704/2026 (microbasurales), 2.075/2013 (reserva natural) y 2.465/2021
  (estación solar), sin instrumento. La 2.607/2024 crea un fondo para acceder al
  agua, financiado con la tarifa: se lo dejó afuera por ser de servicio público.
- **Por palabras clave**: General Lagos (2/2026), Sa Pereira (146/25) y Tartagal
  (460/2026, que remite los fitosanitarios a la 241/2011, no encontrada).
- **Totoras**: la página municipal describe un canje de reciclables por plantines,
  sin norma identificada.

Octava tanda (sf-m103 a sf-m191 y sf-36 a sf-40, diciembre de 2026, PR #11). Además se actualizaron fichas anteriores de Santa
Fe, Rosario, Rafaela y Esperanza. Lo que no se comprobó está en la nota de cada ficha.

Fuentes nuevas que rindieron:

- **Fitosanitarios**: ordenanzas reunidas por el Colegio de Ingenieros Agrónomos
  (`ciasfe2.org.ar`) y por `devenado.ar`. Ésta se terminó de revisar.
- **San Jerónimo Norte**: 962 ordenanzas en
  `sanjeronimonorte.dyndns.org/ordenanzas/Ordenanza.html`.
- **Esperanza**: `hcmesperanza.gob.ar/sancion-ordenanza/`.
- **Rosario**: ver su apartado.
- **Bigand** y otras comunas publican un boletín propio con los textos completos.
- **PDF escaneados**: Firecrawl les reconoce el texto. Permite volver sobre fichas
  que quedaron sin leer. Así se completaron El Chaltén, Ushuaia, Pinamar y Coronel
  Suárez, fuera de la provincia.
- **Sitios hechos con WordPress**: se recorren con su propio buscador de datos
  (`/wp-json/wp/v2/posts?search=…` o `/wp-json/wp/v2/media?search=…`).
- **San Lorenzo**: `sanlorenzo.gob.ar`. **Arroyo Seco, San Isidro y otras**: digestos
  propios. **Rosario**: `concejorosario.gov.ar/digesto-ambiental/`, ya recorrido.

Pistas abiertas:

- **Correa (sf-m183)**: texto de la Ordenanza 2.537/2018 y tributaria 2026 (3.741).
- **Cañada de Gómez**: 9.704, 5.335, 11.057 y 9.233. **Roldán**: 378/03, 441/05, 459/06,
  471/06 y 490/06; 738/12 y 1.227/23 no abren.
- **Suardi**: 217/2022, 289/2024, 302/2024, 316/2025 y 345/2026
  (el sitio del concejo no abrió). **Villa Cañás**: 1.021/15.
- **Vera**: un proyecto de octubre de 2025 haría pagar el valor de reposición de los
  árboles extraídos. Falta saber si se aprobó. Rige la 1.765/14.
- **Funes**: proyecto de tasas para 2027, visto en la prensa.
- **Vicente López (buen-m26)**: confirmar si sigue el canje de puntos por reciclables.
- **Esperanza**: 3.752 (aparatos eléctricos) y 4.146. **Arrufó**: tributaria 918/2025.
- **Hughes**: régimen 709/2025, visto sólo en Instagram.
- **Armstrong**: fondo de obras
  menores 2026. **San José del Rincón**: cobro por retirar ramas, sin norma.
- **Comités de cuenca**: Castellanos Sur cobra cuatro cuotas anuales de 1 litro de
  gasoil por hectárea; Pantanoso y Saladillo Amargo votaba subir la tasa 60 % el
  9/10/2026. Falta la norma de cada tasa y el resultado.
- **Consorcios de residuos**: estatutos del Departamento Belgrano (Las Parejas
  1.481/2016 y 1.504/2017), Microrregión 5D (Villa Cañás 962/14, 1.150/17 y 1.209/19)
  e Intercuencas (Bigand 10/2026), sin aportes fijados.

Leídas al cierre de la octava tanda y descartadas:

- **Roldán**: 539/08 y 863/15 eximen de tasas a una granja que recibe escuelas; el fin
  es educativo y turístico. 1.023/19 cobra el corte de malezas en baldíos. 1.202/23
  manda la chatarra de autos compactados a los centros de salud.
- **Villa Cañás**: 1.384/26 (control de plagas, sólo registro y sanciones), 1.272/21
  (convenio por colillas, sin importes) y 1.342/24 (no es ambiental).
- **El Trébol, 1.117**: ratifica un consorcio de residuos, sin aportes fijados.
- **Rosario**: 9.482/2015, 10.677/2024, 10.526/2023 y 10.527/2023, sin instrumento
  fiscal propio. La 10.526 sólo promete «promover» incentivos.
- **San Lorenzo**: 4.094/2022 (alquiler por ocupar la costa, sin destino ambiental),
  3.148/2012, 3.020/2011, 2.863 a 2.874 y el convenio 3.072.
- **Santo Tomé**: tributaria 2.823/10 y la emergencia hídrica, que sólo adhiere a la
  Ley 14.477 (sf-37 y sf-38).
- **Pérez** 3.579/22; **Puerto General San Martín** 13/01 y 10/22; **Villa
  Constitución** 5.291 (ya está en sf-m85).

Para decidir con un criterio común:

- **Tarifas de agua por bloques crecientes** (San Carlos Centro 1.063/26, San Jerónimo
  Norte 186/2025): castigan el consumo alto, pero son precio de un servicio.
- **Contribución por mejoras hídricas** de la Ley 13.740 (arts. 161 a 168, hasta el
  40 % del costo): sin ficha.
- **Créditos provinciales por inundaciones** ($17.960 millones, 2026): es ayuda
  productiva; se los dejó afuera.
- **Antenas (sf-17, sacr-m03 y tier-m04)**: su carácter ambiental sigue siendo discutible.

Revisadas sin instrumento fiscal propio: San Carlos Centro, Pueblo Esther, Villa
Trinidad, Capitán Bermúdez, Romang, Las Toscas, Calchaquí, Cayastá y Florencia (de
las cuatro últimas no se encontró normativa en línea). Unas sesenta ordenanzas de
fitosanitarios se descartaron porque sólo regulan y multan.

Método de la quinta tanda, el que más rindió: recorrer el índice de ordenanzas del
sitio de cada municipio o del concejo. El de Arroyo Seco tiene un digesto con
buscador (`arroyoseco.gov.ar/digesto`). Sin índice legible en forma automática,
para revisar a mano: Hughes, Cayastá, Villa Eloísa, Funes, María Susana y Desvío
Arijón. No usar la
página de ordenanzas de Coronel Arnold: está tomada por contenido basura.

Método de la cuarta tanda: buscar en la web limitando el dominio a
`santafe.gob.ar`, y revisar los sitios comunales, que a veces publican la
tributaria completa (`ramona.gob.ar/ordenanzas.html`, `mariateresa.gob.ar/archivos`,
`soldini.gob.ar/archivos`). Recorrer el Boletín edición por edición rinde poco.

Revisadas por palabras clave y descartadas: las tributarias de Humberto Primo,
Villa Saralegui (35/2025), Margarita y Jacinto L. Arauz. Se miraron además, sin
hallazgos, unas cuarenta ediciones del Boletín entre el 18/12/2025 y el 19/3/2026.

Buscado sin encontrar instrumentos: Puerto General San Martín (61/86 y 9/96, sólo
registro y multas). Fue una búsqueda web: no prueba que no existan. Sin buscar a
fondo: Granadero Baigorria, salvo la 5.984/24 (sf-m190).

Novena tanda (sf-m192 a sf-m211, diciembre de 2026;
fusionada por el PR #12). Además se actualizaron sf-m138 y sf-40. Lo que no se
comprobó está en la nota de cada ficha; casi siempre falta el monto adjudicado.

**Fuente nueva que rindió**: el buscador avanzado del Boletín Oficial
(`santafe.gob.ar/boletinoficial/avanzada.php`), sección Licitaciones. Las frases con
tilde no dan resultados: buscar sin tilde. Muestra sólo los primeros 15 resultados y no
llega a las ediciones que salieron únicamente en PDF.

Pistas abiertas:

- **Humberto Primo**: hay 681 ordenanzas en un panel de gestión de la comuna, no en una
  página de consulta, y por eso no se abrieron. Por el título interesan 920/2011 (aporte
  para recuperar residuos), 2027/2017 (estación solar) y 2086/2018 (bolsas). Pedirlas.
- **Candioti (sf-m198)**: pedir la tributaria vigente y el valor de la Tasa Ecológica.
- **Coronel Domínguez (sf-m138)**: Ordenanza 11/2020 de fitosanitarios y tributaria 2026.
- **Armstrong**: la tributaria se descarga sólo desde el navegador.
- **Arequito**: 2.073/2018 (bolsas) y 2.123/2020 (fideicomiso para luces LED).
- **Rafaela**: reforma de la 5.331/21 de fitosanitarios, aprobada en diciembre de 2026, y
  Tributaria 2027. Ver si cambian sf-m24.
- **Las Toscas**: proyecto de Código Tributario 2027.
- **San Guillermo**: presupuesto 2026 (613/2026).
- **Alumbrado LED**: hay compras grandes en Rafaela, Villa Gobernador Gálvez, Funes, Santo
  Tomé y Casilda. Los avisos no alegan un fin ambiental y no se ficharon.

Leídas y descartadas:

- **San Guillermo**: 650/2026 (sólo multas) y 618/2026 (entrega de un compactador usado).
  El parque solar Coral es una inversión privada.
- **Suardi**: 217 y 222 de 2022, 278 y 289 de 2024, 338, 344, 345 y 354 de 2026.
- **Arequito**: 2.291/2026 y 2.119/2020. El canje de residuos por compost es de 2020 y no
  se encontró la norma.
- **Coronel Domínguez**: 21/2022, sólo multas. **Chapuy**: tributaria 2025.
- **Otras**: Videla (1053/2026), Villa Trinidad (476/2025), San Javier (27/2026 y
  23/2025), Santa Isabel (30/2022), Las Toscas (26/2026), Puerto Gaboto («Un egresado = un
  árbol», adhesión a una ley provincial), Emilia (1033 y 1035 de 2022) y Piamonte (taller
  de compostaje).
- **Santa Fe, 13.133/2026**: ya estaba fichada (sf-m11).
- **Sin ordenanzas a la vista en su sitio**: San Gregorio, Providencia, Villa Minetti,
  María Susana, Villa Mugueta, Desvío Arijón, Maciel, Arteaga, Grutly y Cayastá.

Décima tanda (sf-m212 a sf-m221 y sf-41, diciembre de 2026;
fusionada por el PR #13). Además se actualizaron sf-m24, sf-m144, sf-m200 y
sf-m207.

**Boletín Oficial, dónde mirar**: los avisos de las comunas están en
`ver.php?seccion=AAAA/AAAA-MM-DDavisospriv.html` hasta el 22/7/2026 y en
`…AAAA-MM-DDavisos.html` desde el 23/7/2026. Se recorrieron por palabras clave las ediciones
de 2018 a diciembre de 2026 que abrieron en esas direcciones; las demás faltan (entre
ellas, todo enero de 2019 y casi todo abril y mayo de 2020).

Pistas abiertas:

- **Iluminá tu Provincia (sf-41)**: leer la Resolución EPE 608/2018 y ver si la compra se
  concretó. Sunchales firmó por 643 luces.
- **San Agustín**: pedir los protocolos de compostaje y el porcentaje de rebaja rural.
- **Rufino**: ordenanza que aprueba el convenio del parque solar, si la hay. Los boletines
  de febrero a mayo y de julio de 2026 no se leyeron.
- **Coronda**: tributaria vigente y Ordenanza 167/14 (residuos industriales).
- **Alejandra**: tributarias 2025 y 2026 en PDF, sin leer.
- **Esperanza**: licitación 31732/26, retropala para la planta de residuos, sin monto.
- **Santa Isabel**: la tributaria 1/2023 cobra la poda del arbolado dentro de la tasa; no se
  fichó porque es un servicio común.
- **San Javier**: 34/2014 y 13/2020 (fitosanitarios), sin leer.
- **Cavour**: unas 110 ordenanzas publicadas sin título, sin revisar.

Revisadas y descartadas: Armstrong (738 ordenanzas, por palabras clave), San Cristóbal
(tributaria consolidada a 2026), Carcarañá (tributaria 2990/26 y otras cuatro), Las Tunas
255/2012, Colonia Bossi 396/2018 y 389/2017, Coronel Bogado 482/19 y 111/07, Colonia Aldao
(tributaria 2021), Cañada de Gómez 9.286/2018 (fitosanitarios, sin cobro a la vista),
licitaciones de Humboldt y Alvear, y las ordenanzas de antenas de Cayastacito, Colonia San
José, Barrancas y El Rabón.

Undécima tanda (sf-m222 a sf-m231, diciembre de 2026;
fusionada por el PR #14). Se recorrieron los sitios municipales de unas setenta
localidades sin ficha; el Boletín Oficial ya no da hallazgos nuevos.

Pistas abiertas:

- **Hersilia**: ordenanzas 1.712/2011 (fitosanitarios) y 2.078/2017; pedir a la comuna si el
  fondo agroecológico (sf-m222) funciona.
- **Sastre y Ortiz**: Anexo II de la tributaria 2026 y Ordenanza 1.174/2019, para los montos
  de fitosanitarios (sf-m229); modificatorias 1.458 y 1.474 de 2026.
- **Funes**: la ordenanza que creó el cargo «Disposición Final» (sf-m225) y la 1.016/15; el
  visor de ordenanzas del Concejo está en Dropbox.
- **Vera**: ver si se aprobó la reforma de la Ordenanza 1.765/14 de arbolado, que cobraría el
  valor de reposición de los árboles extraídos.
- **Chabás**: ordenanzas 2023-2025 publicadas sólo por número; la comuna tiene un ecoparque.
- **San Carlos Centro**: presupuesto 2026 y ordenanzas de aceites usados y de aparatos
  electrónicos.
- **Malabrigo**: el concurso del mejor jardín exime de la tasa de inmuebles a los ganadores
  (Ordenanza 1.253/17); no se fichó por no tener fin ambiental declarado.
- **Villa Guillermina**: posible convenio comunal dentro del proyecto forestal con pagos REDD+.
- **San Javier**: Ordenanza 11/2026, adhesión a la Ley del Árbol.

Revisadas y descartadas: Alejandra (las tributarias 2025 y 2026 publicadas son sólo la
carátula), San Javier 13/2020 y 34/2014 (fitosanitarios, sólo multas), Margarita (tributaria
1.039/2024), Fortín Olmos (tributaria 1.282/2024), Elisa (tributaria 2/2026), Villa Trinidad
498/2026 (presupuesto sin partidas ambientales), General Lagos (índice completo; la tasa de
19/2026 a camiones es vial), Pueblo Esther (digesto; 99/2021, 35/2024 y tributaria 50/2023),
Arequito 2.073/2018 (bolsas, sólo multas) y las ordenanzas de fitosanitarios de Oliveros,
Chabás, San José de la Esquina, Sanford y Alcorta (sólo regulan y multan). Sin normativa en
línea: Capitán Bermúdez, Puerto General San Martín, Calchaquí, Cayastá, Frontera, Ataliva,
Egusquiza, Arroyo Aguiar y la mayoría de las comunas chicas del norte.

Duodécima tanda (sf-m232 a sf-m238, diciembre de 2026; fusionada por el PR #15). Se revisaron unas 150 localidades más, casi todas comunas
chicas: la mayoría no publica normativa en línea, y el norte no dio ninguna ficha.

**Fuente nueva para probar**: el registro provincial de convenios
(`santafe.gob.ar/conv_int`) tiene convenios del Ministerio de Ambiente con comunas y
consorcios, a veces con aportes no reintegrables (por ejemplo, Bouquet, 2021, $118.530).
Conviene recorrerlo por nombre de comuna o de consorcio.

Pistas abiertas:

- **Montes de Oca**: confirmar si la ordenanza de fitosanitarios es la 1.772/20 o la
  1.773/20; leer la 1.885/24 y la tributaria 2026.
- **Cafferata**: detalle de partidas del presupuesto 2026 (744/2025), escaneado.
- **Chovet**: Ordenanza 7/2024 de separación de residuos, citada en redes.
- **Villa Mugueta**: hay un proyecto de ordenanza de fitosanitarios de 2021 con aranceles, sin
  número ni fecha; ver si se sancionó.
- **Tartagal**: Ordenanza 241/2011 de fitosanitarios, a la que remite la tributaria 460/2026.
- **Lehmann**: tributaria 1.371/2023 (prorrogada por la 1.446/2024); el sitio bloquea las
  consultas automáticas.
- **Consorcios**: el de San Jerónimo (convenio marco 16028 de 2024, sin montos), el de Las
  Colonias (2025) y los de las microrregiones 1A y 1E (aportes provinciales de $350 y $35
  millones en 2025, ya mencionados en sf-35).

Revisadas y descartadas: ordenanzas de fitosanitarios de Albarellos, Classon, Godoy, Juncal,
Los Molinos, Pueblo Muñoz, Rueda, Tortugas, Villada y Murphy (sólo regulan y multan);
tributarias de Amenábar (2018 y 2020), Tartagal (460/2026) y Santa Clara de Buena Vista
(828/2016); ordenanzas de Colonia Aldao, Nuevo Torino y Vila publicadas en sus sitios.

Decimotercera tanda (sf-42 y sf-m239 a sf-m244, diciembre de 2026; fusionada por el PR #16). Se recorrió el registro provincial de convenios
(`santafe.gob.ar/conv_int`) por el tema «Medio Ambiente»: 530 de los 565 convenios. Ninguno
estaba citado en la base. Los PDF son escaneos; se leyeron con reconocimiento de texto.

Cómo usar el registro: el buscador no responde a consultas directas por POST; hay que elegir
el tema en el formulario y pasar las páginas desde un navegador. Cada convenio tiene una página
`item.php?id=…&cod=…` y un PDF `getFile.php?…`, que sí se pueden pedir sin navegador.

Lo cargado: el programa de árboles (sf-42, 277 convenios), las Unidades Locales de Producción
Más Limpia de Villa Ocampo, el consorcio de Firmat y Chañar Ladeado, y Tostado (sf-m239 a
sf-m241), la planta de bidones de agroquímicos de Margarita (sf-m242), las pilas de Chañar
Ladeado (sf-m243) y los equipos de compostaje y reciclado de Luis Palacios (sf-m244). La ficha
de Progreso (sf-m238) pasó a citar el convenio 8262.

Pistas abiertas:

- ~~**Temas sin recorrer**~~: recorridos en la decimocuarta tanda.
- **Producción Más Limpia**: convenio 8263 (Villa Ocampo, $750.000, 2018), 8338 (curso en
  Chañar Ladeado, $500.000) y 8940 (consorcio Los Quebrachales, desempeño ambiental de
  empresas, 2018). Ver si las unidades siguen funcionando.
- **Aportes de residuos a municipios** (2015-2021) no cargados uno por uno porque los cubre
  sf-35 o son equipamiento común: San Justo (relleno, $4,6 millones), Reconquista (centro
  ambiental, $2,5 millones), Casilda (consorcio Intercuencas, $14,1 millones), Gálvez,
  Villa Ocampo (celda sanitaria, $2 millones), San Javier, San José del Rincón, Bouquet y
  otros. Conviene sumarlos a la nota de sf-35.
- **Aportes «para gastos varios»** (Coronda, Rufino, Romang): no dicen destino; descartados
  salvo que el PDF diga otra cosa.

Ya estaban en la base: el programa ERA y las instalaciones solares en clubes (sf-30), y las
hojas de ruta con consorcios de 2024-2025 (sf-35).

Decimocuarta tanda (sf-43 y sf-m245, diciembre de 2026; fusionada por el PR #17). Se terminó de recorrer el registro de convenios por tema:
Medio Ambiente (550 de 565), Forestación (320 de 321), Energías Renovables (65 de 68), Residuos
(19 de 22), Eficiencia Energética (7) y Bosques (6). Lo que faltaba en cada tema son números
repetidos. Rindió poco: casi todo eran convenios con universidades, organismos nacionales o
del exterior, sin dinero para municipios.

Cómo consultar el registro sin navegador: `POST /conv_int/src/busqueda.php?organismo=&tbusqueda=`
con el encabezado `X-Requested-With: XMLHttpRequest` y los campos del formulario
(`tema[]`, `pagina`, `ordenarPor=2`, `ordenBusqueda=ASC`). La búsqueda por texto
(`textoNorma`) devuelve error 500, así que sólo sirve por tema.

Lo cargado: el Programa de Eficiencia Energética con el CFI (sf-43, 2020) y los préstamos de la
Provincia a Rosario para créditos de renovables a pymes (sf-m245, 2015 y 2017). La ficha del
programa de árboles (sf-42) pasó a unos 320 convenios con unas 280 localidades, al sumar los
del tema Forestación.

Pistas abiertas:

- **PERMER y PERMER II** (convenios 4280 de 2010 y 7385 de 2016): energía renovable en escuelas
  y viviendas rurales con fondos nacionales. Ver si corresponde una ficha nacional.
- **Ayuda económica mensual a pescadores** (convenio 3003 de 2007 y adenda 3015): ver si era
  una compensación por veda.
- **Prosumidores con el CFI** (convenio 8300 de 2018): financiamiento de equipos; revisar si
  agrega algo a sf-31.

### Verificación de las fichas «a verificar» (15/12/2026)

Se revisaron las 147 fichas de Santa Fe en estado «a verificar» (fusionada por el PR #18).
Cambiaron 37: la mayoría pasa a «vigente», y hay algunas en «parcialmente vigente», «derogado»
(Roldán sf-m113 y Gálvez sf-m90, derogaciones tácitas), «cancelado» (Rafaela sf-m203) y
«sin reglamentar» (sf-36). Cada cambio agrega a la nota una oración que empieza con
«Verificación del 15/12/2026» y cita la fuente.

Criterio: sólo se cambió el estado con fuente oficial y confianza alta o media. Una tributaria
que rige «hasta que se dicte otra», sin una posterior publicada, se tomó como vigente. Quedaron
«a verificar», con el dato nuevo en la nota, las propuestas de confianza baja (sf-m215, sf-m88,
sf-m47, sf-m233, sf-13) y las que sólo tenían fuentes no oficiales: Ecofield (Timbúes sf-m28 a
sf-m30, Funes sf-m225), Instagram (Humberto Primo sf-m193), FECOI (Rosario sf-m176) y la página
del Banco Municipal que no carga sin JavaScript (sf-m180).

Siguen «a verificar» 109 fichas. Casi la mitad son aranceles de fitosanitarios de comunas que no
publican su tributaria: sólo se pueden confirmar pidiéndola.

Pistas, revisadas el mismo día (rama `verificacion-santa-fe-2`):

- ~~**Rosario, sf-m176**: leer la Ordenanza 10.139/2020.~~ Leída en el digesto municipal. Deroga
  la 9.144 y mantiene la exención de TGI a quintas y viveros (art. 10.3.3), ahora por disposición
  del Ejecutivo. El recargo a baldíos del área de alimentos no reaparece. Pasa a «parcialmente
  vigente», con la norma y la fuente corregidas.
- **Ramona, sf-m60 y sf-m61**: la lista comunal de ordenanzas (870 a 1.005) no registra ninguna
  que derogue la 970/24, y la Tributaria 2026 no trae ni la tasa de neumáticos ni la exención
  solar. La 852/21 es anterior al primer número publicado. Siguen «a verificar»: falta saber si
  la tasa se cobra y conseguir el texto de la 852/21, pidiéndolos a la Comuna.
- **Timbúes, sf-m28 a sf-m30**: el sitio comunal sigue con error 503 y la Tributaria 2026 no
  está en los avisos del Boletín Oficial entre el 15/12/2025 y el 27/2/2026. Siguen «a verificar».
- **Funes, sf-m225**: el boletín oficial del sitio municipal devuelve la lista de ordenanzas
  vacía. Sigue «a verificar».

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

- ~~**sf-35**: transferencias a consorcios de residuos, sin norma general.~~ Es la
  Ley 13.055, arts. 15 a 18. Falta saber cuánto se pagó de lo anunciado.
- **sf-m19, sf-m20, sf-m22, sf-m23**: programas municipales sin ordenanza ni
  norma identificada. Puede que no la tengan, y entonces corresponde decirlo
  en la ficha en vez de dejarla «a verificar».

---

## Resto de las jurisdicciones

En curso, de la más débil a la más fuerte, por cantidad de fichas al empezar
esta pasada:

| Fichas | Jurisdicción |
|---|---|
| 7 | San Juan (hecha; tenía 2) |
| 8 | San Luis (hecha; tenía 2) |
| 10 | La Pampa (hecha; tenía 3) |
| 7 | Chaco (hecha; tenía 3) |
| 5 | Formosa (hecha; tenía 3) |
| 11 | Tucumán (hecha; tenía 6) |
| 13 | Catamarca (hecha; tenía 6) |
| 13 | Santiago del Estero (hecha; tenía 7) |
| 17 | Chubut (hecha; tenía 7) |
| 15 | La Rioja (hecha; tenía 8) |

Conviene no leer la tabla como un ranking de ambición ecofiscal: puede
reflejar sólo cuánto se buscó en cada provincia.

### San Juan

De 2 fichas a 7, todas con texto oficial leído.

**Fuentes.** El Digesto (`digestosanjuan.gob.ar`) responde 503 en todos los
intentos. El Boletín Oficial funciona y su archivo arranca en noviembre de
2018. La fuente que destrabó todo es el repositorio de la Cámara de Diputados
en `minio.legsanjuan.gob.ar/normasconsolidaciones/`: un bucket público con
listado navegable (17.259 archivos) que publica el texto consolidado de cada
ley, el original firmado y una «tabla de antecedentes» con sus
modificaciones. Esa tabla sirve para saber si una ley fue modificada sin
recorrer el Boletín.

- ~~**sanj-01, Ley 1705-A.**~~ Leída en el original firmado. El resumen de
  Microjuris era correcto. La tabla de antecedentes confirma que no tiene
  modificaciones: pasa a «vigente».
- ~~**Fichas nuevas:**~~
  - **sanj-03**: arancel diferenciado por vertido de residuos (Ley Impositiva
    2026, art. 30). El residuo mezclado paga el doble que el separado, y quedan
    exentos el reciclable y los municipios que cumplen metas de separación.
    Es el instrumento más claramente ecofiscal de la provincia.
  - **sanj-04**: tasas a generadores de residuos peligrosos y patogénicos,
    escalonadas por volumen (art. 29).
  - **sanj-05**: Fondo Provincial de Bosques Nativos (Ley 1094-L).
  - **sanj-06**: Fondo Provincial del Ambiente (Ley 513-L).
  - **sanj-07**: bombeo de riego fotovoltaico con crédito fiscal (Ley 2304-J).
- **Descartadas**, leídas:
  - **Ley 1443-A**: sólo adhiere a las leyes 26.190 y 27.191. Quedó mencionada
    en la nota de sanj-01.
  - **Ley 1744-I**: programa general de certificados de crédito fiscal a la
    inversión, por $1.000 millones. Lo ambiental es apenas uno de cinco
    criterios de evaluación, así que no es un instrumento ecofiscal.

- ~~**sanj-02, Ley 1878-A.**~~ Leída en el BO del 28/12/2018, junto con el
  Decreto 0008/2020. Corregida: la ley **no otorga incentivos**, sólo manda
  definir un programa (art. 4), y el decreto dejó ese artículo «sin
  reglamentar». El régimen que funciona es el técnico (Res. 706-MOSP-2020 y
  normas del EPRE). Tipo pasado de «beneficio» a «marco».

Siguen abiertas:

- **Ley Impositiva 2027** (expediente 3142, en comisión desde el 10/12/2026).
  Cuando se sancione, revisar si mantiene los arts. 29 y 30 (sanj-03 y
  sanj-04).
- **sanj-07**: no se encontró el decreto reglamentario de la Ley 2304-J, y la
  vigencia de diez años del programa corre desde la reglamentación.
- **sanj-06**: falta saber si el fondo recibe hoy recursos reales.
- **Ley de Emergencia por Riesgo Hidrometeorológico y Climático**, sancionada
  el 10/12/2026: 180 días, con prórrogas y planes de pago para damnificados.
  Todavía no tiene número publicado. Es alivio fiscal de adaptación, no un
  instrumento ecofiscal en sentido estricto; decidir si entra.
- **Municipios**: sin relevar. Candidatos: Capital, Rivadavia, Rawson y Santa
  Lucía.

### San Luis

De 2 fichas a 8.

**Fuentes.** El Boletín Oficial (`boletinoficial.sanluis.gov.ar`) publica
completas las ediciones recientes, pero las de 2014 ya no están en línea. El
digesto de la Cámara de Diputados migró a una aplicación nueva: las páginas
viejas `NormaDetalle.asp` dan 404. Rentas (DPIP) publica en PDF las leyes
tributarias y de promoción.

- ~~**sanl-01, Ley IX-0697-2009.**~~ Leída. La ficha no sabía si la ley creaba
  un fondo propio: lo crea, el Fondo de Bosques Nativos Sanluiseño (art. 10).
- ~~**Fichas nuevas:**~~
  - **sanl-02**: exención de Ingresos Brutos a renovables que venden al MEM.
    Aparece en la Ley Impositiva 2026 y se repite en la 2027 (art. 96).
  - **sanl-03**: bonificación del 25 % del Automotor a eléctricos e híbridos.
  - **sanl-04**: tasas a residuos peligrosos, escalonadas por peligrosidad y
    volumen.
  - **sanl-05**: Plan de Incentivos de Energías Renovables (Ley IX-0921-2014).
  - **sanl-06**: cargo tarifario afectado y Fondo de Fomento de Energías
    Renovables (misma ley, arts. 17 a 20).
  - **sanl-07**: Fomento Forestal (Ley VIII-0249-2004), con el Bono Verde y el
    crédito por prevención de incendios.

**Hallazgo para el informe.** La Ley IX-0921-2014 crea un cargo sobre la
factura eléctrica para financiar un fondo de renovables, y manda fijarlo en la
ley impositiva. Ni la 2026 ni la 2027 lo fijan. Es el mismo patrón de Santa
Fe: el fondo existe por ley y su fuente de recursos nunca se activa. Con esto
ya son cuatro casos en dos provincias.

Siguen abiertas:

- **sanl-05 y sanl-06**: texto leído en FAOLEX, no en fuente oficial. Falta el
  BO del 31/12/2014 y saber si la ley se reglamentó. Una fuente secundaria de
  2018 dice que no.
- **sanl-06**: revisar el Código Tributario (Ley VI-0490-2005), donde también
  podría estar definido el cargo.
- **sanl-07**: confirmar si el Bono Verde se prorrogó tras su vencimiento de
  2014 y leer la Ley VIII-0564-2007.
- **sanl-02**: leer la Resolución 461-CRPEE-2025.
- **sanl-m01** (municipio de San Luis): sigue débil y sin tocar en esta tanda.

### La Pampa

De 3 fichas a 10.

**Fuentes.** El digesto del Tribunal de Cuentas (`digesto.tcuentaslp.gob.ar`)
tiene buena parte de las leyes con sus modificaciones. Rentas publica el Código
Fiscal actualizado. La Ley 3.285 se leyó en la copia de Pampetrol.

- ~~**Fichas nuevas:**~~
  - **lapa-03 y lapa-04**: beneficios a la generación renovable y a la
    generación distribuida (Ley 3.285).
  - **lapa-05**: Fondo Específico para la Transición Energética.
  - **lapa-06**: deducción para autos eléctricos, que desde 2026 reemplaza a la
    exención que incluía a los híbridos.
  - **lapa-07**: Fondo Ambiental Provincial (Ley 3.195).
  - **lapa-08**: tasa anual a los residuos peligrosos.
  - **lapa-m02**: tasa de neumáticos de Macachín, invalidada por el STJ.

**Hallazgos para el informe.** El fondo pampeano es el contraejemplo del patrón
de Santa Fe y San Luis: se nutre del 5 % de la renta petrolera y el decreto
activó esa fuente desde enero de 2021. Y el caso Macachín marca hasta dónde
puede llegar una tasa ambiental municipal sin ley que la habilite.

Siguen abiertas:

- **lapa-06**: leer la Impositiva 2027, aprobada el 19/11/2026 y todavía sin
  texto publicado. Cambia el beneficio para eléctricos, y quizá para híbridos.
- **lapa-08**: conseguir el anexo de tasas de la Ley 3.636 para saber si la tasa
  sigue y con qué valores.
- **lapa-05**: recaudación y ejecución del fondo; porcentaje vigente del cargo.
- **lapa-02**: siguen sin aparecer los valores del aforo forestal.
- **lapa-m01** (Santa Rosa): sin tocar en esta tanda.
- ~~**lapa-m02**: recurso ante la Corte Suprema.~~ Rechazado el 12/11/2026 por el
  art. 280, sin pronunciarse sobre el fondo.

**Para Santa Fe:** una fuente secundaria informa que el 13/08/2026 quedó firme un
fallo contra la Comuna de Acebal por una tasa de neumáticos similar
(Bridgestone). Falta confirmarlo en la Corte y cargarlo.

### Chaco

De 3 fichas a 7.

**Fuentes.** El digesto legislativo, Rentas (ATP) y la Subsecretaría de Energía
no respondieron a la lectura automática. Se trabajó con SAIJ, FAOLEX y extractos
del Boletín Oficial y de otros PDF oficiales.

- ~~**chac-02, Ley 3.001-R.**~~ Vigente y reglamentada (Decreto 872/2020). El
  «668/19» era el número del proyecto.
- ~~**chac-03, Ley 6.409.**~~ Hoy es la 1.762-R y sigue rigiendo las
  compensaciones. La actualización de 2024 es la Ley 4.005-R.
- ~~**Fichas nuevas:**~~ **chac-04** (incentivos a renovables, Ley 2.671-K),
  **chac-05** (aforos y tasas forestales afectados), **chac-06** (promoción
  industrial para renovables) y **chac-m01** (Ecotasa de Resistencia).

**Cuidado con el proyecto 480/2024.** La web legislativa lo muestra como
«Aprobado, Ley 4005R», y crea un fondo provincial de bosques. La ley sancionada
tiene otro texto y no crea ese fondo.

Siguen abiertas:

- **chac-01**: si hubo prórroga o adecuación del régimen de biocombustibles,
  cuyo plazo habría vencido en 2025.
- **chac-02 y chac-04**: alcance de los vetos parciales. De chac-04, además, si
  se reglamentó.
- **chac-05**: valores vigentes de aforos y tasas.
- **chac-m01**: leer la Ordenanza Tributaria 15.495 (2026) y confirmar si la
  Ecotasa se cobra.
- Ley Tarifaria 299-F: no se pudo abrir; falta buscar ahí tratamientos
  ambientales.

### Formosa

De 3 fichas a 5.

**Fuentes.** La Legislatura publica el Código Rural completo y el gobierno
provincial, la Ley 1.660.

- ~~**form-01.**~~ Corregida. La Ley 1.552 está derogada desde 2018 y la
  provincia sí tiene un fondo propio: el Fondo Provincial de Bosques.
- ~~**Fichas nuevas:**~~ **form-04** (exención a renovables, Ley 1.639) y
  **form-05** (derecho de reforestación y Fondo Forestal, Ley 488).

Siguen abiertas:

- **form-04**: si existe la reglamentación de la que depende la exención.
- **form-05**: cómo convive el Fondo Forestal de la Ley 488 con el Fondo
  Provincial de Bosques del Código Rural.
- **form-02 y form-03**: valor actual de la Unidad Tributaria.
- No se relevó ningún municipio.

### Tucumán

De 6 fichas a 11.

**Fuentes.** El sistema de leyes de la Legislatura
(`app2.legislaturadetucuman.gob.ar/leyesydecretos/busquedasimple.php?ley=<n>`)
da el texto, la vigencia, el Boletín Oficial y los decretos reglamentarios de
cada ley. Conviene empezar siempre por ahí.

- ~~**tucu-01, Ley 9.159.**~~ Leída: un solo artículo, sin beneficios
  provinciales. Pasó de beneficio a marco.
- ~~**tucu-02, Ley 8.994.**~~ Leída y vigente: es el régimen provincial de
  inyección a la red.
- ~~**tucu-05, Ley 8.304.**~~ Leída: no crea fondo propio; canaliza el nacional.
- ~~**Fichas nuevas:**~~ **tucu-06** (bosques cultivados, Ley 7.021),
  **tucu-07** (Fondo de Conservación de Suelos), **tucu-08** (exención del
  Inmobiliario a tierras forestadas), **tucu-09** (parques productivos
  sostenibles) y **tucu-10** (biocombustibles de caña).

**Hallazgo para el informe.** Dos fondos de la misma provincia con reglas
opuestas: lo que no se gasta en bosques queda para el año siguiente; lo que no
se gasta en suelos vuelve a Rentas Generales.

Siguen abiertas:

- **tucu-07**: leer el Decreto 3.587/3-2024. Sin él no se sabe si se fijó la
  alícuota de hasta el 10 % ni si el fondo recauda. El registro oficial de leyes
  y decretos no entregó el PDF.
- **tucu-09**: reglamentación de la Ley 10.012, que define los beneficios.
- **tucu-10**: si el Instituto del Azúcar reglamentó la ley y si el presupuesto
  le asignó fondos.
- San Miguel de Tucumán: las ordenanzas tributarias 2026 (5.486 y 5.487) se
  revisaron por búsqueda de términos y no tienen un instrumento ecofiscal claro.
  Sólo aparecen el retiro especial de residuos, a costo convenido, y aranceles
  de arbolado.
- **tucu-m01** (Yerba Buena): sin tocar en esta tanda.

### Catamarca

De 6 fichas a 13.

**Fuentes.** El digesto (`digesto.catamarca.gob.ar/digesto/crearpdf/ley/<id>` y
`/decreto/<id>`) se puede leer, aunque su numeración interna no coincide con el
número de la norma. La verificación automática de enlaces da 403; no están
caídos. Los decretos figuran sin anexos.

- ~~**cata-04, Ley 5.927.**~~ Leída: eléctricos e híbridos pagan 1,5 % contra 2 %.
- ~~**cata-02, Ley 5.273 sin relevar.**~~ Leída y cargada como **cata-06**.
- ~~**cata-03, decreto reglamentario.**~~ Leído: prevé un derecho de desmonte
  graduado por superficie y zona, sin importes a la vista.
- ~~**Tasa de neumáticos de Belén.**~~ Cargada como **cata-m02**, cancelada.
- ~~**Otras fichas nuevas:**~~ **cata-07** (bosques cultivados), **cata-08**
  (canon de agua con coeficiente minero), **cata-09** (regalías mineras y
  departamentos que aportan el agua), **cata-10** (residuos peligrosos) y
  **cata-11** (residuos urbanos, aporte de los productores).

**Hallazgos para el informe.** El canon de agua tiene una señal fuerte en el
diseño (la minería multiplica por 36) que se licúa porque el valor se actualiza
de a saltos. Y la provincia tiene una ley que permite la responsabilidad
extendida del productor (cata-11), pero Belén quiso cobrarla por ordenanza y
perdió.

Siguen abiertas:

- **cata-08**: leer la Resolución 227/2024 y los anexos del Decreto 1.148/2010;
  confirmar si hubo actualización en 2026 y si el coeficiente 36 rige también
  para el agua subterránea.
- **cata-03**: importes del derecho de desmonte y de las tasas forestales.
- **cata-10**: si la tasa de residuos peligrosos tiene valor fijado.
- **cata-11**: reglamentación de las obligaciones de los productores.
- **cata-04, cata-02, cata-06 y cata-07**: revisar cuando se sancione la
  Impositiva 2027. El proyecto lleva Sellos a 0 % para todos, y dejaría sin
  efecto práctico esas exenciones.
- **cata-m02**: leer la ordenanza y buscar el resultado de las causas de
  Michelin.
- **cata-05**: el texto de la Ley 5.948 todavía no está en el digesto.
- **cata-m01**: leer la Ordenanza Fiscal de la capital.
- Fideicomiso del Salar del Hombre Muerto: nació de un reclamo por el canon de
  agua, pero se conoce sólo por fuentes secundarias. Evaluar si merece ficha.

### Santiago del Estero

De 7 fichas a 13. Ojo con los ids: `sant-02` y `sant-03` son de Santa Cruz.

**Fuentes.** Rentas (`dgrsantiago.gov.ar/wp-content/uploads/...`) publica el
Código Fiscal, las tasas y la Ley 6.841; hay que ir al PDF, porque la portada no
lista los enlaces. El Concejo de la capital publica la Tarifaria en
`cdsde.com.ar`. La página de SAIJ del Código de Aguas no abrió.

- ~~**sant-01, Ley 6.841: vigencia y texto.**~~ Leída en la copia de Rentas. El
  saldo del fondo pasa al año siguiente.
- ~~**sant-04, ficha de Vida Silvestre.**~~ Leída: montos de 2019 y deforestación.
- ~~**sant-m01, sant-m02 y sant-m03: cotejo con la Tarifaria.**~~ Hecho con la de
  2026. Sólo aparecen los cánones por predio de los parques (sant-m03).
- ~~**Fichas nuevas:**~~ **sant-05** (generación distribuida), **sant-06**
  (eléctricos e híbridos exentos al 100 %), **sant-07** (tasas forestales),
  **sant-08** (canon de agua), **sant-09** (fondo de fauna) y **sant-m06**
  (canon por extracción de árboles).

**Hallazgo para el informe.** Es la provincia del norte con más desmonte en 2026,
según Greenpeace, y cobra muy poco por sacar productos del monte: las tasas de
Rentas rondan el 1 % del precio del carbón. Inscribir una empresa de desmonte
cuesta $ 11.000, sin importar las hectáreas.

Revisadas, sin instrumento fiscal: Ley 6.321 (ambiente; sólo multas) y Ley 5.787
(áreas protegidas). La resolución de tasas 2026 tampoco trae tasas de ambiente,
residuos peligrosos ni agua.

Siguen abiertas:

- **sant-08**: leer el Código de Aguas completo y conseguir el valor del canon y
  de la tarifa de riego del Río Dulce.
- **sant-07**: norma que fija la guía de la Dirección de Bosques y destino de lo
  recaudado.
- **sant-01**: reglamentación del art. 95 (superficie liberada cinco veces mayor).
- **sant-04**: leer la ley y el decreto; seguir la causa contra la Nación en la
  Corte.
- **sant-09**: vigencia y valores de las licencias.
- **sant-m02**: si la Ordenanza 2.727 fue derogada. **sant-m04**: sin novedades.
- Promoción industrial: el 09/12/2026 la Legislatura reformó la Ley 6.750. No se
  encontró el texto; ver si trae incentivos ambientales o energéticos.
- Residuos peligrosos: la Provincia adhirió a la Ley 24.051 por Ley 6.080. No se
  encontró una tasa. Tampoco se leyó el Decreto 1.151/10, de vertidos.
- La Banda: hay un proyecto de ordenanza de higiene urbana (abril de 2026) con
  aranceles a grandes generadores. No consta que se haya sancionado.

### Chubut

De 7 fichas a 17. Primeras fichas municipales: Puerto Madryn, Esquel y Trelew.

**Fuentes.** El digesto provincial (`sistemas.chubut.gov.ar/digesto`) abre por
número interno. El Consejo Provincial de Responsabilidad Fiscal publica las
tarifarias de los municipios en `economia.chubut.gov.ar/cprf-legistribmuni/`.

- ~~**chub-01, Ley XVII 95: cotejo con texto oficial.**~~ Hecho, en extractos.
- ~~**chub-02: qué tributos abarca la exención.**~~ Resuelto: la Ley XVII 161
  (2025) reescribió el régimen.
- ~~**chub-03: si la ley está sin reglamentar.**~~ No lo está: Decretos 1195/24 y
  1218/24. Lo que no aparece reglamentado es el fondo.
- ~~**chub-04: discrepancia sobre el módulo.**~~ Resuelta: $ 16 para las tasas de
  servicios; otros capítulos usan otros módulos.
- ~~**chub-07: número de la ley de bosques.**~~ Es la Ley XVII 92 (2010).
- ~~**Fichas nuevas:**~~ **chub-08** (canon de agua), **chub-09** (Sellos para
  híbridos y eléctricos), **chub-10** (fondos del Código Ambiental), **chub-11**
  (aforos forestales), **chub-12** (fondo de renovables), **chub-m01 a m03**
  (Puerto Madryn), **chub-m04** (Esquel) y **chub-m05** (Trelew).

**Hallazgo para el informe.** La tasa a los residuos petroleros es de las mejor
diseñadas del relevamiento: cobra por metro cúbico y duplica el importe si el
residuo no se trata a tiempo. Puerto Madryn muestra la tensión contraria: cobra
por cada aerogenerador y sólo libera el autoconsumo.

Revisada, sin ficha: Trelew, Ordenanza 14.224 (2026). Crea un Fondo de Limpieza
de Baldíos con el 25 % de lo que recauda esa ordenanza; es higiene urbana.

Siguen abiertas:

- **Todas las de la Ley XXIV 119**: cotejar con las Obligaciones Tributarias 2027,
  aprobadas el 12/12/2026 y todavía sin texto publicado.
- **chub-08**: leer la Ley XVII 53 y la ley del fondo de incentivo del Instituto
  del Agua.
- **chub-10** y **chub-12**: si los fondos tienen movimientos.
- **chub-05**: norma de creación de los programas. **chub-06**: la prensa cita
  también la Ley XI 84 como marco climático; no se leyó.
- **chub-m05**: importes en la ordenanza tributaria de Trelew para 2027.
- Comodoro Rivadavia: la Ordenanza 7.584/01 crearía un fondo para contingencias
  con residuos peligrosos. Sólo se vio en un índice. No se relevó su tarifaria.

### La Rioja

De 8 fichas a 15. En las búsquedas se mezclan normas de La Rioja, España.

**Fuentes.** Los PDF de la Legislatura que habían quedado como «escaneo ilegible»
se pudieron leer con Perplexity. Conviene probar lo mismo con otros escaneos.

- ~~**lari-01, lari-04, lari-05, lari-07 y lari-08: leer los textos.**~~ Leídos en
  la copia de la Legislatura. La Ley 9.818 no exime nada por sí misma: delega en
  el Ejecutivo.
- ~~**lari-03: fecha y contenido de la Ley 10.150.**~~ Sancionada el 13/12/2018.
  Su fondo fue derogado en 2022.
- ~~**lari-06: si la Ley 7.801 crea un fondo o tasas.**~~ No crea tasas; manda las
  multas al fondo de la Ley 5.555.
- ~~**lari-07: la cita «Ley XVII-92».**~~ Era la ley de bosques de Chubut. Se
  retiraron las hectáreas y los planes de esa ficha, por dudosos.
- ~~**Fichas nuevas:**~~ **lari-09** (híbridos y eléctricos), **lari-10** (tasas
  forestales), **lari-11** (canon de agua), **lari-12** (canon de vertidos),
  **lari-13** (fondo de la Ley 5.555), **lari-14** (residuos peligrosos) y
  **lari-m01** (tasa ambiental de la capital).

**Hallazgo para el informe.** La Rioja cobra el agua en litros de nafta, lo que
protege el valor del canon frente a la inflación, y rebaja un 25 % a quien riega
ahorrando. Pero verter efluentes cuesta 48 litros al año, sin importar cuánto se
vuelque.

Siguen abiertas:

- **lari-09 a lari-12**: cotejar con la Impositiva 2027, aprobada el 10/12/2026 y
  todavía sin texto publicado.
- **lari-07**: cotejar hectáreas y planes en el informe nacional de bosques.
- **lari-03**: leer la Ley 10.150 en la copia del Ministerio.
- **lari-05**: si el Ejecutivo fijó los beneficios que la ley le delegó.
- **lari-13**: texto de la Ley 5.555 y movimientos del fondo.
- **lari-14**: resolución que fija la tasa de residuos peligrosos.
- **lari-02**: estado de la reestructuración y texto de la Ley 10.810.
- Chilecito y otros municipios: sin relevar.

---

## Fuentes caídas

Chequeo completo de las 371 fichas, 09/12/2026. Son 312 URL distintas —varias
fichas comparten fuente—. Método: `HEAD` y, si el servidor lo rechaza, `GET`
del primer bloque, siguiendo redirecciones.

**Resultado: 331 fichas con fuente que responde y 40 con problema.** De esas
40 se repararon 12 y quedan 28, el 7,5 % del relevamiento.

### Reparado: las doce fichas de Buenos Aires

Dos causas distintas, un mismo arreglo.

- **Siete fichas** (buen-07, 11, 13, 14, 15, 16, 17) citaban
  `intranet.hcdiputados-ba.gov.ar`. Ese host **ya no existe**: no resuelve ni
  desde esta red ni desde una externa. El nombre lo anticipaba.
- **Cinco fichas** (buen-01, 05, 06, 12 y m08) usaban enlaces cortos del tipo
  `normas.gba.gob.ar/documentos/<hash>.html`, que caducaron. El mismo sitio
  sirve las normas en `/ar-b/ley/<año>/<número>/<id>`, que sí es estable: hay
  tres fichas que ya lo usaban y responden.

Las doce se repusieron contra el buscador oficial de la Provincia, resolviendo
cada ley por número, y se verificó que las nuevas URL devuelvan 200. Cada
ficha dice en su nota qué fuente tenía y por qué se cambió.

Un detalle anotado al pasar: el sitio oficial archiva la **Ley 14.888 bajo el
año 2017**, mientras las fichas buen-06 y buen-07 la fechan en 2016. Puede ser
sanción en un año y publicación en el otro; conviene confirmarlo.

### Lo que queda, por jurisdicción

| Jurisdicción | Fichas afectadas | De un total de |
|---|---|---|
| Misiones | 8 | 36 |
| Santa Fe | 5 | 58 |
| Córdoba | 5 | 26 |
| Catamarca | 3 | 6 |
| Salta | 2 | 11 |
| CABA | 2 | 10 |
| Buenos Aires | 1 | 44 |
| Entre Ríos | 1 | 16 |
| Río Negro | 1 | 18 |

### Por tipo de falla

- **404 (6 fichas restantes)** — el documento ya no está. Misiones es el caso
  más concentrado: cinco fichas apuntan a
  `digestomisiones.gob.ar/uploads/documentos/leyes/LEY XVI - N 60.pdf` y
  similares. El digesto se rehízo como aplicación JavaScript y las rutas de
  los PDF individuales cambiaron; se probaron seis variantes de ruta y ninguna
  responde. Las fichas que sí funcionan de Misiones apuntan a compendios, no a
  leyes sueltas. **Pendiente manual**: entrar al buscador del digesto y
  recuperar la dirección de cada ley.
- **403 (9 fichas)** — el servidor responde pero bloquea el acceso
  automatizado: `cordoba.gob.ar` (3), `digesto.catamarca.gob.ar` (3),
  `rest.hcdn.gob.ar` y `conclusion.com.ar` (2). **No están caídas**: hay que
  verificarlas a mano desde un navegador.
- **000 (2 fichas)** — no resuelven: `ministeriodeserviciospublicos.cba.gov.ar`
  y `www2.cedom.gob.ar` (el digesto de la Legislatura porteña).
- **500 (2 fichas)** — `santafe.gob.ar/ms/generfe`, el PDF del Decreto 158/07,
  da error de servidor en intentos separados.
- **522 (1)** y **400 (1)** — Gualeguaychú y un CDN de La Voz.

### Segunda corrida, 13/12/2026: sólo las URL nuevas

Se probaron las 75 direcciones agregadas desde el chequeo anterior, en el campo
`fuente` o dentro de las notas. Respondieron 65. Las de Chubut y La Rioja
funcionan todas, y ninguna redirige a una portada.

- ~~**chac-02 (404).**~~ La noticia de la Legislatura del Chaco ya no está. Se
  reemplazó por una oficial de la Nación.
- **Catamarca (403), siete direcciones**: cata-06 a cata-11 y una nota de
  cata-03. El digesto bloquea el acceso automatizado, igual que en la primera
  corrida. Hay que abrirlas a mano desde un navegador.
- **chac-05 (502)**: argentina.gob.ar dio error tres veces desde esta red, pero
  la página abrió desde un lector externo. No está caída.
- **chac-03, enlace de la nota**: SAIJ no respondió en la primera prueba y
  también abrió desde el lector externo.

Que una dirección responda no prueba que el contenido siga siendo el mismo.

### Cómo repetirlo

El script está en el historial de esta rama. Lo que conviene institucionalizar
no es el script sino la frecuencia: una corrida por semestre alcanza para
detectar migraciones de sitio como las dos de esta tanda, que entre las dos
afectaban a doce fichas sin que nada lo avisara.

---

## Pendientes manuales

Lo que no se pudo resolver por web y requiere pedirlo:

1. Anexo de gasto climático del Presupuesto 2026 de Santa Fe — Dirección
   General de Presupuesto.
2. Norma de prórroga del Programa Prosumidores 4.0 — Secretaría de Energía.
3. Ley provincial que autoriza el endeudamiento del crédito AFD de 65 millones
   de euros (sf-29): no aparece en ninguna fuente consultada.
