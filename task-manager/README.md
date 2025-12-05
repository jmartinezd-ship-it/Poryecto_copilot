# Task Manager — Sistema de Gestión de Tareas

Un software educativo de gestión de tareas que implementa y utiliza una **Cola con Prioridad (Priority Queue)** basada en un montículo (heap) como estructura de datos fundamental.

## Características

- **Estructura de Datos Principal:** Cola con Prioridad (Priority Queue) usando montículo (heap)
- **Operaciones Soportadas:**
  - Agregar tarea con prioridad: O(log n)
  - Obtener tarea prioritaria: O(1)
  - Completar tarea: O(log n)
  - Actualizar prioridad: O(n log n)
  - Listar tareas ordenadas: O(n log n)

- **CLI Interactivo:** Menú para interactuar con el sistema en tiempo real
- **Tests Unitarios:** Validación de funcionalidad

## Estructura del Proyecto

```
task-manager/
├── src/
│   ├── priority_queue.py      # Implementación de Cola con Prioridad
│   └── task_manager.py        # Gestor de tareas
├── main.py                    # CLI interactivo
├── tests.py                   # Tests unitarios
└── README.md                  # Este archivo
```

## Instalación y Ejecución

### 1. Ejecutar la aplicación interactiva

```bash
cd task-manager
python main.py
```

### 2. Ejecutar tests

```bash
cd task-manager
python -m pytest tests.py -v
# O con unittest:
python tests.py
```

## Uso

El programa presenta un menú interactivo con las siguientes opciones:

1. **Agregar nueva tarea** — Ingresa nombre, prioridad (1-5) y descripción
2. **Ver siguiente tarea prioritaria** — Muestra la tarea de mayor prioridad
3. **Completar siguiente tarea** — Marca como completada la tarea prioritaria
4. **Listar todas las tareas** — Muestra pendientes y completadas
5. **Actualizar prioridad** — Cambia la prioridad de una tarea
6. **Ver estadísticas** — Muestra contadores

## Ejemplo de Uso

```
GESTOR DE TAREAS - MENÚ PRINCIPAL
============================================================
1. Agregar nueva tarea
2. Ver siguiente tarea prioritaria
3. Completar siguiente tarea
4. Listar todas las tareas
5. Actualizar prioridad de tarea
6. Ver estadísticas
0. Salir

Seleccione una opción: 1
  Nombre de la tarea: Revisar código
  Prioridad (1=Alta, 2, 3, 4, 5=Baja): 1
  Descripción (opcional): Revisar PR del equipo
✓ Tarea agregada: [○] ID:1 | Revisar código (Prioridad: 1)
```

## Detalles de Implementación

### Cola con Prioridad (Priority Queue)

La estructura utiliza:
- **Montículo (Min-Heap)** para mantener eficiencia O(log n)
- **Clase Task** con atributos: id, nombre, prioridad, descripción, estado
- **Comparador personalizado** para ordenar por prioridad

### Gestor de Tareas (TaskManager)

Proporciona:
- Almacenamiento de tareas pendientes y completadas
- Métodos para CRUD (Create, Read, Update, Delete) de tareas
- Estadísticas en tiempo real
- Integración completa con la cola con prioridad

## Historias de Usuario Cumplidas

✓ **Implementación de Estructura de Datos:** Cola con Prioridad (heap)  
✓ **Entorno de Desarrollo:** Creado en Visual Studio Code  
✓ **Asistencia por IA:** Código generado con Copilot  
✓ **Funcionalidad Mínima:** Gestión activa de tareas con almacenamiento y manipulación

## Complejidades Temporales

| Operación | Complejidad |
|-----------|-----------|
| Enqueue (insertar) | O(log n) |
| Dequeue (extraer) | O(log n) |
| Peek (ver primero) | O(1) |
| Update Priority | O(n log n) |
| Get All Tasks | O(n) |

## Licencia

Proyecto educativo — uso libre.
