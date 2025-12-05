"""
Tests unitarios para verificar la funcionalidad de las estructuras de datos
y el sistema de gestión de tareas.
"""

import unittest
from src.priority_queue import PriorityQueue, Task
from src.task_manager import TaskManager


class TestPriorityQueue(unittest.TestCase):
    """Pruebas para la Cola con Prioridad."""
    
    def setUp(self):
        """Inicializa una cola para cada test."""
        self.queue = PriorityQueue()
    
    def test_enqueue_dequeue(self):
        """Prueba inserción y extracción."""
        task1 = Task(1, "Tarea 1", 3)
        task2 = Task(2, "Tarea 2", 1)
        task3 = Task(3, "Tarea 3", 2)
        
        self.queue.enqueue(task1)
        self.queue.enqueue(task2)
        self.queue.enqueue(task3)
        
        # Se debe extraer en orden de prioridad (1, 2, 3)
        first = self.queue.dequeue()
        self.assertEqual(first.priority, 1)
        
        second = self.queue.dequeue()
        self.assertEqual(second.priority, 2)
        
        third = self.queue.dequeue()
        self.assertEqual(third.priority, 3)
    
    def test_peek(self):
        """Prueba ver el siguiente elemento sin removerlo."""
        task = Task(1, "Tarea", 1)
        self.queue.enqueue(task)
        
        peeked = self.queue.peek()
        self.assertEqual(peeked.task_id, 1)
        self.assertEqual(self.queue.size(), 1)
    
    def test_is_empty(self):
        """Prueba si la cola está vacía."""
        self.assertTrue(self.queue.is_empty())
        self.queue.enqueue(Task(1, "Tarea", 1))
        self.assertFalse(self.queue.is_empty())
    
    def test_size(self):
        """Prueba el tamaño de la cola."""
        self.assertEqual(self.queue.size(), 0)
        self.queue.enqueue(Task(1, "Tarea 1", 1))
        self.queue.enqueue(Task(2, "Tarea 2", 2))
        self.assertEqual(self.queue.size(), 2)


class TestTaskManager(unittest.TestCase):
    """Pruebas para el gestor de tareas."""
    
    def setUp(self):
        """Inicializa un gestor para cada test."""
        self.manager = TaskManager()
    
    def test_add_task(self):
        """Prueba agregar una tarea."""
        task_id = self.manager.add_task("Test Task", 1, "Description")
        status = self.manager.get_task_status()
        self.assertEqual(status['pending'], 1)
    
    def test_complete_task(self):
        """Prueba completar una tarea."""
        self.manager.add_task("Task to Complete", 1)
        self.manager.complete_task()
        
        status = self.manager.get_task_status()
        self.assertEqual(status['pending'], 0)
        self.assertEqual(status['completed'], 1)
    
    def test_task_priority_order(self):
        """Prueba que las tareas se completan en orden de prioridad."""
        self.manager.add_task("High Priority", 1)
        self.manager.add_task("Low Priority", 5)
        self.manager.add_task("Medium Priority", 3)
        
        # Debe completarse la de prioridad 1 primero
        task1 = self.manager.complete_task()
        self.assertEqual(task1.priority, 1)
        
        # Luego prioridad 3
        task2 = self.manager.complete_task()
        self.assertEqual(task2.priority, 3)
        
        # Finalmente prioridad 5
        task3 = self.manager.complete_task()
        self.assertEqual(task3.priority, 5)
    
    def test_list_pending_tasks(self):
        """Prueba listar tareas pendientes."""
        self.manager.add_task("Task 1", 2)
        self.manager.add_task("Task 2", 1)
        
        pending = self.manager.list_pending_tasks()
        self.assertEqual(len(pending), 2)
        # Deben estar ordenadas por prioridad
        self.assertEqual(pending[0].priority, 1)
        self.assertEqual(pending[1].priority, 2)


if __name__ == "__main__":
    unittest.main()
