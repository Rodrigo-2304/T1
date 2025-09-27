import random

# --- SECCIÓN DE CLASES ---

class Entrenador:
    """
    Representa a un entrenador Pokémon. Solo tiene un atributo: nombre.
    """
    def __init__(self, nombre):
        """
        Constructor para inicializar un nuevo entrenador.
        :param nombre: El nombre del entrenador (str).
        """
        self.nombre = nombre

class Pokemon:
    """
    Representa a un Pokémon con sus estadísticas de batalla.
    """
    def __init__(self, nombre):
        """
        Constructor para inicializar un nuevo Pokémon.
        El nombre se pasa como parámetro. Las estadísticas se generan al azar.
        :param nombre: El nombre del Pokémon (str).
        """
        self.nombre = nombre
        self.maximo_ataque = random.randint(20, 100)
        self.vida_maxima = random.randint(150, 400)
        self.vida_actual = self.vida_maxima

    def recuperar(self):
        """
        Restaura la vida actual del Pokémon a su valor máximo.
        Se usa antes de cada nueva batalla.
        """
        self.vida_actual = self.vida_maxima

# --- SECCIÓN DE FUNCIONES ---

def crearEntrenadorPokemon(numero):
    """
    Crea un objeto Entrenador y un objeto Pokemon.
    Pide los nombres por teclado.
    :param numero: Un entero (1 para el jugador, 2 para el rival).
    :return: Una tupla con el objeto Entrenador y el objeto Pokemon creados.
    """
    print(f"\n--- Creación del Entrenador {numero} ---")
    nombre_entrenador = input("Ingrese el nombre del entrenador: ")
    nombre_pokemon = input(f"Ingrese el nombre de su Pokémon: ")
    
    entrenador = Entrenador(nombre_entrenador)
    pokemon = Pokemon(nombre_pokemon)
    
    return entrenador, pokemon

def valorDeAtaque(numero):
    """
    Calcula un valor de ataque aleatorio para un Pokémon.
    El valor estará entre 0 y el ataque máximo del Pokémon correspondiente.
    :param numero: Un entero que indica qué Pokémon ataca (1 o 2).
    :return: Un entero con el valor del ataque.
    """
    if numero == 1:
        # Ataque del Pokémon del jugador
        ataque = random.randint(0, pokemon1.maximo_ataque)
    else:
        # Ataque del Pokémon del rival
        ataque = random.randint(0, pokemon2.maximo_ataque)
    return ataque

def defender(pokemon_receptor, valor_ataque):
    """
    Calcula y aplica el daño a un Pokémon que es atacado.
    Hay una probabilidad de 1/6 de que el ataque falle (daño cero).
    :param pokemon_receptor: Un entero que indica qué Pokémon recibe el ataque (1 o 2).
    :param valor_ataque: El valor del ataque del oponente.
    :return: La vida actual del Pokémon que se defendió.
    """
    pokemon_a_defender = pokemon1 if pokemon_receptor == 1 else pokemon2
    
    # Hay una probabilidad de 1 en 6 de esquivar el ataque
    dado = random.randint(1, 6)
    if dado == 6:
        print(f"¡{pokemon_a_defender.nombre} ha esquivado el ataque!")
        valor_ataque = 0
    
    # Aplicar el daño
    pokemon_a_defender.vida_actual -= valor_ataque
    
    # Asegurarse de que la vida no sea negativa para la visualización
    if pokemon_a_defender.vida_actual < 0:
        pokemon_a_defender.vida_actual = 0
        
    return pokemon_a_defender.vida_actual

# --- PROGRAMA PRINCIPAL ---

# 1. Creación del entrenador y Pokémon del jugador
entrenador1, pokemon1 = crearEntrenadorPokemon(1)
print(f"\n¡Bienvenido, {entrenador1.nombre}!")
print(f"Tu Pokémon {pokemon1.nombre} tiene las siguientes estadísticas:")
print(f" - Vida Máxima: {pokemon1.vida_maxima}")
print(f" - Ataque Máximo: {pokemon1.maximo_ataque}")

# 2. Inicialización de contadores
victorias = 0
derrotas = 0

# 3. Bucle del menú principal
while True:
    opcion = input("\n¿Qué desea hacer? [P]elear o [F]inalizar juego: ").upper()
    
    if opcion == 'P':
        # --- INICIO DE LA PELEA ---
        
        # Recuperar la vida del Pokémon del jugador antes de la batalla
        pokemon1.recuperar()
        
        # Crear al rival para esta batalla
        entrenador2, pokemon2 = crearEntrenadorPokemon(2)
        print("\n--- ¡Ha aparecido un rival! ---")
        print(f"Entrenador: {entrenador2.nombre} con su Pokémon {pokemon2.nombre}")
        print(f"Estadísticas de {pokemon2.nombre}:")
        print(f" - Vida Máxima: {pokemon2.vida_maxima}")
        print(f" - Ataque Máximo: {pokemon2.maximo_ataque}")
        
        input("\nPresione Enter para comenzar la batalla...")
        
        # Bucle de combate por turnos
        turno = 1
        while pokemon1.vida_actual > 0 and pokemon2.vida_actual > 0:
            print(f"\n--- Turno {turno} ---")
            
            # Turno del jugador 1
            print(f"¡Es tu turno, {entrenador1.nombre}!")
            ataque_jugador1 = valorDeAtaque(1)
            print(f"{pokemon1.nombre} ataca con una potencia de {ataque_jugador1}.")
            vida_restante_rival = defender(2, ataque_jugador1)
            print(f"A {pokemon2.nombre} le quedan {vida_restante_rival} puntos de vida.")
            
            # Comprobar si el rival fue derrotado
            if pokemon2.vida_actual <= 0:
                break
            
            print("-" * 20)
            
            # Turno del jugador 2 (rival)
            print(f"¡Turno del rival, {entrenador2.nombre}!")
            ataque_jugador2 = valorDeAtaque(2)
            print(f"{pokemon2.nombre} ataca con una potencia de {ataque_jugador2}.")
            vida_restante_jugador = defender(1, ataque_jugador2)
            print(f"A {pokemon1.nombre} le quedan {vida_restante_jugador} puntos de vida.")
            
            turno += 1

        # Fin de la batalla: determinar ganador
        print("\n--- ¡La batalla ha terminado! ---")
        if pokemon1.vida_actual > 0:
            print(f"¡Felicidades, {entrenador1.nombre}! ¡Has ganado la batalla!")
            print(f"{pokemon1.nombre} es el Pokémon ganador.")
            victorias += 1
        else:
            print(f"¡Oh no, {entrenador2.nombre} ha ganado la batalla!")
            print(f"{pokemon2.nombre} es el Pokémon ganador.")
            derrotas += 1

    elif opcion == 'F':
        # --- FINALIZAR JUEGO ---
        print("\n--- Resumen Final del Juego ---")
        print(f"Entrenador: {entrenador1.nombre}")
        print(f"Pokémon: {pokemon1.nombre}")
        print(f" - Vida Máxima: {pokemon1.vida_maxima}")
        print(f" - Ataque Máximo: {pokemon1.maximo_ataque}")
        print("\n--- Estadísticas de Batalla ---")
        print(f"Encuentros ganados: {victorias}")
        print(f"Encuentros perdidos: {derrotas}")
        print("\n¡Gracias por jugar!")
        break
    else:
        print("Opción no válida. Por favor, elija 'P' o 'F'.")