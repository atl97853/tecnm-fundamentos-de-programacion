# Integración de módulos en Python

Este programa de consola combina dos módulos propios para realizar cálculos matemáticos y validar datos. Muestra cada valor de entrada junto con el resultado de la operación.

## Estructura del proyecto

Guarda los siguientes archivos en la misma carpeta. Conserva los nombres indicados para que `main.py` pueda importar ambos módulos correctamente.

| Archivo | Función |
| --- | --- |
| [main.py](main.py) | Define los datos de ejemplo, llama a las siete funciones y muestra los resultados en la consola. |
| [matematicas.py](matematicas.py) | Calcula el área y el perímetro de un círculo, determina si un número es primo y calcula el factorial de un entero no negativo. |
| [validaciones.py](validaciones.py) | Comprueba la edad mínima para votar, identifica palíndromos y valida el formato básico de una dirección de correo electrónico. |
| [README.md](README.md) | Explica cómo ejecutar el programa y cómo se utilizan ambos módulos en `main.py`. |

## Ejecución

Abre una terminal en la carpeta del proyecto y ejecuta el programa con Python 3.

```bash
python3 main.py
```

En Windows también puedes usar `py main.py`. El programa utiliza funciones integradas de Python y los dos módulos del proyecto. No requiere instalar paquetes adicionales.

Los datos están definidos en `main()`. El programa ejecuta ambos bloques una vez y termina sin solicitar datos por teclado. Para probar otros casos, cambia los valores de `radio`, `numero`, `edad`, `texto` o `email` y vuelve a ejecutarlo.

## Cómo se integran los módulos en main.py

El archivo principal importa ambos módulos por su nombre.

```python
import matematicas
import validaciones
```

La expresión `matematicas.area_circulo(radio)` indica qué módulo contiene la función y qué dato recibe. Python evalúa la llamada y devuelve un valor que `main()` incorpora al mensaje de salida. Este mismo patrón se aplica a las siete funciones.

### 1. Operaciones con matematicas.py

El primer bloque de `main()` usa el mismo radio para calcular el área y el perímetro. Después usa un solo número para comprobar si es primo y calcular su factorial.

| Llamada en `main()` | Entrada | Operación | Resultado en consola |
| --- | --- | --- | --- |
| `matematicas.area_circulo(radio)` | `5` | Calcula el área mediante πr². | `78.54` |
| `matematicas.perimetro_circulo(radio)` | `5` | Calcula la longitud de la circunferencia mediante 2πr. | `31.42` |
| `matematicas.es_primo(numero)` | `7` | Comprueba que el número sea al menos 2 y que no tenga divisores enteros entre 2 y su raíz cuadrada. | `True` |
| `matematicas.factorial(numero)` | `7` | Multiplica el número por el factorial de su antecesor hasta llegar al caso base, 0! = 1. | `5040` |

Las dos primeras funciones comparten la constante `PI`. El formato `:.2f` de las siguientes líneas limita la salida a dos decimales y conserva la precisión del valor devuelto por cada función.

```python
radio = 5
print(f"Área: {matematicas.area_circulo(radio):.2f}")
print(f"Perímetro: {matematicas.perimetro_circulo(radio):.2f}")
```

Un radio negativo o un entero negativo para `factorial()` genera una excepción `ValueError`. Usa enteros pequeños para el factorial, ya que cada llamada recursiva consume un nivel de la pila de ejecución.

### 2. Comprobaciones con validaciones.py

El segundo bloque de `main()` pasa una edad, una frase y una dirección de correo a tres funciones independientes. Cada una devuelve `True` cuando se cumple su condición y `False` en caso contrario.

| Llamada en `main()` | Entrada | Criterio | Resultado |
| --- | --- | --- | --- |
| `validaciones.puede_votar(edad)` | `18` | Compara la edad con la constante `EDAD_MINIMA_PARA_VOTAR`, cuyo valor es 18. | `True` |
| `validaciones.es_palindromo(texto)` | `"Anita lava la tina"` | Elimina los espacios, ignora las diferencias entre mayúsculas y minúsculas y compara la frase con su versión invertida. | `True` |
| `validaciones.es_email_valido(email)` | `"atl@example.com"` | Revisa que haya una sola arroba, que no haya espacios y que el usuario y el dominio cumplan las reglas básicas de formato. | `True` |

En la segunda comprobación, la frase se convierte en `anitalavalatina`, que se lee igual en ambos sentidos. Los acentos y los signos de puntuación sí cuentan. La validación del correo solo comprueba el formato de la dirección. No verifica si la cuenta existe.

## Salida de ejemplo

```text
=== OPERACIONES MATEMÁTICAS ===

Radio del círculo: 5
Área: 78.54
Perímetro: 31.42

Número: 7
¿Es primo? True
Factorial: 5040

=== VALIDACIONES ===

Edad: 18
¿Puede votar? True

Texto: Anita lava la tina
¿Es palíndromo? True

Correo electrónico: atl@example.com
¿Es válido? True
```

## Uso independiente de las funciones

El bloque `if __name__ == "__main__":` inicia la demostración al ejecutar `main.py` directamente. También puedes importar los módulos desde el intérprete de Python en la misma carpeta y probar otros valores.

```python
import matematicas
import validaciones

assert matematicas.factorial(0) == 1
assert not matematicas.es_primo(25)
assert not validaciones.puede_votar(17)
assert validaciones.es_palindromo("Somos")
assert not validaciones.es_email_valido("atl@ejemplo")
```

Si todas las comprobaciones se cumplen, estas instrucciones terminan sin imprimir mensajes.

---

atl97853 · Fundamentos de Programación · Diciembre de 2026