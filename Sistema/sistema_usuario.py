cambios = {}
class Sistema:
    
    def __init__(self,base_de_datos): #designa los atributos de la clase sistema
        self.base_de_datos = dict(base_de_datos)
    
    def __str__(self):
        return f"Sistema con {len(self.base_de_datos)} registros"
    
    def registrar(self): # le pide al usuario un username, un password y sus datos para asi crear una cuenta y almacenarla en el atributo base_de_datos de la clase Sistema
        username = input("ingrese un nombre de usuario: ")
        password = input("ingrese una contraseña: ")
        nombre = input("ingrese su nombre: ")
        edad = input("ingrese su edad: ")
        email = input("ingrese su email: ")
        datos_usuario = [password,nombre,edad,email]
        usuario_registrados = list(self.base_de_datos.keys())
        if username in usuario_registrados:
            print("Ese nombre de usuario ya esta usado por favor ingrese otro")
        else:    
            self.base_de_datos[username]= datos_usuario
            
    def iniciar_sesion(self): # pide al usuario que ponga su username y su password para ingresar a su cuenta lo que despliega un nuevo menu con mas opciones que puede hacer en su cuenta
        username = input("ingrese su nombre de usuario: ")
        password = input("ingrese su contraseña: ")
        lista_usuarios = list(self.base_de_datos.keys())
        if username in lista_usuarios and self.base_de_datos[username][0] == password:
            usuario_conectado = Usuario(username,self.base_de_datos[username][0],self.base_de_datos[username][1],self.base_de_datos[username][2],self.base_de_datos[username][3])
            print(f"Bienvenido {username}")
            esta_conectado = True
            while esta_conectado == True:
                print("-Para cambiar password toca 1\n-Para cambiar nombre toca 2\n-Para cambiar edad toca 3\n-Para cambiar email toca 4\n-Para mostrar tu informacion toca 5\n-Para cerrar sesion toca 6")
                opcion = int(input("ingrese una : "))
                if opcion == 1:
                    Usuario.cambiar_password(usuario_conectado)
                elif opcion == 2:
                    Usuario.cambiar_nombre(usuario_conectado)
                elif opcion == 3:
                    Usuario.cambiar_edad(usuario_conectado)
                elif opcion == 4:
                    Usuario.cambiar_email(usuario_conectado)
                elif opcion == 5:
                    Usuario.mostrar_info(usuario_conectado)
                elif opcion == 6:
                    print(f"hasta luego {username}")
                    esta_conectado == False
                    Usuario.guardar_datos(usuario_conectado)
                    break
        else:
            print("contraseña o usuario incorrecto")
            
    def mostrar_usuarios_registrados (self): #imprime en pantalla los nombres de los usuarios registrados
        lista_usuarios = list(self.base_de_datos.keys())
        print(lista_usuarios) 
    
class Usuario:
    def __init__(self,usuario,password,nombre,edad,email):#define los atributos de la clase Usuario
        self.usuario = usuario
        self.password = password
        self.nombre = nombre
        self.edad = edad
        self.email = email
       
    def cambiar_password(self):# pide al usuario que ingrese su nueva contraseña y cambia el atributo del objeto
         password_nuevo = input("ingrese su nueva contraseña: ")
         self.password = password_nuevo
    
    def cambiar_nombre(self): #pide al usuario que ingrese su nuevo nombre y cambia el atributo del objeto
        nombre_nuevo = input("ingrese su nuevo nombre: ")
        self.nombre = nombre_nuevo
        
    def cambiar_edad(self): #pide al usuario que ingrese su nueva edad valida si la edad es un numero natural y si lo es, cambia el atributo del objeto
        edad_correcta = True
        while edad_correcta == True:
            edad_nueva = int(input("ingrese una edad nueva: "))
            if edad_nueva >= 0 and type(edad_nueva) == int:
                self.edad = edad_nueva
                edad_correcta = False
            else:
                print("edad incorrecta")
    
    def cambiar_email(self): #pide al usuario que ingrese su nuevo Email y cambia el atributo del objeto
        email_nuevo = input("ingrese e-mail nuevo: ")
        self.email = email_nuevo
    
    def guardar_datos(self): # se ejecuta al cerrar sesion para modificar los datos del usuario si es que hubo algun cambio
        datos_usuario_conectado = [self.password,self.nombre,self.edad,self.email]
        cambios[self.usuario]= datos_usuario_conectado

    
    def mostrar_info(self): #muestra los datos del usuario en pantalla
        print(f"Nombre: {self.nombre}\nEdad: {self.edad}\nE-mail: {self.email}")