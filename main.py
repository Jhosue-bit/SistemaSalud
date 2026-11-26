
from sistema_salud import SistemaSalud


def mostrar_menu():
    print("\n===================================")
    print("       SISTEMA DE SALUD")
    print("===================================")
    print("1. Registrar paciente")
    print("2. Mostrar pacientes")
    print("3. Registrar cita")
    print("4. Mostrar citas")
    print("5. Registrar atención médica")
    print("6. Mostrar atenciones médicas")
    print("7. Mostrar resumen general")
    print("8. Guardar datos")
    print("9. Salir")
    print("===================================")



def mostrar_detalles(registro, nivel=0):
    sangria = "    " * nivel

    for campo, valor in registro.items():

        # Evitar mostrar DNI y teléfono en los listados
        if campo in ("dni", "telefono"):
            continue

        nombre_campo = campo.replace("_", " ").capitalize()

        if isinstance(valor, dict):
            print(f"{sangria}{nombre_campo}:")
            mostrar_detalles(valor, nivel + 1)
        else:
            print(f"{sangria}{nombre_campo}: {valor}")


def mostrar_registros(titulo, registros):
    print(f"\n{titulo}")
    print("=" * 50)

    if not registros:
        print("No hay registros disponibles.")
        return

    for numero, registro in enumerate(registros, start=1):
        print(f"\nRegistro N° {numero}")
        print("-" * 50)

        mostrar_detalles(registro)

        print("-" * 50)



def ejecutar_sistema():
    sistema = SistemaSalud()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                print("\nREGISTRAR PACIENTE")

                id_paciente = input("ID: ").strip()
                nombres = input("Nombres: ").strip()
                apellidos = input("Apellidos: ").strip()
                dni = input("DNI: ").strip()
                telefono = input("Teléfono: ").strip()

                if not all([
                    id_paciente, nombres, apellidos, dni, telefono
                ]):
                    raise ValueError("Todos los campos son obligatorios.")

                sistema.registrar_paciente(
                    id_paciente, nombres, apellidos, dni, telefono
                )

                print("Paciente registrado correctamente.")

            elif opcion == "2":
                mostrar_registros(
                    "LISTA DE PACIENTES",
                    sistema.listar_pacientes()
                )

            elif opcion == "3":
                print("\nREGISTRAR CITA")

                id_cita = input("ID de la cita: ").strip()
                id_paciente = input("ID del paciente: ").strip()
                fecha = input("Fecha: ").strip()
                hora = input("Hora: ").strip()
                motivo = input("Motivo: ").strip()

                if not all([id_cita, id_paciente, fecha, hora, motivo]):
                    raise ValueError("Todos los campos son obligatorios.")

                sistema.registrar_cita(
                    id_cita, id_paciente, fecha, hora, motivo
                )

                print("Cita registrada correctamente.")

            elif opcion == "4":
                mostrar_registros(
                    "LISTA DE CITAS",
                    sistema.listar_citas()
                )

            elif opcion == "5":
                print("\nREGISTRAR ATENCIÓN MÉDICA")

                id_atencion = input("ID de la atención: ").strip()
                id_cita = input("ID de la cita: ").strip()
                diagnostico = input("Diagnóstico: ").strip()
                tratamiento = input("Tratamiento: ").strip()
                observaciones = input("Observaciones: ").strip()

                if not all([
                    id_atencion, id_cita, diagnostico, tratamiento
                ]):
                    raise ValueError(
                        "Los campos ID, cita, diagnóstico y tratamiento "
                        "son obligatorios."
                    )

                sistema.registrar_atencion(
                    id_atencion, id_cita, diagnostico,
                    tratamiento, observaciones
                )

                print("Atención médica registrada correctamente.")

            elif opcion == "6":
                mostrar_registros(
                    "LISTA DE ATENCIONES MÉDICAS",
                    sistema.listar_atenciones()
                )

            elif opcion == "7":
                print("\nRESUMEN GENERAL")
                print("=" * 35)

                resumen = sistema.mostrar_resumen()

                for concepto, cantidad in resumen.items():
                    print(f"{concepto.replace('_', ' ').capitalize()}: {cantidad}")

            elif opcion == "8":
                sistema.guardar_datos()
                print("Datos guardados correctamente.")

            elif opcion == "9":
                sistema.guardar_datos()
                print("Datos guardados. Hasta luego.")
                break

            else:
                print("Opción no válida. Intente nuevamente.")

        except ValueError as error:
            print(f"Error: {error}")

        except Exception as error:
            print(f"Ocurrió un error inesperado: {error}")


if __name__ == "__main__":
    ejecutar_sistema()
