"""Tabla v2 (31-12-2026): la v1 y lo que se vio en el segundo pasaje. Es edición, no prueba.
T = b: dos veces, «bien» y «bons», las dos en el margen.   +9 = c y 8~ = y: una vez cada una, en «icy», que el margen omite; solo por el sentido.
8" y o: = nulos (inferido): signos con dos rasgos o puntos encima, una vez cada uno, los dos metidos entre letras dobles (el-l-e, advertis-s-ement)."""
from tabla_v1 import TABLA as V1
TABLA = V1 | {"T": "b", "+9": "c", "8~": "y", '8"': "", "o:": ""}
DUDOSOS = {"+9", "8~", '8"', "o:"}
