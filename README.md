# 📘 Sistema de Gestión de Estudiantes

Este programa en Python permite registrar, consultar, actualizar y eliminar estudiantes en una institución educativa, además de mostrar el promedio de sus notas. Está diseñado como parte de un plan de mejoramiento para aplicar estructuras como condicionales, ciclos, listas y diccionarios.

---

## 🧠 Funcionalidades principales

El sistema permite:

1. **Registrar estudiantes**: nombre, ID, edad y al menos 3 notas.
2. **Consultar estudiante**: ver nombre, edad, lista de notas y promedio.
3. **Actualizar notas**: modificar todas las notas de un estudiante.
4. **Eliminar estudiante**: borrar un registro usando el ID.
5. **Ver todos los estudiantes**: listar cada estudiante con su promedio.
6. **Salir** del programa.

---

## ▶️ Cómo ejecutar el programa

1. Asegúrate de tener **Python instalado** (versión 3 o superior).
2. Guarda el archivo como `gestion_estudiantes.py`.
3. Abre una terminal o consola de comandos.
4. Ejecuta el programa con:

```bash
python gestion_estudiantes.py
```

---

## 🧭 Guía del menú

Cuando ejecutes el programa, verás un menú como este:

```
MENÚ ESTUDIANTES
1. Registrar estudiante
2. Consultar estudiante
3. Actualizar notas
4. Eliminar estudiante
5. Ver todos los estudiantes
6. Salir
```

Debes escribir el número de la opción que desees usar y seguir las instrucciones.

---

## ✅ Ejemplo de uso

### 1. Registrar estudiante:
- Ingresa un ID único (ej: `1010`).
- Nombre (ej: `Ana`).
- Edad (ej: `18`).
- Cantidad de notas (mínimo 3).
- Ingresa cada nota una por una (entre `0.0` y `5.0`).

### 2. Consultar:
- Escribe el mismo ID registrado para ver los datos y su promedio.

### 3. Actualizar:
- Ingresa el ID y reemplaza todas las notas por otras nuevas.

### 4. Eliminar:
- Escribe el ID para borrar el estudiante del sistema.

### 5. Ver todos:
- Lista todos los estudiantes registrados con sus promedios.

---

## 🛠 Validaciones del sistema

- No permite edades menores o iguales a 0.
- No acepta menos de 3 notas.
- Controla errores si escribes letras donde van números.
- Verifica si el estudiante ya existe antes de registrarlo.

---

## ✍️ Autor

Este proyecto fue desarrollado por **Vanessa Gómez** como parte del **plan de mejoramiento académico** para recuperar la nota de la prueba de desempeño y afianzar sus conocimientos en Python.

Está diseñado para reforzar el uso de:

- Diccionarios y listas.
- Estructuras `while`, `for` y `if`.
- Manejo de errores con `try` y `except`.

---

## 🗂 Archivos entregables

- `gestion_estudiantes.py` → Código fuente del programa.
- `README.md` → Manual de usuario (este archivo).