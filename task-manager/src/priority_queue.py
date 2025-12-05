"""
Implementación de una Cola con Prioridad usando un montículo (Heap).
Estructura de datos fundamental para la gestión de tareas.
"""

import heapq
from typing import Any, List, Tuple


class Task:
    """Representa una tarea con prioridad."""
    
    def __init__(self, task_id: int, name: str, priority: int, description: str = ""):
        self.task_id = task_id
        self.name = name
        self.priority = priority
        self.description = description
        self.completed = False
    
    def __lt__(self, other):
        """Comparador para heap (menor prioridad sale primero)."""
        return self.priority < other.priority
    
    def __repr__(self):
        status = "✓" if self.completed else "○"
        return f"[{status}] ID:{self.task_id} | {self.name} (Prioridad: {self.priority})"


class PriorityQueue:
    """
    Cola con Prioridad implementada con un montículo (heap).
    Las tareas con menor valor de prioridad se procesan primero.
    """
    
    def __init__(self):
        self.heap: List[Task] = []
        self.counter = 0  # Para mantener orden de inserción
    
    def enqueue(self, task: Task) -> None:
        """Inserta una tarea en la cola. O(log n)"""
        heapq.heappush(self.heap, (task.priority, self.counter, task))
        self.counter += 1
    
    def dequeue(self) -> Task:
        """Extrae la tarea con mayor prioridad. O(log n)"""
        if not self.heap:
            raise IndexError("Cola vacía")
        _, _, task = heapq.heappop(self.heap)
        return task
    
    def peek(self) -> Task:
        """Retorna la tarea con mayor prioridad sin removerla. O(1)"""
        if not self.heap:
            raise IndexError("Cola vacía")
        return self.heap[0][2]
    
    def is_empty(self) -> bool:
        """Verifica si la cola está vacía."""
        return len(self.heap) == 0
    
    def size(self) -> int:
        """Retorna el número de tareas en la cola."""
        return len(self.heap)
    
    def update_priority(self, task_id: int, new_priority: int) -> bool:
        """
        Actualiza la prioridad de una tarea.
        Nota: En un heap estándar esto requiere reconstrucción.
        """
        for i, (_, _, task) in enumerate(self.heap):
            if task.task_id == task_id:
                task.priority = new_priority
                heapq.heapify(self.heap)
                return True
        return False
    
    def get_all_tasks(self) -> List[Task]:
        """Retorna todas las tareas sin orden específico."""
        return [task for _, _, task in self.heap]
    
    def get_sorted_tasks(self) -> List[Task]:
        """Retorna todas las tareas ordenadas por prioridad."""
        sorted_heap = sorted(self.heap, key=lambda x: x[0])
        return [task for _, _, task in sorted_heap]
