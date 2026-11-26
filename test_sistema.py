from cryptography.fernet import Fernet

from conexion_datos import ConexionDatos
from sistema_salud import SistemaSalud

import pytest

from persona import Persona
from paciente import Paciente
from gestor_pacientes import GestorPacientes


def test_crear_persona():
    persona = Persona("P001", "Ana", "Torres")

    assert persona.obtener_id() == "P001"
    assert persona.obtener_nombres() == "Ana"
    assert persona.obtener_apellidos() == "Torres"


def test_persona_sin_nombre():
    with pytest.raises(ValueError):
        Persona("P001", "", "Torres")


def test_crear_paciente():
    paciente = Paciente(
        "P001", "Ana", "Torres",
        "12345678", "987654321"
    )

    assert paciente.obtener_dni() == "12345678"
    assert paciente.obtener_telefono() == "987654321"


def test_paciente_sin_dni():
    with pytest.raises(ValueError):
        Paciente("P001", "Ana", "Torres", "", "987654321")


def test_registrar_paciente():
    gestor = GestorPacientes()
    paciente = Paciente(
        "P001", "Ana", "Torres",
        "12345678", "987654321"
    )

    gestor.registrar_paciente(paciente)

    assert gestor.contar_pacientes() == 1
    assert gestor.buscar_paciente("P001") is paciente


def test_paciente_duplicado():
    gestor = GestorPacientes()

    paciente = Paciente(
        "P001", "Ana", "Torres",
        "12345678", "987654321"
    )

    gestor.registrar_paciente(paciente)

    with pytest.raises(ValueError):
        gestor.registrar_paciente(paciente)


from cita import Cita
from atencion_medica import AtencionMedica
from gestor_citas import GestorCitas
from gestor_atenciones import GestorAtenciones
from reporte import Reporte


def crear_paciente_prueba():
    return Paciente(
        "P100", "Maria", "Lopez",
        "87654321", "987654321"
    )


def crear_cita_prueba():
    paciente = crear_paciente_prueba()
    return Cita(
        "C100", paciente,
        "2026-11-20", "10:00",
        "Consulta general"
    )


def test_registrar_cita():
    gestor = GestorCitas()
    cita = crear_cita_prueba()

    gestor.registrar_cita(cita)

    assert gestor.contar_citas() == 1
    assert gestor.buscar_cita("C100") is cita


def test_cita_duplicada():
    gestor = GestorCitas()
    cita = crear_cita_prueba()

    gestor.registrar_cita(cita)

    with pytest.raises(ValueError):
        gestor.registrar_cita(cita)


def test_cambiar_estado_cita():
    cita = crear_cita_prueba()

    cita.cambiar_estado("Atendida")

    assert cita.obtener_estado() == "Atendida"


def test_estado_cita_invalido():
    cita = crear_cita_prueba()

    with pytest.raises(ValueError):
        cita.cambiar_estado("Desconocido")


def test_registrar_atencion():
    gestor = GestorAtenciones()
    cita = crear_cita_prueba()

    atencion = AtencionMedica(
        "A100", cita,
        "Diagnostico de prueba",
        "Tratamiento de prueba",
        "Sin observaciones"
    )

    gestor.registrar_atencion(atencion)

    assert gestor.contar_atenciones() == 1
    assert gestor.buscar_atencion("A100") is atencion


def test_generar_reporte():
    gestor_pacientes = GestorPacientes()
    gestor_citas = GestorCitas()
    gestor_atenciones = GestorAtenciones()

    paciente = crear_paciente_prueba()
    gestor_pacientes.registrar_paciente(paciente)

    cita = Cita(
        "C100", paciente,
        "2026-11-20", "10:00",
        "Consulta general"
    )
    gestor_citas.registrar_cita(cita)

    reporte = Reporte(
        gestor_pacientes,
        gestor_citas,
        gestor_atenciones
    )

    resumen = reporte.generar_resumen()

    assert resumen["total_pacientes"] == 1
    assert resumen["total_citas"] == 1
    assert resumen["total_atenciones"] == 0
    assert len(reporte.obtener_citas_pendientes()) == 1



def test_filtrar_citas_pendientes():
    gestor_pacientes = GestorPacientes()
    gestor_citas = GestorCitas()
    gestor_atenciones = GestorAtenciones()

    paciente = crear_paciente_prueba()
    gestor_pacientes.registrar_paciente(paciente)

    cita1 = Cita(
        "C101", paciente,
        "2026-11-26", "10:00",
        "Consulta general"
    )

    cita2 = Cita(
        "C102", paciente,
        "2026-11-26", "11:00",
        "Control medico"
    )

    cita2.cambiar_estado("Atendida")

    gestor_citas.registrar_cita(cita1)
    gestor_citas.registrar_cita(cita2)

    reporte = Reporte(
        gestor_pacientes,
        gestor_citas,
        gestor_atenciones
    )

    pendientes = reporte.obtener_citas_pendientes()

    assert len(pendientes) == 1
    assert pendientes[0]["estado"] == "Pendiente"


def test_reporte_pacientes_sin_datos_sensibles():
    gestor_pacientes = GestorPacientes()
    gestor_citas = GestorCitas()
    gestor_atenciones = GestorAtenciones()

    paciente = crear_paciente_prueba()
    gestor_pacientes.registrar_paciente(paciente)

    reporte = Reporte(
        gestor_pacientes,
        gestor_citas,
        gestor_atenciones
    )

    resultado = reporte.generar_reporte_pacientes()

    assert len(resultado) == 1
    assert resultado[0] == {
        "id": "P100",
        "nombres": "Maria",
        "apellidos": "Lopez"
    }

    assert "dni" not in resultado[0]
    assert "telefono" not in resultado[0]


def test_patron_singleton():
    conexion1 = ConexionDatos.obtener_instancia()
    conexion2 = ConexionDatos.obtener_instancia()
    conexion3 = ConexionDatos()

    assert conexion1 is conexion2
    assert conexion1 is conexion3


def test_patron_fachada(monkeypatch):
    monkeypatch.setattr(
        ConexionDatos,
        "cargar_datos",
        lambda self, nombre_archivo: []
    )

    sistema = SistemaSalud()

    sistema.registrar_paciente(
        "P200", "Ana", "Torres",
        "12345678", "987654321"
    )

    sistema.registrar_cita(
        "C200", "P200",
        "2026-11-26", "10:00",
        "Consulta general"
    )

    sistema.registrar_atencion(
        "A200", "C200",
        "Diagnostico de prueba",
        "Tratamiento de prueba",
        "Sin observaciones"
    )

    resumen = sistema.mostrar_resumen()

    assert resumen["total_pacientes"] == 1
    assert resumen["total_citas"] == 1
    assert resumen["total_atenciones"] == 1
    assert sistema.listar_citas()[0]["estado"] == "Atendida"


def test_fachada_paciente_inexistente(monkeypatch):
    monkeypatch.setattr(
        ConexionDatos,
        "cargar_datos",
        lambda self, nombre_archivo: []
    )

    sistema = SistemaSalud()

    with pytest.raises(ValueError):
        sistema.registrar_cita(
            "C300", "P999",
            "2026-11-26", "11:00",
            "Consulta general"
        )



def test_principio_sustitucion_liskov():
    def obtener_datos_generales(persona: Persona):
        datos = persona.obtener_datos()

        return (
            datos["id"],
            datos["nombres"],
            datos["apellidos"]
        )

    persona = Persona(
        "P400", "Ana", "Torres"
    )

    paciente = Paciente(
        "P400", "Ana", "Torres",
        "12345678", "987654321"
    )

    assert isinstance(paciente, Persona)

    assert obtener_datos_generales(persona) == (
        "P400", "Ana", "Torres"
    )

    assert obtener_datos_generales(paciente) == (
        "P400", "Ana", "Torres"
    )


def test_gestor_pacientes_dni_duplicado():
    gestor = GestorPacientes()

    paciente1 = Paciente(
        "P401", "Ana", "Torres",
        "12345678", "987654321"
    )

    paciente2 = Paciente(
        "P402", "Maria", "Lopez",
        "12345678", "987654322"
    )

    gestor.registrar_paciente(paciente1)

    with pytest.raises(
        ValueError,
        match="Ya existe un paciente con ese DNI."
    ):
        gestor.registrar_paciente(paciente2)

    assert gestor.contar_pacientes() == 1



# Entorno aislado para las pruebas de cifrado
@pytest.fixture
def conexion_temporal(tmp_path, monkeypatch):
    carpeta_datos = tmp_path / "Datos"
    carpeta_datos.mkdir()

    cifrador = Fernet(Fernet.generate_key())

    conexion = ConexionDatos.obtener_instancia()

    monkeypatch.setattr(
        conexion,
        "_ConexionDatos__carpeta_datos",
        str(carpeta_datos)
    )

    monkeypatch.setattr(
        conexion,
        "_ConexionDatos__cifrador",
        cifrador
    )

    return conexion, carpeta_datos


# Prueba 20: almacenamiento cifrado
def test_almacenamiento_cifrado(conexion_temporal):
    conexion, carpeta = conexion_temporal

    datos = [
        {
            "id": "P001",
            "nombres": "Paciente Ficticio",
            "dni": "00000001"
        }
    ]

    conexion.guardar_datos("pacientes.json", datos)

    archivo = carpeta / "pacientes.enc"

    assert archivo.exists()

    contenido = archivo.read_bytes()

    assert b"Paciente Ficticio" not in contenido
    assert b"00000001" not in contenido
    assert not (carpeta / "pacientes.json").exists()


# Prueba 21: descifrado correcto
def test_descifrado_correcto(conexion_temporal):
    conexion, carpeta = conexion_temporal

    datos = [
        {
            "id": "P002",
            "nombres": "Paciente de prueba"
        }
    ]

    conexion.guardar_datos("pacientes.json", datos)

    recuperados = conexion.cargar_datos("pacientes.json")

    assert recuperados == datos


# Prueba 22: detección de archivos alterados
def test_archivo_cifrado_alterado(conexion_temporal):
    conexion, carpeta = conexion_temporal

    conexion.guardar_datos(
        "pacientes.json",
        [{"id": "P003"}]
    )

    archivo = carpeta / "pacientes.enc"

    contenido = archivo.read_bytes()

    archivo.write_bytes(b"X" + contenido[1:])

    with pytest.raises(
        ValueError,
        match="No se pudo descifrar"
    ):
        conexion.cargar_datos("pacientes.json")


# Prueba 23: detección de clave incorrecta
def test_clave_incorrecta(conexion_temporal, monkeypatch):
    conexion, carpeta = conexion_temporal

    conexion.guardar_datos(
        "pacientes.json",
        [{"id": "P004"}]
    )

    cifrador_incorrecto = Fernet(Fernet.generate_key())

    monkeypatch.setattr(
        conexion,
        "_ConexionDatos__cifrador",
        cifrador_incorrecto
    )

    with pytest.raises(
        ValueError,
        match="No se pudo descifrar"
    ):
        conexion.cargar_datos("pacientes.json")


# Prueba 24: persistencia de registros cifrados
def test_persistencia_cifrada(conexion_temporal):
    conexion, carpeta = conexion_temporal

    sistema = SistemaSalud()

    sistema.registrar_paciente(
        "P500",
        "Paciente",
        "Ficticio",
        "00000005",
        "900000005"
    )

    sistema.registrar_cita(
        "C500",
        "P500",
        "2026-12-01",
        "10:00",
        "Consulta de prueba"
    )

    sistema.registrar_atencion(
        "A500",
        "C500",
        "Diagnostico de prueba",
        "Tratamiento de prueba",
        "Observacion de prueba"
    )

    sistema.guardar_datos()

    assert (carpeta / "pacientes.enc").exists()
    assert (carpeta / "citas.enc").exists()
    assert (carpeta / "atenciones.enc").exists()

    sistema_recuperado = SistemaSalud()

    assert sistema_recuperado.mostrar_resumen() == {
        "total_pacientes": 1,
        "total_citas": 1,
        "total_atenciones": 1
    }

    assert (
        sistema_recuperado.listar_pacientes()
        == sistema.listar_pacientes()
    )

    assert (
        sistema_recuperado.listar_citas()
        == sistema.listar_citas()
    )

    assert (
        sistema_recuperado.listar_atenciones()
        == sistema.listar_atenciones()
    )
