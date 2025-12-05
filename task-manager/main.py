"""
CLI interactivo para el gestor de tareas.
Permite al usuario interactuar con el sistema de gestión de tareas.
"""

from src.task_manager import TaskManager


def display_menu():
    """Muestra el menú principal."""
    print("\n" + "="*60)
    print("GESTOR DE TAREAS - MENÚ PRINCIPAL")
    print("="*60)
    print("1. Agregar nueva tarea")
    print("2. Ver siguiente tarea prioritaria")
    print("3. Completar siguiente tarea")
    print("4. Listar todas las tareas")
    print("5. Actualizar prioridad de tarea")
    print("6. Ver estadísticas")
    print("0. Salir")
    print("="*60)


def get_priority_input() -> int:
    """Solicita prioridad al usuario."""
    while True:
        try:
            priority = int(input("  Prioridad (1=Alta, 2, 3, 4, 5=Baja): "))
            if 1 <= priority <= 5:
                return priority
            print("  Error: Ingrese un valor entre 1 y 5")
        except ValueError:
            print("  Error: Ingrese un número válido")


def main():
    """Función principal del CLI."""
    manager = TaskManager()
    
    # Datos de ejemplo
    print("\n[INICIALIZACIÓN] Agregando tareas de ejemplo...\n")
    manager.add_task("Reportar proyecto", 2, "Completar reporte mensual de avances")
    manager.add_task("Revisar código", 1, "Revisar pull request del equipo")
    manager.add_task("Actualizar documentación", 3, "Actualizar README y guías")
    manager.add_task("Corregir bugs", 1, "Corregir 5 bugs identificados")
    manager.add_task("Planificar sprint", 4, "Preparar sprint planning del próximo mes")
    
    while True:
        display_menu()
        choice = input("Seleccione una opción: ").strip()
        
        try:
            if choice == "1":
                # Agregar tarea
                name = input("  Nombre de la tarea: ").strip()
                if not name:
                    print("  Error: El nombre no puede estar vacío")
                    continue
                priority = get_priority_input()
                description = input("  Descripción (opcional): ").strip()
                manager.add_task(name, priority, description)
            
            elif choice == "2":
                # Ver siguiente tarea
                try:
                    task = manager.get_next_task()
                    print(f"\n  Siguiente tarea prioritaria: {task}")
                except ValueError as e:
                    print(f"  Error: {e}")
            
            elif choice == "3":
                # Completar tarea
                try:
                    manager.complete_task()
                except ValueError as e:
                    print(f"  Error: {e}")
            
            elif choice == "4":
                # Listar todas las tareas
                manager.display_all_tasks()
            
            elif choice == "5":
                # Actualizar prioridad
                try:
                    task_id = int(input("  ID de la tarea a actualizar: "))
                    new_priority = get_priority_input()
                    manager.update_task_priority(task_id, new_priority)
                except ValueError:
                    print("  Error: Ingrese valores válidos")
            
            elif choice == "6":
                # Estadísticas
                status = manager.get_task_status()
                print(f"\n  Tareas pendientes: {status['pending']}")
                print(f"  Tareas completadas: {status['completed']}")
                print(f"  Total: {status['total']}\n")
            
            elif choice == "0":
                print("\n¡Hasta luego!\n")
                break
            
            else:
                print("  Error: Opción no válida")
        
        except Exception as e:
            print(f"  Error inesperado: {e}")


if __name__ == "__main__":
    main()
