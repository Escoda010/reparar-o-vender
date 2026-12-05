"""Infografias "que hacer segun el codigo" para las guias de caldera por marca.

Genera assets/img/caldera-<marca>-codigos.svg (1200 px de ancho, alto variable).
Los codigos y las acciones salen de los manuales citados en cada guia: si cambias
una guia, cambia tambien su entrada aqui y vuelve a ejecutar:

    python _fuente/diagramas_caldera.py
"""
import os
from xml.sax.saxutils import escape

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALIDA = os.path.join(RAIZ, "assets", "img")

VERDE, AMBAR, ROJO = "#1f7a3f", "#9a6416", "#b42318"
TINTA, GRIS, LINEA, MARCA = "#14181f", "#5f6675", "#dde1e7", "#b8285a"
FUENTE = "Arial, Helvetica, sans-serif"

DIAGRAMAS = {
    "hermann": {
        "titulo": "Caldera Hermann bloqueada: qué hacer según el código",
        "fuente": "Fuente: manuales de la Hermann Micraplus Condens (usuario e instalación)",
        "columnas": [
            ("Lo puedes resolver tú", VERDE, [
                ("F.22", "Falta de agua: rellena el circuito. Si baja a menudo, avisa al instalador."),
            ]),
            ("Rearma, con límite", AMBAR, [
                ("F.28", "No enciende tras 5 intentos. Mira que la llave del gas esté abierta y pulsa la tecla de averías."),
                ("Límite", "Si sigue tras 3 intentos manuales, técnico."),
            ]),
            ("Llama al técnico", ROJO, [
                ("F.20", "Sobrecalentamiento"),
                ("F.27", "Error en la detección de llama"),
                ("F.29", "Pérdida de llama"),
                ("F.32", "Ventilador"),
                ("F.75", "Sensor de presión"),
                ("F.83", "No sube la temperatura al encender"),
            ]),
        ],
    },
    "junkers": {
        "titulo": "Caldera Junkers con avería: qué hacer según el código",
        "fuente": "Fuente: manuales de usuario Cerapur y manual técnico Cerapur Smart ZWB 28-3C",
        "columnas": [
            ("Lo puedes resolver tú", VERDE, [
                ("Presión", "Normal entre 1 y 2 bar. Si está por debajo, rellena con la llave de llenado."),
            ]),
            ("Rearma, con límite", AMBAR, [
                ("EA", "No detecta llama al encender. Comprueba que la llave del gas esté abierta y pulsa reset."),
                ("E9", "Sobrecalentamiento. Revisa la presión, rellena si falta y pulsa reset 3 s."),
                ("Límite", "Si vuelve, servicio técnico."),
            ]),
            ("Llama al técnico", ROJO, [
                ("C6", "El ventilador no arranca"),
                ("E2", "Sensor de temperatura de primario"),
                ("A7", "Sensor de agua caliente"),
                ("F7", "Detecta llama con la caldera apagada"),
                ("d3", "Bloqueo por termostato o accesorio externo"),
            ]),
        ],
    },
    "vaillant": {
        "titulo": "Caldera Vaillant: qué hacer según el código",
        "fuente": "Fuente: manual de instalación ecoTEC exclusive (Vaillant España) y Vaillant UK",
        "columnas": [
            ("Lo puedes resolver tú", VERDE, [
                ("F.22", "Presión del agua baja: rellena hasta la presión de servicio (1-2 bar en la ecoTEC exclusive)."),
            ]),
            ("Comprueba y rearma", AMBAR, [
                ("F.28", "No hay llama al encender. Mira la llave del gas y si funcionan otros aparatos de gas."),
                ("F.29", "Se pierde la llama. Mira también el tubo de condensados por si se ha helado."),
            ]),
            ("Llama al técnico", ROJO, [
                ("F.20", "Limitador de temperatura de seguridad"),
                ("F.27", "Señal de llama con el quemador apagado"),
                ("F.32", "Velocidad del ventilador fuera de tolerancia"),
                ("F.75", "La presión no sube al arrancar la bomba"),
                ("F.83", "No sube la temperatura al encender"),
            ]),
        ],
    },
    "saunier-duval": {
        "titulo": "Caldera Saunier Duval: qué hacer según el código",
        "fuente": "Fuente: manuales Semia Condens, Duomax Condens y Thema Condens (Saunier Duval España)",
        "columnas": [
            ("Lo puedes resolver tú", VERDE, [
                ("F.22", "Falta de agua: rellena hasta 1-1,5 bar. Si baja a menudo, instalador."),
            ]),
            ("Rearma, con límite", AMBAR, [
                ("F.28", "Tres encendidos fallidos seguidos. Mira las llaves del gas y pulsa reset."),
                ("Reset", "Pulsa la tecla y espera cinco segundos. Si persiste, instalador."),
            ]),
            ("Llama al técnico", ROJO, [
                ("F.20", "Limitador de temperatura"),
                ("F.23", "Variación de temperatura excesiva"),
                ("F.24", "Aumento de temperatura demasiado rápido"),
                ("F.26", "Válvula de gas sin función"),
                ("F.27", "Detección de llama incorrecta"),
                ("F.29", "Fallos de encendido en funcionamiento"),
            ]),
        ],
    },
    "baxi": {
        "titulo": "Caldera Baxi bloqueada: qué hacer según el código",
        "fuente": "Fuente: manuales de usuario Baxi Platinum Compact ECO y Neodens Lite",
        "columnas": [
            ("Lo puedes resolver tú", VERDE, [
                ("E118", "Presión baja: rellena hasta 1-1,5 bar con la instalación fría."),
                ("H.02.07", "Lo mismo en las Baxi con códigos nuevos."),
            ]),
            ("Rearma, con límite", AMBAR, [
                ("E133", "Falta de encendido. Comprueba el gas y mantén pulsado el rearme 2 s."),
                ("Límite", "5 rearmes seguidos y la caldera se bloquea 15 minutos."),
            ]),
            ("Llama al técnico", ROJO, [
                ("E110", "Termostato de seguridad por sobretemperatura"),
                ("E117", "Presión demasiado alta (más de 2,7 bar)"),
                ("E125", "Falta de circulación"),
                ("E160", "Funcionamiento del ventilador"),
                ("Repetido", "Cualquier código que vuelva"),
            ]),
        ],
    },
}


def partir(texto, max_chars):
    lineas, actual = [], ""
    for palabra in texto.split():
        prueba = (actual + " " + palabra).strip()
        if len(prueba) > max_chars and actual:
            lineas.append(actual)
            actual = palabra
        else:
            actual = prueba
    if actual:
        lineas.append(actual)
    return lineas


def svg(d):
    ancho, margen, hueco = 1200, 40, 24
    col_w = (ancho - 2 * margen - 2 * hueco) // 3
    lineas_titulo = partir(d["titulo"], 56)
    y0 = 70 + 46 * (len(lineas_titulo) - 1) + 60
    cuerpo, alto_cols = [], 0
    for i, (cabecera, color, filas) in enumerate(d["columnas"]):
        x = margen + i * (col_w + hueco)
        y = y0
        cuerpo.append('<rect x="%d" y="%d" width="%d" height="56" fill="%s"/>' % (x, y, col_w, color))
        cuerpo.append('<text x="%d" y="%d" font-size="24" font-weight="700" fill="#fff">%s</text>'
                      % (x + 18, y + 37, escape(cabecera)))
        y += 56 + 26
        for codigo, texto in filas:
            cuerpo.append('<text x="%d" y="%d" font-size="30" font-weight="700" fill="%s">%s</text>'
                          % (x + 18, y + 26, color, escape(codigo)))
            y += 40
            for linea in partir(texto, 31):
                cuerpo.append('<text x="%d" y="%d" font-size="20" fill="%s">%s</text>'
                              % (x + 18, y + 18, TINTA, escape(linea)))
                y += 27
            y += 18
        alto_cols = max(alto_cols, y)
    alto = alto_cols + 90
    for i in range(3):
        x = margen + i * (col_w + hueco)
        cuerpo.insert(0, '<rect x="%d" y="%d" width="%d" height="%d" fill="#fff" stroke="%s" stroke-width="2"/>'
                      % (x, y0, col_w, alto_cols - y0, LINEA))
    titulo = "".join('<text x="%d" y="%d" font-size="38" font-weight="700" fill="%s">%s</text>'
                     % (margen, 70 + j * 46, TINTA, escape(t)) for j, t in enumerate(lineas_titulo))
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" width="{ancho}" height="{alto}" font-family="{fuente}" role="img" aria-label="{titulo_attr}">
<rect width="{ancho}" height="{alto}" fill="#f6f7f9"/>
<rect width="{ancho}" height="10" fill="{marca}"/>
{titulo}
{cuerpo}
<text x="{margen}" y="{pie_y}" font-size="18" fill="{gris}">{fuente_txt}</text>
<text x="{fin}" y="{pie_y}" font-size="18" font-weight="700" fill="{marca}" text-anchor="end">repararovender.es</text>
</svg>
""".format(ancho=ancho, alto=alto, fuente=FUENTE, titulo_attr=escape(d["titulo"], {'"': "&quot;"}),
           marca=MARCA, titulo=titulo, cuerpo="\n".join(cuerpo), margen=margen, pie_y=alto - 34,
           gris=GRIS, fuente_txt=escape(d["fuente"]), fin=ancho - margen)


def main():
    for marca, d in DIAGRAMAS.items():
        ruta = os.path.join(SALIDA, "caldera-%s-codigos.svg" % marca)
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(svg(d))
        print("ok", os.path.relpath(ruta, RAIZ))


if __name__ == "__main__":
    main()
