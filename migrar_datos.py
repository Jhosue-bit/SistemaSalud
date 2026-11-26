
import json
from pathlib import Path
from conexion_datos import ConexionDatos


def migrar_datos():
    conexion = ConexionDatos.obtener_instancia()

    archivos = [
        "pacientes.json",
        "citas.json",
        "atenciones.json"
    ]

    print("\nMIGRACIÓN DE DATOS")
    print("=" * 50)

    for nombre in archivos:
        ruta_original = Path("Datos") / nombre
        ruta_cifrada = ruta_original.with_suffix(".enc")

        if not ruta_original.exists():
            print(f"{nombre}: archivo no encontrado.")
            continue

        try:
            with ruta_original.open(
                "r", encoding="utf-8"
            ) as archivo:
                datos = json.load(archivo)

            if not isinstance(datos, list):
                raise ValueError(
                    "El archivo debe contener una lista."
                )

            if ruta_cifrada.exists():
                print(f"{nombre}: ya existe un archivo cifrado.")
                continue

            conexion.guardar_datos(nombre, datos)

            datos_recuperados = conexion.cargar_datos(nombre)

            if datos_recuperados != datos:
                raise ValueError(
                    "Los datos recuperados no coinciden."
                )

            print(f"{nombre}: migración correcta.")
            print(f"Registros verificados: {len(datos)}")
            print("-" * 50)

        except (OSError, ValueError) as error:
            print(f"Error al migrar {nombre}: {error}")
            print("Migración interrumpida.")
            return

    print("Proceso de migración finalizado.")


if __name__ == "__main__":
    migrar_datos()
