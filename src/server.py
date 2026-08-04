from mcp.server.fastmcp import FastMCP

# Creamos una instancia del servidor MCP.
mcp = FastMCP(
    name="Teradata MCP Lab",
    instructions=(
        "Servidor MCP de aprendizaje para validar archivos, "
        "consultar Teradata y practicar agentes de IA."
    ),
)


@mcp.tool()
def saludar(nombre: str) -> str:
    """Devuelve un saludo personalizado."""

    return f"Hola, {nombre}. Tu primer servidor MCP está funcionando."


def main() -> None:
    """Inicia el servidor MCP utilizando el transporte estándar de entrada y salida."""

    mcp.run()


if __name__ == "__main__":
    main()