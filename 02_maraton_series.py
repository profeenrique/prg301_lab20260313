# P1: solicitar los datos al usuario
nombre = input("Ingrese su nombre: ")
serie = input("Ingrese el nombre de la serie: ")
episodios = input("Ingrese la cantidad de episodios: ")
duracion = input("Ingrese la duración de cada episodio: ")

# P2: convertir los datos numéricos a número entero
episodios = int(episodios)
duracion = int(duracion)

# P3: calcular el tiempo total de la maratón
tiempo_total = episodios * duracion

# P4: mostrar el resumen de la maratón
print("Resumen de maratón")
print(f"Usuario: {nombre}")
print(f"Serie: {serie}")
print(f"Episodios: {episodios}")
print(f"Duración por episodio: {duracion} minutos")
print(f"Tiempo total de maratón: {tiempo_total} minutos")