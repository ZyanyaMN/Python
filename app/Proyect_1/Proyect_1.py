#1. Mostramos un encabezado de bienvenida usando \n (salto de línea) para dar espacio visual en consola
print("=================================\n GENERADOR DE MARCAS DE TACOS1.0 \n=====================================")

#2.Damos una instrucción clara al usuario antes de comenzar a pedir los datos 
print("Responde estas dos preguntas con UNA sola palabra para bautizar tu taquería:\n")

#3. Usamos input() para pausar el programa, hacer la primera pregunta y guarda el texto en 'palabra_1'
#El espacio al final ("... picante?:") evita que la respuesta del usuario quede pegada a los dos puntos
palabra_1 = input("¿Cuál es tu ingrediente o sabor favorito?: ")

#4. Solicitamos el segundo concepto y lo almacenamos en una segunda variable llamada 'palabra_2'
palabra_2 = input("Escribe un adjetivo diverto o intenso (ej. Bravo, Loco, Supremo): ")

#5.Imprimimos una pausa visual con saltos de línea para separar las preguntas del resultado 
print("\n\nCelntando el comal de indeas...\n\n")

#6.Construimos y mostramos el resultado final en una sola instrucción print():
#-\n divide el texto en dos líneas distintas.
#-\" permite mostrar comillas dobles literales sin cerrar prematuramente el string.
# -El operados + concatena (une) la palabra fija "Tacos", los espacios y nuestras dos variables.
print("¡Listo para abrir! El nombre oficial de tu taquería es: \n\"Tacos " + palabra_1 + " " + palabra_2 + "\"")
