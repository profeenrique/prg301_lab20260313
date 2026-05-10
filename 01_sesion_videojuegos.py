# P1: solicitar los datos al usuario
nombre = input("Ingrese su nombre: ")
videojuego = input("Ingrese el nombre del videojuego: ")
partidas = input("Ingrese la cantidad de partidas: ")
puntaje_por_partida = input("Ingrese el puntaje por partida: ")

# P2: convertir los datos numéricos a número entero
partidas = int(partidas)
puntaje_por_partida = int(puntaje_por_partida)

# P3: calcular el puntaje total de la sesión
puntaje_total = partidas * puntaje_por_partida

# P4: mostrar el resumen de la sesión
print("Resumen de sesión")
print(f"Jugador: {nombre}")
print(f"Videojuego: {videojuego}")
print(f"Partidas jugadas: {partidas}")
print(f"Puntaje por partida: {puntaje_por_partida}")
print(f"Puntaje total: {puntaje_total}")