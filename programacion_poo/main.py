# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota

# Creamos al menos 2 objetos de la clase Mascota
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)

# Ejecutamos los métodos para mostrar información y sonido
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()