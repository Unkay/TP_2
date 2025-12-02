import json
from Sistema import Sistema,cambios
BD ={}
with open("BD.json","r") as archivo:
    BD = json.load(archivo)
print(BD)

def main():
    sist = Sistema(BD)
    while True:
        print("-Ingrese 1 para registrarse \n-ingrese 2 para iniciar sesion \n-ingrese 3 para ver usuarios registrados \n-ingrese 4 para finalizar el programa ")
        opcion = input("ingrese una opcion: ")
        if opcion == "1":
            sist.registrar()
        elif opcion == "2":
            sist.iniciar_sesion()
            BD.update(cambios)
            sist.base_de_datos.update(BD)
            print(BD)
            print(sist.base_de_datos)
        elif opcion == "3":
            sist.mostrar_usuarios_registrados()
        elif opcion == "4":
            with open("BD.json","w") as archivo:
                json.dump(sist.base_de_datos,archivo)
            print("El programa termino")
            break
        
main()