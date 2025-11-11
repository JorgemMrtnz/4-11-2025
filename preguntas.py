import random

# --- 1. Clase Base ---
class Animal:
    """Clase base que almacena el nombre y el sonido."""
    def __init__(self, nombre, sonido):
        self.nombre = nombre
        self.sonido = sonido

# --- 2. Rama de Animales Domésticos ---
class AnimalDomestico(Animal):
    def __init__(self, nombre, sonido):
        super().__init__(nombre, sonido)

class Perro(AnimalDomestico):
    def __init__(self):
        super().__init__("Perro", "guau guau")

class Gato(AnimalDomestico):
    def __init__(self):
        super().__init__("Gato", "miau miau")

class Hamster(AnimalDomestico):
    def __init__(self):
        super().__init__("Hamster", "*roe algo*")

# --- 3. Rama de Animales de Granja ---
class AnimalGranja(Animal):
    def __init__(self, nombre, sonido):
        super().__init__(nombre, sonido)

class Vaca(AnimalGranja):
    def __init__(self, nombre):
        super().__init__(nombre, "Muu")

class Cerdo(AnimalGranja):
    def __init__(self, nombre):
        super().__init__(nombre, "Oink")

class Oveja(AnimalGranja):
    def __init__(self, nombre):
        super().__init__(nombre, "Bee")

# --- 4. LÓGICA DEL JUEGO ---

# 4.1. Creamos una lista de *instancias* de animales para el juego
# Nota: Para los animales de granja, les damos un nombre
# que coincida con su tipo para que el juego funcione.
lista_de_animales = [
    Perro(),
    Gato(),
    Hamster(),
    Vaca("Vaca"),
    Cerdo("Cerdo"),
    Oveja("Oveja")
]

# 4.2. Elegimos un animal al azar de esa lista
animal_elegido = random.choice(lista_de_animales)

# 4.3. Hacemos que el animal "haga su sonido"
print("=============================")
print(f"Un animal dice: ¡{animal_elegido.sonido}!")
print("=============================")

# 4.4. Pedimos al usuario que adivine
respuesta = input("¿Qué animal crees que es? ")

# 4.5. Comparamos la respuesta
# Usamos .lower() para ignorar si el usuario usa mayúsculas o minúsculas
nombre_correcto = animal_elegido.nombre

if respuesta.lower() == nombre_correcto.lower():
    print("\n¡CORRECTO!")
else:
    print(f"\nINCORRECTO .El animal era un {nombre_correcto}.")

# 1. Creamos una "población" de todos los animales que existen
poblacion_total = [
    Perro(),
    Gato(),
    Vaca("Lola"),
    Cerdo("Babe"),
    (),
    (),
    (),
    ()
]

# 2. Creamos nuestro "mapa" vacío
# Usamos un diccionario donde cada llave es una ubicación
mapa_mundi = {
    "ciudad": [],
    "granja": [],
    "campo": [],
    "playa": []
}

# 3. Distribuimos cada animal de la población en el mapa
for animal in poblacion_total:
    # Obtenemos la ubicación del animal (ej. "ciudad")
    ubicacion = animal.ubicacion 
    
    # Añadimos el animal (el objeto entero) a la lista correcta en el mapa
    if ubicacion in mapa_mundi:
        mapa_mundi[ubicacion].append(animal)

# 4. ¡Mostramos el resultado!
print("🗺️ --- MAPA DE ANIMALES --- 🗺️")

# Iteramos sobre el diccionario 'mapa_mundi'
for ubicacion, lista_animales in mapa_mundi.items():
    print(f"\n--- Ubicación: {ubicacion.upper()} ---")
    
    if not lista_animales:
        print("(No hay nadie aquí)")
        continue
    
    # Imprimimos el nombre de cada animal en esa lista
    for animal in lista_animales:
        print(f"  > {animal.nombre}")