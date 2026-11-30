# Formato de archivos TXT

## Descripción general

El analizador financiero permite importar información económica mediante archivos de texto con extensión `.txt`.

Para que el programa pueda interpretar correctamente los registros, los archivos deben respetar una estructura específica basada en campos identificados mediante etiquetas y valores separados por dos puntos (`:`).

Cada registro debe estar separado del siguiente por una línea en blanco.

## 1. Estructura general

Todos los registros deben contener los siguientes campos:

```text
Indicador: [Nombre del indicador]
Pais: [Nombre del país]
Periodo: [Año o periodo correspondiente]
Valor: [Valor numérico]
Unidad: [Unidad de medida]
Frecuencia: [Frecuencia de los datos]
Tipo_dato: [Definición específica del indicador]
```

### Descripción de los campos

| Campo | Descripción | Ejemplo |
|---|---|---|
| `Indicador` | Variable económica que se desea analizar. | Inflacion |
| `Pais` | País al que corresponden los datos. | Mexico |
| `Periodo` | Año o periodo de observación. | 2025 |
| `Valor` | Valor numérico del indicador. | 4.5 |
| `Unidad` | Unidad de medida. | % |
| `Frecuencia` | Periodicidad de los registros. | Anual |
| `Tipo_dato` | Definición específica del dato. | Inflacion anual |

## 2. Indicadores disponibles

### A. Inflación

Representa la variación porcentual del nivel general de precios durante un periodo determinado.

**Ejemplo de estructura:**

```text
Indicador: Inflacion
Pais: Mexico
Periodo: 2025
Valor: 4.5
Unidad: %
Frecuencia: Anual
Tipo_dato: Inflacion anual
```

### B. Producto Interno Bruto (PIB)

Representa el valor monetario de los bienes y servicios finales producidos por un país durante un periodo determinado.

**Ejemplo de estructura:**

```text
Indicador: PIB
Pais: Mexico
Periodo: 2025
Valor: 1900000000000
Unidad: USD
Frecuencia: Anual
Tipo_dato: PIB nominal
```

### C. Desempleo

Representa la proporción de la población económicamente activa que se encuentra desempleada.

**Ejemplo de estructura:**

```text
Indicador: Desempleo
Pais: Mexico
Periodo: 2025
Valor: 2.9
Unidad: %
Frecuencia: Anual
Tipo_dato: Desempleo total
```

### D. Tipo de cambio

Representa el valor de una moneda en relación con otra.

Este indicador requiere dos campos adicionales:

- `Moneda_base`: moneda que se toma como referencia.
- `Moneda_cotizada`: moneda en la que se expresa el valor.

**Ejemplo de estructura:**

```text
Indicador: Tipo de cambio
Pais: Mexico
Periodo: 2025
Valor: 19.25
Unidad: MXN/USD
Frecuencia: Anual
Tipo_dato: Tipo de cambio oficial
Moneda_base: USD
Moneda_cotizada: MXN
```

## 3. Importación de múltiples registros

Un mismo archivo puede contener varios registros correspondientes al mismo indicador, país, frecuencia y tipo de dato.

Para incorporar nuevas observaciones, cada registro debe separarse mediante una línea en blanco.

**Ejemplo:**

```text
Indicador: Inflacion
Pais: Mexico
Periodo: 2023
Valor: 5.53
Unidad: %
Frecuencia: Anual
Tipo_dato: Inflacion anual

Indicador: Inflacion
Pais: Mexico
Periodo: 2024
Valor: 4.72
Unidad: %
Frecuencia: Anual
Tipo_dato: Inflacion anual

Indicador: Inflacion
Pais: Mexico
Periodo: 2025
Valor: 4.5
Unidad: %
Frecuencia: Anual
Tipo_dato: Inflacion anual
```

## 4. Reglas de formato

Para evitar errores durante la importación, deben respetarse las siguientes condiciones:

1. El archivo debe tener extensión `.txt`.
2. Cada campo debe escribirse utilizando su etiqueta correspondiente.
3. Los nombres de los campos deben estar separados de sus valores mediante dos puntos (`:`).
4. Cada registro debe separarse mediante una línea en blanco.
5. El campo `Valor` debe contener un dato numérico.
6. Todos los registros de un archivo deben corresponder al mismo país, indicador, frecuencia y tipo de dato para su posterior análisis.
7. Los registros de tipo de cambio deben incluir las monedas base y cotizada.
8. Los periodos no deben repetirse dentro de un mismo conjunto de datos.
9. Se recomienda utilizar codificación UTF-8.

## 5. Consideraciones importantes

- Los valores deben corresponder a la unidad indicada.
- No deben mezclarse diferentes definiciones de un mismo indicador.
- Los datos deben mantener una frecuencia homogénea.
- Para facilitar la interpretación de los resultados, se recomienda ordenar los registros cronológicamente.
- Los archivos pueden contener tantos registros como observaciones históricas se deseen analizar, siempre que cumplan las condiciones de validación del programa.

**Nota:** El cumplimiento de este formato permite que el módulo de importación identifique y organice los registros para su posterior procesamiento mediante Pandas.