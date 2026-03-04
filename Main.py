import random

def generar_usuarios_servicio(cantidad=10):
    print("Listado de usuarios de servicio:")
    import random
    usuarios = []
    for i in range(1, cantidad + 1):
        usuario = {
            "id": i,
            "nombre": f"Usuario{i}",
            "documento": random.randint(1000, 9999),
            "estrato": random.randint(1, 6),
            "consumoEnergetico": [random.uniform(50, 500) for _ in range(30)],
            "estado": random.choice(["ACTIVO", "SUSPENDIDO"]),
        }
        usuarios.append(usuario)
    return usuarios


def menu_login(credenciales):
    """Menú de autenticación con opción de login y/o registro."""
    while True:
        print("\n" + "="*50)
        print("SISTEMA DE AUTENTICACIÓN")
        print("="*50)
        print("1. Ingresar con usuario existente")
        print("2. Crear nuevo usuario")
        print("3. Salir del programa")
        print("="*50)
        
        opcion = input("Selecciona una opción: ").strip()
        
        if opcion == "1":
            if login_existente(credenciales):
                return True
        elif opcion == "2":
            if crear_nuevo_usuario(credenciales):
                return True
        elif opcion == "3":
            print("\nSaliendo del programa...")
            return False
        else:
            print("\n Opción no válida. Intenta de nuevo.")


def login_existente(credenciales):
    """Intenta hacer login con usuario y contraseña ya existentes."""
    print("\n--- INGRESAR CON USUARIO EXISTENTE ---")
    intentos = 0
    max_intentos = 3
    
    while intentos < max_intentos:
        usuario = input("Usuario: ")
        contraseña = input("Contraseña: ")
        
        if usuario in credenciales and credenciales[usuario] == contraseña:
            print(f"\n Login exitoso. ¡Bienvenido {usuario}!\n")
            return True
        else:
            intentos += 1
            print(f" Credenciales incorrectas. Intentos restantes: {max_intentos - intentos}\n")
    
    print("Se agotaron los intentos. Cuenta bloqueada temporalmente...\n")
    return False


def crear_nuevo_usuario(credenciales):
    print("\n--- CREAR NUEVO USUARIO ---")
    
    usuario = input("Nombre de usuario: ")
    contraseña = input("Contraseña: ")
    
    credenciales[usuario] = contraseña
    print(f"\nUsuario '{usuario}' creado exitosamente.")
    print(f"Credenciales guardadas: {usuario}: {contraseña}\n")
    return True


def ordenar_por_consumo(usuarios_servicio):
    """Ordena la lista de usuarios de servicio por consumo total."""
    usuarios_servicio.sort(key=lambda u: sum(u["consumoEnergetico"]))
    print("\nLista ordenada por consumo.")


def añadir_usuario_servicio(usuarios_servicio):
    """Agrega un nuevo usuario al final de la lista."""
    nuevo_id = max((u["id"] for u in usuarios_servicio), default=0) + 1
    nombre = input("Nombre del nuevo usuario: ")
    documento = input("Documento: ")
    estrato = int(input("Estrato (1-6): "))
    consumos = [random.uniform(50, 500) for _ in range(30)]
    estado = random.choice(["ACTIVO", "SUSPENDIDO"])
    nuevo = {"id": nuevo_id, "nombre": nombre, "documento": documento,
             "estrato": estrato, "consumoEnergetico": consumos, "estado": estado}
    usuarios_servicio.append(nuevo)
    print(f"Usuario agregado: {nuevo}")


def eliminar_usuario_servicio(usuarios_servicio):
    """Elimina un usuario por ID si existe."""
    try:
        usuario_id = int(input("ID del usuario a eliminar: "))
        usuario = next((u for u in usuarios_servicio if u["id"] == usuario_id), None)
        if usuario:
            usuarios_servicio.remove(usuario)
            print(f"Usuario con ID {usuario_id} eliminado.")
        else:
            print("Usuario no encontrado.")
    except ValueError:
        print("ID inválido.")


def menu_principal():
    """Menú principal de control."""
    usuarios_servicio = generar_usuarios_servicio(10)
    
    while True:
        print("\n" + "="*50)
        print("MENÚ PRINCIPAL")
        print("="*50)
        print("1. Ver usuarios de servicio")
        print("2. Ver detalles de un usuario")
        print("3. Ordenar usuarios por consumo")
        print("4. Añadir usuario de servicio")
        print("5. Eliminar usuario de servicio")
        print("6. Cerrar sesión")
        print("="*50)
        
        opcion = input("Selecciona una opción: ").strip()
        
        if opcion == "1":
            print("\n--- USUARIOS DE SERVICIO ---")
            for u in usuarios_servicio:
                print(f"ID: {u['id']}, Nombre: {u['nombre']}, Estado: {u['estado']}, Estrato: {u['estrato']}")
        elif opcion == "2":
            ver_detalles_usuario(usuarios_servicio)
        elif opcion == "3":
            ordenar_por_consumo(usuarios_servicio)
        elif opcion == "4":
            añadir_usuario_servicio(usuarios_servicio)
        elif opcion == "5":
            eliminar_usuario_servicio(usuarios_servicio)
        elif opcion == "6":
            print("\n Sesión cerrada.\n")
            return
        else:
            print("\n Opción no válida.")


def ver_detalles_usuario(usuarios_servicio):
    try:
        usuario_id = int(input("\nIngresa el ID del usuario: ").strip())
        usuario = next((u for u in usuarios_servicio if u["id"] == usuario_id), None)
        
        if usuario:
            print(f"\n DETALLES DEL USUARIO {usuario_id} ")
            for clave, valor in usuario.items():
                if clave == "consumoEnergetico":
                    print(f"{clave}: {len(valor)} registros (promedio: {sum(valor)/len(valor):.2f} KWH)")
                else:
                    print(f"{clave}: {valor}")
        else:
            print(f" Usuario con ID {usuario_id} no encontrado.")
    except ValueError:
        print(" ID inválido.")



def main():
    """Función principal del programa."""

    credenciales = {
        "admin": "admin123",
        "seb": "417",
    }
    
    print("\n" + "="*50)
    print("BIENVENIDO AL SISTEMA")
    print("="*50)
    
    if menu_login(credenciales):
        
        menu_principal()
    
    print("\n¡Hasta luego!\n")


if __name__ == "__main__":
    main()

