import json

# Inicializar una estructura de datos como lista
datos = []

# Agregar un nuevo dato
nuevo_dato = {"nombre": "Raul", "edad": 30}
datos.append(nuevo_dato)

# Guardar la lista en un archivo JSON
with open('datos.json', 'w') as archivo:
    json.dump(datos, archivo, indent=4)

print("Datos guardados exitosamente en 'datos.json'")
print(datos)





"""
import json
# Removed incorrect import of datos.json
# Leer el archivo JSON existente

with open('datos.json', 'r') as archivo:
    datos = json.load(archivo)

# Agregar nuevos datos al diccionario o lista existente
nuevo_dato = {"nombre": "Juan", "edad": 30}
datos.append(nuevo_dato)  # Usa append si el JSON es una lista de objetos

# Guardar los datos actualizados de vuelta en el archivo JSON
with open('datos.json', 'w') as archivo:
    json.dump(datos, archivo, indent=4)


"""