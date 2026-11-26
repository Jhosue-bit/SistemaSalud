
import json
import os
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken


class ConexionDatos:
    """
    Administra el almacenamiento cifrado de datos JSON.
    Implementa el patrón Singleton.
    """

    __instancia = None

    def __new__(cls):
        if cls.__instancia is None:
            cls.__instancia = super().__new__(cls)

        return cls.__instancia

    def __init__(self):
        if hasattr(self, "_inicializado"):
            return

        self.__carpeta_datos = "Datos"
        os.makedirs(self.__carpeta_datos, exist_ok=True)

        self.__cifrador = self.__cargar_clave()

        self._inicializado = True

    # Cargar la clave de cifrado
    def __cargar_clave(self):
        ruta_clave = Path("clave.key")

        if not ruta_clave.is_file():
            raise FileNotFoundError(
                "No se encontró la clave de cifrado."
            )

        try:
            clave = ruta_clave.read_bytes()
            return Fernet(clave)

        except (OSError, ValueError) as error:
            raise ValueError(
                "No se pudo cargar una clave de cifrado válida."
            ) from error

    # Validar el nombre y obtener la ruta
    def __obtener_ruta(self, nombre_archivo):
        if (
            not isinstance(nombre_archivo, str)
            or not nombre_archivo.endswith(".json")
            or os.path.basename(nombre_archivo) != nombre_archivo
        ):
            raise ValueError("Nombre de archivo JSON no válido.")

        nombre_cifrado = nombre_archivo[:-5] + ".enc"

        return os.path.join(
            self.__carpeta_datos,
            nombre_cifrado
        )

    # Cifrar y guardar información
    def guardar_datos(self, nombre_archivo, datos):
        ruta = self.__obtener_ruta(nombre_archivo)

        try:
            contenido_json = json.dumps(
                datos,
                ensure_ascii=False,
                indent=4
            )

            datos_cifrados = self.__cifrador.encrypt(
                contenido_json.encode("utf-8")
            )

            ruta_temporal = ruta + ".tmp"

            with open(ruta_temporal, "wb") as archivo:
                archivo.write(datos_cifrados)

            os.replace(ruta_temporal, ruta)

        except OSError as error:
            raise OSError(
                f"No se pudo guardar el archivo {nombre_archivo}."
            ) from error

    # Leer y descifrar información
    def cargar_datos(self, nombre_archivo):
        ruta = self.__obtener_ruta(nombre_archivo)

        if not os.path.exists(ruta):
            ruta_anterior = os.path.join(
                self.__carpeta_datos,
                nombre_archivo
            )

            if os.path.exists(ruta_anterior):
                raise ValueError(
                    f"El archivo {nombre_archivo} "
                    "todavía requiere migración."
                )

            return []

        try:
            with open(ruta, "rb") as archivo:
                datos_cifrados = archivo.read()

            datos_originales = self.__cifrador.decrypt(
                datos_cifrados
            )

            return json.loads(
                datos_originales.decode("utf-8")
            )

        except InvalidToken as error:
            raise ValueError(
                f"No se pudo descifrar {nombre_archivo}. "
                "La clave es incorrecta o el archivo fue alterado."
            ) from error

        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            raise ValueError(
                f"El archivo {nombre_archivo} "
                "contiene información inválida."
            ) from error

        except OSError as error:
            raise OSError(
                f"No se pudo leer el archivo {nombre_archivo}."
            ) from error

    # Obtener la instancia Singleton
    @classmethod
    def obtener_instancia(cls):
        return cls()
