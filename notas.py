"""Artículos de la sección Notas (calmointerior.com/notas).

Para agregar una nota: copia un bloque de NOTES, cambia slug, título, fecha,
texto y preguntas, y corre `python3 build.py`. La más reciente va primero.
Usa solo datos reales del estudio (precios, proyectos, procesos).
"""

NOTES = [
    dict(
        slug="diseno-de-interiores-en-barcelona",
        title="Diseño de interiores en Barcelona desde México: cómo trabajamos un piso a distancia",
        desc="Cómo diseñamos un piso en Barcelona desde Calmo Interior: el caso BCN00, qué se define en un proyecto de acabados, iluminación y mobiliario, y precios en dólares.",
        date="2026-12-12", img="bcn00-2",
        body="""
<p class="lead">Calmo Interior diseña pisos en España a distancia, desde nuestro estudio en Guadalajara. Un solo espacio cuesta <b>US$450</b> y el piso completo <b>US$25 por metro cuadrado</b>, desde US$840. Te cuento cómo, con BCN00, un piso que diseñamos en Barcelona.</p>

<h2>BCN00, Barcelona</h2>
<p><a href="/bcn00">BCN00</a> es un piso de 2025 donde el material, la luz y la composición marcan cómo se vive cada espacio. El alcance fue acabados, iluminación, mobiliario y decoración.</p>
<p>Acabados naturales, texturas discretas y mobiliario de líneas limpias, con una distribución que da continuidad entre áreas. Acabados, iluminación, mobiliario y decoración se especificaron como una sola decisión de diseño.</p>

<h2>Por qué decidirlo todo junto</h2>
<p>En un piso los espacios se continúan unos en otros. Si el suelo, la luz y los muebles se eligen por separado, cada cuarto cuenta algo distinto. En BCN00 la paleta de materiales y la iluminación se pensaron a la vez que el mobiliario, para que el piso se lea como un solo lugar.</p>

<h2>Cómo funciona a distancia</h2>
<ul>
<li><b>Videollamadas</b> para conocer el piso y cómo lo vives.</li>
<li><b>Planos, medidas y fotos</b> que nos compartes; con eso trabajamos la distribución.</li>
<li><b>Renders y especificaciones</b> para aprobar cada decisión antes de comprar o construir.</li>
<li><b>Pago con tarjeta</b> desde el cotizador.</li>
</ul>
<p>Trabajamos así con clientes en España, Estados Unidos, Guatemala y México. La obra y los muebles se pagan aparte, directo a quien los hace o los vende.</p>

<h2>Precios</h2>
<table>
<tr><th></th><th>Asesoría por espacio</th><th>Proyecto integral</th></tr>
<tr><td>En dólares</td><td>US$17/m², mínimo US$450</td><td>US$25/m², mínimo US$840</td></tr>
<tr><td>En pesos mexicanos</td><td>MX$300/m², mínimo MX$8,000</td><td>MX$450/m², mínimo MX$15,000</td></tr>
<tr><td>Para</td><td>Un espacio de hasta 30 m² que ejecutas tú</td><td>Un piso completo o una reforma</td></tr>
<tr><td>Entrega</td><td>10 días hábiles</td><td>De 4 a 8 semanas</td></tr>
</table>
<p>Ejemplos con el mismo cálculo del cotizador:</p>
<ul>
<li><b>Un salón de 25 m²</b>, asesoría: US$450.</li>
<li><b>Un piso de 70 m²</b>, proyecto integral: US$1,750.</li>
<li><b>Un piso de 120 m²</b>, proyecto integral: US$3,000.</li>
</ul>
<p>Tu precio exacto sale en el <a href="/cotizar">cotizador</a>, en pesos y en dólares, y ahí eliges con qué moneda pagar.</p>
""",
        faq=[
            ("¿Hacen diseño de interiores en Barcelona?",
             "Sí. Diseñamos BCN00, un piso en Barcelona, a distancia desde Guadalajara. Trabajamos por videollamada con clientes en España, Estados Unidos, Guatemala y México."),
            ("¿Cuánto cuesta diseñar un piso completo?",
             "El proyecto integral cuesta US$25 por metro cuadrado con un mínimo de US$840. Un piso de 70 m² sale en US$1,750. La obra y los muebles se pagan aparte."),
            ("¿En qué moneda se paga?",
             "Con tarjeta, en dólares o en pesos mexicanos, desde el cotizador."),
        ],
    ),
    dict(
        slug="remote-interior-design-new-build-home",
        lang="en",
        title="Remote interior design for a new-build home in the US: how we worked KOPKO in Florida",
        desc="How Calmo Interior designs new-build homes in the United States remotely: the KOPKO case in St. Petersburg, Florida, what a full interior design covers, and prices in US dollars.",
        date="2026-12-11", img="kopko-2",
        body="""
<p class="lead">A new build is the best moment to design the interiors: every finish, light and built-in can be decided before construction locks it in. Calmo Interior does this remotely for homes in the United States, at <b>US$25 per square meter</b> (about US$2.30 per sq ft), from US$840.</p>

<h2>KOPKO, St. Petersburg, Florida</h2>
<p><a href="/kopko">KOPKO</a> is the interior design for a new-build home in St. Petersburg, Florida. The scope was full construction documents and FF&amp;E (furniture, fixtures and equipment).</p>
<p>We defined every interior space: materials and finishes, millwork, lighting, furniture, textiles and accessories, with one identity throughout the house. The result is a restrained palette, custom pieces and art with character; an elegant home made for everyday life.</p>

<h2>Why design the interiors during construction</h2>
<ul>
<li><b>Millwork and lighting are drawn once.</b> Built-ins and light fixtures go into the documents the builder works from, instead of being added later.</li>
<li><b>One identity for the whole house.</b> Finishes, furniture and art are chosen together, so rooms read as one home.</li>
<li><b>Fewer decisions on site.</b> With everything specified, the builder and suppliers have what they need to execute it as designed.</li>
</ul>

<h2>How it works from Mexico</h2>
<p>Our studio is in Guadalajara. We meet by video call, work from your architectural plans, and share every decision in writing and in renders for your approval. We work this way with clients in the United States, Guatemala and Spain. Payment is by card in US dollars, from the quote form.</p>

<h2>Prices</h2>
<table>
<tr><th></th><th>Full interior design</th><th>Per-space consultation</th></tr>
<tr><td>Price</td><td>US$25/m², minimum US$840</td><td>US$17/m², minimum US$450 per space</td></tr>
<tr><td>Best for</td><td>New builds, renovations, whole homes</td><td>One room up to 30 m² that you carry out yourself</td></tr>
<tr><td>Delivery</td><td>4 to 8 weeks</td><td>10 business days</td></tr>
<tr><td>How it starts</td><td>US$70 discovery call</td><td>Pay and book your video call</td></tr>
</table>
<p>Examples, calculated the same way our quote form does:</p>
<ul>
<li><b>A 200 m² home</b> (about 2,150 sq ft): US$5,000.</li>
<li><b>A 350 m² home</b> (about 3,770 sq ft): US$8,750.</li>
</ul>
<p>Construction and furniture are paid separately, directly to the builder or supplier. If you like, we buy the furniture for you for 15% of its value. Get your exact price in the <a href="/cotizar?lang=en">quote form</a>.</p>
""",
        faq=[
            ("Can a designer in Mexico do the interiors for my home in the US?",
             "Yes. Calmo Interior designed KOPKO, a new-build home in St. Petersburg, Florida, remotely from Guadalajara. Meetings are by video call and payment is by card in US dollars."),
            ("How much does interior design for a new-build home cost?",
             "At Calmo Interior, full interior design is US$25 per square meter (about US$2.30 per sq ft) with a US$840 minimum. A 200 m² home is US$5,000."),
            ("What is FF&E?",
             "Furniture, fixtures and equipment: the furniture, lighting, textiles and accessories specified for a project, as we did for KOPKO."),
        ],
    ),
    dict(
        slug="diseno-de-interiores-en-guatemala",
        title="Diseño de interiores en Guatemala: remodelar un departamento a distancia",
        desc="Cómo diseñamos la remodelación de un departamento en Ciudad de Guatemala desde Calmo Interior: el caso D11, cómo funciona el trabajo a distancia y precios en pesos y dólares.",
        date="2026-12-11", img="d11-4",
        body="""
<p class="lead">Calmo Interior diseña departamentos y casas en Guatemala a distancia, desde nuestro estudio en Guadalajara. Puedes diseñar un solo espacio desde <b>US$450</b> (MX$8,000) o el departamento completo a <b>US$25/m²</b> (MX$450/m²). Te explico cómo, con D11, una remodelación que hicimos en Ciudad de Guatemala.</p>

<h2>D11, Ciudad de Guatemala</h2>
<p><a href="/d11">D11</a> es la remodelación de un departamento en 2026. La madera y los tonos cálidos le dan carácter a una sala y un comedor abiertos a la ciudad.</p>
<p>La luz natural convive con lámparas colgantes y luz indirecta. Madera, textiles y mobiliario se equilibran para un interior cálido, con lugar para conversar y reunirse alrededor de la mesa.</p>

<h2>Cómo funciona a distancia</h2>
<ul>
<li><b>Videollamadas</b> para conocer el espacio, tu forma de vivir y lo que quieres cambiar.</li>
<li><b>Fotos, medidas y planos</b> que nos compartes; con eso trabajamos la distribución.</li>
<li><b>Renders y documentos</b> para que veas cada decisión antes de comprar o construir.</li>
<li><b>Pago con tarjeta</b> en pesos o dólares, desde el cotizador.</li>
</ul>
<p>Además de Guatemala, trabajamos así con clientes en México, Estados Unidos y España.</p>

<h2>Remodelación: proyecto integral</h2>
<p>Cuando hay obra (cambiar pisos, carpinterías, iluminación o baños), lo que conviene es el proyecto integral: concepto y distribución; materiales, colores, mobiliario e iluminación; renders y especificaciones completas para que tu contratista lo construya como se diseñó. La obra y los muebles se pagan aparte, directo a quien los hace o los vende.</p>
<p>Si solo quieres renovar un cuarto sin obra, la asesoría por espacio es suficiente: moodboard, paleta de color, distribución, muebles e iluminación con links de compra y 3 renders.</p>

<h2>Precios</h2>
<table>
<tr><th></th><th>Asesoría por espacio</th><th>Proyecto integral</th></tr>
<tr><td>En dólares</td><td>US$17/m², mínimo US$450</td><td>US$25/m², mínimo US$840</td></tr>
<tr><td>En pesos</td><td>MX$300/m², mínimo MX$8,000</td><td>MX$450/m², mínimo MX$15,000</td></tr>
<tr><td>Entrega</td><td>10 días hábiles</td><td>De 4 a 8 semanas</td></tr>
<tr><td>Cómo empieza</td><td>Pagas y agendas tu videollamada</td><td>Llamada de descubrimiento de US$70 (MX$1,200)</td></tr>
</table>
<p>Ejemplos con el mismo cálculo del cotizador:</p>
<ul>
<li><b>Una sala de 25 m²</b>, asesoría: US$450 (MX$8,000).</li>
<li><b>Un departamento de 100 m²</b>, proyecto integral: US$2,500 (MX$45,000).</li>
</ul>
<p>Tu precio exacto sale en el <a href="/cotizar">cotizador</a>, en pesos y en dólares, y ahí mismo eliges con qué moneda pagar.</p>
""",
        faq=[
            ("¿Hacen diseño de interiores en Guatemala?",
             "Sí. Diseñamos D11, la remodelación de un departamento en Ciudad de Guatemala, y trabajamos a distancia por videollamada desde Guadalajara."),
            ("¿Cuánto cuesta diseñar la remodelación de un departamento?",
             "El proyecto integral cuesta US$25 por metro cuadrado (MX$450/m²). Un departamento de 100 m² sale en US$2,500. La obra y los muebles se pagan aparte."),
            ("¿Puedo pagar en dólares?",
             "Sí. Pagas con tarjeta desde el cotizador, en pesos mexicanos o en dólares."),
        ],
    ),
    dict(
        slug="interiorismo-para-hospitalidad",
        title="Interiorismo para hoteles, restaurantes y haciendas: cómo diseñamos espacios de hospitalidad",
        desc="Cómo trabaja Calmo Interior un proyecto de hospitalidad: el caso de Hacienda Agavos en Guanajuato, qué se diseña, cuánto cuesta por metro cuadrado y cómo empezar.",
        date="2026-12-11", img="hacienda-agavos-1",
        body="""
<p class="lead">En un espacio de hospitalidad el interiorismo es parte de lo que vendes: es lo primero que siente quien llega. En Calmo Interior diseñamos hoteles, haciendas y espacios para recibir como proyecto integral, a <b>MX$450 por metro cuadrado</b>, con supervisión de obra opcional en cualquier parte de México.</p>

<h2>Hacienda Agavos, Guanajuato</h2>
<p><a href="/hacienda-agavos">Hacienda Agavos</a> es un proyecto de 2024 para una hacienda familiar rodeada de campos de agave, dedicada a la producción de tequila en Guanajuato.</p>
<p>Materiales locales, texturas hechas a mano y una paleta cálida reinterpretan la arquitectura de hacienda sin volverla museo. Cada espacio está pensado para recibir y para hacer una pausa entre los agaves: un lugar donde la historia de la familia y el paisaje se viven de cerca.</p>

<h2>Qué cambia frente a una casa</h2>
<ul>
<li><b>La historia del lugar manda.</b> En Agavos, la familia, el tequila y el paisaje son el punto de partida; los materiales y la paleta salen de ahí.</li>
<li><b>Se diseña para muchas personas.</b> Los espacios tienen que recibir, guiar y dar ganas de quedarse, no solo verse bien.</li>
<li><b>Todo va especificado.</b> Materiales, carpinterías, mobiliario e iluminación quedan definidos para que el contratista y los proveedores lo ejecuten igual a lo diseñado.</li>
</ul>

<h2>Qué incluye el proyecto integral</h2>
<p>Concepto y distribución; materiales, colores, mobiliario e iluminación; renders del proyecto y especificaciones completas para construirlo. Trabajamos con una red de renderistas, carpinteros, proveedores y contratistas que conocemos bien.</p>
<p>Fuera del diseño, y si lo necesitas: supervisión de obra en cualquier parte de México (se cotiza según ubicación y alcance) y compra del mobiliario por ti, con un 15% sobre su valor. La obra y los muebles se pagan aparte, directo a quien los hace o los vende.</p>

<h2>Cuánto cuesta</h2>
<p>El proyecto integral cuesta MX$450/m², con un mínimo de MX$15,000, y empieza con una llamada de descubrimiento de MX$1,200. Ejemplos con el mismo cálculo del cotizador:</p>
<ul>
<li><b>Un restaurante o café de 120 m²:</b> MX$54,000.</li>
<li><b>Un lobby y áreas comunes de 250 m²:</b> MX$112,500.</li>
</ul>
<p>El tiempo de diseño va de 4 a 8 semanas según el tamaño. En el <a href="/cotizar">cotizador</a> eliges "Hotel u hospitalidad", ves tu precio aproximado y agendas la llamada.</p>
""",
        faq=[
            ("¿Diseñan hoteles y restaurantes?",
             "Sí. Calmo Interior hace proyectos residenciales y de hospitalidad, como Hacienda Agavos en Guanajuato. Trabajamos en todo México y en el extranjero."),
            ("¿Cuánto cuesta el interiorismo de un restaurante u hotel?",
             "El proyecto integral cuesta MX$450 por metro cuadrado con un mínimo de MX$15,000. Un restaurante de 120 m² sale en MX$54,000. La obra y el mobiliario se pagan aparte."),
            ("¿Supervisan la obra?",
             "Sí, en cualquier parte de México. La supervisión se cotiza aparte según ubicación y alcance."),
        ],
    ),
    dict(
        slug="diseno-de-interiores-en-ciudad-de-mexico",
        title="Diseño de interiores en Ciudad de México: cómo trabajamos un departamento completo",
        desc="Cómo diseñamos un departamento en CDMX desde Calmo Interior: el caso de DEPTO A+N, qué incluye un proyecto integral, precios por metro cuadrado y supervisión de obra.",
        date="2026-12-11", img="depto-an-4",
        body="""
<p class="lead">Desde nuestro estudio en Guadalajara diseñamos departamentos en Ciudad de México con dos servicios: <b>asesoría por espacio</b> desde MX$8,000, en línea, y <b>proyecto integral</b> a MX$450/m², con supervisión de obra opcional en cualquier parte de México. Te cuento cómo, con nuestro proyecto más reciente en la ciudad.</p>

<h2>DEPTO A+N, Ciudad de México</h2>
<p><a href="/depto-an">DEPTO A+N</a> es un departamento familiar de 2026 con vista abierta a la ciudad. El alcance fue el interiorismo completo: carpinterías, mobiliario e iluminación.</p>
<p>Lo pensamos alrededor de la madera de nogal, que envuelve muros, puertas y libreros, y de una paleta de terracotas, verdes y crema que lo vuelve cálido a cualquier hora del día. La sala y el comedor comparten una sola luz, con piezas de piedra y mármol rojizo como contrapunto. La recámara principal, el estudio y la sala de TV siguen la misma línea; el baño de visitas se atreve un poco más, en vino y travertino.</p>

<h2>Una sola idea para todo el departamento</h2>
<p>En un departamento los espacios se ven entre sí, así que conviene decidirlos juntos. En A+N, el nogal y la paleta de color son el hilo que une sala, comedor, recámaras y estudio. Eso es lo que resuelve un proyecto integral: materiales, colores, mobiliario e iluminación definidos como una sola decisión, no cuarto por cuarto.</p>

<h2>Cuánto cuesta</h2>
<table>
<tr><th></th><th>Asesoría por espacio</th><th>Proyecto integral</th></tr>
<tr><td>Precio</td><td>MX$300/m², mínimo MX$8,000 por espacio</td><td>MX$450/m², mínimo MX$15,000</td></tr>
<tr><td>Para</td><td>Un cuarto de hasta 30 m² que ejecutas tú</td><td>Un departamento completo, remodelación o carpintería a medida</td></tr>
<tr><td>Entrega</td><td>10 días hábiles</td><td>De 4 a 8 semanas</td></tr>
<tr><td>Cómo empieza</td><td>Pagas y agendas tu videollamada</td><td>Llamada de descubrimiento de MX$1,200</td></tr>
</table>
<p>Ejemplos con el mismo cálculo del cotizador:</p>
<ul>
<li><b>Un estudio o recámara de 20 m²</b>, asesoría: MX$8,000.</li>
<li><b>Un departamento de 90 m²</b>, proyecto integral: MX$40,500.</li>
<li><b>Un departamento de 140 m²</b>, proyecto integral: MX$63,000.</li>
</ul>
<p>La obra y los muebles se pagan aparte, directo a quien los hace o los vende. Tu precio exacto sale en el <a href="/cotizar">cotizador</a>, donde también agendas y pagas con tarjeta.</p>

<h2>¿Y si no estás en Guadalajara?</h2>
<p>No hace falta. Las reuniones son por videollamada y cada decisión te llega por escrito y en renders. Si el proyecto lleva obra, la supervisamos en cualquier parte de México; se cotiza según ubicación y alcance. También podemos comprar el mobiliario por ti, con un 15% sobre su valor.</p>
""",
        faq=[
            ("¿Hacen diseño de interiores en Ciudad de México?",
             "Sí. Diseñamos DEPTO A+N en Ciudad de México en 2026 y trabajamos en todo el país. La supervisión de obra está disponible en cualquier parte de México."),
            ("¿Cuánto cuesta diseñar un departamento completo en CDMX?",
             "En Calmo Interior, el proyecto integral cuesta MX$450 por metro cuadrado con un mínimo de MX$15,000. Un departamento de 90 m² sale en MX$40,500."),
            ("¿Puedo diseñar solo un cuarto?",
             "Sí. La asesoría por espacio cuesta MX$8,000 por un espacio de hasta 30 m², es en línea y se entrega en 10 días hábiles."),
        ],
    ),
    dict(
        slug="interior-design-los-cabos",
        lang="en",
        title="Interior design in Los Cabos: how we work and what it costs",
        desc="Designing a home in Los Cabos with Calmo Interior: what we did at CASACABO in San José del Cabo, how remote design works, and real prices in US dollars.",
        date="2026-12-11", img="casacabo-1",
        body="""
<p class="lead">Calmo Interior designs homes in Los Cabos remotely from our studio in Guadalajara, with on-site supervision available anywhere in Mexico. A single room costs <b>US$450</b>; a full home is <b>US$25 per square meter</b>, from US$840. Below is how it works, using our house in San José del Cabo as the example.</p>

<h2>CASACABO, San José del Cabo</h2>
<p><a href="/casacabo">CASACABO</a> is a 2025 residence we designed with SAND Arquitectos. Architecture and interiors were worked out together from day one, so the house and what goes inside it were never two separate decisions.</p>
<p>The brief was a home that felt natural and tied to the desert and the sea. We used handcrafted pieces in local materials, marble and dark wood, and kept the interiors bright so they open straight onto the terrace and the pool.</p>

<h2>Designing from a distance</h2>
<p>Many Los Cabos homes belong to people who live somewhere else for part of the year. Our process is built for that: we meet by video call, share every decision in writing and in renders, and you approve from wherever you are. We already work this way with clients in the United States, Guatemala and Spain.</p>
<p>When the project needs someone on site, we supervise construction anywhere in Mexico. That service is quoted separately, by location and scope. We can also buy the furniture for you, for 15% of its value.</p>

<h2>Prices in US dollars</h2>
<table>
<tr><th></th><th>Per-space consultation</th><th>Full interior design</th></tr>
<tr><td>Price</td><td>US$17/m², minimum US$450 per space</td><td>US$25/m², minimum US$840</td></tr>
<tr><td>Best for</td><td>One room up to 30 m² that you carry out yourself</td><td>A whole home, a renovation or new construction</td></tr>
<tr><td>Delivery</td><td>10 business days</td><td>4 to 8 weeks</td></tr>
<tr><td>How it starts</td><td>Pay and book your video call</td><td>US$70 discovery call</td></tr>
</table>
<p>Some examples, calculated the same way our quote form does:</p>
<ul>
<li><b>A 25 m² bedroom</b>, consultation: US$450.</li>
<li><b>A 45 m² living and dining room</b>, consultation: US$900 (a space over 30 m² counts as two).</li>
<li><b>A 250 m² home</b>, full design: US$6,250.</li>
<li><b>A 400 m² home</b>, full design: US$10,000.</li>
</ul>
<p>Construction and furniture are paid separately, directly to the builder or supplier. Your exact price is in the <a href="/cotizar?lang=en">quote form</a>, where you also book and pay by card.</p>

<h2>Which one do you need?</h2>
<p>If you are furnishing or refreshing one room, the consultation is enough: you get a moodboard, color palette, layout, furniture and lighting with shopping links, and three renders. If you are building, renovating or furnishing a whole house, the full design covers concept, materials, furniture, lighting, renders and the specifications to build it.</p>
""",
        faq=[
            ("Do you design homes in Los Cabos?",
             "Yes. We designed CASACABO in San José del Cabo with SAND Arquitectos, and we work remotely with clients anywhere in Mexico and abroad. On-site supervision is available anywhere in Mexico."),
            ("How much does an interior designer cost for a home in Los Cabos?",
             "At Calmo Interior, full interior design is US$25 per square meter with a US$840 minimum, so a 250 m² home is US$6,250. A single room up to 30 m² is US$450."),
            ("Can I work with you if I don't live in Mexico?",
             "Yes. Meetings are by video call, you approve decisions in writing and in renders, and you pay by card. We have clients in the United States, Guatemala and Spain."),
        ],
    ),
    dict(
        slug="cuanto-cuesta-un-disenador-de-interiores-en-guadalajara",
        title="¿Cuánto cuesta un diseñador de interiores en Guadalajara?",
        desc="Precios reales de Calmo Interior en 2026: asesoría por espacio desde MX$8,000 y proyecto integral a MX$450/m². Ejemplos con metros cuadrados y qué incluye cada uno.",
        date="2026-12-11", img="depto-an-1",
        body="""
<p class="lead">En Calmo Interior, una asesoría para un solo espacio cuesta <b>MX$8,000</b> y un proyecto integral cuesta <b>MX$450 por metro cuadrado</b>, desde MX$15,000. Esos son nuestros precios en 2026; abajo explico qué incluye cada uno y cuánto saldría tu caso.</p>

<h2>Los dos servicios y sus precios</h2>
<table>
<tr><th></th><th>Asesoría por espacio</th><th>Proyecto integral</th></tr>
<tr><td>Precio</td><td>MX$300/m², mínimo MX$8,000 por espacio</td><td>MX$450/m², mínimo MX$15,000</td></tr>
<tr><td>Modalidad</td><td>Remota</td><td>Remota o presencial</td></tr>
<tr><td>Quién lo ejecuta</td><td>Tú</td><td>Nosotros especificamos todo para construirlo</td></tr>
<tr><td>Entrega</td><td>10 días hábiles</td><td>De 4 a 8 semanas</td></tr>
<tr><td>Cómo empieza</td><td>Pagas y agendas tu videollamada</td><td>Llamada de descubrimiento de MX$1,200</td></tr>
</table>

<h2>Ejemplos con números</h2>
<ul>
<li><b>Una recámara de 16 m²</b> con asesoría: MX$8,000 (16 × 300 = 4,800, así que aplica el mínimo).</li>
<li><b>Sala y comedor de 45 m²</b> con asesoría: MX$16,000. Un espacio de más de 30 m² cuenta como dos.</li>
<li><b>Un departamento de 80 m²</b> con proyecto integral: MX$36,000.</li>
<li><b>Una casa de 120 m²</b> con proyecto integral: MX$54,000.</li>
</ul>
<p>Si no sabes los metros exactos, el <a href="/cotizar">cotizador</a> te da un precio de partida y lo ajustamos en la llamada.</p>

<h2>Qué incluye cada uno</h2>
<p><b>Asesoría por espacio:</b> videollamada de 60 minutos, moodboard y paleta de color con códigos, distribución sugerida, muebles e iluminación con links de compra y 3 renders del espacio. No incluye planos técnicos, visitas ni compras.</p>
<p><b>Proyecto integral:</b> concepto y distribución; materiales, colores, mobiliario e iluminación; renders del proyecto y especificaciones completas para ejecutarlo.</p>

<h2>Lo que no está en el precio</h2>
<p>La obra y los muebles se pagan aparte, directo a quien los hace o los vende. Si quieres, supervisamos la obra en cualquier parte de México (se cotiza según ubicación y alcance) y compramos el mobiliario por ti con un 15% sobre su valor. Una ronda extra de cambios cuesta MX$3,500 y un render adicional, MX$1,500.</p>

<h2>¿Cuál te conviene?</h2>
<p>Si es un solo cuarto y te gusta hacerlo tú, la asesoría. Si es una casa, un departamento completo o un negocio, o no quieres coordinar nada, el proyecto integral. Lo comparo con más detalle en <a href="/notas/asesoria-o-proyecto-integral">asesoría o proyecto integral: cuál elegir</a>.</p>
""",
        faq=[
            ("¿Cuánto cuesta una asesoría de interiorismo en Guadalajara?",
             "En Calmo Interior, MX$8,000 por un espacio de hasta 30 m². Es remota, así que el precio es el mismo para Guadalajara o cualquier ciudad."),
            ("¿Se cobra por metro cuadrado?",
             "Sí. La asesoría es a MX$300/m² con un mínimo de MX$8,000 por espacio, y el proyecto integral a MX$450/m² con un mínimo de MX$15,000."),
            ("¿El precio incluye muebles u obra?",
             "No. El precio es del diseño. La obra y los muebles se pagan aparte; si quieres, supervisamos la obra y compramos el mobiliario por ti."),
        ],
    ),
    dict(
        slug="asesoria-de-interiorismo-en-linea",
        title="Asesoría de interiorismo en línea: cómo funciona y qué recibes",
        desc="Cómo es una asesoría de diseño de interiores a distancia con Calmo Interior: qué necesitas, cómo es la videollamada, qué te entregamos y en cuánto tiempo.",
        date="2026-12-11", img="d11-1",
        body="""
<p class="lead">Una asesoría de interiorismo en línea es un proyecto para un solo espacio que se hace por videollamada. En Calmo Interior cuesta MX$8,000 (US$450), dura una sesión de 60 minutos y en 10 días hábiles recibes todo lo necesario para hacerlo tú: paleta, distribución, lista de compras y 3 renders.</p>

<h2>Cómo funciona, paso a paso</h2>
<ol>
<li><b>Cotizas en línea.</b> Respondes seis preguntas sobre tu espacio (tipo, metros, ciudad, qué quieres lograr, tiempos) y ves el precio al momento.</li>
<li><b>Pagas y agendas.</b> Eliges día y hora en el calendario y pagas con tarjeta. Tu lugar queda apartado con el pago.</li>
<li><b>Videollamada con Cristina.</b> Una hora para ver tu espacio, entender cómo lo usas y decidir la dirección.</li>
<li><b>Entrega.</b> En 10 días hábiles recibes el proyecto para ejecutarlo a tu ritmo.</li>
</ol>

<h2>Qué te entregamos</h2>
<ul>
<li>Moodboard y paleta de color con códigos exactos</li>
<li>Distribución sugerida del espacio</li>
<li>Muebles e iluminación con links de compra</li>
<li>3 renders de tu espacio</li>
</ul>

<h2>Qué conviene tener a la mano</h2>
<p>Fotos del espacio, medidas aproximadas e imágenes de lo que te gusta (Pinterest, Instagram o una carpeta de Drive). En el cotizador puedes dejar el link.</p>

<h2>Para quién es y para quién no</h2>
<p>Es para quien quiere transformar <b>un espacio</b> (una recámara, la sala, el comedor) y comprar y acomodar por su cuenta. Un espacio de hasta 30 m²; si es más grande cuenta como dos.</p>
<p>No incluye planos técnicos, visitas ni compras. Si necesitas obra, carpintería a medida o diseñar varios espacios a la vez, te conviene el <a href="/servicios">proyecto integral</a>.</p>

<h2>¿Funciona si no vivo en Guadalajara?</h2>
<p>Sí, está pensada para eso. El estudio tiene proyectos en México, Estados Unidos, Guatemala y España, y atiende en español e inglés.</p>
""",
        faq=[
            ("¿Cuánto cuesta una asesoría de interiorismo en línea?",
             "En Calmo Interior, MX$8,000 o US$450 por un espacio de hasta 30 m²."),
            ("¿Cuánto tarda la entrega?",
             "10 días hábiles después de la videollamada."),
            ("¿Puedo cancelar?",
             "Sí. Si cancelas con 2 días hábiles de anticipación, se reembolsa el pago."),
        ],
    ),
    dict(
        slug="asesoria-o-proyecto-integral",
        title="Asesoría o proyecto integral: cuál elegir para tu casa",
        desc="La diferencia entre una asesoría de diseño por espacio y un proyecto integral de interiorismo: alcance, precio, tiempos y en qué casos conviene cada uno.",
        date="2026-12-11", img="kopko-1",
        body="""
<p class="lead">La asesoría es para diseñar <b>un espacio</b> y hacerlo tú; el proyecto integral es para diseñar <b>una casa o varios espacios</b> con todo especificado para construirlo. Si dudas, la regla rápida: hasta 30 m² y sin obra, asesoría; más que eso, o con obra, integral.</p>

<h2>La diferencia en una tabla</h2>
<table>
<tr><th></th><th>Asesoría por espacio</th><th>Proyecto integral</th></tr>
<tr><td>Tamaño</td><td>Un espacio, hasta 30 m²</td><td>Casa, departamento, local o varios espacios</td></tr>
<tr><td>Precio</td><td>MX$8,000 por espacio</td><td>MX$450/m², desde MX$15,000</td></tr>
<tr><td>Entregables</td><td>Paleta, distribución, lista de compras, 3 renders</td><td>Concepto, materiales, mobiliario, iluminación, renders y especificaciones</td></tr>
<tr><td>Obra</td><td>No</td><td>Se especifica para construirse; supervisión opcional</td></tr>
<tr><td>Tiempo</td><td>10 días hábiles</td><td>4 a 8 semanas</td></tr>
</table>

<h2>Elige la asesoría si…</h2>
<ul>
<li>Quieres cambiar un cuarto sin construir nada.</li>
<li>Te gusta comprar y acomodar tú, pero quieres una guía clara.</li>
<li>Buscas resultados rápidos y un precio cerrado.</li>
</ul>

<h2>Elige el proyecto integral si…</h2>
<ul>
<li>Vas a construir, remodelar o amueblar una casa completa.</li>
<li>Hay carpintería a medida, cambios de piso, iluminación o baños.</li>
<li>Es un proyecto de hospitalidad, como <a href="/hacienda-agavos">Hacienda Agavos</a>, o una casa de obra nueva, como <a href="/kopko">KOPKO</a>.</li>
<li>Prefieres que el estudio coordine y tú solo decidas.</li>
</ul>

<h2>¿Y si empiezo con asesoría?</h2>
<p>Se puede: diseñas primero un espacio y después cotizas el resto. El <a href="/cotizar">cotizador</a> te recomienda uno según tus respuestas y, si no te convence, puedes cambiar al otro antes de pagar.</p>
""",
        faq=[
            ("¿Qué es un proyecto integral de interiorismo?",
             "Es el diseño completo de una casa o de varios espacios: concepto, distribución, materiales, mobiliario, iluminación, renders y especificaciones para construirlo."),
            ("¿Cuánto cuesta un proyecto integral?",
             "En Calmo Interior, MX$450 por metro cuadrado con un mínimo de MX$15,000. Un departamento de 80 m² sale en MX$36,000."),
            ("¿Puedo empezar con una asesoría y luego hacer el proyecto completo?",
             "Sí. Puedes diseñar primero un espacio y después cotizar el resto de la casa."),
        ],
    ),
]
