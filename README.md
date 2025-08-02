# 🧮 Calculadora de Promedios Académicos

## 📋 Descripción

Esta es una calculadora de promedios académicos desarrollada en Python que implementa **validaciones de seguridad** y **buenas prácticas de programación**. El programa permite ingresar notas académicas en el rango de 1.0 a 7.0, clasifica cada nota como aprobada o reprobada, y genera un reporte completo al finalizar.

## 🔐 Características de Seguridad

### Validaciones Implementadas:
- **Filtrado de caracteres peligrosos**: Evita la inyección de comandos bloqueando caracteres como `;`, `|`, `&`, `$`, `` ` ``, `\`, `>`, `<`
- **Límite de longitud**: Previene ataques de buffer overflow limitando las entradas a 20 caracteres
- **Manejo robusto de errores**: Captura y maneja excepciones de manera segura
- **Validación de tipos**: Verifica que las entradas sean números válidos en el rango correcto

### Principios de Ciberseguridad Aplicados:
- **Defensa en profundidad**: Múltiples capas de validación
- **Principio de menor privilegio**: Solo acepta entradas específicamente válidas
- **Fail-safe**: El programa continúa funcionando incluso con entradas maliciosas

## 🚀 Funcionalidades

- ✅ Ingreso de múltiples notas (1.0 - 7.0)
- ✅ Validación en tiempo real de cada entrada
- ✅ Clasificación automática (Aprobado ≥ 6.0 / Reprobado < 6.0)
- ✅ Cálculo de promedio general
- ✅ Estadísticas completas al finalizar
- ✅ Interfaz amigable con mensajes informativos

## 💻 Cómo usar

1. **Ejecutar el programa:**
   ```bash
   python calculadora_promedios.py
   ```

2. **Ingresar notas:**
   - Escribe un número entre 1.0 y 7.0
   - Presiona Enter después de cada nota
   - El programa te indicará si la nota es válida y su clasificación

3. **Finalizar:**
   - Escribe `fin` para terminar el ingreso
   - El programa mostrará el reporte completo

## 📊 Ejemplo de Uso

```
Calculadora de Promedios Académicos (notas entre 1.0 y 7.0)
Escribe 'fin' para terminar el ingreso de notas.

Ingresa una nota o 'fin': 6.5
Nota 6.5: aprobado
Ingresa una nota o 'fin': 4.2
Nota 4.2: reprobado
Ingresa una nota o 'fin': 7.0
Nota 7.0: aprobado
Ingresa una nota o 'fin': fin

--- Resultados ---
Total de notas ingresadas: 3
Promedio general: 5.90
Cantidad de aprobados: 2
Cantidad de reprobados: 1
```

## 🛡️ Pruebas de Seguridad

### Entradas Maliciosas Bloqueadas:
- `6.0; rm -rf /` ❌ (Caracteres peligrosos)
- `very_long_string_that_exceeds_limit` ❌ (Entrada muy larga)
- `$(whoami)` ❌ (Inyección de comandos)
- `abc` ❌ (No es un número)
- `8.5` ❌ (Fuera del rango válido)

### Entradas Válidas:
- `6.0` ✅
- `7.0` ✅
- `1.0` ✅
- `fin` ✅

## 🏗️ Arquitectura del Código

### Funciones Principales:

- **`es_nota_valida(entrada)`**: Valida que la entrada sea un número entre 1.0 y 7.0
- **`clasificar_nota(nota)`**: Determina si una nota es aprobado o reprobado
- **`entrada_segura(prompt)`**: Implementa las validaciones de seguridad
- **`main()`**: Función principal que coordina todo el flujo del programa

### Principios de Programación Aplicados:
- **Modularidad**: Código dividido en funciones específicas
- **Responsabilidad única**: Cada función tiene una tarea específica
- **Manejo de errores**: Try-catch apropiados en cada función crítica
- **Documentación**: Docstrings descriptivos en cada función

## 🎯 Objetivos Educativos

Este proyecto demuestra:
- **Programación defensiva** contra entradas maliciosas
- **Validación de datos** en aplicaciones interactivas
- **Manejo seguro de errores** en Python
- **Buenas prácticas** de desarrollo seguro
- **Principios básicos de ciberseguridad** en el desarrollo

## 📚 Tecnologías Utilizadas

- **Lenguaje**: Python 3.x
- **Conceptos**: Programación defensiva, validación de entrada, manejo de errores
- **Seguridad**: Filtrado de entrada, prevención de inyección, límites de buffer

## 🔧 Requisitos

- Python 3.6 o superior
- Sistema operativo: Windows, Linux, macOS

## 🤝 Contribuciones

Este es un proyecto educativo enfocado en demostrar principios de programación segura. Las mejoras son bienvenidas, especialmente en:
- Nuevas validaciones de seguridad
- Optimización del rendimiento
- Mejoras en la experiencia del usuario
- Documentación adicional

---

**Desarrollado con enfoque en ciberseguridad educativa** 🛡️✨
