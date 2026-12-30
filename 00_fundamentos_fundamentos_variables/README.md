# 00 — Fundamentos, funciones y variables

Fundamentos de sintaxis en Python: tipos de datos, entrada y salida por consola, operadores, métodos de cadenas (`str`) y definición de funciones propias.

## Conceptos clave

- **Tipado dinámico (*dynamic typing*):** Una variable no tiene un tipo fijo; puede reasignarse a otro tipo de dato durante la ejecución (por ejemplo, pasar de `int` a `str`).
- **Comentarios y *docstrings*:** Usa `#` para comentarios de una línea. Las comillas triples (`"""..."""`) son cadenas multilínea pensadas para documentar módulos o funciones (*docstrings*), no comentarios reales. Sin embargo, de manera rústica se pueden usar para hacer comentarios de múltiples líneas en scripts.
- **Entrada estándar:** `input()` siempre devuelve una cadena (`str`). Para operar matemáticamente es obligatorio hacer una conversión de tipos (*casting*) con `int()` o `float()`.
- **Alcance (*scope*):** Las variables creadas dentro de una función solo existen dentro de esa función (alcance local).

## Tipos de datos básicos

| Tipo | Ejemplo | Uso principal |
| :--- | :--- | :--- |
| `int` | `10`, `-4` | Números enteros |
| `float` | `10.56`, `3.14` | Números reales (siempre con punto `.`) |
| `str` | `"Elmer"` | Cadenas de texto (`'...'` o `"..."`) |
| `bool` | `True`, `False` | Valores lógicos de verdad |
| `NoneType` | `None` | Ausencia explícita de valor |

## Entrada, salida y *f-strings*

`print()` acepta parámetros nombrados (*keyword arguments*) como `sep` (separador entre argumentos, por defecto `" "`) y `end` (carácter final, por defecto `"\n"`). Para formatear salidas, el estándar actual son las ***f-strings***:

```python
name = input("Nombre: ")
age = int(input("Edad: "))
pi = 3.14159265

print(f"Hola {name}, tienes {age} años.")
print(f"Valor redondeado: {pi:.2f}")
print("A", "B", "C", sep="-", end="!\n")
```

**Salida:**

```text
Hola Elmer, tienes 22 años.
Valor redondeado: 3.14
A-B-C!
```

Sin embargo, no son las únicas formas de formatear salidas; existen otras alternativas válidas para obtener el mismo resultado:

```python
name = input("Nombre: ")
age = int(input("Edad: "))

# 1. Argumentos separados por comas (print agrega espacios automáticamente)
print("Hola", name, "tienes", age, "años.")

# 2. Concatenación con '+' (requiere convertir números a str explícitamente)
print("Hola " + name + ", tienes " + str(age) + " años.")

# 3. Método .format() (alternativa clásica, útil para plantillas reutilizables)
print("Hola {}, tienes {} años.".format(name, age))
```

### Especificadores de formato comunes (*format specifiers*)

Se escriben después de la variable dentro de una *f-string* (`f"{variable:formato}"`) o de `.format()`:

| Especificador | Qué hace | Ejemplo (`x = 1234.5678`) | Resultado |
| :--- | :--- | :--- | :--- |
| `:.2f` | Redondea la salida a 2 decimales (punto fijo) | `f"{x:.2f}"` | `1234.57` |
| `:,` | Agrega separador de miles con coma | `f"{x:,.2f}"` | `1,234.57` |
| `:.2e` | Muestra el número en notación científica | `f"{x:.2e}"` | `1.23e+03` |
| `:.1%` | Multiplica por 100 y agrega símbolo `%` | `f"{0.854:.1%}"` | `85.4%` |
| `:04d` | Rellena un entero con ceros a la izquierda (4 dígitos) | `f"{7:04d}"` | `0007` |

## Métodos comunes de cadenas (`str`)

Las cadenas son **inmutables**: sus métodos no modifican el texto original, sino que devuelven una cadena nueva.

| Método | Qué hace | Ejemplo |
| :--- | :--- | :--- |
| `.strip()` | Elimina espacios (u otros caracteres) al inicio y al final | `"  hola  ".strip()` → `"hola"` |
| `.format(...)` | Inserta valores dentro de llaves `{}` en una cadena (alternativa clásica a las *f-strings*) | `"Hola {}, tienes {}".format("Elmer", 22)` → `"Hola Elmer, tienes 22"` |
| `.lower()` / `.upper()` | Convierte todo a minúsculas o mayúsculas | `"Python".lower()` → `"python"` |
| `.title()` / `.capitalize()` | Pone mayúscula a cada palabra o solo al inicio | `"elmer caicedo".title()` → `"Elmer Caicedo"` |
| `.split(sep)` | Divide la cadena en una lista según el separador | `"a,b,c".split(",")` → `['a', 'b', 'c']` |
| `.replace(a, b)` | Reemplaza apariciones de `a` por `b` | `"hola".replace("a", "o")` → `"holo"` |

Los métodos se pueden encadenar (*method chaining*) en una sola línea:

```python
full_name = "   elmer caicedo   ".strip().title()
first, last = full_name.split(" ")  # Desempaquetado (unpacking)
print(f"Nombre: {first} | Apellido: {last}")
```

**Salida:**

```text
Nombre: Elmer | Apellido: Caicedo
```

## Operadores y prioridad real en Python

De mayor (1) a menor (9) precedencia:

1. `()` — Paréntesis
2. `**` — Exponenciación
3. `+x`, `-x` — Signos unarios
4. `*`, `/`, `//`, `%` — Multiplicación, división real, división entera y módulo
5. `+`, `-` — Suma y resta
6. `<`, `<=`, `>`, `>=`, `==`, `!=`, `in`, `is` — Comparadores e identidad
7. `not` — Negación lógica
8. `and` — Conjunción lógica
9. `or` — Disyunción lógica

*(Asignación compuesta disponible: `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`.)*

## Funciones integradas útiles (*built-ins*)

| Función | Ejemplo | Resultado |
| :--- | :--- | :--- |
| `type(x)` | `type(10.5)` | `<class 'float'>` |
| `len(x)` | `len("Elmer")` | `5` |
| `abs(x)` | `abs(-90)` | `90` |
| `round(x, n)` | `round(9.426, 2)` | `9.43` |
| `int(x, base)` | `int("0b1010", 2)` | `10` |
| `float(x)` | `float("10.3")` | `10.3` |
| `str(x)` | `str(10.98)` | `"10.98"` |
| `bin(x)` / `hex(x)` | `bin(10)` | `"0b1010"` |

## Funciones propias (`def`)

Una función encapsula lógica reutilizable. Puede recibir parámetros con valores por defecto (*default values*) que se sobrescriben si se pasa un argumento al llamarla.

Se recomienda organizar el flujo principal dentro de `main()` y devolver resultados con `return` en lugar de solo imprimirlos. Esto permite escribir el código de manera más natural, iniciando por `main()` y definiendo las funciones auxiliares inmediatamente después.

```python
def main():
    x = float(input("Número: "))
    print(f"Al cuadrado: {square(x)}")


def square(n, power=2):
    """Devuelve n elevado a power (por defecto, al cuadrado)."""
    return n ** power


# Ejecuta main() solo si este archivo se corre directamente (no al importarlo)
if __name__ == "__main__":
    main()
```

## Errores comunes (*Pitfalls*)

> [!WARNING]
> Usa siempre punto (`.`) para decimales, nunca coma. `round(9, 42)` pasa dos argumentos (redondear `9` a `42` decimales) en lugar de redondear `9.42`.

> [!WARNING]
> Si una función no tiene sentencia `return`, devuelve `None` de forma implícita.

> [!TIP]
> Estilo **PEP 8**: evita espacios antes del paréntesis al llamar funciones (`print("Hola")`, no `print ("Hola")`), usa espacios alrededor de `=` (`x = 10`) y nombra variables y funciones en `snake_case`.

## Scripts en esta carpeta

- [`01_strings_io.py`](./01_strings.py) — Entrada de datos, limpieza de cadenas y *f-strings*.
- [`02_numeros_operadores.py`](./02_numeros_operadores.py) — Operadores aritméticos, redondeo y conversiones de base.
- [`03_funciones_propias.py`](./03_funciones_propias.py) — Definición con `def`, parámetros por defecto, `return` y bloque `main()`.