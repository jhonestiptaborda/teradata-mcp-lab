from pathlib import Path

from mcp.server.fastmcp import FastMCP

# Creamos una instancia del servidor MCP.
mcp = FastMCP(
    name="Teradata MCP Lab",
    instructions=(
        "Servidor MCP de aprendizaje para validar archivos, "
        "consultar Teradata y practicar agentes de IA."
    ),
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIRECTORY = PROJECT_ROOT / "data"

EXPECTED_BANK_FILES = (
    "accounts.csv",
    "branches.csv",
    "cards.csv",
    "customers.csv",
    "loans.csv",
    "merchants.csv",
)

@mcp.tool()
def saludar(nombre: str) -> str:
    """Devuelve un saludo personalizado."""

    return f"Hola, {nombre}. Tu primer servidor MCP está funcionando."

@mcp.tool()
def validar_archivos_bancarios() -> dict[str, object]:
    """Valida existencia y contenido de los archivos bancarios esperados."""

    archivos: list[dict[str, object]] = []
    archivos_faltantes: list[str] = []
    archivos_vacios: list[str] = []

    for nombre_archivo in EXPECTED_BANK_FILES:
        ruta_archivo = DATA_DIRECTORY / nombre_archivo
        existe = ruta_archivo.is_file()
        tamano_bytes = ruta_archivo.stat().st_size if existe else 0
        tiene_contenido = existe and tamano_bytes > 0

        if not existe:
            archivos_faltantes.append(nombre_archivo)
        elif tamano_bytes == 0:
            archivos_vacios.append(nombre_archivo)

        archivos.append(
            {
                "nombre": nombre_archivo,
                "ruta": str(ruta_archivo),
                "existe": existe,
                "tamano_bytes": tamano_bytes,
                "tiene_contenido": tiene_contenido,
            }
        )

    total_validos = sum(
        1 for archivo in archivos if archivo["tiene_contenido"]
    )

    return {
        "directorio": str(DATA_DIRECTORY),
        "total_esperados": len(EXPECTED_BANK_FILES),
        "total_encontrados": len(EXPECTED_BANK_FILES) - len(archivos_faltantes),
        "total_validos": total_validos,
        "conjunto_completo": not archivos_faltantes,
        "conjunto_valido": not archivos_faltantes and not archivos_vacios,
        "archivos_faltantes": archivos_faltantes,
        "archivos_vacios": archivos_vacios,
        "archivos": archivos,
    }

def main() -> None:
    """Inicia el servidor MCP utilizando el transporte estándar de entrada y salida."""

    mcp.run()


if __name__ == "__main__":
    main()