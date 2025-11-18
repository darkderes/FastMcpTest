from fastmcp import FastMCP
import datetime
import random

# Crear instancia del servidor MCP
mcp = FastMCP("Tutorial MCP Server")

# ===== HERRAMIENTAS BÁSICAS =====

@mcp.tool()
def suma(a: int, b: int) -> int:
    """Suma dos números enteros.
    
    Args:
        a: Primer número
        b: Segundo número
    
    Returns:
        La suma de a y b
    """
    return a + b

@mcp.tool()
def calcular_area_circulo(radio: float) -> dict:
    """Calcula el área de un círculo dado su radio.
    
    Args:
        radio: El radio del círculo
    
    Returns:
        Diccionario con el radio y el área calculada
    """
    import math
    area = math.pi * radio ** 2
    return {
        "radio": radio,
        "area": round(area, 2),
        "formula": "π × r²"
    }

# ===== HERRAMIENTAS CON STRINGS =====

@mcp.tool()
def invertir_texto(texto: str) -> str:
    """Invierte el orden de los caracteres en un texto.
    
    Args:
        texto: El texto a invertir
    
    Returns:
        El texto invertido
    """
    return texto[::-1]

@mcp.tool()
def contar_palabras(texto: str) -> dict:
    """Analiza un texto y devuelve estadísticas sobre él.
    
    Args:
        texto: El texto a analizar
    
    Returns:
        Diccionario con estadísticas del texto
    """
    palabras = texto.split()
    return {
        "num_palabras": len(palabras),
        "num_caracteres": len(texto),
        "num_caracteres_sin_espacios": len(texto.replace(" ", "")),
        "palabra_mas_larga": max(palabras, key=len) if palabras else ""
    }

# ===== HERRAMIENTAS CON LISTAS =====

@mcp.tool()
def generar_numeros_aleatorios(cantidad: int, minimo: int = 1, maximo: int = 100) -> list:
    """Genera una lista de números aleatorios.
    
    Args:
        cantidad: Cuántos números generar
        minimo: Valor mínimo (por defecto 1)
        maximo: Valor máximo (por defecto 100)
    
    Returns:
        Lista de números aleatorios
    """
    return [random.randint(minimo, maximo) for _ in range(cantidad)]

@mcp.tool()
def estadisticas_lista(numeros: list) -> dict:
    """Calcula estadísticas de una lista de números.
    
    Args:
        numeros: Lista de números a analizar
    
    Returns:
        Diccionario con estadísticas
    """
    if not numeros:
        return {"error": "La lista está vacía"}
    
    return {
        "suma": sum(numeros),
        "promedio": sum(numeros) / len(numeros),
        "minimo": min(numeros),
        "maximo": max(numeros),
        "cantidad": len(numeros)
    }

# ===== HERRAMIENTAS DE FECHA/HORA =====

@mcp.tool()
def obtener_fecha_actual() -> dict:
    """Obtiene la fecha y hora actual del sistema.
    
    Returns:
        Diccionario con información de fecha y hora
    """
    ahora = datetime.datetime.now()
    return {
        "fecha": ahora.strftime("%Y-%m-%d"),
        "hora": ahora.strftime("%H:%M:%S"),
        "dia_semana": ahora.strftime("%A"),
        "timestamp": ahora.timestamp()
    }

@mcp.tool()
def calcular_edad(fecha_nacimiento: str) -> dict:
    """Calcula la edad basándose en una fecha de nacimiento.
    
    Args:
        fecha_nacimiento: Fecha en formato YYYY-MM-DD
    
    Returns:
        Diccionario con la edad en años, meses y días
    """
    try:
        nacimiento = datetime.datetime.strptime(fecha_nacimiento, "%Y-%m-%d")
        hoy = datetime.datetime.now()
        edad = hoy.year - nacimiento.year - ((hoy.month, hoy.day) < (nacimiento.month, nacimiento.day))
        
        return {
            "fecha_nacimiento": fecha_nacimiento,
            "edad_años": edad,
            "dias_vividos": (hoy - nacimiento).days
        }
    except ValueError:
        return {"error": "Formato de fecha inválido. Use YYYY-MM-DD"}

# ===== RECURSOS (datos que el servidor puede proporcionar) =====

@mcp.resource("config://server-info")
def obtener_info_servidor() -> str:
    """Proporciona información sobre el servidor MCP."""
    return """
    Este es un servidor MCP de tutorial que incluye:
    - Operaciones matemáticas básicas
    - Manipulación de texto
    - Análisis de listas
    - Funciones de fecha/hora
    - Generación de datos aleatorios
    """

if __name__ == "__main__":
    mcp.run()