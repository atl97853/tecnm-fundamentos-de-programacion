# Utilidades de fechas y texto

Programa de consola en Python que calcula fechas, compara cadenas, cuenta las apariciones de una palabra y convierte nombres a mayúsculas. Muestra cada resultado antes de solicitar el siguiente dato.

## Ejecución

Se requiere **Python 3.9 o posterior**. El proyecto usa únicamente la biblioteca estándar de Python.

Guarda los siguientes archivos en la misma carpeta. Usa los nombres indicados para que Python pueda importar el módulo correctamente.

| Archivo | Función |
| --- | --- |
| [main.py](main.py) | Solicita los datos, llama a las funciones y muestra los resultados. |
| [utilidades.py](utilidades.py) | Contiene las cinco funciones reutilizables y la validación de fechas. |
| [README.md](README.md) | Documenta el uso del programa y del módulo. |

Abre una terminal en la carpeta del proyecto y ejecuta el programa.

```bash
python3 main.py
```

En Windows también puedes usar `py main.py`.

Al terminar cada consulta, el programa vuelve a solicitar una fecha. Para cerrar la sesión, escribe **`salir`** en cualquier campo. También se aceptan variantes como `Salir` o `SALIR`.

## Ejemplo de ejecución

```text
Escribe «salir» en cualquier momento para terminar.

Fecha (YYYY-MM-DD): 2024-03-31
Una semana después: 2024-04-07
Un mes antes: 2024-02-29

Primera cadena: Python
Segunda cadena: python
Misma longitud: Sí
Cadenas idénticas: No
Iguales sin distinguir mayúsculas: Sí

Texto para contar sus palabras: Pan, panadero y PAN.
Palabra que deseas contar dentro del texto: pan
Apariciones de «pan»: 2

Nombre completo: Atl Villaseñor
Nombre en mayúsculas: ATL VILLASEÑOR

Fecha (YYYY-MM-DD): salir
Hasta luego.
```

El 31 de marzo de 2024 se convierte en el 29 de febrero al restar un mes porque febrero termina ese día en un año bisiesto. En el conteo, `Pan` y `PAN` coinciden con `pan`, mientras que `panadero` queda fuera por ser una palabra distinta.

## Funciones de `utilidades`

Todas las funciones reciben cadenas de texto. Puedes importarlas desde otro programa sin iniciar la sesión interactiva.

| Función | Valor devuelto |
| --- | --- |
| `fecha_semana_despues(fecha_str)` | La fecha siete días después en formato `YYYY-MM-DD`. |
| `fecha_mes_antes(fecha_str)` | El mismo día del mes anterior o el último día de ese mes si el día original no existe. |
| `comparar_cadenas(cad1, cad2)` | Una tupla de tres booleanos que indican, en orden, si las cadenas tienen la misma longitud, si son idénticas y si coinciden al ignorar las mayúsculas. |
| `contar_palabra(texto, palabra)` | El número de coincidencias de la palabra completa, sin distinguir mayúsculas de minúsculas. |
| `nombre_mayusculas(nombre)` | El nombre en mayúsculas, con los espacios originales. |

### Ejemplo de uso desde Python

```python
import utilidades

assert utilidades.fecha_semana_despues("2026-12-28") == "2027-01-04"
assert utilidades.fecha_mes_antes("2026-03-31") == "2026-02-28"
assert utilidades.comparar_cadenas("Hola", "hola") == (True, False, True)
assert utilidades.contar_palabra("Café, CAFÉ y cafe", "café") == 2
assert utilidades.nombre_mayusculas("José Muñoz") == "JOSÉ MUÑOZ"
```

### Reglas de entrada

- **Fechas.** Usa cuatro dígitos para el año y dos para el mes y el día. Si la fecha no existe, tiene un formato incorrecto o el cálculo excede el intervalo admitido, el programa solicita otra fecha.
- **Comparación.** Los espacios y los signos de puntuación cuentan. Por ejemplo, `"Hola"` y `"Hola "` tienen distinta longitud.
- **Conteo.** Las letras, los números y el guion bajo forman parte de una palabra. Los acentos se conservan. Una búsqueda vacía o de varias palabras devuelve `0`.

---

atl97853 · Fundamentos de Programación · Diciembre de 2026