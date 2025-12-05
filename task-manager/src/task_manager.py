"""
Sistema de gestión de tareas que utiliza una Cola con Prioridad.
Permite agregar, listar, completar y gestionar tareas de forma eficiente.
"""

from src.priority_queue import PriorityQueue, Task


class TaskManager:
    """Gestor de tareas usando estructura de datos de Cola con Prioridad."""
    
    def __init__(self):
        self.priority_queue = PriorityQueue()
        self.completed_tasks = []
        self.next_id = 1
    
    def add_task(self, name: str, priority: int, description: str = "") -> int:
        """
        Agrega una nueva tarea a la cola.
        
        Args:
            name: Nombre de la tarea
            priority: Prioridad (1-5, donde 1 es la más alta)
            description: Descripción opcional
        
        Returns:
            ID de la tarea creada
        """
        task = Task(self.next_id, name, priority, description)
        self.priority_queue.enqueue(task)
        task_id = self.next_id
        self.next_id += 1
        print(f"✓ Tarea agregada: {task}")
        return task_id
    
    def get_next_task(self) -> Task:
        """
        Obtiene la tarea con mayor prioridad sin removerla.
        """
        if self.priority_queue.is_empty():
            raise ValueError("No hay tareas en la cola")
        return self.priority_queue.peek()
    
    def complete_task(self) -> Task:
        """
        Marca la tarea de mayor prioridad como completada.
        La remueve de la cola activa.
        """
        task = self.priority_queue.dequeue()
        task.completed = True
        self.completed_tasks.append(task)
        print(f"✓ Tarea completada: {task.name}")
        return task
    
    def list_pending_tasks(self) -> list:
        """Retorna todas las tareas pendientes ordenadas por prioridad."""
        return self.priority_queue.get_sorted_tasks()
    
    def list_completed_tasks(self) -> list:
        """Retorna todas las tareas completadas."""
        return self.completed_tasks
    
    def get_task_status(self) -> dict:
        """Retorna estadísticas sobre las tareas."""
        pending = self.priority_queue.size()
        completed = len(self.completed_tasks)
        return {
            'pending': pending,
            'completed': completed,
            'total': pending + completed
        }
    
    def update_task_priority(self, task_id: int, new_priority: int) -> bool:
        """Actualiza la prioridad de una tarea pendiente."""
        result = self.priority_queue.update_priority(task_id, new_priority)
        if result:
            print(f"✓ Prioridad de tarea {task_id} actualizada a {new_priority}")
        return result
    
    def display_all_tasks(self):
        """Muestra todas las tareas (pendientes y completadas)."""
        print("\n" + "="*60)
        print("TAREAS PENDIENTES (ordenadas por prioridad)")
        print("="*60)
        
        pending = self.list_pending_tasks()
        if pending:
            for task in pending:
                print(f"  {task}")
        else:
            print("  (Sin tareas pendientes)")
        
        print("\n" + "="*60)
        print("TAREAS COMPLETADAS")
        print("="*60)
        
        if self.completed_tasks:
            for task in self.completed_tasks:
                print(f"  {task}")
        else:
            print("  (Sin tareas completadas)")
        
        status = self.get_task_status()
        print("\n" + "-"*60)
        print(f"ESTADÍSTICAS: Pendientes: {status['pending']} | Completadas: {status['completed']} | Total: {status['total']}")
        print("="*60 + "\n")
