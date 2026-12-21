#!/usr/bin/env python3
"""Genera las páginas de llegada + librito de los pisos de Isard (El Tarter).

Uso:  python3 isard/generar.py            -> escribe isard-<piso>/index.html
Datos: instrucciones de llegada (repo bones-vacances, instrucciones-llegada/isard-*.md),
hoja INFO PROPIEDADES y los libritos de cada piso (Canva / PDF en Drive).
El código de la cerradura del piso NO va nunca aquí (regla de Aida).
Idiomas: los 5 del librito (CA, ES, EN, FR, PT), Aida 14 dic 2026.
"""
import json, pathlib, html, base64, sys, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import variantes

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PLANTILLA = (pathlib.Path(__file__).parent / "plantilla.html").read_text(encoding="utf-8")

WA = "https://wa.me/376662217"
MAPS = "https://maps.app.goo.gl/xfsD9PsrHJksBTgaA"
PORTAL = "A009691"
SPA = "4231"

# ---------------------------------------------------------------- pisos
PISOS = {
    "d01": dict(
        nombre="Isard D01", hut="HUT1-008358",
        bloque="D", planta="0", puerta="1",
        video="https://youtu.be/xNDyOhmK2d0",
        descarga="https://drive.google.com/drive/folders/1BYswUJiX3B8zY7mzc6f2iGhRAMTJ7XTV?usp=sharing",
        plaza="6", taquilla="10", taq_codigo="1133",
        wifi=("BonesVacances", "andorra123"),
        lavadora="Beko",
        apartamento=["calefaccion", "ventilador", "pufs", "cocina"],
        electro=["placa", "horno", "lavadora", "micro", "lavavajillas", "cafetera",
                 "hervidor", "tostadora", "batidora", "exprimidor", "tv"],
    ),
    "a12": dict(nombre="Isard A12", hut="HUT1-008418", bloque="A", planta="1", puerta="2",
        video="https://youtu.be/QFdDrT9xUJM", descarga="https://drive.google.com/drive/folders/17dOnNhWpnW7iiVohSoCFbVruko3riz0-?usp=sharing",
        plaza="", taquilla="6", taq_codigo="4133", wifi=('AT-7212', 'UUD2K7RRFV'), lavadora="Whirlpool",
        apartamento=['calefaccion', 'cocina'], electro=['placa', 'horno', 'lavadora', 'micro', 'lavavajillas', 'cafetera', 'hervidor', 'tostadora', 'exprimidor'], box='49'),
    "b01": dict(nombre="Isard B01", hut="HUT1-008351", bloque="B", planta="0", puerta="1",
        video="https://youtu.be/Gk1IYfsTR7I", descarga="https://drive.google.com/drive/folders/1K1jgWKW1R3HV4Tmw9K_9JTXQGKouoI23?usp=sharing",
        plaza="10", taquilla="9", taq_codigo="4333", wifi=('BonesVacances', 'andorra123'), lavadora="Beko",
        apartamento=['calefaccion', 'ventilador', 'sofa', 'cocina'], electro=['placa', 'horno', 'lavadora', 'micro', 'lavavajillas', 'cafetera', 'hervidor', 'tostadora', 'batidora', 'exprimidor', 'tv']),
    "b02": dict(nombre="Isard B02", hut="HUT1-008347", bloque="B", planta="0", puerta="2",
        video="https://youtube.com/shorts/bqMqx9VPMzU", descarga="https://drive.google.com/drive/folders/18RgwhTSP5w5lurvuJ-DMp8mLG82WjGC7?usp=sharing",
        plaza="7", taquilla="1", taq_codigo="3241", wifi=('BonesVacances', 'andorra123'), lavadora="Beko",
        apartamento=['calefaccion', 'ventilador', 'sofa', 'cocina'], electro=['placa', 'horno', 'lavadora', 'micro', 'lavavajillas', 'cafetera', 'hervidor', 'tostadora', 'batidora', 'exprimidor', 'tv']),
    "b11": dict(nombre="Isard B11", hut="HUT1-008348", bloque="B", planta="1", puerta="1",
        video="https://youtube.com/shorts/dFrpwMgItog", descarga="https://drive.google.com/drive/folders/1BLJw9g-WIOECdtNguL3TX54Jqx6PztoG?usp=drive_link",
        plaza="2", taquilla="2", taq_codigo="1143", wifi=('BonesVacances', 'andorra123'), lavadora="Beko",
        apartamento=['calefaccion', 'ventilador', 'cocina'], electro=['placa', 'horno', 'lavadora', 'micro', 'lavavajillas', 'cafetera', 'hervidor', 'tostadora', 'batidora', 'exprimidor', 'tv']),
    "b13": dict(nombre="Isard B13", hut="HUT1-008349", bloque="B", planta="1", puerta="3",
        video="https://youtu.be/ROhv19wVQC4", descarga="https://drive.google.com/drive/folders/1X4ia0APuYpj2cjYPBqy9XM1dh9DH6X43?usp=drive_link",
        plaza="5", taquilla="5", taq_codigo="4213", wifi=('BonesVacances', 'andorra123'), lavadora="Beko",
        apartamento=['calefaccion', 'ventilador', 'pufs', 'cocina'], electro=['placa', 'horno', 'lavadora', 'micro', 'lavavajillas', 'cafetera', 'hervidor', 'tostadora', 'batidora', 'exprimidor', 'tv']),
    "b16": dict(nombre="Isard B16", hut="HUT1-008350", bloque="B", planta="1", puerta="6",
        video="https://youtube.com/shorts/l-YvfRv3i7g?feature=share", descarga="https://drive.google.com/drive/folders/1h9n97_yfw0ienvWlSnDCrODE2GRZxafm?usp=drive_link",
        plaza="3", taquilla="3", taq_codigo="4221", wifi=('BonesVacances', 'andorra123'), lavadora="Beko",
        apartamento=['calefaccion', 'ventilador', 'sofa', 'cocina'], electro=['placa', 'horno', 'lavadora', 'micro', 'lavavajillas', 'cafetera', 'hervidor', 'tostadora', 'batidora', 'exprimidor', 'tv']),
    "b25": dict(nombre="Isard B25", hut="HUT1-008359", bloque="B", planta="2", puerta="5",
        video="https://youtu.be/pCN863WP4D0", descarga="https://drive.google.com/drive/folders/19-uJW6PHweze5eaBtkKoXeKTsIPE4HSf?usp=drive_link",
        plaza="9", taquilla="8", taq_codigo="4342", wifi=('BonesVacances', 'andorra123'), lavadora="Beko",
        apartamento=['calefaccion', 'ventilador', 'sofa', 'cocina'], electro=['placa', 'horno', 'lavadora', 'micro', 'lavavajillas', 'cafetera', 'hervidor', 'tostadora', 'batidora', 'exprimidor', 'tv']),
    "b32": dict(nombre="Isard B32", hut="HUT1-008411", bloque="B", planta="3", puerta="2",
        video="https://youtu.be/8G-MP8l8jHM", descarga="https://drive.google.com/drive/folders/1bRSb2FnM9N_sQ0LWfS75p5UOu8PXJcip?usp=sharing",
        plaza="", taquilla="7", taq_codigo="2343", wifi=('BonesVacances', 'andorra123'), lavadora="AEG",
        apartamento=['calefaccion', 'ventilador', 'cocina'], electro=['placa', 'horno', 'lavadora', 'secadora', 'micro', 'lavavajillas', 'cafetera', 'hervidor', 'tostadora', 'exprimidor', 'batidora'], box='43', cargador=True, marcas={'hervidor': 'Breville', 'tostadora': 'Moulinex', 'exprimidor': 'Create', 'batidora': 'Vitamix'}),
    "d32": dict(nombre="Isard D32", hut="HUT1-008360", bloque="D", planta="3", puerta="2",
        video="@@NOVIDEO@@", descarga="@@NOVIDEO@@",
        plaza="1", taquilla="51", taq_codigo="4433", wifi=("BonesVacances", "andorra123"), lavadora="",
        apartamento=['calefaccion', 'cocina'], electro=[]),
    "c12": dict(nombre="Isard C12", hut="HUT1-008356", bloque="C", planta="1", puerta="2",
        video="https://youtube.com/shorts/PmRUi7QV-Xc?feature=share", descarga="https://drive.google.com/drive/folders/16oc1XRP58gSRn3uNpgifKkdeHvadVz1d?usp=drive_link",
        plaza="4", taquilla="4", taq_codigo="2313", wifi=('BonesVacances', 'andorra123'), lavadora="Beko",
        apartamento=['calefaccion', 'ventilador', 'sofa', 'cocina'], electro=['placa', 'horno', 'lavadora', 'micro', 'lavavajillas', 'cafetera', 'hervidor', 'tostadora', 'batidora', 'exprimidor', 'tv']),
}

# ---------------------------------------------------------------- piezas
def C(h, b): return f'<div class="card">{f"<h3>{h}</h3>" if h else ""}{b}</div>'
def P(*a): return "".join(f"<p>{x}</p>" for x in a)
def UL(a): return "<ul>" + "".join(f"<li>{x}</li>" for x in a) + "</ul>"
def OL(a): return '<ol class="steps">' + "".join(f"<li>{x}</li>" for x in a) + "</ol>"
def AV(b, t): return f'<div class="avis"><b>{b}</b>{t}</div>'
def NOTE(t): return f'<p class="note">{t}</p>'
def BTN(href, t): return f'<p class="bt"><a class="btn" href="{href}" target="_blank" rel="noopener">{t}</a></p>'
def A(href, t): return f'<a href="{href}" target="_blank" rel="noopener">{t}</a>'
def TAB(rows): return "<table>" + "".join(f'<tr><td>{a}</td><td class="code">{b}</td></tr>' for a, b in rows) + "</table>"
def HRS(e, s): return (f'<div class="hrs"><div><b>{e[0]}</b><small>{e[1]}</small><div class="t">16:00</div></div>'
                       f'<div><b>{s[0]}</b><small>{s[1]}</small><div class="t">11:00</div></div></div>')
def CHK(a): return '<ol class="chk">' + "".join(
    f'<li data-n="{n}" role="checkbox" aria-checked="false" tabindex="0"><span class="tx"><b>{t}</b><small>{m}</small></span><span class="bx">@check@</span></li>'
    for n, (t, m) in enumerate(a)) + "</ol>"

ICON = dict(llegada="pin", codigos="key", wifi="wifi", parking="car", spa="spa", ski="ski", basura="trash",
            calefaccion="heat", ventilador="fan", pufs="bed", cocina="kitchen", placa="hob", horno="oven",
            lavadora="wash", micro="micro", lavavajillas="dish", cafetera="coffee", hervidor="kettle",
            tostadora="toast", secadora="wash", sofa="bed", batidora="blend", exprimidor="juice", tv="tv", salida="door", normas="rules",
            limpieza="broom", telefonos="phone", recomendaciones="star", reclamaciones="book")

# ---------------------------------------------------------------- textos por idioma
def es(d):
    U = dict(sub="El Tarter · Tu llegada y la guía del apartamento",
             hello="¡Hola! Aquí tienes todo lo que necesitas para llegar y para estar a gusto en el apartamento. Pulsa cada botón para ver los detalles.",
             help="¿Alguna duda? Escríbenos", back="Volver", bye="¡Disfruta mucho de Andorra!",
             dudas=f'Si tienes alguna duda, escríbenos por {A(WA, "WhatsApp")}.',
             groups=["Tu llegada", "El edificio", "El apartamento", "Electrodomésticos", "Información"],
             addr=f"Camí Pont del Tarter 5, ISARD Home Residences, Bloque {d['bloque']}, Planta {d['planta']}, Puerta {d['puerta']} · AD100 El Tarter")
    F = {
     "llegada": ("Cómo llegar", "Dirección y horario",
        HRS(("Entrada", "a partir de las"), ("Salida", "hasta las")) +
        C("Dirección", P(f"Camí Pont del Tarter 5<br>ISARD Home Residences<br>Bloque {d['bloque']} · Planta {d['planta']} · Puerta {d['puerta']}<br>AD100 El Tarter") + BTN(MAPS, "Abrir en Google Maps")) +
        C("Al llegar", OL([f"Abre la puerta de la calle con el código <b>{PORTAL}</b>.",
                           "Entra en el apartamento con el código de la cerradura que te enviamos en tus instrucciones de check-in (acaba en <b>#</b>).",
                           "Dentro del apartamento tienes el mando del parking."])) +
        C("Mira el vídeo antes de llegar", P("En el vídeo del check-in verás la entrada, el parking y cómo funciona todo.") + BTN(d["video"], "Ver el vídeo") +
          P(f'{A(d["descarga"], "Descargar el vídeo y el librito")} (útil si te quedas sin internet)'))),
     "codigos": ("Códigos", "Calle, spa y taquilla", C("", TAB([("Puerta de la calle", PORTAL), ("Apartamento", '<span class="nc">Te lo enviamos en tus instrucciones de check-in</span>'), ("Spa y guardaesquís", SPA), (f"Taquilla nº {d['taquilla']}", d["taq_codigo"])]))),
     "wifi": ("Wifi", "Red y contraseña", C("", TAB([("Red", d["wifi"][0]), ("Contraseña", d["wifi"][1])]))),
     "parking": ("Parking", f"Plaza nº {d['plaza']}",
        C("Tu plaza", P(f"Plaza nº {d['plaza']} (Bones Vacances). El mando del parking está dentro del apartamento.") +
          UL(["Aparca solo en tu plaza.", "No bloquees otras plazas ni aparques en zonas de paso, rampas o delante de puertas.", "Deja el coche centrado dentro de la plaza."])) +
        C("Para salir", P("Puedes salir sin el mando: pulsa el botón que hay en el lado izquierdo de la puerta del parking (lo enseñamos al final del vídeo del check-in).")) +
        AV("Al irte, deja el mando dentro del apartamento", "Si se pierde, la sustitución cuesta 150 €.")),
     "spa": ("Spa y gimnasio", "Planta baja, escalera C",
        C("Qué hay", P("Sauna, baño de vapor, piscina interior, gimnasio, vestuarios y duchas.", f"Horario: de 8:00 a 22:00 · Código de acceso: <b>{SPA}</b>", "Están en la planta baja, escalera C.")) +
        C("Antes de entrar", UL(["Dúchate antes de entrar.", "El bañador es obligatorio y el gorro, recomendable.", "Lleva chanclas.", "Los niños, siempre con un adulto.", "No se permiten animales.", "Usa las papeleras y no dejes nada.", "No entres si estás en tratamiento por heridas o problemas de piel."])) +
        NOTE("Las instalaciones del edificio son un extra gratuito y no forman parte de la reserva, así que no podemos garantizar que estén siempre disponibles. Los niños no pueden jugar en rellanos, pasillos ni garajes, ni ir solos en el ascensor (siempre con un adulto, mayor de 12 años).")),
     "ski": ("Guardaesquís", f"Taquilla nº {d['taquilla']}",
        C("Tu taquilla", P(f"Taquilla nº {d['taquilla']} · código <b>{d['taq_codigo']}</b>. Al guardaesquís se entra con el código <b>{SPA}</b>.") +
          UL(["Para abrir: pon el código y gira a la derecha.", "Para cerrar: gira a la izquierda y mueve los números para que no se vea el código."])) +
        C("Directo a las pistas", P("Entra y sal con las botas de esquí o snowboard siempre por el guardaesquís, en el lateral del edificio. Dentro hay una puerta que da a la calle y, al final de la calle, tienes el acceso a Grandvalira."))),
     "basura": ("Basura", "Entrada del parking", C("", P("Los contenedores están en la entrada del parking (te lo enseñamos en el vídeo del check-in). Separa bien los residuos y respeta las normas de reciclaje del edificio. ¡Gracias!"))),
     "calefaccion": ("Calefacción", "Suelo radiante",
        C("Suelo radiante", P("La temperatura está programada a unos 21 ºC. Es un sistema lento: cualquier cambio puede tardar varias horas en notarse.", "Si quieres más o menos calor, escríbenos por WhatsApp y la cambiamos a distancia. En verano está apagada.")) +
        C("Radiador del baño", P("Funciona junto con el termostato del baño, así que no se regula por separado. Puedes colgar las toallas en él."))),
     "ventilador": ("Ventilador de techo", "Salón y habitación",
        C("", P("El panel está en la pared del salón o del dormitorio donde está el ventilador.") + UL(["Para encenderlo, elige una velocidad: 1 es la más baja y 6 la más alta.", "Para apagarlo, pulsa el botón de apagado."]))),
     "pufs": ("Pufs cama", "Camas para niños",
        C("", P("Los pufs se convierten en camas individuales, solo para niños. Las sábanas y los edredones están en un paquete dentro del armario de la habitación principal.") +
          OL(["Quita la funda.", "Abre el puf y saca el colchón plegado.", "Despliega la estructura tirando hacia los lados.", "Extiende el colchón del todo."]))),
     "cocina": ("Cocina", "Productos y cajones",
        C("Productos de cortesía", P("Tienes algunos productos básicos de limpieza y de cocina.")) +
        AV("Trae sal y aceite si vas a cocinar", "Por normativa del Departamento de Salud de Andorra, no podemos dejar alimentos en el apartamento entre estancias (tampoco sal ni aceite).") +
        C("Los cajones", P("Se abren con un clic. Para cerrarlos:") + OL(["Empuja el cajón desde el centro.", "Hazlo con un poco de firmeza, sin golpear.", "Suéltalo y se cerrará solo, suavemente."]) + P("En el vídeo del check-in lo enseñamos."))),
     "placa": ("Placa de inducción", "Siemens",
        C("", P("Solo funciona con una olla o sartén apta para inducción encima: sin ella no se enciende.") +
          OL(["Enciende la placa con el botón ON/OFF.", "Pon la olla o sartén sobre la zona.", "Toca el símbolo de la zona que quieres usar.", "Desliza el dedo por la escala para elegir el calor, del 1 (mínimo) al 9 (máximo).", "Para apagar una zona, desliza hasta el 0.", "Pulsa ON/OFF otra vez para apagarla del todo."]) +
          P("La zona izquierda se controla con el panel izquierdo y la derecha con el derecho."))),
     "horno": ("Horno", "Siemens",
        C("", OL(["Gira el mando izquierdo para elegir el modo de cocción.", "Gira el mando derecho para elegir la temperatura. La luz se enciende mientras se calienta.", "Si hace falta precalentar, espera a que la luz se apague.", "Usa siempre recipientes aptos para horno.", "Al terminar, pon los dos mandos en 0. El ventilador puede seguir unos minutos para enfriar el horno."]) +
          P("Los mandos se esconden y salen al pulsarlos."))),
     "lavadora": ("Lavadora-secadora", d["lavadora"],
        C("", UL(["Para lavar y secar, elige uno de los programas en azul.", "Para lavar solo, elige uno de los programas en gris.", "Pon el detergente en el cajetín.", "Para secar bien, no pases de 4 kg de ropa: el aire necesita espacio para circular."]))),
     "micro": ("Microondas", "Siemens",
        C("Cómo usarlo", P("Elige la potencia, desliza el dedo por la barra para poner el tiempo y pulsa START. STOP lo detiene.")) +
        C("Qué potencia usar", UL(["90: descongelar alimentos delicados.", "180: descongelar y seguir cocinando.", "360: carne, pescado o calentar alimentos delicados.", "600: calentar y cocinar.", "900: calentar líquidos."]))),
     "lavavajillas": ("Lavavajillas", "Siemens",
        C("", OL(["Abre la puerta.", "Pulsa el botón de encendido, a la derecha.", "Pon una pastilla (están en el cajón de los productos de limpieza).", "Elige el programa en el panel.", "Pulsa START.", "Cierra la puerta y empezará solo."])) +
        AV("El día que te vayas", "Pon un programa a 60 ºC para dejar la vajilla limpia.") +
        NOTE("Si sale el aviso de que falta abrillantador, no te preocupes: la pastilla ya lo lleva.")),
     "cafetera": ("Cafetera", "Nespresso Vertuo",
        C("", OL(["Enciéndela. La luz parpadea mientras se calienta y se queda fija cuando está lista.", "Llena el depósito de agua y colócalo.", "Abre la tapa y pon una cápsula Vertuo con la parte redonda hacia abajo.", "Cierra girando la palanca a la izquierda y pon una taza.", "Pulsa el botón.", "Al terminar, abre la tapa para que salga la cápsula."])) +
        C("Cápsulas", P("Te dejamos algunas de cortesía. Si se te acaban, puedes comprarlas en la tienda oficial de Nespresso en Andorra o pedírnoslas (0,52 € la cápsula)."))),
     "hervidor": ("Hervidor", "Smeg",
        C("", OL(["Levanta el hervidor de la base.", "Abre la tapa con el botón de arriba.", "Llénalo de agua hasta MAX y cierra bien.", "Ponlo otra vez sobre la base.", "Baja la palanca para encenderlo. Se apaga solo cuando el agua hierve."])) +
        NOTE("Solo agua (nada de leche), nunca vacío y sin meterlo en agua.")),
     "tostadora": ("Tostadora", "Smeg",
        C("", OL(["Enchúfala y pon el pan en las ranuras.", "Elige el tostado (1 a 6) o un programa: recalentar, descongelar o bagel.", "Baja la palanca. El pan sale solo al terminar.", "Pulsa Stop si quieres pararla antes."])) +
        NOTE("Solo para pan, sin objetos de metal. Desenchúfala antes de limpiarla.")),
     "batidora": ("Batidora", "Smeg",
        C("", OL(["Pon la jarra sobre la base.", "Añade los ingredientes (máximo 1,5 l).", "Cierra con la tapa y el vaso medidor.", "Enchúfala: la luz roja indica que está lista.", "Elige velocidad o programa, o usa PULSE.", "Pulsa START. Al terminar, STOP, el mando en 0 y desenchúfala."]))),
     "exprimidor": ("Exprimidor", "Smeg",
        C("", OL(["Corta la fruta por la mitad.", "Ponlo en una superficie estable y seca.", "Abre el pico y pon un vaso debajo.", "Aprieta la fruta sobre el cono y se pone en marcha.", "Al terminar, levanta la fruta y sube el pico para que no gotee."]))),
     "tv": ("Smart TV", "Netflix, YouTube…",
        C("", P("Tiene aplicaciones como Netflix, Prime Video, YouTube y Samsung TV Plus. Para las plataformas, entra con tu propia cuenta; para YouTube puedes usar el modo invitado. Se maneja con el mando inteligente o con la voz.")) +
        AV("Antes de irte", "Acuérdate de cerrar la sesión de tus cuentas.")),
     "salida": ("Salida", "Hasta las 11:00",
        CHK([("Saca la basura", "A los contenedores de la entrada del parking."),
             ("No dejes comida ni platos sucios", "Pon el lavavajillas a 60 ºC."),
             ("Revisa el apartamento y los armarios", "No nos hacemos responsables de lo que se quede olvidado."),
             ("Deja el mando del parking dentro", "Si se pierde, la sustitución cuesta 150 €.")]) +
        NOTE("Si te vas antes de lo previsto, avísanos, que así nos organizamos mejor. ¡Gracias! 😊")),
     "normas": ("Normas de la casa", "Para todos",
        C("", UL(["No se puede fumar.", "No se admiten mascotas.", "No se permiten fiestas ni eventos.", "Haz el menor ruido posible de 23:00 a 8:00.", "No superes el número de personas de la reserva."])) +
        NOTE("Si no se cumplen las normas o hay daños, se descontará del depósito. Si te molesta el ruido fuera de horario, puedes avisar a la policía (110).")),
     "limpieza": ("Limpieza extra", "Si la necesitas",
        C("", P("La estancia incluye la limpieza antes de tu llegada. Al ser un alojamiento turístico, no hay limpieza diaria.", "Si quieres una limpieza extra (cambio de sábanas y toallas, limpieza general), escríbenos por WhatsApp y te decimos precio, disponibilidad y horario."))),
     "telefonos": ("Teléfonos útiles", "Emergencias y taxi",
        C("", TAB([("Emergencias", "112"), ("Policía", "110"), ("Bomberos", "118"), ("Médicos", "116"), ("Información", "111"), ("Andorra Taxi", "+376 696 600"), ("Aida y Edu (WhatsApp)", f'<a href="{WA}">+376 662 217</a>')])) +
        C("Para moverte", P("Si necesitas un traslado privado, escríbenos.", "Apps útiles: CityXerpa (comida a domicilio) y Moovit (autobús)."))),
     "recomendaciones": ("Recomendaciones", "Comer y descubrir",
        C("Restaurantes", UL(["<b>La Ovella Negra</b> (+376 388 702): restaurante de montaña precioso, ideal después de un paseo por el Valle de Incles.",
                              "<b>Lamont</b> (+376 322 373): para una fondue, raclette u otros platos de montaña.",
                              "<b>Manacor</b> (+376 342 859): buena relación calidad-precio y raciones generosas. Prueba las carnes.",
                              "<b>KAO Soldeu</b> (+376 398 150): cocina china de calidad en un ambiente elegante."]) + P("Mejor reservar con antelación.")) +
        C("Qué hacer", UL(["<b>Grandvalira</b>: una de las estaciones de esquí más grandes de los Pirineos.", "<b>Caldea</b>: spa termal con aguas termales.", "<b>Naturland y MontMagic</b>: parques de aventura, ideales con niños.", "<b>Puente tibetano y Mirador del Quer</b>: vistas impresionantes.", "<b>Senderismo</b>: Valle de Incles, Lagos de Tristaina y Lago de Engolasters.", "<b>Avenida Meritxell</b> (Andorra la Vella): para ir de tiendas."]))),
     "reclamaciones": ("Hoja de reclamaciones", "Oficial",
        C("", P(f'Como exige la ley en Andorra, tienes acceso a la hoja de reclamaciones oficial en {A("https://webapps.govern.ad/reclamacions/?id=es", "webapps.govern.ad/reclamacions")}.', "Si algo no va bien, escríbenos antes, que te ayudamos encantados."))),
    }
    return U, F


def ca(d):
    U = dict(sub="El Tarter · La teva arribada i la guia de l'apartament",
             hello="Hola! Aquí tens tot el que necessites per arribar i estar a gust a l'apartament. Prem cada botó per veure'n els detalls.",
             help="Tens cap dubte? Escriu-nos", back="Tornar", bye="Gaudeix molt d'Andorra!",
             dudas=f'Si tens cap dubte, escriu-nos per {A(WA, "WhatsApp")}.',
             groups=["La teva arribada", "L'edifici", "L'apartament", "Electrodomèstics", "Informació"],
             addr=f"Camí Pont del Tarter 5, ISARD Home Residences, Bloc {d['bloque']}, Planta {d['planta']}, Porta {d['puerta']} · AD100 El Tarter")
    F = {
     "llegada": ("Com arribar", "Adreça i horari",
        HRS(("Entrada", "a partir de les"), ("Sortida", "fins a les")) +
        C("Adreça", P(f"Camí Pont del Tarter 5<br>ISARD Home Residences<br>Bloc {d['bloque']} · Planta {d['planta']} · Porta {d['puerta']}<br>AD100 El Tarter") + BTN(MAPS, "Obrir a Google Maps")) +
        C("En arribar", OL([f"Obre la porta del carrer amb el codi <b>{PORTAL}</b>.",
                            "Entra a l'apartament amb el codi del pany que t'enviem a les instruccions de check-in (acaba en <b>#</b>).",
                            "Dins de l'apartament hi ha el comandament del pàrquing."])) +
        C("Mira el vídeo abans d'arribar", P("Al vídeo del check-in veuràs l'entrada, el pàrquing i com funciona tot.") + BTN(d["video"], "Veure el vídeo") +
          P(f'{A(d["descarga"], "Descarregar el vídeo i el llibret")} (útil si et quedes sense internet)'))),
     "codigos": ("Codis", "Carrer, spa i taquilla", C("", TAB([("Porta del carrer", PORTAL), ("Apartament", '<span class="nc">Te l\'enviem a les instruccions de check-in</span>'), ("Spa i guardaesquís", SPA), (f"Taquilla núm. {d['taquilla']}", d["taq_codigo"])]))),
     "wifi": ("Wifi", "Xarxa i contrasenya", C("", TAB([("Xarxa", d["wifi"][0]), ("Contrasenya", d["wifi"][1])]))),
     "parking": ("Pàrquing", f"Plaça núm. {d['plaza']}",
        C("La teva plaça", P(f"Plaça núm. {d['plaza']} (Bones Vacances). El comandament del pàrquing és dins de l'apartament.") +
          UL(["Aparca només a la teva plaça.", "No bloquegis altres places ni aparquis en zones de pas, rampes o davant de portes.", "Deixa el cotxe centrat dins de la plaça."])) +
        C("Per sortir", P("Pots sortir sense el comandament: prem el botó que hi ha al costat esquerre de la porta del pàrquing (ho ensenyem al final del vídeo del check-in).")) +
        AV("Quan marxis, deixa el comandament dins de l'apartament", "Si es perd, la substitució costa 150 €.")),
     "spa": ("Spa i gimnàs", "Planta baixa, escala C",
        C("Què hi ha", P("Sauna, bany de vapor, piscina interior, gimnàs, vestidors i dutxes.", f"Horari: de 8:00 a 22:00 · Codi d'accés: <b>{SPA}</b>", "Són a la planta baixa, escala C.")) +
        C("Abans d'entrar", UL(["Dutxa't abans d'entrar.", "El banyador és obligatori i la gorra, recomanable.", "Porta xancletes.", "Els nens, sempre amb un adult.", "No s'hi permeten animals.", "Fes servir les papereres i no hi deixis res.", "No hi entris si estàs en tractament per ferides o problemes de pell."])) +
        NOTE("Les instal·lacions de l'edifici són un extra gratuït i no formen part de la reserva, així que no podem garantir que estiguin sempre disponibles. Els nens no poden jugar als replans, passadissos ni garatges, ni anar sols a l'ascensor (sempre amb un adult, major de 12 anys).")),
     "ski": ("Guardaesquís", f"Taquilla núm. {d['taquilla']}",
        C("La teva taquilla", P(f"Taquilla núm. {d['taquilla']} · codi <b>{d['taq_codigo']}</b>. Al guardaesquís s'hi entra amb el codi <b>{SPA}</b>.") +
          UL(["Per obrir: posa el codi i gira cap a la dreta.", "Per tancar: gira cap a l'esquerra i mou els números perquè no es vegi el codi."])) +
        C("Directe a les pistes", P("Entra i surt amb les botes d'esquí o de snowboard sempre pel guardaesquís, al lateral de l'edifici. A dins hi ha una porta que dona al carrer i, al final del carrer, tens l'accés a Grandvalira."))),
     "basura": ("Escombraries", "Entrada del pàrquing", C("", P("Els contenidors són a l'entrada del pàrquing (t'ho ensenyem al vídeo del check-in). Separa bé els residus i respecta les normes de reciclatge de l'edifici. Gràcies!"))),
     "calefaccion": ("Calefacció", "Terra radiant",
        C("Terra radiant", P("La temperatura està programada a uns 21 ºC. És un sistema lent: qualsevol canvi pot trigar unes quantes hores a notar-se.", "Si vols més o menys escalfor, escriu-nos per WhatsApp i la canviem a distància. A l'estiu està apagada.")) +
        C("Radiador del bany", P("Funciona juntament amb el termòstat del bany, així que no es regula per separat. Hi pots penjar les tovalloles."))),
     "ventilador": ("Ventilador de sostre", "Menjador i habitació",
        C("", P("El panell és a la paret del menjador o de l'habitació on hi ha el ventilador.") + UL(["Per encendre'l, tria una velocitat: l'1 és la més baixa i el 6, la més alta.", "Per apagar-lo, prem el botó d'apagar."]))),
     "pufs": ("Pufs llit", "Llits per a nens",
        C("", P("Els pufs es converteixen en llits individuals, només per a nens. Els llençols i els edredons són en un paquet dins de l'armari de l'habitació principal.") +
          OL(["Treu la funda.", "Obre el puf i treu el matalàs plegat.", "Desplega l'estructura estirant cap als costats.", "Estén el matalàs del tot."]))),
     "cocina": ("Cuina", "Productes i calaixos",
        C("Productes de cortesia", P("Tens alguns productes bàsics de neteja i de cuina.")) +
        AV("Porta sal i oli si vols cuinar", "Per normativa del Departament de Salut d'Andorra, no podem deixar aliments a l'apartament entre estades (tampoc sal ni oli).") +
        C("Els calaixos", P("S'obren amb un clic. Per tancar-los:") + OL(["Empeny el calaix des del centre.", "Fes-ho amb una mica de fermesa, sense donar cops.", "Deixa'l anar i es tancarà sol, suaument."]) + P("Al vídeo del check-in t'ho ensenyem."))),
     "placa": ("Placa d'inducció", "Siemens",
        C("", P("Només funciona amb una olla o paella apta per a inducció a sobre: sense, no s'encén.") +
          OL(["Encén la placa amb el botó ON/OFF.", "Posa l'olla o la paella sobre la zona.", "Toca el símbol de la zona que vols fer servir.", "Llisca el dit per l'escala per triar l'escalfor, de l'1 (mínim) al 9 (màxim).", "Per apagar una zona, llisca fins al 0.", "Torna a prémer ON/OFF per apagar-la del tot."]) +
          P("La zona esquerra es controla amb el panell esquerre i la dreta, amb el dret."))),
     "horno": ("Forn", "Siemens",
        C("", OL(["Gira el comandament esquerre per triar el mode de cocció.", "Gira el comandament dret per triar la temperatura. El llum s'encén mentre s'escalfa.", "Si cal preescalfar, espera que el llum s'apagui.", "Fes servir sempre recipients aptes per al forn.", "Quan acabis, posa els dos comandaments a 0. El ventilador pot continuar uns minuts per refredar el forn."]) +
          P("Els comandaments s'amaguen i surten quan els prems."))),
     "lavadora": ("Rentadora-assecadora", d["lavadora"],
        C("", UL(["Per rentar i assecar, tria un dels programes en blau.", "Per rentar només, tria un dels programes en gris.", "Posa el detergent al calaixet.", "Per assecar bé, no passis de 4 kg de roba: l'aire necessita espai per circular."]))),
     "micro": ("Microones", "Siemens",
        C("Com fer-lo servir", P("Tria la potència, llisca el dit per la barra per posar el temps i prem START. STOP l'atura.")) +
        C("Quina potència fer servir", UL(["90: descongelar aliments delicats.", "180: descongelar i continuar cuinant.", "360: carn, peix o escalfar aliments delicats.", "600: escalfar i cuinar.", "900: escalfar líquids."]))),
     "lavavajillas": ("Rentaplats", "Siemens",
        C("", OL(["Obre la porta.", "Prem el botó d'encesa, a la dreta.", "Posa-hi una pastilla (són al calaix dels productes de neteja).", "Tria el programa al panell.", "Prem START.", "Tanca la porta i començarà sol."])) +
        AV("El dia que marxis", "Posa un programa a 60 ºC per deixar la vaixella neta.") +
        NOTE("Si surt l'avís que falta abrillantador, no pateixis: la pastilla ja en porta.")),
     "cafetera": ("Cafetera", "Nespresso Vertuo",
        C("", OL(["Engega-la. El llum fa pampallugues mentre s'escalfa i queda fix quan està a punt.", "Omple el dipòsit d'aigua i col·loca'l.", "Obre la tapa i posa-hi una càpsula Vertuo amb la part rodona cap avall.", "Tanca girant la palanca cap a l'esquerra i posa-hi una tassa.", "Prem el botó.", "Quan acabi, obre la tapa perquè surti la càpsula."])) +
        C("Càpsules", P("Te'n deixem algunes de cortesia. Si se t'acaben, les pots comprar a la botiga oficial de Nespresso a Andorra o demanar-nos-les (0,52 € la càpsula)."))),
     "hervidor": ("Bullidor", "Smeg",
        C("", OL(["Aixeca el bullidor de la base.", "Obre la tapa amb el botó de dalt.", "Omple'l d'aigua fins a MAX i tanca bé.", "Torna'l a posar sobre la base.", "Abaixa la palanca per encendre'l. S'apaga sol quan l'aigua bull."])) +
        NOTE("Només aigua (gens de llet), mai buit i sense posar-lo dins l'aigua.")),
     "tostadora": ("Torradora", "Smeg",
        C("", OL(["Endolla-la i posa el pa a les ranures.", "Tria el torrat (de l'1 al 6) o un programa: reescalfar, descongelar o bagel.", "Abaixa la palanca. El pa surt sol quan acaba.", "Prem Stop si la vols aturar abans."])) +
        NOTE("Només per a pa, sense objectes de metall. Desendolla-la abans de netejar-la.")),
     "batidora": ("Batedora", "Smeg",
        C("", OL(["Posa la gerra sobre la base.", "Afegeix-hi els ingredients (màxim 1,5 l).", "Tanca amb la tapa i el got mesurador.", "Endolla-la: el llum vermell indica que està a punt.", "Tria la velocitat o un programa, o fes servir PULSE.", "Prem START. Quan acabis, STOP, el comandament a 0 i desendolla-la."]))),
     "exprimidor": ("Espremedora", "Smeg",
        C("", OL(["Talla la fruita per la meitat.", "Posa-la en una superfície estable i seca.", "Obre el broc i posa-hi un got a sota.", "Prem la fruita sobre el con i es posa en marxa.", "Quan acabis, aixeca la fruita i puja el broc perquè no degoti."]))),
     "tv": ("Smart TV", "Netflix, YouTube…",
        C("", P("Té aplicacions com Netflix, Prime Video, YouTube i Samsung TV Plus. Per a les plataformes, entra amb el teu propi compte; per a YouTube pots fer servir el mode convidat. Es fa anar amb el comandament intel·ligent o amb la veu.")) +
        AV("Abans de marxar", "Recorda tancar la sessió dels teus comptes.")),
     "salida": ("Sortida", "Fins a les 11:00",
        CHK([("Treu les escombraries", "Als contenidors de l'entrada del pàrquing."),
             ("No deixis menjar ni plats bruts", "Posa el rentaplats a 60 ºC."),
             ("Revisa l'apartament i els armaris", "No ens fem responsables del que es quedi oblidat."),
             ("Deixa el comandament del pàrquing a dins", "Si es perd, la substitució costa 150 €.")]) +
        NOTE("Si marxes abans del previst, avisa'ns, que així ens organitzem millor. Gràcies! 😊")),
     "normas": ("Normes de la casa", "Per a tothom",
        C("", UL(["No es pot fumar.", "No s'admeten mascotes.", "No es permeten festes ni esdeveniments.", "Fes el mínim soroll possible de 23:00 a 8:00.", "No superis el nombre de persones de la reserva."])) +
        NOTE("Si no es compleixen les normes o hi ha danys, es descomptarà del dipòsit. Si et molesta el soroll fora d'horari, pots avisar la policia (110).")),
     "limpieza": ("Neteja extra", "Si la necessites",
        C("", P("L'estada inclou la neteja abans de la teva arribada. Com que és un allotjament turístic, no hi ha neteja diària.", "Si vols una neteja extra (canvi de llençols i tovalloles, neteja general), escriu-nos per WhatsApp i et diem preu, disponibilitat i horari."))),
     "telefonos": ("Telèfons útils", "Emergències i taxi",
        C("", TAB([("Emergències", "112"), ("Policia", "110"), ("Bombers", "118"), ("Metges", "116"), ("Informació", "111"), ("Andorra Taxi", "+376 696 600"), ("Aida i Edu (WhatsApp)", f'<a href="{WA}">+376 662 217</a>')])) +
        C("Per moure't", P("Si necessites un trasllat privat, escriu-nos.", "Apps útils: CityXerpa (menjar a domicili) i Moovit (autobús)."))),
     "recomendaciones": ("Recomanacions", "Menjar i descobrir",
        C("Restaurants", UL(["<b>La Ovella Negra</b> (+376 388 702): un restaurant de muntanya preciós, ideal després d'una passejada per la Vall d'Incles.",
                             "<b>Lamont</b> (+376 322 373): per a una fondue, una raclette o altres plats de muntanya.",
                             "<b>Manacor</b> (+376 342 859): bona relació qualitat-preu i racions generoses. Tasta'n les carns.",
                             "<b>KAO Soldeu</b> (+376 398 150): cuina xinesa de qualitat en un ambient elegant."]) + P("Millor reservar amb antelació.")) +
        C("Què fer", UL(["<b>Grandvalira</b>: una de les estacions d'esquí més grans dels Pirineus.", "<b>Caldea</b>: spa termal amb aigües termals.", "<b>Naturland i MontMagic</b>: parcs d'aventura, ideals amb nens.", "<b>Pont tibetà i Mirador del Quer</b>: unes vistes impressionants.", "<b>Senderisme</b>: Vall d'Incles, estanys de Tristaina i estany d'Engolasters.", "<b>Avinguda Meritxell</b> (Andorra la Vella): per anar de botigues."]))),
     "reclamaciones": ("Full de reclamacions", "Oficial",
        C("", P(f'Tal com exigeix la llei a Andorra, tens accés al full de reclamacions oficial a {A("https://webapps.govern.ad/reclamacions/?id=ca", "webapps.govern.ad/reclamacions")}.', "Si alguna cosa no va bé, escriu-nos abans, que t'ajudarem encantats."))),
    }
    return U, F


def en(d):
    U = dict(sub="El Tarter · Your arrival and apartment guide",
             hello="Hi! Here's everything you need to get here and feel at home in the apartment. Tap each button to see the details.",
             help="Any questions? Message us", back="Back", bye="Enjoy Andorra!",
             dudas=f'If you have any questions, message us on {A(WA, "WhatsApp")}.',
             groups=["Your arrival", "The building", "The apartment", "Appliances", "Information"],
             addr=f"Camí Pont del Tarter 5, ISARD Home Residences, Block {d['bloque']}, Floor {d['planta']}, Door {d['puerta']} · AD100 El Tarter")
    F = {
     "llegada": ("Getting here", "Address and times",
        HRS(("Check-in", "from"), ("Check-out", "until")) +
        C("Address", P(f"Camí Pont del Tarter 5<br>ISARD Home Residences<br>Block {d['bloque']} · Floor {d['planta']} · Door {d['puerta']}<br>AD100 El Tarter") + BTN(MAPS, "Open in Google Maps")) +
        C("When you arrive", OL([f"Open the street door with the code <b>{PORTAL}</b>.",
                                 "Open the apartment with the lock code we send you in your check-in instructions (it ends in <b>#</b>).",
                                 "The parking remote is inside the apartment."])) +
        C("Watch the video before you arrive", P("The check-in video shows you the entrance, the car park and how everything works.") + BTN(d["video"], "Watch the video") +
          P(f'{A(d["descarga"], "Download the video and the guidebook")} (handy if you lose signal)'))),
     "codigos": ("Codes", "Street, spa and locker", C("", TAB([("Street door", PORTAL), ("Apartment", '<span class="nc">Sent with your check-in instructions</span>'), ("Spa and ski room", SPA), (f"Locker no. {d['taquilla']}", d["taq_codigo"])]))),
     "wifi": ("Wi-Fi", "Network and password", C("", TAB([("Network", d["wifi"][0]), ("Password", d["wifi"][1])]))),
     "parking": ("Parking", f"Space no. {d['plaza']}",
        C("Your space", P(f"Space no. {d['plaza']} (Bones Vacances). The parking remote is inside the apartment.") +
          UL(["Only park in your own space.", "Don't block other spaces or park in driveways, on ramps or in front of doors.", "Park the car centred within the lines."])) +
        C("Driving out", P("You can leave without the remote: just press the button on the left-hand side of the garage door (we show it at the end of the check-in video).")) +
        AV("When you leave, keep the remote inside the apartment", "If it gets lost, the replacement costs €150.")),
     "spa": ("Spa and gym", "Ground floor, staircase C",
        C("What's there", P("Sauna, steam room, indoor pool, gym, changing rooms and showers.", f"Open 8:00 to 22:00 · Access code: <b>{SPA}</b>", "You'll find them on the ground floor, staircase C.")) +
        C("Before you go in", UL(["Have a shower first.", "Swimwear is required and a swim cap is recommended.", "Wear flip-flops.", "Children must always be with an adult.", "No animals allowed.", "Use the bins and don't leave anything behind.", "Please don't use them if you're being treated for wounds or skin conditions."])) +
        NOTE("The building's facilities are a free extra and aren't part of your booking, so we can't guarantee they'll always be available. Children can't play on landings, in corridors or in the car park, or use the lift on their own (always with an adult over 12).")),
     "ski": ("Ski room", f"Locker no. {d['taquilla']}",
        C("Your locker", P(f"Locker no. {d['taquilla']} · code <b>{d['taq_codigo']}</b>. The ski room opens with the code <b>{SPA}</b>.") +
          UL(["To open: enter the code and turn right.", "To close: turn left and scramble the numbers so the code isn't visible."])) +
        C("Straight to the slopes", P("Always come and go in ski or snowboard boots through the ski room, on the side of the building. Inside there's a door straight onto the street, and at the end of the street you'll find the way into Grandvalira."))),
     "basura": ("Rubbish", "Car park entrance", C("", P("The bins are at the entrance to the car park (we show you in the check-in video). Please sort your rubbish and follow the building's recycling rules. Thank you!"))),
     "calefaccion": ("Heating", "Underfloor heating",
        C("Underfloor heating", P("The temperature is set to around 21 ºC. It's a slow system, so any change can take a few hours to notice.", "If you'd like it warmer or cooler, message us on WhatsApp and we'll change it remotely. It's switched off in summer.")) +
        C("Bathroom radiator", P("It works together with the bathroom thermostat, so it can't be adjusted on its own. Feel free to hang your towels on it."))),
     "ventilador": ("Ceiling fan", "Living room and bedroom",
        C("", P("The control panel is on the wall of the living room or bedroom where the fan is.") + UL(["To turn it on, pick a speed: 1 is the lowest and 6 the highest.", "To turn it off, press the off button."]))),
     "pufs": ("Pouf beds", "Beds for children",
        C("", P("The poufs turn into single beds, for children only. The sheets and duvets are in a pack inside the wardrobe of the main bedroom.") +
          OL(["Take off the cover.", "Open the pouf and take out the folded mattress.", "Unfold the frame by pulling it outwards.", "Lay the mattress out flat."]))),
     "cocina": ("Kitchen", "Supplies and drawers",
        C("Courtesy supplies", P("You'll find a few basic cleaning and kitchen products.")) +
        AV("Bring salt and oil if you plan to cook", "Andorran health regulations don't allow us to leave any food in the apartment between stays (salt and oil included).") +
        C("The drawers", P("They open with a click. To close them:") + OL(["Push the drawer from the middle.", "Push firmly, no need to slam it.", "Let go and it will close softly on its own."]) + P("We show you in the check-in video."))),
     "placa": ("Induction hob", "Siemens",
        C("", P("It only works with an induction-friendly pot or pan on top: without one, it won't switch on.") +
          OL(["Switch the hob on with the ON/OFF button.", "Put the pot or pan on the zone.", "Tap the symbol of the zone you want to use.", "Slide your finger along the scale to set the heat, from 1 (low) to 9 (high).", "To switch a zone off, slide back to 0.", "Press ON/OFF again to switch the hob off completely."]) +
          P("The left-hand zone is controlled from the left panel and the right-hand zone from the right one."))),
     "horno": ("Oven", "Siemens",
        C("", OL(["Turn the left knob to choose the cooking mode.", "Turn the right knob to set the temperature. The light stays on while it heats up.", "If you need to preheat, wait until the light goes off.", "Always use oven-safe dishes.", "When you're done, turn both knobs to 0. The fan may keep running for a few minutes to cool the oven down."]) +
          P("Press the knobs to pop them out or hide them."))),
     "lavadora": ("Washer-dryer", d["lavadora"],
        C("", UL(["To wash and dry, choose one of the programmes in blue.", "To wash only, choose one of the programmes in grey.", "Put the detergent in the drawer.", "For good drying results, don't go over 4 kg of laundry: the air needs room to circulate."]))),
     "micro": ("Microwave", "Siemens",
        C("How to use it", P("Choose the power, slide your finger along the bar to set the time and press START. STOP stops it.")) +
        C("Which power to use", UL(["90: defrost delicate food.", "180: defrost and carry on cooking.", "360: meat, fish or warming delicate food.", "600: heat and cook.", "900: heat liquids."]))),
     "lavavajillas": ("Dishwasher", "Siemens",
        C("", OL(["Open the door.", "Press the power button on the right.", "Add a tablet (you'll find them in the cleaning products drawer).", "Choose the programme on the panel.", "Press START.", "Close the door and it will start on its own."])) +
        AV("On the day you leave", "Run a 60 ºC programme so the dishes are left clean.") +
        NOTE("Don't worry if the rinse aid warning comes on: the tablet already has it.")),
     "cafetera": ("Coffee machine", "Nespresso Vertuo",
        C("", OL(["Switch it on. The light blinks while it heats up and stays on when it's ready.", "Fill the water tank and put it back.", "Open the lid and put in a Vertuo capsule with the dome facing down.", "Close it by turning the lever to the left and put a cup underneath.", "Press the button.", "When it's done, open the lid to eject the capsule."])) +
        C("Capsules", P("We leave you a few to start with. If you run out, you can buy them at the official Nespresso shop in Andorra or ask us (€0.52 per capsule)."))),
     "hervidor": ("Kettle", "Smeg",
        C("", OL(["Lift the kettle off the base.", "Open the lid with the button on top.", "Fill it with water up to MAX and close it properly.", "Put it back on the base.", "Press the lever down to switch it on. It turns off by itself once the water boils."])) +
        NOTE("Water only (no milk), never switch it on empty and don't put it in water.")),
     "tostadora": ("Toaster", "Smeg",
        C("", OL(["Plug it in and put the bread in the slots.", "Choose how toasted (1 to 6) or a programme: reheat, defrost or bagel.", "Push the lever down. The bread pops up when it's done.", "Press Stop if you want to cancel."])) +
        NOTE("Bread only, no metal objects. Unplug it before cleaning.")),
     "batidora": ("Blender", "Smeg",
        C("", OL(["Put the jug on the base.", "Add the ingredients (1.5 l max).", "Close it with the lid and the measuring cup.", "Plug it in: the red light means it's ready.", "Choose a speed or programme, or use PULSE.", "Press START. When you're done, press STOP, turn the dial to 0 and unplug it."]))),
     "exprimidor": ("Juicer", "Smeg",
        C("", OL(["Cut the fruit in half.", "Put the juicer on a stable, dry surface.", "Open the spout and put a glass underneath.", "Press the fruit onto the cone and it starts.", "When you're done, lift the fruit and close the spout so it doesn't drip."]))),
     "tv": ("Smart TV", "Netflix, YouTube…",
        C("", P("It has apps like Netflix, Prime Video, YouTube and Samsung TV Plus. Use your own account for the streaming apps; for YouTube you can use guest mode. You can control it with the smart remote or by voice.")) +
        AV("Before you leave", "Remember to log out of your accounts.")),
     "salida": ("Check-out", "By 11:00",
        CHK([("Take the rubbish out", "To the bins at the car park entrance."),
             ("Don't leave food or dirty dishes", "Run the dishwasher at 60 ºC."),
             ("Check the apartment and wardrobes", "We can't be responsible for anything left behind."),
             ("Leave the parking remote inside", "If it gets lost, the replacement costs €150.")]) +
        NOTE("If you're leaving earlier than planned, just let us know, it helps us get organised. Thanks! 😊")),
     "normas": ("House rules", "For everyone",
        C("", UL(["No smoking.", "No pets.", "No parties or events.", "Please keep noise down between 23:00 and 8:00.", "Don't go over the number of guests in your booking."])) +
        NOTE("Breaking the rules or causing damage will be charged to the deposit. If noise outside these hours bothers you, you can call the police (110).")),
     "limpieza": ("Extra cleaning", "If you need it",
        C("", P("Your stay includes cleaning before you arrive. As this is a holiday rental, there's no daily cleaning.", "If you'd like an extra clean (fresh sheets and towels, general cleaning), message us on WhatsApp and we'll tell you the price, availability and times."))),
     "telefonos": ("Useful numbers", "Emergencies and taxi",
        C("", TAB([("Emergencies", "112"), ("Police", "110"), ("Fire brigade", "118"), ("Doctors", "116"), ("Information", "111"), ("Andorra Taxi", "+376 696 600"), ("Aida & Edu (WhatsApp)", f'<a href="{WA}">+376 662 217</a>')])) +
        C("Getting around", P("If you need a private transfer, just message us.", "Handy apps: CityXerpa (food delivery) and Moovit (buses)."))),
     "recomendaciones": ("Recommendations", "Eat and explore",
        C("Restaurants", UL(["<b>La Ovella Negra</b> (+376 388 702): a lovely mountain restaurant, perfect after a walk in the Incles Valley.",
                             "<b>Lamont</b> (+376 322 373): for fondue, raclette and other mountain dishes.",
                             "<b>Manacor</b> (+376 342 859): great value and generous portions. Try the meat.",
                             "<b>KAO Soldeu</b> (+376 398 150): quality Chinese food in an elegant setting."]) + P("Best to book ahead.")) +
        C("Things to do", UL(["<b>Grandvalira</b>: one of the biggest ski resorts in the Pyrenees.", "<b>Caldea</b>: thermal spa with hot springs.", "<b>Naturland and MontMagic</b>: adventure parks, great with kids.", "<b>Tibetan bridge and Mirador del Quer</b>: stunning views.", "<b>Hiking</b>: Incles Valley, Tristaina Lakes and Engolasters Lake.", "<b>Avinguda Meritxell</b> (Andorra la Vella): for shopping."]))),
     "reclamaciones": ("Complaint form", "Official",
        C("", P(f'As required by Andorran law, you can access the official complaint form at {A("https://webapps.govern.ad/reclamacions/?id=en", "webapps.govern.ad/reclamacions")}.', "If anything isn't right, please message us first and we'll be happy to help."))),
    }
    return U, F


def fr(d):
    U = dict(sub="El Tarter · Votre arrivée et le guide de l'appartement",
             hello="Bonjour ! Vous trouverez ici tout ce qu'il faut pour arriver et vous sentir bien dans l'appartement. Touchez chaque bouton pour voir les détails.",
             help="Une question ? Écrivez-nous", back="Retour", bye="Profitez bien d'Andorre !",
             dudas=f'Pour toute question, écrivez-nous sur {A(WA, "WhatsApp")}.',
             groups=["Votre arrivée", "L'immeuble", "L'appartement", "Électroménager", "Informations"],
             addr=f"Camí Pont del Tarter 5, ISARD Home Residences, Bloc {d['bloque']}, Étage {d['planta']}, Porte {d['puerta']} · AD100 El Tarter")
    F = {
     "llegada": ("Comment arriver", "Adresse et horaires",
        HRS(("Arrivée", "à partir de"), ("Départ", "jusqu'à")) +
        C("Adresse", P(f"Camí Pont del Tarter 5<br>ISARD Home Residences<br>Bloc {d['bloque']} · Étage {d['planta']} · Porte {d['puerta']}<br>AD100 El Tarter") + BTN(MAPS, "Ouvrir dans Google Maps")) +
        C("À votre arrivée", OL([f"Ouvrez la porte de la rue avec le code <b>{PORTAL}</b>.",
                                 "Entrez dans l'appartement avec le code de la serrure que nous vous envoyons dans vos instructions d'arrivée (il se termine par <b>#</b>).",
                                 "La télécommande du parking se trouve dans l'appartement."])) +
        C("Regardez la vidéo avant d'arriver", P("Dans la vidéo d'arrivée, vous verrez l'entrée, le parking et comment tout fonctionne.") + BTN(d["video"], "Voir la vidéo") +
          P(f'{A(d["descarga"], "Télécharger la vidéo et le livret")} (pratique si vous n\'avez plus de réseau)'))),
     "codigos": ("Codes", "Rue, spa et casier", C("", TAB([("Porte de la rue", PORTAL), ("Appartement", '<span class="nc">Envoyé avec vos instructions d\'arrivée</span>'), ("Spa et local à skis", SPA), (f"Casier n° {d['taquilla']}", d["taq_codigo"])]))),
     "wifi": ("Wifi", "Réseau et mot de passe", C("", TAB([("Réseau", d["wifi"][0]), ("Mot de passe", d["wifi"][1])]))),
     "parking": ("Parking", f"Place n° {d['plaza']}",
        C("Votre place", P(f"Place n° {d['plaza']} (Bones Vacances). La télécommande du parking se trouve dans l'appartement.") +
          UL(["Garez-vous uniquement sur votre place.", "Ne bloquez pas les autres places et ne vous garez pas dans les passages, sur les rampes ou devant les portes.", "Garez la voiture bien au centre de la place."])) +
        C("Pour sortir", P("Vous pouvez sortir sans la télécommande : appuyez sur le bouton situé à gauche de la porte du parking (on vous le montre à la fin de la vidéo d'arrivée).")) +
        AV("En partant, laissez la télécommande dans l'appartement", "En cas de perte, le remplacement coûte 150 €.")),
     "spa": ("Spa et salle de sport", "Rez-de-chaussée, escalier C",
        C("Ce qu'il y a", P("Sauna, hammam, piscine intérieure, salle de sport, vestiaires et douches.", f"Horaires : de 8h00 à 22h00 · Code d'accès : <b>{SPA}</b>", "Au rez-de-chaussée, escalier C.")) +
        C("Avant d'entrer", UL(["Prenez une douche avant d'entrer.", "Le maillot de bain est obligatoire et le bonnet conseillé.", "Portez des tongs.", "Les enfants doivent toujours être accompagnés d'un adulte.", "Les animaux ne sont pas admis.", "Utilisez les poubelles et ne laissez rien derrière vous.", "N'entrez pas si vous suivez un traitement pour des plaies ou des problèmes de peau."])) +
        NOTE("Les installations de l'immeuble sont un extra gratuit et ne font pas partie de la réservation : nous ne pouvons donc pas garantir qu'elles soient toujours disponibles. Les enfants ne peuvent pas jouer sur les paliers, dans les couloirs ni au parking, ni prendre l'ascenseur seuls (toujours avec un adulte de plus de 12 ans).")),
     "ski": ("Local à skis", f"Casier n° {d['taquilla']}",
        C("Votre casier", P(f"Casier n° {d['taquilla']} · code <b>{d['taq_codigo']}</b>. Le local à skis s'ouvre avec le code <b>{SPA}</b>.") +
          UL(["Pour ouvrir : entrez le code et tournez vers la droite.", "Pour fermer : tournez vers la gauche et brouillez les chiffres pour que le code ne soit pas visible."])) +
        C("Direct aux pistes", P("Entrez et sortez toujours en chaussures de ski ou de snowboard par le local à skis, sur le côté de l'immeuble. À l'intérieur, une porte donne directement sur la rue et, au bout de la rue, vous trouverez l'accès à Grandvalira."))),
     "basura": ("Poubelles", "Entrée du parking", C("", P("Les conteneurs se trouvent à l'entrée du parking (on vous le montre dans la vidéo d'arrivée). Merci de bien trier vos déchets et de respecter les règles de recyclage de l'immeuble !"))),
     "calefaccion": ("Chauffage", "Chauffage au sol",
        C("Chauffage au sol", P("La température est programmée à environ 21 ºC. C'est un système lent : un changement peut mettre plusieurs heures à se faire sentir.", "Si vous voulez plus ou moins de chaleur, écrivez-nous sur WhatsApp et nous la réglons à distance. Il est éteint en été.")) +
        C("Radiateur de la salle de bain", P("Il fonctionne avec le thermostat de la salle de bain, il ne se règle donc pas séparément. Vous pouvez y suspendre vos serviettes."))),
     "ventilador": ("Ventilateur de plafond", "Salon et chambre",
        C("", P("Le panneau de commande est sur le mur du salon ou de la chambre où se trouve le ventilateur.") + UL(["Pour l'allumer, choisissez une vitesse : 1 est la plus basse et 6 la plus haute.", "Pour l'éteindre, appuyez sur le bouton d'arrêt."]))),
     "pufs": ("Poufs lits", "Lits pour enfants",
        C("", P("Les poufs se transforment en lits simples, uniquement pour les enfants. Les draps et les couettes sont dans un paquet, dans l'armoire de la chambre principale.") +
          OL(["Retirez la housse.", "Ouvrez le pouf et sortez le matelas plié.", "Dépliez la structure en tirant sur les côtés.", "Étalez complètement le matelas."]))),
     "cocina": ("Cuisine", "Produits et tiroirs",
        C("Produits d'accueil", P("Vous trouverez quelques produits de base pour le ménage et la cuisine.")) +
        AV("Pensez au sel et à l'huile si vous cuisinez", "D'après la réglementation du ministère de la Santé d'Andorre, nous ne pouvons pas laisser d'aliments dans l'appartement entre deux séjours (ni sel ni huile).") +
        C("Les tiroirs", P("Ils s'ouvrent d'un simple clic. Pour les fermer :") + OL(["Poussez le tiroir par le milieu.", "Avec un peu de fermeté, sans le claquer.", "Lâchez-le, il se fermera tout seul, en douceur."]) + P("On vous le montre dans la vidéo d'arrivée."))),
     "placa": ("Plaque à induction", "Siemens",
        C("", P("Elle ne fonctionne qu'avec une casserole ou une poêle compatible induction posée dessus : sinon, elle ne s'allume pas.") +
          OL(["Allumez la plaque avec le bouton ON/OFF.", "Posez la casserole ou la poêle sur la zone.", "Touchez le symbole de la zone que vous voulez utiliser.", "Faites glisser le doigt sur l'échelle pour choisir la puissance, de 1 (minimum) à 9 (maximum).", "Pour éteindre une zone, faites glisser jusqu'à 0.", "Appuyez à nouveau sur ON/OFF pour tout éteindre."]) +
          P("La zone de gauche se règle avec le panneau de gauche et celle de droite avec celui de droite."))),
     "horno": ("Four", "Siemens",
        C("", OL(["Tournez le bouton de gauche pour choisir le mode de cuisson.", "Tournez le bouton de droite pour choisir la température. Le voyant reste allumé pendant qu'il chauffe.", "S'il faut préchauffer, attendez que le voyant s'éteigne.", "Utilisez toujours des plats allant au four.", "À la fin, remettez les deux boutons sur 0. Le ventilateur peut continuer quelques minutes pour refroidir le four."]) +
          P("Appuyez sur les boutons pour les faire sortir ou les rentrer."))),
     "lavadora": ("Lave-linge séchant", d["lavadora"],
        C("", UL(["Pour laver et sécher, choisissez un des programmes en bleu.", "Pour laver seulement, choisissez un des programmes en gris.", "Mettez la lessive dans le bac.", "Pour bien sécher, ne dépassez pas 4 kg de linge : l'air a besoin de circuler."]))),
     "micro": ("Micro-ondes", "Siemens",
        C("Comment l'utiliser", P("Choisissez la puissance, faites glisser le doigt sur la barre pour régler le temps et appuyez sur START. STOP l'arrête.")) +
        C("Quelle puissance choisir", UL(["90 : décongeler des aliments délicats.", "180 : décongeler puis continuer la cuisson.", "360 : viande, poisson ou réchauffer des aliments délicats.", "600 : réchauffer et cuire.", "900 : réchauffer des liquides."]))),
     "lavavajillas": ("Lave-vaisselle", "Siemens",
        C("", OL(["Ouvrez la porte.", "Appuyez sur le bouton marche, à droite.", "Mettez une pastille (elles sont dans le tiroir des produits ménagers).", "Choisissez le programme sur le panneau.", "Appuyez sur START.", "Fermez la porte, il démarrera tout seul."])) +
        AV("Le jour de votre départ", "Lancez un programme à 60 ºC pour laisser la vaisselle propre.") +
        NOTE("Si le voyant du liquide de rinçage s'allume, pas d'inquiétude : la pastille en contient déjà.")),
     "cafetera": ("Machine à café", "Nespresso Vertuo",
        C("", OL(["Allumez-la. Le voyant clignote pendant qu'elle chauffe et reste fixe quand elle est prête.", "Remplissez le réservoir d'eau et remettez-le en place.", "Ouvrez le couvercle et mettez une capsule Vertuo, partie bombée vers le bas.", "Fermez en tournant le levier vers la gauche et placez une tasse.", "Appuyez sur le bouton.", "À la fin, ouvrez le couvercle pour éjecter la capsule."])) +
        C("Capsules", P("Nous vous en laissons quelques-unes. Si vous n'en avez plus, vous pouvez en acheter à la boutique officielle Nespresso d'Andorre ou nous en demander (0,52 € la capsule)."))),
     "hervidor": ("Bouilloire", "Smeg",
        C("", OL(["Soulevez la bouilloire de son socle.", "Ouvrez le couvercle avec le bouton du haut.", "Remplissez d'eau jusqu'à MAX et refermez bien.", "Reposez-la sur le socle.", "Abaissez le levier pour l'allumer. Elle s'éteint toute seule quand l'eau bout."])) +
        NOTE("Uniquement de l'eau (pas de lait), jamais à vide et sans la plonger dans l'eau.")),
     "tostadora": ("Grille-pain", "Smeg",
        C("", OL(["Branchez-le et mettez le pain dans les fentes.", "Choisissez le niveau (1 à 6) ou un programme : réchauffer, décongeler ou bagel.", "Abaissez le levier. Le pain remonte tout seul à la fin.", "Appuyez sur Stop pour l'arrêter avant."])) +
        NOTE("Uniquement pour le pain, aucun objet en métal. Débranchez-le avant de le nettoyer.")),
     "batidora": ("Blender", "Smeg",
        C("", OL(["Posez le bol sur le socle.", "Ajoutez les ingrédients (1,5 l maximum).", "Fermez avec le couvercle et le gobelet doseur.", "Branchez-le : le voyant rouge indique qu'il est prêt.", "Choisissez une vitesse ou un programme, ou utilisez PULSE.", "Appuyez sur START. À la fin, STOP, le bouton sur 0, puis débranchez."]))),
     "exprimidor": ("Presse-agrumes", "Smeg",
        C("", OL(["Coupez le fruit en deux.", "Posez l'appareil sur une surface stable et sèche.", "Ouvrez le bec verseur et placez un verre dessous.", "Appuyez le fruit sur le cône et il se met en marche.", "À la fin, soulevez le fruit et relevez le bec pour éviter les gouttes."]))),
     "tv": ("Smart TV", "Netflix, YouTube…",
        C("", P("Elle propose des applis comme Netflix, Prime Video, YouTube et Samsung TV Plus. Pour les plateformes, connectez-vous avec votre propre compte ; pour YouTube, vous pouvez utiliser le mode invité. Elle se commande avec la télécommande intelligente ou à la voix.")) +
        AV("Avant de partir", "Pensez à vous déconnecter de vos comptes.")),
     "salida": ("Départ", "Avant 11h00",
        CHK([("Sortez les poubelles", "Dans les conteneurs à l'entrée du parking."),
             ("Ne laissez ni nourriture ni vaisselle sale", "Lancez le lave-vaisselle à 60 ºC."),
             ("Vérifiez l'appartement et les armoires", "Nous ne sommes pas responsables des objets oubliés."),
             ("Laissez la télécommande du parking à l'intérieur", "En cas de perte, le remplacement coûte 150 €.")]) +
        NOTE("Si vous partez plus tôt que prévu, prévenez-nous, ça nous aide à nous organiser. Merci ! 😊")),
     "normas": ("Règlement intérieur", "Pour tous",
        C("", UL(["Interdit de fumer.", "Animaux non admis.", "Pas de fêtes ni d'événements.", "Faites le moins de bruit possible entre 23h00 et 8h00.", "Ne dépassez pas le nombre de personnes prévu dans la réservation."])) +
        NOTE("En cas de non-respect du règlement ou de dégâts, le montant sera retenu sur la caution. Si le bruit vous dérange en dehors de ces horaires, vous pouvez appeler la police (110).")),
     "limpieza": ("Ménage supplémentaire", "Si besoin",
        C("", P("Le séjour comprend le ménage avant votre arrivée. Comme il s'agit d'une location de vacances, il n'y a pas de ménage quotidien.", "Si vous souhaitez un ménage en plus (changement des draps et des serviettes, ménage général), écrivez-nous sur WhatsApp et nous vous indiquerons le prix, les disponibilités et l'horaire."))),
     "telefonos": ("Numéros utiles", "Urgences et taxi",
        C("", TAB([("Urgences", "112"), ("Police", "110"), ("Pompiers", "118"), ("Médecins", "116"), ("Renseignements", "111"), ("Andorra Taxi", "+376 696 600"), ("Aida et Edu (WhatsApp)", f'<a href="{WA}">+376 662 217</a>')])) +
        C("Pour vous déplacer", P("Si vous avez besoin d'un transfert privé, écrivez-nous.", "Applis utiles : CityXerpa (livraison de repas) et Moovit (bus)."))),
     "recomendaciones": ("Nos conseils", "Manger et découvrir",
        C("Restaurants", UL(["<b>La Ovella Negra</b> (+376 388 702) : un très joli restaurant de montagne, idéal après une balade dans la vallée d'Incles.",
                             "<b>Lamont</b> (+376 322 373) : pour une fondue, une raclette ou d'autres plats de montagne.",
                             "<b>Manacor</b> (+376 342 859) : bon rapport qualité-prix et portions généreuses. Goûtez les viandes.",
                             "<b>KAO Soldeu</b> (+376 398 150) : cuisine chinoise de qualité dans un cadre élégant."]) + P("Mieux vaut réserver à l'avance.")) +
        C("Que faire", UL(["<b>Grandvalira</b> : l'un des plus grands domaines skiables des Pyrénées.", "<b>Caldea</b> : spa thermal aux eaux chaudes.", "<b>Naturland et MontMagic</b> : parcs d'aventure, parfaits avec des enfants.", "<b>Pont tibétain et Mirador del Quer</b> : des vues magnifiques.", "<b>Randonnée</b> : vallée d'Incles, lacs de Tristaina et lac d'Engolasters.", "<b>Avinguda Meritxell</b> (Andorre-la-Vieille) : pour le shopping."]))),
     "reclamaciones": ("Feuille de réclamation", "Officielle",
        C("", P(f'Comme l\'exige la loi en Andorre, vous avez accès à la feuille de réclamation officielle sur {A("https://webapps.govern.ad/reclamacions/?id=fr", "webapps.govern.ad/reclamacions")}.', "Si quelque chose ne va pas, écrivez-nous d'abord, nous serons ravis de vous aider."))),
    }
    return U, F


def pt(d):
    U = dict(sub="El Tarter · A tua chegada e o guia do apartamento",
             hello="Olá! Aqui tens tudo o que precisas para chegar e te sentires em casa no apartamento. Toca em cada botão para ver os detalhes.",
             help="Alguma dúvida? Escreve-nos", back="Voltar", bye="Aproveita bem Andorra!",
             dudas=f'Se tiveres alguma dúvida, escreve-nos pelo {A(WA, "WhatsApp")}.',
             groups=["A tua chegada", "O edifício", "O apartamento", "Eletrodomésticos", "Informações"],
             addr=f"Camí Pont del Tarter 5, ISARD Home Residences, Bloco {d['bloque']}, Piso {d['planta']}, Porta {d['puerta']} · AD100 El Tarter")
    F = {
     "llegada": ("Como chegar", "Morada e horário",
        HRS(("Entrada", "a partir das"), ("Saída", "até às")) +
        C("Morada", P(f"Camí Pont del Tarter 5<br>ISARD Home Residences<br>Bloco {d['bloque']} · Piso {d['planta']} · Porta {d['puerta']}<br>AD100 El Tarter") + BTN(MAPS, "Abrir no Google Maps")) +
        C("Quando chegares", OL([f"Abre a porta da rua com o código <b>{PORTAL}</b>.",
                                 "Entra no apartamento com o código da fechadura que te enviamos nas instruções de check-in (termina em <b>#</b>).",
                                 "O comando da garagem está dentro do apartamento."])) +
        C("Vê o vídeo antes de chegar", P("No vídeo do check-in vês a entrada, a garagem e como funciona tudo.") + BTN(d["video"], "Ver o vídeo") +
          P(f'{A(d["descarga"], "Descarregar o vídeo e o guia")} (útil se ficares sem internet)'))),
     "codigos": ("Códigos", "Rua, spa e cacifo", C("", TAB([("Porta da rua", PORTAL), ("Apartamento", '<span class="nc">Enviado nas instruções de check-in</span>'), ("Spa e sala de esquis", SPA), (f"Cacifo n.º {d['taquilla']}", d["taq_codigo"])]))),
     "wifi": ("Wi-Fi", "Rede e palavra-passe", C("", TAB([("Rede", d["wifi"][0]), ("Palavra-passe", d["wifi"][1])]))),
     "parking": ("Garagem", f"Lugar n.º {d['plaza']}",
        C("O teu lugar", P(f"Lugar n.º {d['plaza']} (Bones Vacances). O comando da garagem está dentro do apartamento.") +
          UL(["Estaciona só no teu lugar.", "Não bloqueies outros lugares nem estaciones em zonas de passagem, rampas ou em frente a portas.", "Deixa o carro centrado no lugar."])) +
        C("Para sair", P("Podes sair sem o comando: carrega no botão que está do lado esquerdo da porta da garagem (mostramos no fim do vídeo do check-in).")) +
        AV("Quando saíres, deixa o comando dentro do apartamento", "Em caso de perda, a substituição custa 150 €.")),
     "spa": ("Spa e ginásio", "Rés-do-chão, escada C",
        C("O que há", P("Sauna, banho turco, piscina interior, ginásio, balneários e duches.", f"Horário: das 8:00 às 22:00 · Código de acesso: <b>{SPA}</b>", "Ficam no rés-do-chão, escada C.")) +
        C("Antes de entrar", UL(["Toma um duche antes de entrar.", "O fato de banho é obrigatório e a touca recomendável.", "Usa chinelos.", "As crianças sempre acompanhadas por um adulto.", "Não são permitidos animais.", "Usa os caixotes do lixo e não deixes nada.", "Não entres se estiveres a fazer tratamento a feridas ou problemas de pele."])) +
        NOTE("As instalações do edifício são um extra gratuito e não fazem parte da reserva, por isso não podemos garantir que estejam sempre disponíveis. As crianças não podem brincar nos patamares, corredores ou garagens, nem andar sozinhas no elevador (sempre com um adulto, maior de 12 anos).")),
     "ski": ("Sala de esquis", f"Cacifo n.º {d['taquilla']}",
        C("O teu cacifo", P(f"Cacifo n.º {d['taquilla']} · código <b>{d['taq_codigo']}</b>. A sala de esquis abre com o código <b>{SPA}</b>.") +
          UL(["Para abrir: marca o código e roda para a direita.", "Para fechar: roda para a esquerda e mexe nos números para o código não ficar à vista."])) +
        C("Direto às pistas", P("Entra e sai com as botas de esqui ou snowboard sempre pela sala de esquis, na lateral do edifício. Lá dentro há uma porta que dá para a rua e, ao fundo da rua, tens o acesso a Grandvalira."))),
     "basura": ("Lixo", "Entrada da garagem", C("", P("Os contentores estão na entrada da garagem (mostramos no vídeo do check-in). Separa bem o lixo e respeita as regras de reciclagem do edifício. Obrigado!"))),
     "calefaccion": ("Aquecimento", "Piso radiante",
        C("Piso radiante", P("A temperatura está programada para cerca de 21 ºC. É um sistema lento: qualquer mudança pode demorar várias horas a notar-se.", "Se quiseres mais ou menos calor, escreve-nos pelo WhatsApp e mudamos à distância. No verão está desligado.")) +
        C("Radiador da casa de banho", P("Funciona em conjunto com o termóstato da casa de banho, por isso não se regula à parte. Podes pendurar as toalhas nele."))),
     "ventilador": ("Ventoinha de teto", "Sala e quarto",
        C("", P("O painel está na parede da sala ou do quarto onde está a ventoinha.") + UL(["Para ligar, escolhe uma velocidade: 1 é a mais baixa e 6 a mais alta.", "Para desligar, carrega no botão de desligar."]))),
     "pufs": ("Pufes cama", "Camas para crianças",
        C("", P("Os pufes transformam-se em camas individuais, só para crianças. Os lençóis e os edredões estão num pacote dentro do roupeiro do quarto principal.") +
          OL(["Tira a capa.", "Abre o pufe e tira o colchão dobrado.", "Abre a estrutura puxando para os lados.", "Estica bem o colchão."]))),
     "cocina": ("Cozinha", "Produtos e gavetas",
        C("Produtos de cortesia", P("Tens alguns produtos básicos de limpeza e de cozinha.")) +
        AV("Traz sal e azeite se fores cozinhar", "Por norma do Departamento de Saúde de Andorra, não podemos deixar alimentos no apartamento entre estadias (nem sal nem azeite).") +
        C("As gavetas", P("Abrem com um clique. Para as fechar:") + OL(["Empurra a gaveta pelo meio.", "Com alguma firmeza, sem bater.", "Larga-a e fecha-se sozinha, devagarinho."]) + P("Mostramos no vídeo do check-in."))),
     "placa": ("Placa de indução", "Siemens",
        C("", P("Só funciona com um tacho ou frigideira próprios para indução em cima: sem isso, não liga.") +
          OL(["Liga a placa no botão ON/OFF.", "Põe o tacho ou a frigideira na zona.", "Toca no símbolo da zona que queres usar.", "Desliza o dedo pela escala para escolher o calor, de 1 (mínimo) a 9 (máximo).", "Para desligar uma zona, desliza até ao 0.", "Carrega outra vez em ON/OFF para desligar tudo."]) +
          P("A zona da esquerda controla-se no painel da esquerda e a da direita no da direita."))),
     "horno": ("Forno", "Siemens",
        C("", OL(["Roda o botão da esquerda para escolher o modo de cozedura.", "Roda o botão da direita para escolher a temperatura. A luz acende enquanto aquece.", "Se for preciso pré-aquecer, espera que a luz se apague.", "Usa sempre recipientes próprios para forno.", "No fim, põe os dois botões no 0. A ventoinha pode continuar uns minutos para arrefecer o forno."]) +
          P("Os botões escondem-se e saem quando carregas neles."))),
     "lavadora": ("Máquina de lavar e secar", d["lavadora"],
        C("", UL(["Para lavar e secar, escolhe um dos programas a azul.", "Só para lavar, escolhe um dos programas a cinzento.", "Põe o detergente na gaveta.", "Para secar bem, não passes de 4 kg de roupa: o ar precisa de espaço para circular."]))),
     "micro": ("Micro-ondas", "Siemens",
        C("Como usar", P("Escolhe a potência, desliza o dedo pela barra para pôr o tempo e carrega em START. STOP para.")) +
        C("Que potência usar", UL(["90: descongelar alimentos delicados.", "180: descongelar e continuar a cozinhar.", "360: carne, peixe ou aquecer alimentos delicados.", "600: aquecer e cozinhar.", "900: aquecer líquidos."]))),
     "lavavajillas": ("Máquina de lavar loiça", "Siemens",
        C("", OL(["Abre a porta.", "Carrega no botão de ligar, à direita.", "Põe uma pastilha (estão na gaveta dos produtos de limpeza).", "Escolhe o programa no painel.", "Carrega em START.", "Fecha a porta e começa sozinha."])) +
        AV("No dia em que saíres", "Põe um programa a 60 ºC para deixar a loiça limpa.") +
        NOTE("Se aparecer o aviso de falta de abrilhantador, não te preocupes: a pastilha já tem.")),
     "cafetera": ("Máquina de café", "Nespresso Vertuo",
        C("", OL(["Liga-a. A luz pisca enquanto aquece e fica fixa quando está pronta.", "Enche o depósito de água e volta a pô-lo no sítio.", "Abre a tampa e põe uma cápsula Vertuo com a parte redonda para baixo.", "Fecha rodando a alavanca para a esquerda e põe uma chávena.", "Carrega no botão.", "No fim, abre a tampa para a cápsula sair."])) +
        C("Cápsulas", P("Deixamos-te algumas de cortesia. Se acabarem, podes comprá-las na loja oficial da Nespresso em Andorra ou pedir-nos (0,52 € cada cápsula)."))),
     "hervidor": ("Chaleira", "Smeg",
        C("", OL(["Levanta a chaleira da base.", "Abre a tampa com o botão de cima.", "Enche de água até ao MAX e fecha bem.", "Volta a pô-la na base.", "Baixa a alavanca para ligar. Desliga-se sozinha quando a água ferve."])) +
        NOTE("Só água (nada de leite), nunca vazia e sem a meter dentro de água.")),
     "tostadora": ("Torradeira", "Smeg",
        C("", OL(["Liga-a à tomada e põe o pão nas ranhuras.", "Escolhe o nível (1 a 6) ou um programa: reaquecer, descongelar ou bagel.", "Baixa a alavanca. O pão salta sozinho no fim.", "Carrega em Stop se quiseres parar antes."])) +
        NOTE("Só para pão, sem objetos de metal. Desliga da tomada antes de limpar.")),
     "batidora": ("Liquidificadora", "Smeg",
        C("", OL(["Põe o copo na base.", "Junta os ingredientes (máximo 1,5 l).", "Fecha com a tampa e o copo medidor.", "Liga à tomada: a luz vermelha indica que está pronta.", "Escolhe a velocidade ou um programa, ou usa PULSE.", "Carrega em START. No fim, STOP, o botão no 0 e desliga da tomada."]))),
     "exprimidor": ("Espremedor", "Smeg",
        C("", OL(["Corta a fruta ao meio.", "Põe o espremedor numa superfície estável e seca.", "Abre o bico e põe um copo por baixo.", "Pressiona a fruta no cone e começa a funcionar.", "No fim, levanta a fruta e fecha o bico para não pingar."]))),
     "tv": ("Smart TV", "Netflix, YouTube…",
        C("", P("Tem aplicações como Netflix, Prime Video, YouTube e Samsung TV Plus. Nas plataformas, entra com a tua própria conta; no YouTube podes usar o modo convidado. Controla-se com o comando inteligente ou por voz.")) +
        AV("Antes de saíres", "Lembra-te de terminar a sessão das tuas contas.")),
     "salida": ("Saída", "Até às 11:00",
        CHK([("Leva o lixo", "Aos contentores da entrada da garagem."),
             ("Não deixes comida nem loiça suja", "Põe a máquina da loiça a 60 ºC."),
             ("Revê o apartamento e os roupeiros", "Não nos responsabilizamos pelo que ficar esquecido."),
             ("Deixa o comando da garagem lá dentro", "Em caso de perda, a substituição custa 150 €.")]) +
        NOTE("Se saíres mais cedo do que o previsto, avisa-nos, assim organizamo-nos melhor. Obrigado! 😊")),
     "normas": ("Regras da casa", "Para todos",
        C("", UL(["Não é permitido fumar.", "Não são permitidos animais.", "Não são permitidas festas nem eventos.", "Faz o menor barulho possível entre as 23:00 e as 8:00.", "Não ultrapasses o número de pessoas da reserva."])) +
        NOTE("Se as regras não forem cumpridas ou houver danos, será descontado da caução. Se o barulho te incomodar fora de horas, podes avisar a polícia (110).")),
     "limpieza": ("Limpeza extra", "Se precisares",
        C("", P("A estadia inclui a limpeza antes da tua chegada. Como é um alojamento turístico, não há limpeza diária.", "Se quiseres uma limpeza extra (mudança de lençóis e toalhas, limpeza geral), escreve-nos pelo WhatsApp e dizemos-te o preço, a disponibilidade e o horário."))),
     "telefonos": ("Telefones úteis", "Emergências e táxi",
        C("", TAB([("Emergências", "112"), ("Polícia", "110"), ("Bombeiros", "118"), ("Médicos", "116"), ("Informações", "111"), ("Andorra Taxi", "+376 696 600"), ("Aida e Edu (WhatsApp)", f'<a href="{WA}">+376 662 217</a>')])) +
        C("Para te deslocares", P("Se precisares de um transfer privado, escreve-nos.", "Apps úteis: CityXerpa (entrega de comida) e Moovit (autocarros)."))),
     "recomendaciones": ("Sugestões", "Comer e descobrir",
        C("Restaurantes", UL(["<b>La Ovella Negra</b> (+376 388 702): um restaurante de montanha lindíssimo, ideal depois de um passeio pelo Vale de Incles.",
                              "<b>Lamont</b> (+376 322 373): para uma fondue, raclette ou outros pratos de montanha.",
                              "<b>Manacor</b> (+376 342 859): boa relação qualidade-preço e doses generosas. Prova as carnes.",
                              "<b>KAO Soldeu</b> (+376 398 150): cozinha chinesa de qualidade num ambiente elegante."]) + P("É melhor reservar com antecedência.")) +
        C("O que fazer", UL(["<b>Grandvalira</b>: uma das maiores estâncias de esqui dos Pirenéus.", "<b>Caldea</b>: spa termal com águas termais.", "<b>Naturland e MontMagic</b>: parques de aventura, ideais com crianças.", "<b>Ponte tibetana e Mirador del Quer</b>: vistas impressionantes.", "<b>Caminhadas</b>: Vale de Incles, Lagos de Tristaina e Lago de Engolasters.", "<b>Avinguda Meritxell</b> (Andorra la Vella): para ir às compras."]))),
     "reclamaciones": ("Livro de reclamações", "Oficial",
        C("", P(f'Como exige a lei em Andorra, tens acesso ao livro de reclamações oficial em {A("https://webapps.govern.ad/reclamacions/?id=es", "webapps.govern.ad/reclamacions")}.', "Se alguma coisa não estiver bem, escreve-nos primeiro, que ajudamos com todo o gosto."))),
    }
    return U, F


IDIOMAS = [("ca", "Català", ca), ("es", "Español", es), ("en", "English", en), ("fr", "Français", fr), ("pt", "Português", pt)]
GRUPOS = lambda d: [["llegada", "codigos", "wifi", "parking"], ["spa", "ski", "basura"], d["apartamento"], d["electro"],
                    ["salida", "normas", "limpieza", "telefonos", "recomendaciones", "reclamaciones"]]


def generar(clave, d):
    datos = {}
    for code, _, fn in IDIOMAS:
        U, F = fn(dict(d, wifi=d["wifi"] or ("", "")))
        variantes.aplicar(code, d, F, dict(C=C, P=P, UL=UL, OL=OL, AV=AV, NOTE=NOTE))
        if d["video"] == "@@NOVIDEO@@":  # sin vídeo todavía: fuera la tarjeta del vídeo
            t, sb, b = F["llegada"]
            F["llegada"] = (t, sb, re.sub(r'<div class="card"><h3>[^<]*</h3><p>[^<]*</p><p class="bt"><a class="btn" href="@@NOVIDEO@@".*?</div>', "", b))
            assert "@@NOVIDEO@@" not in F["llegada"][2]
        if d["wifi"] is None:
            F.pop("wifi")
        datos[code] = dict(
            ui={k: v for k, v in U.items() if k != "groups"},
            groups=[[U["groups"][i], [k for k in ks if k in F]] for i, ks in enumerate(GRUPOS(d)) if any(k in F for k in ks)],
            f={k: dict(i=ICON[k], t=t, s=s, b=b) for k, (t, s, b) in F.items()},
        )
    pagina = (PLANTILLA
              .replace("@@NOMBRE@@", html.escape(d["nombre"]))
              .replace("@@LOGO@@", "data:image/png;base64," + base64.b64encode((pathlib.Path(__file__).parent / "logo.png").read_bytes()).decode())
              .replace("@@HUT@@", d["hut"])
              .replace("@@CLAVE@@", clave)
              .replace("@@LANGS@@", json.dumps([[c, n] for c, n, _ in IDIOMAS], ensure_ascii=False))
              .replace("@@DATOS@@", json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")))
    destino = RAIZ / f"isard-{clave}"
    destino.mkdir(exist_ok=True)
    (destino / "index.html").write_text(pagina, encoding="utf-8")
    print("escrito", destino / "index.html", len(pagina), "bytes")


if __name__ == "__main__":
    for k, d in PISOS.items():
        generar(k, d)
