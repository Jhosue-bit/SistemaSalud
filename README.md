# SistemaSalud

## Descripción del proyecto

SistemaSalud es un módulo de software desarrollado en Python para la gestión de pacientes, citas y atenciones médicas, tomando como contexto el Centro Materno Infantil Buenos Aires de Villa, ubicado en Chorrillos, Lima, Perú.

El proyecto fue desarrollado para el curso de Lenguajes de Programación de la Universidad Privada del Norte (UPN).

## Funcionalidades

- Registro y listado de pacientes.
- Registro y listado de citas médicas.
- Registro y listado de atenciones médicas.
- Actualización del estado de las citas atendidas.
- Generación de reportes y resúmenes generales.
- Validación de datos y prevención de registros duplicados.
- Almacenamiento y recuperación de información cifrada.
- Manejo de errores y excepciones.

## Características técnicas

- Programación orientada a objetos.
- Programación imperativa.
- Elementos de programación funcional mediante map() y filter().
- Encapsulamiento, herencia y polimorfismo.
- Patrones de diseño Singleton y Fachada.
- Aplicación de los principios SOLID de responsabilidad única y sustitución de Liskov.
- Pruebas automatizadas con pytest.
- Cifrado autenticado mediante Fernet.
- Control de versiones mediante Git y GitHub.

## Tecnologías utilizadas

| Tecnología | Versión |
|---|---|
| Python | 3.14.6 |
| Cryptography | 50.0.2 |
| Pytest | 9.2.0 |
| Visual Studio Code | Entorno de desarrollo |
| Git y GitHub | Control de versiones |

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/Jhosue-bit/SistemaSalud.git
cd SistemaSalud
```

### 2. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 3. Generar la clave de cifrado

Para una instalación nueva, ejecutar:

```bash
python -c "from cryptography.fernet import Fernet; from pathlib import Path; f = Path('clave.key').open('xb'); f.write(Fernet.generate_key()); f.close(); print('Clave generada correctamente')"
```

La clave se genera localmente y no debe compartirse ni publicarse.

Si ya existe una clave de cifrado, debe conservarse para recuperar los datos almacenados anteriormente.

## Ejecución del sistema

```bash
python main.py
```

## Menú principal

1. Registrar paciente.
2. Mostrar pacientes.
3. Registrar cita.
4. Mostrar citas.
5. Registrar atención médica.
6. Mostrar atenciones médicas.
7. Resumen general.
8. Guardar datos.
9. Salir.

## Pruebas automatizadas

Después de instalar las dependencias y generar la clave de cifrado, ejecutar:

```bash
python -m pytest -v
```

El proyecto cuenta con 24 pruebas automatizadas que evalúan las funcionalidades principales, las validaciones, las funciones de orden superior, los patrones de diseño y la seguridad del almacenamiento.

## Estructura del proyecto

```text
SistemaSalud/
├── persona.py
├── paciente.py
├── cita.py
├── atencion_medica.py
├── gestor_pacientes.py
├── gestor_citas.py
├── gestor_atenciones.py
├── reporte.py
├── conexion_datos.py
├── sistema_salud.py
├── main.py
├── migrar_datos.py
├── test_sistema.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Seguridad y protección de datos personales

El sistema utiliza Fernet para cifrar la información almacenada localmente.

Los archivos de pacientes, citas y atenciones se guardan con extensión .enc dentro de la carpeta Datos.

La clave de cifrado, los archivos de datos y las copias de seguridad se excluyen del repositorio mediante .gitignore.

Estas medidas contribuyen a la protección de datos personales considerando la Ley N.° 29733, Ley de Protección de Datos Personales del Perú.

Para las pruebas y demostraciones deben utilizarse exclusivamente datos ficticios.

## Limitaciones

- El sistema funciona mediante una interfaz de consola.
- El almacenamiento es local.
- No cuenta con autenticación de usuarios ni control de acceso por roles.
- La protección de la información depende de la conservación segura de la clave de cifrado.
- Es un prototipo académico y no está destinado al uso clínico real.

## Mejoras futuras

- Implementar una interfaz gráfica.
- Incorporar una base de datos.
- Implementar autenticación y autorización de usuarios.
- Incorporar mecanismos de auditoría y control de acceso.

## Información académica

- Universidad: Universidad Privada del Norte.
- Curso: Lenguajes de Programación.
- Proyecto: Desafío Cognitivo.
- Año: 2026.# SistemaSalud

## Descripción del proyecto

SistemaSalud es un módulo de software desarrollado en Python para la gestión de pacientes, citas y atenciones médicas, tomando como contexto el Centro Materno Infantil Buenos Aires de Villa, ubicado en Chorrillos, Lima, Perú.

El proyecto fue desarrollado para el curso de Lenguajes de Programación de la Universidad Privada del Norte (UPN).

## Funcionalidades

- Registro y listado de pacientes.
- Registro y listado de citas médicas.
- Registro y listado de atenciones médicas.
- Actualización del estado de las citas atendidas.
- Generación de reportes y resúmenes generales.
- Validación de datos y prevención de registros duplicados.
- Almacenamiento y recuperación de información cifrada.
- Manejo de errores y excepciones.

## Características técnicas

- Programación orientada a objetos.
- Programación imperativa.
- Elementos de programación funcional mediante map() y filter().
- Encapsulamiento, herencia y polimorfismo.
- Patrones de diseño Singleton y Fachada.
- Aplicación de los principios SOLID de responsabilidad única y sustitución de Liskov.
- Pruebas automatizadas con pytest.
- Cifrado autenticado mediante Fernet.
- Control de versiones mediante Git y GitHub.

## Tecnologías utilizadas

| Tecnología | Versión |
|---|---|
| Python | 3.14.6 |
| Cryptography | 50.0.2 |
| Pytest | 9.2.0 |
| Visual Studio Code | Entorno de desarrollo |
| Git y GitHub | Control de versiones |

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/Jhosue-bit/SistemaSalud.git
cd SistemaSalud
```

### 2. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 3. Generar la clave de cifrado

Para una instalación nueva, ejecutar:

```bash
python -c "from cryptography.fernet import Fernet; from pathlib import Path; f = Path('clave.key').open('xb'); f.write(Fernet.generate_key()); f.close(); print('Clave generada correctamente')"
```

La clave se genera localmente y no debe compartirse ni publicarse.

Si ya existe una clave de cifrado, debe conservarse para recuperar los datos almacenados anteriormente.

## Ejecución del sistema

```bash
python main.py
```

## Menú principal

1. Registrar paciente.
2. Mostrar pacientes.
3. Registrar cita.
4. Mostrar citas.
5. Registrar atención médica.
6. Mostrar atenciones médicas.
7. Resumen general.
8. Guardar datos.
9. Salir.

## Pruebas automatizadas

Después de instalar las dependencias y generar la clave de cifrado, ejecutar:

```bash
python -m pytest -v
```

El proyecto cuenta con 24 pruebas automatizadas que evalúan las funcionalidades principales, las validaciones, las funciones de orden superior, los patrones de diseño y la seguridad del almacenamiento.

## Estructura del proyecto

```text
SistemaSalud/
├── persona.py
├── paciente.py
├── cita.py
├── atencion_medica.py
├── gestor_pacientes.py
├── gestor_citas.py
├── gestor_atenciones.py
├── reporte.py
├── conexion_datos.py
├── sistema_salud.py
├── main.py
├── migrar_datos.py
├── test_sistema.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Seguridad y protección de datos personales

El sistema utiliza Fernet para cifrar la información almacenada localmente.

Los archivos de pacientes, citas y atenciones se guardan con extensión .enc dentro de la carpeta Datos.

La clave de cifrado, los archivos de datos y las copias de seguridad se excluyen del repositorio mediante .gitignore.

Estas medidas contribuyen a la protección de datos personales considerando la Ley N.° 29733, Ley de Protección de Datos Personales del Perú.

Para las pruebas y demostraciones deben utilizarse exclusivamente datos ficticios.

## Limitaciones

- El sistema funciona mediante una interfaz de consola.
- El almacenamiento es local.
- No cuenta con autenticación de usuarios ni control de acceso por roles.
- La protección de la información depende de la conservación segura de la clave de cifrado.
- Es un prototipo académico y no está destinado al uso clínico real.

## Mejoras futuras

- Implementar una interfaz gráfica.
- Incorporar una base de datos.
- Implementar autenticación y autorización de usuarios.
- Incorporar mecanismos de auditoría y control de acceso.

## Información académica

- Universidad: Universidad Privada del Norte.
- Curso: Lenguajes de Programación.
- Proyecto: Desafío Cognitivo.
- Año: 2026.