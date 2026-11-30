# Análisis de datos financieros
### CONTEXTO
El análisis financiero es una disciplina fundamental que aprovecha el análisis de datos, los modelos estadísticos y las herramientas informáticas para ayudar a empresas y particulares a tomar decisiones financieras con conocimiento de causa. Mediante el examen de las tendencias históricas, la dinámica del mercado y el rendimiento de la organización, las empresas pueden identificar patrones, prever tendencias futuras y optimizar sus resultados financieros. Este proceso es vital para crear estrategias que mejoren la eficiencia, gestionen el riesgo y optimicen los recursos.

En análisis financiero sigue evolucionando, su integración con tecnologías como el aprendizaje automático es cada vez más importante. Los algoritmos de aprendizaje automático pueden mejorar las capacidades predictivas, permitiendo a las empresas anticiparse a los cambios del mercado y responder en consecuencia.

Este programa se enfocará a realizar un panel que sea capaz de utilizar librerías especializadas para descargar, limpiar, calcular métricas y visualizar información bursátil o económica de forma automatizada. El analizador funcionará transformando datos contables y de mercado en información clara para guiar la toma de decisiones.

Algunos pasos que busca seguir el programa son:
    -Recopilación de datos
    -Estructuración para la visualización de los datos y ayudar al fácil entendimiento del usuario
    -Procesamiento y cálculos para medir indicadores clave como la liquidez y rentabilidad

El análisis de datos financieros soluciona la falta de visibilidad sobre la salud económica, permitiendo tomar decisiones informadas y detectar riesgos a tiempo. Los Problemas principales que resuelve el análisis de datos son:
    - Desconocimiento de la rentabilidad real
    - Riesgo de crédito y morosidad
    - Falta de liquidez y problemas de flujo de caja
    - Incumplimiento normativo
    - Procesos manuales lentos

    Analizador de Datos Financieros
## Funcionalidades

Actualmente, el programa contempla tres modalidades de análisis:

### 1. Análisis de empresas

Permite consultar y procesar información financiera de empresas mediante su identificador bursátil (ticker).

Incluye:

Información general: nombre, sector, industria, país y moneda.

Estado de resultados: ingresos, utilidad neta, gastos operativos y crecimiento de ingresos.

Balance general: activos, pasivos y patrimonio.

Estado de flujo de efectivo: actividades operativas, de inversión y financiamiento.

Indicadores financieros:

Margen neto.

Rendimiento sobre activos (ROA).

Rendimiento sobre patrimonio (ROE).

Razón de endeudamiento.

### 2. Análisis de activos bursátiles

Permite obtener y analizar información histórica de un activo bursátil durante un periodo determinado.

Incluye:

Recopilación de precios históricos.

Limpieza y organización de datos.

Cálculo del rendimiento porcentual.

Estadísticas descriptivas:

Precio promedio.

Precio máximo.

Precio mínimo.

Mediana.

Cálculo de volatilidad mediante las variaciones porcentuales de los precios de cierre.

### 3. Análisis de información económica

Modalidad contemplada en el menú principal, actualmente en desarrollo.

## Tecnologías utilizadas

### Tecnología

Aplicación

    Python

Lenguaje principal de programación.

    Python

Manipulación y procesamiento de datos:

    Pandas

Obtención de información financiera e histórica.

    yfinance
    requests

Validación y procesamiento de fechas.

    datetime

## Función de las bibliotecas utilizadas
### Uso de la biblioteca Pandas

`Pandas` es una biblioteca de Python especializada en la manipulación, organización y análisis de datos estructurados.

Su principal ventaja es que permite trabajar con grandes conjuntos de información mediante estructuras de datos que facilitan la limpieza, transformación, filtrado y análisis de registros.

En este proyecto, `Pandas` funciona como la herramienta central para procesar la información financiera y económica obtenida mediante diferentes fuentes.

#### ¿Por qué se utiliza en el proyecto?

El analizador financiero necesita trabajar con información procedente de distintas fuentes, como Yahoo Finance, la API del Banco Mundial, archivos TXT y registros introducidos manualmente.

`Pandas` permite transformar estos datos en estructuras organizadas y homogéneas, facilitando su procesamiento y posterior análisis.

Entre sus principales aplicaciones dentro del proyecto se encuentran:

- **Organización de datos:** estructurar información en filas y columnas.
- **Limpieza de datos:** identificar y eliminar registros incompletos o inválidos.
- **Conversión de tipos de datos:** transformar valores para facilitar los cálculos matemáticos.
- **Manipulación de registros:** ordenar, filtrar y seleccionar información.
- **Análisis estadístico:** calcular promedios, máximos, mínimos, medianas y otras medidas.
- **Preparación de visualizaciones:** organizar los datos antes de generar gráficas.

#### Estructuras principales utilizadas

Pandas incorpora dos estructuras fundamentales:

**1. Series**

Una `Series` es una estructura unidimensional que contiene valores asociados a un índice.

Ejemplo:

```python
import pandas as pd

precios = pd.Series([100, 105, 110, 108])

print(precios)
```

Esta estructura puede utilizarse para representar una secuencia de precios o rendimientos de un activo.

**2. DataFrame**

Un `DataFrame` es una estructura bidimensional organizada en filas y columnas. Permite almacenar diferentes variables dentro de una misma tabla.

Ejemplo:

```python
datos = pd.DataFrame({
    "Periodo": [2021, 2022, 2023],
    "PIB": [1000, 1200, 1400],
    "Pais": ["Mexico", "Mexico", "Mexico"]
})

print(datos)
```

Esta estructura es especialmente importante en el analizador financiero, ya que permite trabajar con registros económicos y bursátiles de manera organizada.

#### Implementación en el proyecto

Primero, se importa la biblioteca:

```python
import pandas as pd
```

Posteriormente, se utilizan diferentes métodos y funciones para procesar la información.

**Ejemplo 1: creación de un DataFrame**

```python
datos = pd.DataFrame({
    "Periodo": [2021, 2022, 2023],
    "Valor": [4.1, 3.3, 2.8]
})
```

**Ejemplo 2: limpieza de datos**

```python
datos = datos.dropna()
```

El método `dropna()` permite eliminar registros que contienen valores ausentes.

**Ejemplo 3: conversión de datos numéricos**

```python
datos["Valor"] = pd.to_numeric(
    datos["Valor"],
    errors="coerce"
)
```

Esta operación convierte los valores de una columna a un formato numérico. Los valores que no puedan convertirse se transforman en valores ausentes.

**Ejemplo 4: cálculo de estadísticas**

```python
promedio = datos["Valor"].mean()
maximo = datos["Valor"].max()
minimo = datos["Valor"].min()
mediana = datos["Valor"].median()
```

Estos métodos permiten obtener medidas estadísticas descriptivas de los datos recopilados.

#### Principales métodos utilizados

| Método | Función |
|---|---|
| `pd.DataFrame()` | Construye una tabla de datos. |
| `pd.Series()` | Construye una estructura unidimensional. |
| `pd.to_numeric()` | Convierte valores a formato numérico. |
| `dropna()` | Elimina registros con valores ausentes. |
| `sort_values()` | Ordena los registros según una columna. |
| `iloc[]` | Accede a registros mediante posiciones numéricas. |
| `mean()` | Calcula el promedio. |
| `max()` | Obtiene el valor máximo. |
| `min()` | Obtiene el valor mínimo. |
| `median()` | Calcula la mediana. |
| `pct_change()` | Calcula la variación porcentual entre observaciones consecutivas. |
| `to_string()` | Convierte el contenido de un DataFrame en una representación de texto. |

#### Importancia dentro del analizador financiero

`Pandas` constituye una herramienta transversal dentro del proyecto, ya que participa en el procesamiento de información de las distintas opciones del programa.

Su implementación permite mantener una estructura uniforme de datos, reducir la complejidad de las operaciones de manipulación y facilitar la aplicación de métodos estadísticos.

Gracias a esta biblioteca, el analizador puede trabajar con información bursátil e indicadores económicos de forma sistemática, desde su recopilación hasta la presentación de resultados.

**Documentación oficial:** [Pandas Documentation](https://pandas.pydata.org/docs/)

**Repositorio oficial:** [pandas – GitHub](https://github.com/pandas-dev/pandas)

### Uso de la biblioteca yfinance

`yfinance` es una biblioteca de Python que permite obtener información financiera e histórica del mercado bursátil mediante la interfaz de datos de Yahoo Finance.

Su principal utilidad es facilitar la consulta de información relacionada con empresas y activos financieros, como precios históricos, volúmenes de negociación, cotizaciones y determinados indicadores financieros.

En este proyecto, `yfinance` se utiliza como herramienta principal para recopilar información histórica de activos bursátiles.

#### ¿Por qué se utiliza en el proyecto?

El analizador financiero incorpora `yfinance` para automatizar la obtención de información bursátil, evitando que el usuario tenga que introducir manualmente los precios y registros históricos de cada activo.

Entre los datos que permite consultar se encuentran:

- **Precio de cierre (Close):** último precio registrado durante una sesión bursátil.
- **Precio máximo (High):** precio máximo alcanzado durante la sesión.
- **Precio mínimo (Low):** precio mínimo alcanzado durante la sesión.
- **Precio de apertura (Open):** precio registrado al inicio de la sesión.
- **Volumen (Volume):** cantidad de títulos negociados durante la sesión.

#### Implementación en el proyecto

Primero, se importa la biblioteca:

```python
import yfinance as yf
```

Posteriormente, se utiliza la función `yf.Ticker()` para identificar el activo bursátil que se desea analizar.

Ejemplo:

```python
ticker = yf.Ticker("WMT")

datos = ticker.history(
    start="2024-01-01",
    end="2025-01-01"
)
```

**Descripción de los elementos:**

| Elemento | Función |
|---|---|
| `yf.Ticker()` | Crea un objeto asociado al símbolo bursátil seleccionado. |
| `"WMT"` | Identificador bursátil de Walmart. |
| `history()` | Obtiene información histórica del activo. |
| `start` | Establece la fecha inicial de consulta. |
| `end` | Establece la fecha final de consulta. |

El resultado se almacena en un DataFrame de Pandas, lo que permite manipular, limpiar y analizar los registros obtenidos.

#### Aplicación en el analizador financiero

Dentro del proyecto, `yfinance` participa en el proceso de recopilación de información mediante la función encargada de obtener los datos del activo bursátil.

La información recopilada posteriormente se utiliza para calcular:

- **Rendimiento:** variación porcentual del precio del activo durante el periodo seleccionado.
- **Estadísticas descriptivas:** promedio, máximo, mínimo y mediana de los precios.
- **Volatilidad:** medida de la variabilidad de los rendimientos del activo.

Estos cálculos permiten evaluar el comportamiento histórico del activo y generar información cuantitativa para su interpretación.

#### Importancia dentro del proyecto

La integración de `yfinance` permite automatizar la recopilación de datos bursátiles y ampliar las capacidades de análisis del programa.

Al trabajar con información histórica estructurada, el analizador puede calcular indicadores estadísticos, identificar variaciones en los precios y estudiar el comportamiento de distintos activos financieros.

**Fuente de información:** [Yahoo Finance](https://finance.yahoo.com/)

**Documentación y proyecto de yfinance:** [yfinance – GitHub](https://github.com/ranaroussi/yfinance)

### Uso de la biblioteca Requests

`Requests` es una biblioteca de Python que permite realizar solicitudes HTTP a servidores externos. Su función principal es facilitar la comunicación entre un programa y servicios web que proporcionan información mediante una API (*Application Programming Interface*).

En este proyecto, `Requests` se utiliza para obtener información económica de manera automática mediante la API del **Banco Mundial**.

#### ¿Por qué se utiliza en el proyecto?

    El analizador financiero incorpora tres métodos de adquisición de información económica:
    
    - **Ingreso manual:** permite introducir los datos directamente desde el programa.
    - **Importación TXT:** permite cargar registros económicos almacenados en archivos de texto.
    - **Consulta mediante API:** permite obtener información directamente de una fuente externa.
    
    La biblioteca `Requests` hace posible implementar el tercer método, evitando que el usuario tenga que introducir manualmente todos los registros disponibles en la fuente de datos.

#### Implementación en el proyecto

Primero, se importa la biblioteca:

```python
import requests
```

Posteriormente, se utiliza la función `requests.get()` para enviar una solicitud HTTP a la API del Banco Mundial.

Ejemplo:

    ```python
    url = "https://api.worldbank.org/v2/country/MEX/indicator/NY.GDP.MKTP.CD"
    
    parametros = {
        "date": "2020:2025",
        "format": "json"
    }
    
    respuesta = requests.get(
        url,
        params=parametros,
        timeout=20
    )
    ```

**Descripción de los parámetros:**

| Elemento | Función |
|---|---|
| `url` | Dirección del servicio web consultado. |
| `country/MEX` | Identifica a México mediante su código ISO de país. |
| `indicator/NY.GDP.MKTP.CD` | Identifica el indicador de PIB nominal en dólares estadounidenses. |
| `date` | Define el intervalo de años solicitado. |
| `format` | Especifica que la respuesta debe estar en formato JSON. |
| `timeout` | Establece el tiempo máximo de espera de la solicitud. |

#### Procesamiento de la respuesta

El servidor devuelve una respuesta que contiene información en formato JSON. Para acceder a ella, se utiliza:

```python
datos = respuesta.json()
```

También es recomendable verificar que la solicitud se haya realizado correctamente:

```python
respuesta.raise_for_status()
```

Esto permite detectar errores HTTP antes de procesar la información recibida.

Una vez obtenidos los datos, el programa puede transformarlos en registros estructurados mediante Pandas, para posteriormente realizar cálculos estadísticos y análisis económicos.

### Importancia dentro del analizador financiero

La integración de `Requests` permite ampliar las capacidades del proyecto mediante la conexión con fuentes de información externas.

Su implementación facilita la automatización de la adquisición de datos, reduce la necesidad de captura manual y permite trabajar con información económica publicada por organismos internacionales.

**Fuente de información:** [World Bank Open Data API](https://datahelpdesk.worldbank.org/knowledgebase/articles/889386-developer-information-overview)

**Documentación oficial de Requests:** [Requests Documentation](https://requests.readthedocs.io/en/latest/)
    
    
## Instalación y ejecución

### Requisitos previos

- Python 3 instalado.

- Conexión a Internet.

- Bibliotecas necesarias para el análisis.

### 1. Clonar el repositorio

    git clone https://github.com/PotrilloTJ/An-lisis-de-datos-financieros.git

### 2. Acceder al directorio

    cd An-lisis-de-datos-financieros

### 3. Instalar las dependencias

    pip install pandas yfinance
### 4. Ejecutar el programa

    python "#fix number 19.py"

## Ejemplo de uso

Al iniciar el programa, se presenta un menú que permite seleccionar la modalidad de análisis:

    ======================================
       Analizador de datos financieros
    ======================================
    ¿Qué tipo de análisis deseas realizar?
    
    1. Análisis de una empresa
    2. Análisis de un activo bursátil
    3. Análisis de información económica

Selecciona una opción:

El usuario selecciona la modalidad deseada, proporciona los parámetros solicitados y recibe los resultados correspondientes.

## Indicadores financieros

El proyecto incorpora diferentes indicadores para evaluar aspectos de la situación financiera de una empresa.

    Indicador

    Fórmula

    Margen neto

    Utilidad neta / Ingresos

    ROA (retorno sobre activos)

    Utilidad neta / Activos

    ROE (rentabilidad financiera)

    Utilidad neta / Patrimonio

    Endeudamiento

    Pasivos / Activos

Estos indicadores permiten estudiar la rentabilidad y estructura financiera de una organización.

## Alcance actual y futuras mejoras

El proyecto se encuentra en desarrollo incremental.

Entre las mejoras contempladas se encuentran:

1. Implementación del análisis de información económica.

2. Ampliación de los indicadores financieros.

3. Incorporación de visualizaciones gráficas.

4. Comparación entre diferentes periodos.

5. Optimización de la estructura y organización del código.

6. Implementación de pruebas para validar los resultados.

## Consideraciones

La disponibilidad de información depende de la fuente de datos utilizada.

Algunos indicadores pueden no calcularse cuando faltan datos financieros necesarios.

Los resultados dependen de la información proporcionada por las fuentes externas.

Este proyecto tiene fines educativos y de análisis de datos; sus resultados no constituyen asesoramiento financiero.

## Autor

PotrilloTJ

Desarrollado como proyecto de programación enfocado en el análisis de datos financieros, la automatización y la aplicación de herramientas computacionales.
