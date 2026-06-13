op = 1

op = int(input("Ingrese 1 para continuar o 0 para salir: "))

if op == 1:
        
        print("Bienvenido al sistema de recomendación de películas.")

        pelicula = {
            "accion" : ["Die Hard", "Mad Max", "John Wick"],
            "comedia" : ["The Hangover", "Superbad", "Step Brothers"],
            "drama" : ["The Shawshank Redemption", "Forrest Gump", "The Godfather"],
            "ciencia ficcion" : ["Inception", "The Matrix", "Interstellar"],
            "terror" : ["The Conjuring", "Get Out", "A Nightmare on Elm Street"]
        }

        genero = input("Por favor Ingrese un genero de pelicuas: ").lower()

        if genero in pelicula:
            print ("Recomendaciones: ") 
            for pelicula in pelicula[genero]:
                print("-", pelicula)

        else:  
            print("Lo siento, no tenemos recomendaciones para ese género.")
    
elif op == 0:
    print("Adios")