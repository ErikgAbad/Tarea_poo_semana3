# Función para pedir los datos
def registrar_mascota():
    print("=== REGISTRO DE MASCOTA ===")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej: perro, gato, loro): ")
    edad = input("Ingrese la edad en años: ")
    return nombre, especie, edad

# Función para mostrar la información
def mostrar_informacion(nombre, especie, edad):
    print("\n=== INFORMACIÓN DE LA MASCOTA ===")
    print(f"Nombre  : {nombre}")
    print(f"Especie : {especie}")
    print(f"Edad    : {edad} años")

# Punto de inicio del programa ✅ CORRECTO
if __name__ == "__main__":
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)