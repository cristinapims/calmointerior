"""Artículos de la sección Notas (calmointerior.com/notas).

Para agregar una nota: copia un bloque de NOTES, cambia slug, título, fecha,
texto y preguntas, y corre `python3 build.py`. La más reciente va primero.
Usa solo datos reales del estudio (precios, proyectos, procesos).
"""

NOTES = [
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
