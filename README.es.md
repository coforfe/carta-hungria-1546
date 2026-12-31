# Carta en francés, con cifra, a la reina María de Hungría (Nördlingen, octubre de 1546)

[English version](README.md)

Biblioteca Nacional de España, **MSS/7909/178** ([visor](https://bnedigital.bne.es/bd/es/viewer?id=c421e085-d0ee-4a83-ab62-96106037c8d3&page=4), imágenes 4 y 5). Fecha anotada en la hoja: 30 de octubre de 1546.

**En pocas palabras.** Alguien del séquito de Carlos V escribe a su hermana María, reina viuda de Hungría y gobernadora de los Países Bajos, durante la guerra contra Sajonia y Hesse. La carta va en francés corriente, con **dos pasajes en cifra**. Al margen, una mano de la época anotó lo que dicen. Aquí se saca la clave del primer pasaje, se prueba en el segundo y se ve que la nota del margen **no dice exactamente lo mismo que la cifra**.

## Lectura

**Primer pasaje** (imagen 4). El emperador hace retener a menudo los correos…

> «**pour non les faire partir sans quelque advantageux advertissement**»

…para no hacerlos partir sin alguna noticia favorable.

**Segundo pasaje** (imagen 5). No quiero extenderme, por no cansar a Vuestra Majestad con repeticiones…

> «**bien pourra elle entendre l'anxieté en laquelle les bons serviteurs souvent icy se retreuvent**»

…bien podrá ella entender la ansiedad en que los buenos servidores se encuentran aquí a menudo.

## Lo que el margen no dice

| Lugar | La cifra | El margen |
|:---:|:---:|:---:|
| primer pasaje | pour **non** les faire | «non» casi borrado |
| segundo pasaje | **entendre** | congnoistre |
| segundo pasaje | **les** bons serviteurs | bons serviteurs |
| segundo pasaje | souvent **icy** se retreuvent | souvent se retrouvent |

## La clave

Una letra por signo; varias letras tienen dos signos. Los nombres entre comillas invertidas son los de [`transcripcion/`](transcripcion/).

| Valor | Signo | Forma |
|:---:|:---:|:---:|
| a | `T'`, `:` | T invertida; dos puntos de pie |
| b | `T` | T |
| c | `+9` ² | cruz con gancho arriba |
| d | `|-` | T tumbada |
| e | `..`, `^` | dos puntos echados; ángulo |
| f | `Y` | Y |
| g | `g` ¹ | flecha con lazo |
| i | `//` | dos trazos inclinados |
| l | `o-` | círculo con raya |
| m | `op` ¹ | círculo y p enlazados |
| n | `8` | 8 |
| o | `=`, `8-` | dos rayas; 8 con raya arriba a la derecha |
| p | `-8` | 8 con raya a la izquierda |
| q | `8,` | 8 con palito abajo |
| r | `8^`, `p` ¹ | 8 con palito arriba; p |
| s | `+`, `r1` ¹ | cruz; escuadra |
| t | `#`, `II` ¹ | dos palos con raya; T invertida doble |
| u, v | `+2` | cruz de dos travesaños |
| x | `x` | x |
| y | `8~` ² | palito largo con lazos |
| — | `8"` ¹, `o:` ¹ | 8 y círculo con dos rasgos encima: nulos (inferido) |

¹ Sale una sola vez. ² Una sola vez y sin apoyo del margen: conjetura por el sentido («icy»).

## Qué está comprobado y qué no

- **Comprobado:** la tabla se cerró con el primer pasaje, y quedó guardada, antes de copiar el segundo. En el segundo coinciden con el margen, en orden, letras para el **81 %** de los signos (se pedía el 80 %). La mejor de mil tablas barajadas da el 45 %. Buena parte de lo que falta son las diferencias de arriba.
- **Comprobado:** 21 de 23 palabras se leen. En «pourra» el primer signo es el de la q; «icy» es una conjetura.
- **Comprobado:** la carta va dirigida *a* la reina («Madame», «Vostre Majesté»); el título de la ficha habla de cartas *de* la reina.
- **Inferido:** es un borrador: tiene tachaduras y añadidos, y no hemos visto firma.
- **NO VERIFICADO:** quién la escribe. Cuenta que el emperador le mandó ir a esperar a Granvelle con el vicecanciller. Podría ser Viglius van Zwichem, que siguió esa campaña; no lo hemos comprobado.
- **NO VERIFICADO:** si se parece a la cifra de María de Hungría que describió F. J. Reales Pérez (*Estudios Románicos* 34, 2025, [doi 10.6018/ER.614131](https://doi.org/10.6018/ER.614131)) en dos cartas de junio de 1546. Solo hemos podido leer el resumen.
- Una sola copia, hecha por un modelo de IA (Claude) con el margen a la vista. Nadie experto la ha revisado.

## Trabajo anterior

La carta estaba en la lista de Cyphersolver (entrada 1266), cerrada el 4-11-2026 porque llevaba el descifrado al margen; esa revisión solo describe el primer pasaje. No hemos encontrado ninguna clave ni lectura completa publicada.

Las imágenes son de la BNE (dominio público, CC BY 4.0) y no se reproducen aquí. Comprobar: `python3 -I analisis/prueba1_segundo_pasaje.py .` y `python3 -I analisis/lectura.py .`
