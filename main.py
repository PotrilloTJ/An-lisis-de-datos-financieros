# ANALIZADOR DE DATOS FINANCIEROS

from datetime import datetime
import os
import numpy as np
import requests
# Importar yfinance

try:
    import yfinance as yf
except ImportError:
    yf = None

# Importar pandas
try:
    import pandas as pd
except ImportError:
    pd = None

# Importar requests
try: 
    import requests
except ImportError:
    g = None


# ======================================
# DICCIONARIOS A UTILIZAR PARA OBTENER VALORES DE LOS ESTADOS FINANCIEROS
# ======================================
# Ingresos
ETIQUETAS_INGRESOS = [
    "Total Revenue",
    "Operating Revenue",
    "Revenue",
    "Total Revenues",
    "Sales Revenue",
    "Net Sales"
]

# Utilidad neta
ETIQUETAS_UTILIDAD_NETA = [
    "Net Income",
    "Net Income Common Stockholders",
    "Net Income Continuous Operations",
    "Net Income From Continuing Operation Net Minority Interest",
    "Net Income From Continuing And Discontinued Operation",
    "Net Income Including Noncontrolling Interests"
]

# Gastos operativos
ETIQUETAS_GASTOS = [
    "Operating Expense",
    "Operating Expenses",
    "Total Expenses",
    "Selling General And Administration",
    "Research And Development"
]

# Utilidad operativa
ETIQUETAS_UTILIDAD_OPERATIVA = [
    "Operating Income",
    "Total Operating Income As Reported",
    "EBIT"
]

# Utilidad bruta
ETIQUETAS_UTILIDAD_BRUTA = [
    "Gross Profit"
]

# Costo de ventas
ETIQUETAS_COSTO_VENTAS = [
    "Cost Of Revenue",
    "Reconciled Cost Of Revenue"
]

# Activos
ETIQUETAS_ACTIVOS = [
    "Total Assets",
    "Total Asset"
]

# Pasivos
ETIQUETAS_PASIVOS = [
    "Total Liabilities Net Minority Interest",
    "Total Liabilities",
    "Total Non Current Liabilities Net Minority Interest"
]

# Patrimonio
ETIQUETAS_PATRIMONIO = [
    "Stockholders Equity",
    "Total Stockholder Equity",
    "Common Stock Equity",
    "Total Equity Gross Minority Interest"
]

# Activos corrientes
ETIQUETAS_ACTIVOS_CORRIENTES = [
    "Current Assets",
    "Total Current Assets"
]

# Pasivos corrientes
ETIQUETAS_PASIVOS_CORRIENTES = [
    "Current Liabilities",
    "Total Current Liabilities"
]

# Deuda total
ETIQUETAS_DEUDA = [
    "Total Debt",
    "Long Term Debt",
    "Current Debt",
    "Long Term Debt And Capital Lease Obligation"
]

# Efectivo
ETIQUETAS_EFECTIVO = [
    "Cash And Cash Equivalents",
    "Cash Cash Equivalents And Short Term Investments",
    "Cash Equivalents",
    "Cash Financial"
]

TIQUETAS_FLUJO_OPERATIVO = [
    "Operating Cash Flow",
    "Total Cash From Operating Activities",
    "Cash Flow From Continuing Operating Activities"
]

# Flujo de inversión
ETIQUETAS_FLUJO_INVERSION = [
    "Investing Cash Flow",
    "Total Cash Flows From Investing Activities",
    "Cash Flow From Continuing Investing Activities"
]

# Flujo de financiamiento
ETIQUETAS_FLUJO_FINANCIAMIENTO = [
    "Financing Cash Flow",
    "Total Cash From Financing Activities",
    "Cash Flow From Continuing Financing Activities"
]

# Flujo de efectivo libre
ETIQUETAS_FLUJO_LIBRE = [
    "Free Cash Flow"
]

# Gastos de capital
ETIQUETAS_CAPEX = [
    "Capital Expenditure",
    "Capital Expenditures"
]

# Depreciación y amortización
ETIQUETAS_DEPRECIACION = [
    "Depreciation And Amortization",
    "Depreciation",
    "Depreciation Amortization Depletion",
    "Reconciled Depreciation"
]
# Flujo de efectivo operativo, inversión y financiamiento
ETIQUETAS_FLUJO_OPERATIVO = [
    "Operating Cash Flow",
    "Total Cash From Operating Activities",
    "Cash Flow From Continuing Operating Activities"
]
# Flujo de efectivo de inversión
ETIQUETAS_FLUJO_INVERSION = [
    "Investing Cash Flow",
    "Total Cash Flows From Investing Activities",
    "Cash Flow From Continuing Investing Activities"
]
# Flujo de efectivo de financiamiento
ETIQUETAS_FLUJO_FINANCIAMIENTO = [
    "Financing Cash Flow",
    "Total Cash From Financing Activities",
    "Cash Flow From Continuing Financing Activities"
]

# ======================================
# IMPLEMENTACIÓN DE LAS LIBRERÍAS PARA FACILITAR EL ANÁLISIS DE DATOS FINANCIEROS PQ ME DIÓ FLOJERA HACER TODAS LAS CONDICIONES YO XD
# ======================================

def obtener_valor(dataframe, etiquetas): #Mi cerebro no daba y, la neta, lo tuve que buscar en Yahoo, pero, lo entiendo.

    for etiqueta in etiquetas:

        if etiqueta in dataframe.index:

            valores = dataframe.loc[etiqueta].values

            if len(valores) > 0:
                return valores[0]

    return None

# ======================================
# Limpia de datos
# ======================================

def limpiar_output(valor):

    if isinstance(valor, np.generic):
        valor = valor.item()

    if valor is None:
        return "No disponible"

    if isinstance(valor, (pd.Series, pd.DataFrame)):
        return valor

    if pd.isna(valor):
        return "No disponible"

    return valor

def mostrar_datos(titulo, datos):

    print("\n" + "=" * 55)
    print(f" {titulo.upper()}")
    print("=" * 55)

    for clave, valor in datos.items():

        valor = limpiar_output(valor)
        # 
        print(f"{clave:<30} | {valor}")

def mostrar_tabla(titulo, datos, max_filas=10):

    print("\n" + "=" * 65)
    print(f" {titulo.upper()}")
    print("=" * 65)

    print(f"\nTotal de registros: {len(datos)}")
    print(f"\nMostrando los últimos {max_filas} registros:\n")

    tabla = datos.tail(max_filas).copy()

    if isinstance(tabla.index, pd.DatetimeIndex):
        tabla = tabla.reset_index()

    print(tabla.to_string(index=False))


def remove_numpyfloat64_from_string(string):
    if isinstance(string, str):
        return string.replace("np.float64", "")
    return string

def mostrar_porcentaje(titulo, valor):

    valor = limpiar_output(valor)

    print("\n" + "=" * 55)
    print(f" {titulo.upper()}")
    print("=" * 55)

    if isinstance(valor, (int, float)):
        print(f"{valor:.2f}%")

    else:
        print(valor)

def limpiar_datos(datos):

    # Comprobar valores nulos
    valores_nulos = datos.isnull().sum()

    # Comprobar filas duplicadas
    duplicados = datos.duplicated().sum()

    # Eliminar filas duplicadas
    datos = datos.drop_duplicates()

    # Eliminar filas con valores nulos
    datos = datos.dropna()

    # Ordenar los datos cronológicamente
    datos = datos.sort_index()

    return datos

def importar_archivo_txt():

    print("\n¿Dónde se encuentra tu archivo TXT?")
    print("1. En la misma carpeta que el programa")
    print("2. En otra ubicación")

    opcion = input("\nSelecciona una opción: ")

    if opcion == "1":

        nombre_archivo = input(
            "\nIntroduce el nombre del archivo: "
        )

        ruta = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            nombre_archivo
        )

    elif opcion == "2":
                ruta = input(
            "\nIntroduce la ruta completa del archivo: "
        )

    else:

        print("\nOpción inválida.")
        return None

    try:

        with open(ruta, "r", encoding="utf-8") as archivo:

            contenido = archivo.read()

        print("\nArchivo importado correctamente.")

        return contenido

    except FileNotFoundError:

        print("\nNo se encontró el archivo especificado.")
        return None

    except UnicodeDecodeError:

        print("\nNo fue posible interpretar el archivo.")
        return None

# PRUEBA TEMPORAL

# ======================================
# Comprobación de bibliotecas necesarias
# ======================================

def comprobar_bibliotecas():

    if yf is None:
        print("\nLa biblioteca 'yfinance' no está instalada.")
        print("Instálala con: pip install yfinance")
        return False

    if pd is None:
        print("\nLa biblioteca 'pandas' no está instalada.")
        print("Instálala con: pip install pandas")
        return False

    if g is None:
        print("\nLa biblioteca 'requests' no está instalada.")
        print("Instálala con: pip install requests")
        return False
    return True


# ======================================
# FUNCIONES PARA LA OPCIÓN 1
# ANÁLISIS DE UNA EMPRESA
# ======================================

# La función yf.Ticker() de la biblioteca yfinance se utiliza para crear un objeto que representa una empresa específica en el mercado financiero. Este objeto permite acceder a información detallada sobre la empresa, como su nombre, sector, industria, país, moneda y otros datos relevantes.
def info_empresa(ticker):
    empresa = yf.Ticker(ticker)
    informacion = empresa.info
    return informacion

def resultados_empresa(ticker):
    empresa = yf.Ticker(ticker)
    resultados = empresa.income_stmt
    return resultados

def balance_empresa(ticker):
    empresa = yf.Ticker(ticker)
    balance = empresa.balance_sheet
    return balance

def flujo_empresa(ticker):
    empresa = yf.Ticker(ticker)
    flujo = empresa.cashflow
    return flujo


def obtener_informacion_empresa(informacion, ticker):

    return {
        "Nombre": informacion.get("longName"),
        "Sector": informacion.get("sector"),
        "Industria": informacion.get("industry"),
        "País": informacion.get("country"),
        "Moneda": informacion.get("currency"),
        "Ticker (identificador)": ticker
    }


def analizar_estado_resultados(resultados):
#La instrucción .loc de pandas se utiliza para acceder a filas y columnas específicas de un DataFrame utilizando etiquetas. En este caso, se utiliza para obtener los valores de ingresos, utilidad neta y gastos de la empresa a partir del estado de resultados.
# Devolver resultados
    return {
            # Obtener ingresos
    "Ingresos de la empresa (USD)": resultados.loc["Total Revenue"].values[0] if "Total Revenue" in resultados.index else None,
    # Obtener utilidad neta
    "Utilidad Neta": resultados.loc["Net Income"].values[0] if "Net Income" in resultados.index else None,
    # Obtener gastos
    "Gastos realizados": resultados.loc["Operating Expenses"].values[0] if "Operating Expenses" in resultados.index else None,
    # Calcular crecimiento
    "Crecimiento en los años seleccionados (porcentual)": (resultados.loc["Total Revenue"].values[0] - resultados.loc["Total Revenue"].values[-1]) / resultados.loc["Total Revenue"].values[-1] * 100 if "Total Revenue" in resultados.index and len(resultados.loc["Total Revenue"].values) > 1 else None
        }


def analizar_balance(balance):
    activos = obtener_valor(
        balance, ETIQUETAS_ACTIVOS
    )
    pasivos = obtener_valor(
        balance, ETIQUETAS_PASIVOS
    )

    patrimonio = obtener_valor(
        balance, ETIQUETAS_PATRIMONIO
    )
    return {
        "Activos (conjunto de bienes)": activos,
        "Pasivos (conjunto de deudas)": pasivos,
        "Patrimonio (valor sin deudas)": patrimonio
    }


def analizar_flujo_efectivo(flujo):

    operativo = obtener_valor(
        flujo, ETIQUETAS_FLUJO_OPERATIVO
    )

    inversion = obtener_valor(
        flujo, ETIQUETAS_FLUJO_INVERSION
    )

    financiamiento = obtener_valor(
        flujo, ETIQUETAS_FLUJO_FINANCIAMIENTO
    )

    return {
        "Flujo de efectivo operativo": operativo,
        "Flujo de efectivo de inversión": inversion,
        "Flujo de efectivo de financiamiento": financiamiento
    }



def calcular_indicadores_financieros(resultados, balance):
    # Calcular margen neto
        margen_neto = resultados["Utilidad Neta"] / resultados["Ingresos de la empresa (USD)"] if resultados["Ingresos de la empresa (USD)"] else None
    # Calcular ROA
        roa = resultados["Utilidad Neta"] / balance["Activos (conjunto de bienes)"] if balance["Activos (conjunto de bienes)"] else None
    # Calcular ROE
        roe = resultados["Utilidad Neta"] / balance["Patrimonio (valor sin deudas)"] if balance["Patrimonio (valor sin deudas)"] else None
    # Calcular endeudamiento
        endeudamiento = (
    balance["Pasivos (conjunto de deudas)"] / balance["Activos (conjunto de bienes)"]
    if balance["Activos (conjunto de bienes)"] is not None
    and balance["Pasivos (conjunto de deudas)"] is not None
    and balance["Activos (conjunto de bienes)"] != 0
    else None
)
    # Devolver indicadores
        indicadores = {
        "Margen Neto": margen_neto,
        "ROA": roa,
        "ROE": roe,
        "Endeudamiento": endeudamiento
    }
        return indicadores


def analizar_empresa(ticker):

    print("\n======================================")
    print("       ANÁLISIS DE LA EMPRESA")
    print("======================================")

    print("\nRecopilando información de la empresa...")

    informacion = info_empresa(ticker)
    resultados = resultados_empresa(ticker)
    balance = balance_empresa(ticker)
    flujo = flujo_empresa(ticker)
    # Obtener información general
    informacion_empresa = obtener_informacion_empresa(
        informacion,
        ticker
    )

    # Analizar los diferentes estados financieros
    estado_resultados = analizar_estado_resultados(
        resultados
    )

    estado_balance = analizar_balance(
        balance
    )

    estado_flujo = analizar_flujo_efectivo(
        flujo
    )

    # Calcular indicadores financieros
    indicadores = calcular_indicadores_financieros(
        estado_resultados,
        estado_balance
    )

    print("\nDatos de la empresa recopilados correctamente.")

    mostrar_datos("Información de la empresa", informacion_empresa)
    mostrar_datos("Estado de resultados", estado_resultados)
    mostrar_datos("Balance general", estado_balance)
    mostrar_datos("Flujo de efectivo", estado_flujo)
    mostrar_datos("Indicadores financieros", indicadores)

# ======================================
# FUNCIONES PARA LA OPCIÓN 2
# ANÁLISIS DE UN ACTIVO BURSÁTIL
# ======================================

def recopilar_datos_activo(ticker, fecha_inicio, fecha_fin):

    Datos = yf.download(
        ticker,
        start=fecha_inicio,
        end=fecha_fin
    )

    return Datos


def calcular_rendimiento(datos):
# Calcular el rendimiento del activo bursátil
# La función .iloc de pandas se utiliza para acceder a filas y columnas específicas de un DataFrame utilizando índices enteros. En este caso, se utiliza para obtener el primer y último valor de la columna "Close" del DataFrame de datos del activo bursátil.
    precio_inicial = datos["Close"].iloc[0]
    precio_final = datos["Close"].iloc[-1]

    rendimiento = (
        (precio_final - precio_inicial)
        / precio_inicial
    ) * 100

    return rendimiento


def calcular_estadisticas(datos):
# Calcular estadísticas del activo bursátil
# Valor promedio, máximo, mínimo y mediana de los precios de cierre del activo bursátil utilizando las funciones mean(), max(), min() y median() de pandas.
    estadisticas = {
        "promedio": datos["Close"].mean(),
        "maximo": datos["Close"].max(),
        "minimo": datos["Close"].min(),
        "mediana": datos["Close"].median()
    }

    return estadisticas


def calcular_volatilidad(datos):
    # Ni idea de cómo encontré la función pct_change, pero me sirve para calcular la volatilidad de los precios de cierre del activo bursátil.
    # Aparentemenete, la función pct_change() de pandas calcula el cambio porcentual entre el valor actual y el valor anterior en una serie de datos. En este caso, se utiliza para calcular las variaciones porcentuales diarias del precio de cierre del activo bursátil.
    variaciones = datos["Close"].pct_change()

    volatilidad = variaciones.std()

    return volatilidad


def analizar_activo(ticker, fecha_inicio, fecha_fin):

    print("\n======================================")
    print("       ANÁLISIS DEL ACTIVO")
    print("======================================")

    print("\nRecopilando datos del activo bursátil...")

    datos = recopilar_datos_activo(
        ticker,
        fecha_inicio,
        fecha_fin
    )

    if datos.empty:
        print("\nNo se encontraron datos para el periodo seleccionado.")
        return None

    if isinstance(datos.columns, pd.MultiIndex):
        datos.columns = datos.columns.get_level_values(0)

    datos = limpiar_datos(datos)

    rendimiento = calcular_rendimiento(datos)
    estadisticas = calcular_estadisticas(datos)
    volatilidad = calcular_volatilidad(datos)

    print("\nDatos del activo recopilados correctamente.")

    

    mostrar_tabla("Datos históricos del activo", datos, max_filas=10)

    mostrar_porcentaje("Rendimiento", rendimiento)

    mostrar_datos("Estadísticas (cambio de valor del activo bursátil)", estadisticas)

    mostrar_porcentaje("Volatilidad", volatilidad * 100)

# ======================================
# FUNCIONES PARA LA OPCIÓN 3
# INFORMACIÓN ECONÓMICA
# ======================================


# ================================================
# OPCION 3: ANALISIS DE INFORMACION ECONOMICA
# ================================================


# ================================
# 1. FUNCION PRINCIPAL
# ================================

def analizar_informacion_economica():

    print("\n========================================")
    print("    ANALISIS DE INFORMACION ECONOMICA")
    print("========================================")

    print("\nSelecciona el metodo de ingreso:")
    print("1. Ingreso manual (se requieron 2 ingresos)")
    print("2. Importar archivo TXT")
    print("3. Consultar Banco Mundial")

    opcion = input("\nSelecciona una opcion: ")

    if opcion == "1":
        datos = ingresar_datos_economicos()

    elif opcion == "2":
        datos = importar_datos_economicos()

    elif opcion == "3":
        datos = obtener_datos_banco_mundial()

    else:
        print("\nOpcion invalida.")
        return None

    if datos is None or datos.empty:
        print("\nNo se obtuvieron datos para analizar.")
        return None

    datos = normalizar_datos_economicos(datos)

    if datos is None:
        return None

    estadisticas = calcular_estadisticas_economicas(datos)

    if estadisticas is None:
        return None

    mostrar_resultados_economicos(datos, estadisticas)

    return datos


# ================================
# 2. INGRESO MANUAL
# ================================

def ingresar_datos_economicos():

    print("\n--- INGRESO MANUAL ---")

    print("\nSelecciona el indicador:")
    print("1. Inflacion")
    print("2. PIB")
    print("3. Desempleo")
    print("4. Tipo de cambio")

    opcion = input("\nSelecciona una opcion: ")

    indicadores = {
        "1": "Inflacion",
        "2": "PIB",
        "3": "Desempleo",
        "4": "Tipo de cambio"
    }

    if opcion not in indicadores:
        print("\nIndicador invalido.")
        return None

    indicador = indicadores[opcion]

    pais = input("\nPais: ").strip()

    if not pais:
        print("\nDebes introducir un pais.")
        return None

    frecuencia = input("Frecuencia (Anual, Trimestral, Mensual o Diaria): ").strip()
    tipo_dato = input("Tipo de dato (ej. inflación anual): ").strip()

    unidad = ""

    if indicador in ["Inflacion", "Desempleo"]:
        unidad = "%"

    elif indicador == "PIB":
        unidad = input("Unidad monetaria (ej. millones de USD): ").strip()

    else:
        moneda_base = input("Moneda base (ej. USD): ").strip().upper()
        moneda_cotizada = input("Moneda cotizada (ej. MXN): ").strip().upper()

        if not moneda_base or not moneda_cotizada:
            print("\nDebes indicar ambas monedas.")
            return None

        unidad = f"{moneda_cotizada} por {moneda_base}"

    registros = []

    while True:

        print("\n--- NUEVO REGISTRO ---")

        periodo = input("Periodo (ej. 2025, 2025-Q1 o 2025-01): ").strip()

        try:
            valor = float(input("Valor: "))
        except ValueError:
            print("\nEl valor debe ser numerico.")
            continue

        registro = {
            "indicador": indicador,
            "pais": pais,
            "periodo": periodo,
            "valor": valor,
            "unidad": unidad,
            "frecuencia": frecuencia,
            "tipo_dato": tipo_dato,
            "fuente": "Manual"
        }

        if indicador == "Tipo de cambio":
            registro["moneda_base"] = moneda_base
            registro["moneda_cotizada"] = moneda_cotizada

        registros.append(registro)

        continuar = input("\nDeseas agregar otro periodo? (s/n): ").strip().lower()

        if continuar != "s":
            break

    return pd.DataFrame(registros)


# ================================
# 3. IMPORTACION DE ARCHIVO TXT
# ================================

def importar_datos_economicos():

    print("\n--- IMPORTACION DE ARCHIVO TXT ---")
    print("1. Archivo en la carpeta del programa")
    print("2. Archivo en otra ubicacion")

    opcion = input("\nSelecciona una opcion: ")

    if opcion == "1":

        nombre = input("Nombre del archivo (ej. datos.txt): ")

        ruta = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            nombre
        )

    elif opcion == "2":

        ruta = input("Introduce la ruta completa: ").strip().strip('"')

    else:
        print("\nOpcion invalida.")
        return None

    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()

    except FileNotFoundError:
        print("\nNo se encontro el archivo.")
        return None

    except UnicodeDecodeError:
        print("\nNo se pudo interpretar el archivo.")
        return None

    registros = []

    # Cada registro debe estar separado por una linea vacia
    bloques = contenido.strip().split("\n\n")

    for bloque in bloques:

        registro = {}

        for linea in bloque.splitlines():

            if ":" not in linea:
                continue

            clave, valor = linea.split(":", 1)

            registro[clave.strip().lower()] = valor.strip()

        try:
            dato = {
                "indicador": registro["indicador"],
                "pais": registro["pais"],
                "periodo": registro["periodo"],
                "valor": float(registro["valor"]),
                "unidad": registro["unidad"],
                "frecuencia": registro["frecuencia"],
                "tipo_dato": registro["tipo_dato"],
                "fuente": "TXT"
            }

            if dato["indicador"].lower() == "tipo de cambio":
                dato["moneda_base"] = registro["moneda_base"]
                dato["moneda_cotizada"] = registro["moneda_cotizada"]

            registros.append(dato)

        except (KeyError, ValueError):
            print("\nSe encontro un registro incompleto o invalido.")
            return None

    if not registros:
        print("\nEl archivo no contiene registros validos.")
        return None

    return pd.DataFrame(registros)


# ================================
# 4. CONSULTA AL BANCO MUNDIAL
# ================================

def obtener_datos_banco_mundial():

    print("\n--- CONSULTA AL BANCO MUNDIAL ---")

    pais = input("Codigo ISO3 del pais (ej. MEX, USA, JPN): ").strip().upper()

    if len(pais) != 3 or not pais.isalpha():
        print("\nEl codigo del pais debe tener tres letras.")
        return None

    print("\nSelecciona el indicador:")
    print("1. Inflacion")
    print("2. PIB")
    print("3. Desempleo")
    print("4. Tipo de cambio")

    opcion = input("\nSelecciona una opcion: ")

    indicadores = {
        "1": ("Inflacion", "FP.CPI.TOTL.ZG", "%", "Inflacion anual"),
        "2": ("PIB", "NY.GDP.MKTP.CD", "USD corrientes", "PIB nominal"),
        "3": ("Desempleo", "SL.UEM.TOTL.ZS", "%", "Tasa de desempleo"),
        "4": ("Tipo de cambio", "PA.NUS.FCRF", "Moneda local por USD", "Tipo de cambio oficial")
    }

    if opcion not in indicadores:
        print("\nIndicador invalido.")
        return None

    indicador, codigo, unidad, tipo_dato = indicadores[opcion]

    try:
        anio_inicio = int(input("\nAño inicial: "))
        anio_fin = int(input("Año final: "))

        if anio_inicio < 1900 or anio_fin < anio_inicio:
            print("\nPeriodo de consulta invalido.")
            return None

    except ValueError:
        print("\nLos anos deben ser numericos.")
        return None

    url = (
        f"https://api.worldbank.org/v2/country/{pais}/indicator/{codigo}"
    )

    parametros = {
        "date": f"{anio_inicio}:{anio_fin}",
        "format": "json",
        "per_page": 1000
    }

    try:
        respuesta = requests.get(
            url,
            params=parametros,
            timeout=20
        )

        respuesta.raise_for_status()
        resultado = respuesta.json()

    except requests.RequestException:
        print("\nNo fue posible conectar con el Banco Mundial.")
        return None

    except ValueError:
        print("\nLa respuesta de la API no tiene un formato valido.")
        return None

    if not isinstance(resultado, list) or len(resultado) < 2:
        print("\nNo se encontraron datos para la consulta.")
        return None

    observaciones = resultado[1]

    if not observaciones:
        print("\nNo existen registros disponibles para ese periodo.")
        return None

    registros = []

    for observacion in observaciones:

        valor = observacion.get("value")

        # El Banco Mundial puede devolver valores nulos
        if valor is None:
            continue

        registro = {
            "indicador": indicador,
            "pais": observacion["country"]["value"],
            "periodo": observacion["date"],
            "valor": float(valor),
            "unidad": unidad,
            "frecuencia": "Anual",
            "tipo_dato": tipo_dato,
            "fuente": "Banco Mundial"
        }

        if indicador == "Tipo de cambio":
            registro["moneda_base"] = "USD"
            registro["moneda_cotizada"] = "Moneda local"

        registros.append(registro)

    if not registros:
        print("\nNo hay valores disponibles en los periodos solicitados.")
        return None

    return pd.DataFrame(registros)


# ================================
# 5. NORMALIZACION DE DATOS
# ================================

def normalizar_datos_economicos(datos):

    columnas = [
        "indicador",
        "pais",
        "periodo",
        "valor",
        "unidad",
        "frecuencia",
        "tipo_dato",
        "fuente"
    ]

    if datos is None or datos.empty:
        return None

    for columna in columnas:

        if columna not in datos.columns:
            print(f"\nFalta la columna: {columna}")
            return None

    datos = datos.copy()

    datos["valor"] = pd.to_numeric(
        datos["valor"],
        errors="coerce"
    )

    datos = datos.dropna(subset=["valor", "periodo"])

    if datos.empty:
        print("\nNo existen valores numericos validos.")
        return None

    # Evitar mezclar paises o indicadores
    if datos["pais"].nunique() != 1:
        print("\nLos registros pertenecen a distintos paises.")
        return None

    if datos["indicador"].nunique() != 1:
        print("\nLos registros contienen distintos indicadores.")
        return None

    if datos["frecuencia"].nunique() != 1:
        print("\nNo se pueden mezclar distintas frecuencias.")
        return None

    if datos["tipo_dato"].nunique() != 1:
        print("\nLos registros tienen distintas definiciones.")
        return None

    # Evitar periodos repetidos
    if datos["periodo"].duplicated().any():
        print("\nExisten periodos duplicados.")
        return None

    datos = datos.sort_values("periodo").reset_index(drop=True)

    return datos


# --------------------------------
# 6. CALCULO DE ESTADISTICAS
# --------------------------------

def calcular_estadisticas_economicas(datos):

    if datos is None or len(datos) < 2:
        print("\nSe necesitan al menos dos registros.")
        return None

    valores = datos["valor"]

    indicador = datos["indicador"].iloc[0]

    estadisticas = {
        "promedio": valores.mean(),
        "maximo": valores.max(),
        "minimo": valores.min(),
        "mediana": valores.median()
    }

    inicial = valores.iloc[0]
    final = valores.iloc[-1]

    if indicador in ["Inflacion", "Desempleo"]:

        estadisticas["variacion"] = final - inicial
        estadisticas["unidad_variacion"] = "Puntos porcentuales"

    else:

        if inicial == 0:
            print("\nNo se puede calcular la variacion porcentual.")
            return estadisticas

        estadisticas["variacion_porcentual"] = (
            (final - inicial) / inicial
        ) * 100

    return estadisticas


# --------------------------------
# 7. MOSTRAR RESULTADOS
# --------------------------------

def mostrar_resultados_economicos(datos, estadisticas):

    print("\n========================================")
    print("       RESULTADOS ECONOMICOS")
    print("========================================")

    print(f"\nPais: {datos['pais'].iloc[0]}")
    print(f"Indicador: {datos['indicador'].iloc[0]}")
    print(f"Fuente: {datos['fuente'].iloc[0]}")

    print("\n--- REGISTROS ---")
    print(datos.to_string(index=False))

    print("\n--- ESTADISTICAS ---")

    for clave, valor in estadisticas.items():

        if isinstance(valor, float):
            print(f"{clave:<30}: {valor:,.4f}")
        else:
            print(f"{clave:<30}: {valor}")

    print("\nAnalisis finalizado.")



# ======================================
# PROGRAMA PRINCIPAL
# ======================================

if not comprobar_bibliotecas():

    print("\nNo se puede ejecutar el programa. Comprueba que todas las bibliotecas necesarias estén instaladas.")
    
else:

    print("======================================")
    print("     ANALIZADOR DE DATOS FINANCIEROS")
    print("======================================")

    # ==================================
    # 1. Solicitar el tipo de análisis
    # ==================================

    print("\n¿Qué tipo de análisis deseas realizar?")
    print("1. Análisis de una empresa")
    print("2. Análisis de un activo bursátil")
    print("3. Análisis de información económica")

    opcion = input("\nSelecciona una opción: ")

    # ==================================
    # 2. Solicitar fechas
    # ==================================

    if opcion in ["1", "2"]:

        fecha_inicio = input(
            "\nIngresa la fecha de inicio (YYYY-MM-DD): "
        )

        fecha_fin = input(
            "Ingresa la fecha de fin (YYYY-MM-DD): "
        )

        try:

            fecha_inicio_obj = datetime.strptime(
                fecha_inicio,
                "%Y-%m-%d"
            )

            fecha_fin_obj = datetime.strptime(
                fecha_fin,
                "%Y-%m-%d"
            )

        except ValueError:

            print("\nFormato de fecha inválido.")
            print("Utiliza el formato YYYY-MM-DD.")

        else:

            if fecha_inicio_obj >= fecha_fin_obj:

                print("\nLa fecha de inicio debe ser anterior")
                print("a la fecha final.")

            else:

                print("\nLas fechas tienen un formato válido.")

                # ==================================
                # 3. Seleccionar empresa
                # ==================================

                if opcion == "1":

                    print("\nSelecciona una empresa para analizar (escribe el número):")
                    print("1. Apple (AAPL)")
                    print("2. Microsoft (MSFT)")
                    print("3. Amazon (AMZN)")
                    print("4. Google (GOOGL)")
                    print("5. Tesla (TSLA)")
                    print("6. Meta (META)")
                    print("7. Netflix (NFLX)")
                    print("8. Otra empresa")

                    seleccion_empresa = input(
                        "\nSelecciona una opción: "
                    )

                    if seleccion_empresa == "1":
                        ticker = "AAPL"

                    elif seleccion_empresa == "2":
                        ticker = "MSFT"

                    elif seleccion_empresa == "3":
                        ticker = "AMZN"

                    elif seleccion_empresa == "4":
                        ticker = "GOOGL"

                    elif seleccion_empresa == "5":
                        ticker = "TSLA"

                    elif seleccion_empresa == "6":
                        ticker = "META"

                    elif seleccion_empresa == "7":
                        ticker = "NFLX"

                    elif seleccion_empresa == "8":

                        ticker = input(
                            "\nIntroduce el ticker de la empresa "
                            "(ejemplo: AAPL): "
                        ).upper()

                    else:

                        print("\nOpción inválida.")
                        ticker = None

                    if ticker is not None:

                        print(
                            "\nHas seleccionado el análisis "
                            "de una empresa."
                        )

                        print("\n======================================")
                        print("      INFORMACIÓN GENERAL")
                        print("======================================")
                        analizar_empresa(ticker)
                        print("Gracias por utilizar el Analizador de Datos Financieros.")

                # ==================================
                # OPCIÓN 2
                # ==================================

                elif opcion == "2":

                    print(
                        "\nHas seleccionado el análisis "
                        "de un activo bursátil."
                    )

                    ticker = input(
                        "\nIntroduce el ticker del activo "
                        "(ejemplo: AAPL): "
                    ).upper()

                    resultado = analizar_activo(
                        ticker,
                        fecha_inicio,
                        fecha_fin
                    )

                    if resultado is not None:

                        print("\n======================================")
                        print("       RESULTADOS DEL ANÁLISIS")
                        print("======================================")

                        print(resultado)


                # ==================================
                # OPCIÓN 3
                # ==================================

    elif opcion == "3":

        print(
                        "Has seleccionado el análisis "
                        "de información económica."
                    )
        print("En esta sección se analizarán los siguientes datos económicos:")
        print("==============================================================")
        print("Inflación")
        print("Producto interno bruto (PIB)")
        print("Tasa de desempleo")
        print("Tipo de cambio")
        print("==============================================================")
        analizar_informacion_economica()
    else:

                    print(
                        "\nOpción inválida. Por favor, vuelve a ejecutar "
                        "el programa y selecciona una opción válida."
                    )
