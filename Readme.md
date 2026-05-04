# Calculadora de Nómina — Programación Imperativa

**Autor:** Santiago Ruiz Gallego  
**Código:** 2460348  
**Fecha:** 22 de octubre del 2024  
**Curso:** Programación Imperativa — Universidad del Valle

---

## Descripción

Aplicación de escritorio desarrollada en Python con interfaz gráfica (Tkinter) que calcula el salario neto de empleados según su tipo y salario mensual, acumulando el total de nómina en cada sesión.

---

## Requisitos

- Python 3.x
- Tkinter (incluido en la instalación estándar de Python)
- No requiere dependencias externas

---

## Estructura del proyecto

```
nomina/
├── funciones_SantiagoRuiz_Gallego_2460348.py   # Módulo con la lógica de cálculo
└── principal_SantiagoRuiz_Gallego_2460348.py   # Módulo con la interfaz gráfica (GUI)
```

---

## Instalación y ejecución

### 1. Verificar que Python esté instalado

```bash
python --version
```

### 2. Clonar o descargar el proyecto

```bash
git clone <url-del-repositorio>
cd nomina
```

### 3. Ejecutar la aplicación

```bash
python principal_SantiagoRuiz_Gallego_2460348.py
```

> **Nota:** Asegúrate de que ambos archivos estén en el mismo directorio antes de ejecutar.

---

## Cómo funciona

### Lógica de negocio — `funciones_SantiagoRuiz_Gallego_2460348.py`

El módulo expone dos funciones puras:

#### `calcularIncrementos(tipoE, salarioE)`

Calcula el incremento salarial según el tipo de empleado.

| Tipo | Porcentaje de incremento |
|------|--------------------------|
| 1    | 6% del salario base      |
| 2    | 9% del salario base      |

```python
calcularIncrementos(1, 5000000)  # → 300000.0
calcularIncrementos(2, 5000000)  # → 450000.0
```

#### `calcularSalarioNeto(salarioE, incrementos)`

Calcula el salario neto aplicando el incremento y descontando el 8% de deducciones.

```
Salario neto = Salario base + Incremento − (Salario base × 0.08)
```

```python
calcularSalarioNeto(5000000, 300000)  # → 4900000.0
calcularSalarioNeto(5000000, 450000)  # → 5050000.0
```

---

### Interfaz gráfica — `principal_SantiagoRuiz_Gallego_2460348.py`

La ventana principal (`300x350 px`) está dividida en tres secciones:

**Contenedor 1 — Controles**
- `Iniciar`: lanza el flujo de ingreso de datos mediante diálogos emergentes.
- `Salir`: cierra la aplicación.

**Contenedor 2 — Datos del empleado**
Muestra en campos de solo lectura los datos del último empleado procesado:
- Nombre
- Tipo (1 o 2)
- Salario mensual
- Salario neto calculado

**Contenedor 3 — Total nómina**
Acumula y muestra la suma de todos los salarios netos calculados en la sesión.

---

### Flujo de ejecución

```
Iniciar
  └─▶ ¿Desea calcular el salario de un empleado?
        ├─ No  →  Fin
        └─ Sí  →  Ingresar nombre
                    └─▶ Ingresar tipo [1 o 2]  (valida entrada)
                          └─▶ Ingresar salario > 0  (valida entrada)
                                └─▶ Calcular incremento y salario neto
                                      └─▶ Mostrar resultados
                                            └─▶ ¿Calcular otro empleado?
                                                  ├─ Sí    →  repetir
                                                  ├─ No    →  mostrar total nómina
                                                  └─ Cancel →  mostrar total nómina
```

---

## Validaciones implementadas

- El tipo de empleado debe ser exactamente `1` o `2`. Si no, se muestra un error y se repite la solicitud.
- El salario debe ser mayor a `0`. Si no, se muestra un error y se repite la solicitud.

---

## Ejemplo de sesión

| Campo          | Valor        |
|----------------|--------------|
| Nombre         | Juan Pérez   |
| Tipo           | 1            |
| Salario base   | $5.000.000   |
| Incremento     | $300.000     |
| Deducciones    | $400.000     |
| **Salario neto** | **$4.900.000** |