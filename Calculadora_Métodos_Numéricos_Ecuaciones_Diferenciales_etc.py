# LEONARDO ALEXIS LUNA MORENO 10 / 05 / 2023, 1:07 de la tarde

# Nueva revisión 25 / 05 / 2026, 23:15 pm
# Se revisará la documentación del código y se eliminaran algunos botones de la interfaz


# Importación de las principales librerias que hacen funcionar el código 
from tkinter import *                         # La librería Tkinter sirve para crear interfaces gráficas, usando " * " al final de está línea, se agregan todas sus funciones
import tkinter as tk                          # 
import datetime                               # Usando está librería, se importa la fecha local del equipo, de está manera podemos agregar la fecha en la interfaz  
from datetime import date                     # 
import time                                   # Usando está librería se importa la hora local del equipo. 

                                              # Actualmente estoy trabajando con el Python 3.10.9 ( 10 / 05 / 2023, 1:07 de la tarde )
                                              # ¿ Qué versión de python y tkinter estoy usando actualmente, ¿ Dicha edición tiene soporte o algo así, 
                                              # además de tener soporte, la documentación referente a está versión de python está bien documentada ? 
                                              # Siendo que han pasado 2 años desde el inicio del desarrollo, algo debió haber cambiado, lo investigaré después, 
                                              # teniendo internet. 

                                              # Han pasado casi 3 años desde que revise este código, a juzgar por la fecha escrita en la línea 14 del código 
                                              # Actualmente la fecha es 25 / 05 / 2026, hace 2 días instalé python 3.14.5, pero ese interprete no reconocía algunas 
                                              # de las librerías necesarias para hacer funcionar el código, finalmente decidí volver a usar la versión 3.10.5 
                                              # Ahora lo primero que haré con está versión de está rama, es limpiar la documentación del código y eliminar algunos botones de la interfaz 


# Inicio de la definición de objetos dentro del programa
class Ventana():                                                                                                    # Definiendo la clase " Ventana "
    def __init__(self):                                                                                             # ¿Qué ímplica está línea del código? Según recuerdo, aquí la palabra " Self ", es un parámetro dentro del programa, ¿Pero exactamente para que sirve? ¿ O qué función tiene ? ¿ Cuál es la finalidad de hacerlo así, o existe otra forma ?

            # Ventana principal 1, aquí se mostraran los menús de la interfaz gráfica.
            self.ventana = tk.Tk()                                                                                  #
            self.ventana.iconbitmap("../Calculadora_de_Métodos_Numéricos_Ecuaciones_Diferenciales_etc/mad.ico")     # Icóno de la ventana
            self.ventana.geometry("2000x700")                                                                       # Tamaño de la ventana por defecto 
            self.ventana.title("UNA CALCULADORA PARA PROFESIONALES, PROGRAMADA POR UN PROFESIONAL ")                # Título de la ventana
            self.ventana.config(bg = "darkred")                                                                     # bg funciona igual que background, define el color de la ventana  
            self.ventana.config(bd = 10)                                                                            # bd sirve para agregar los marcos a las ventanas, así como el ancho de los mismos
            self.ventana.config(relief = "groove")                                                                  # Aquí se agrega el marco predeterminado " groove " 
            self.ventana.config(cursor = "hand2")                                                                   # Aquí se agrega el tipo de cursor predominante en la ventana, buscar otro tipo de cursor, que no sea una mano señalando 

            # Reloj dígital, a continuación se definen las características del recuadro en donde estará posicionado el reloj.
            self.etiquetahms = tk.Label(font = ("Arial", 32), fg = "darkred", bg = "white", pady = 10, padx = 55)   # Aqui los primeros 3 argumentos permiten definir el tipo de fuente y color de los números, y el fondo de color de la etiqueta, el argumento 4 y 5 definen el espacio que hay entre las letras y el recuadro. 
            self.etiquetahms.config(bd = 10)                                                                        # bd agrega los marcos del recuadro del reloj dígital  
            self.etiquetahms.config(relief = "groove")                                                              # Aquí se agrega el marco predeterminado " groove ", al igual que en la ventana principal.  
            self.etiquetahms.place(x = 0, y = 0)                                                                    # Aquí se define el lugar que ocupará el reloj dentro de la ventana.
            self.actualizacion()                                                                                    # Sin está linea el reloj no avanza, aparece un recuadro en blanco.  

            # Calendario dígital, a continuación se definen las características del recuadro en donde estará posicionado el calendario de la interfaz. 
            self.week_day_label = tk.Label(text="Leonardo", font=("Arial",32), fg = 'darkred', bg = 'white', pady = 10, padx = 30)
            # En La línea de arriba los primeros 3 argumentos permiten definir el tipo de fuente y color de los números, 
            # y el fondo de color de la etiqueta, el argumento 4 y 5 definen el espacio que hay entre las letras y el recuadro 
            self.week_day_label.config(bd=10)               # bd agrega los marcos del recuadro del reloj dígital
            self.week_day_label.config(relief = "groove")   # Aquí se agrega el marco predeterminado " groove "
            self.week_day_label.place(x = 1049, y = 0)      # Aquí se define el lugar que ocupará el reloj dentro de la ventana    
            self.actualizar_fecha()           # Sin está linea el calendario no avanza y en cambio se muestra el texto
                                              # '  text="Leonardo"  ' dentro del recuadro.  
                                              #  self.week_day_label me parece un nombre muy largo para la variable, 


            # ENCABEZADO VENTANA 2 ( DE MOMENTO LA ESTOY TRABAJANDO COMO SI LA VENTANA 2 FUERA LA VENTANA 1 )
            Frame1 = Frame(self.ventana)  # El frame es necesario para agregar los elementos mostrados en el encabezado
            Frame1.pack(side = "top")     # Sin está línea las siguientes 11 no tienen sentido, es decir, no aparece el encabezado
            Frame1.config(background = "midnightblue" ) # Se cambia el color del encabezado 
            Frame1.config(width = "750", height = "150") # Se define el tamaño del encabezado 

            #Label(miFrame, text = "Estructura de Datos", fg = "white", bg = "midnightblue", font = ("Arial", 30)).place(x = 190, y = 40) # Está línea se usaría para entregar la interfaz gráfica de métodos númericos

            Label(Frame1, text = "MÉTODOS NUMÉRICOS", fg = "white", bg = "midnightblue", font = ("Arial", 30)).place(x = 135, y = 40) # Código propio, Define varios aspectos similares a la etiqueta del reloj
            Frame1.config(bd = 10)               # bd agrega los marcos del recuadro del encabezado 
            Frame1.config(relief = "groove")     # Aquí se agrega el marco predeterminado " groove "

            #Frame1.config(cursor = "hand2")      # Aquí se agrega el tipo de cursor para el encabezado, como el encabezado está dentro de la ventana podemos omitir está línea, debido a que el encabezado está dentro de la ventana

            miImagen = PhotoImage(file = "blanco2.png") # photoimage permite rescatar y manipular imagenes, se agrega el Sprite del profesor
            Label(Frame1, image = miImagen).place(x = 0, y = 0)     # El primer argumento define dentro de cual frame se colocará la imagen, el segundo argumento define el objeto que se colocará dentro del frame, en este caso la imagen 
            miImagen2 = PhotoImage(file = "blanco2.png")            # Está línea y la siguiente son una copia de las 2 líneas de código precedente
            Label(Frame1, image = miImagen2).place(x = 632, y = 0)  # La idea era colocar al profesor 2 veces dentro del encabezado 

            # HASTA AQUÍ EL PROGRAMA ESTÁ DEBIDAMENTE DOCUMENTADO




            # Según parece es necesario definir las operaciones antes de los botones del menú
            # # Eso en caso de escribirlas aquí mismo, en caso de que no, lo que haré será importarlas desde otro 
            # modulo de python, aunque al parecer, no se si sería lo ideal  
            
          #  numeroPantalla= StringVar()
           # pantalla = Entry(miFrame2, textvariable = numeroPantalla )

            # Módulo que define el número de horas que faltan para que se termine el año, corresponde a la primera 
            # instruccion dentro del menu de metodos numericos 
            # fue un pedo agregarla, por que no tenia idea de en que nivel tenia que identar la funcion para 
            # hacer funcionar el programa 
            
           # def horasf(hora_1): 
            #    hora_1 = int(input("Ingrese el número de horas que faltan para que se acabe el año:  "))
             #   if 0 <= hora_1 <= 8760:  ##Condicional 1    # Rango valido de horas en un año normal, no bisiesto 
              #      for i in range(365): 
               #         hora_1 -= 24     # El valor ingresado por el usuario, -24 horas, en cada iteración 
                #        if hora_1 >= 0:  ##Condicional 2    # Solo aquellos valores de hora_1 -=24 >= (mayores que ) 0, son impresos en consola
                 #           print(f"Horas que faltan para que se acabe el año: {hora_1} horas.") # Desconozco si todos los valores del intervalo son calculados, en todo caso solo se imprimen 
               # else: # aquellos cuyo valor es mayor a 0 
                #    print("Revisa el número de horas que faltan para terminar el año")

           # Agregando las operaciones que hace la calculadora 
#            def horasf(hora_1):        
 #               hora_1 = float(hora_1.get())   # "Ingrese el número de horas que faltan para que se acabe el año:  "))
  #              if 0 <= hora_1 <= 8760:       # Condicional 1 **Rango valido de horas en un año normal, no bisiesto ** ¿ Agregar la funcionalidad para años no bisiestos?
   #                 for i in range(365): 
    #                    hora_1 -= 24     # El valor ingresado por el usuario, -24 horas, en cada iteración 
     #                   if hora_1 >= 0:  ##Condicional 2    # Solo aquellos valores de hora_1 -=24 >= (mayores que ) 0, son impresos en consola 
      #                      print(f"Horas que faltan para que se acabe el año: {hora_1} horas.") # Desconozco si todos los valores del intervalo son calculados, en todo caso solo se imprimen 
       #         else: # aquellos cuyo valor es mayor a 0 
        #            print("Revisa el número de horas que faltan para terminar el año")




            def suma():
                num1 = float(Ventana.entrada1.get())
                num2 = float(Ventana.entrada2.get())
                resultado = num1 + num2
                Ventana.etiqueta_resultado.config(text=f"Suma: {resultado}",fg = "white", bg = "midnightblue", font = ("Arial", 0))
            # Hoy en día ( 5 de noviembre del 2025) he notado que ciertas partes del código están marcadas en color rojo,  
            # ¿que implicaciones tiene esto? en todo caso, el codigo funciona al compilarlo 

            # La siguientes líneas respecto de la forma de sumar las proporcionó TARS 
            # def suma(self):
            #     try:
            #         num1 = float(self.entrada1.get())
            #         num2 = float(self.entrada2.get())
            #         resultado = num1 + num2
            #         self.etiqueta_resultado.config(text=f"Suma: {resultado}")
            #     except ValueError:
            #         self.etiqueta_resultado.config(text="Error: ingresa números válidos")

            # Configuración inical del Menú 
            barraMenu = Menu(self.ventana)

            # Menu de MENU DE METODOS NUMERICOS
            menuMetNum = Menu(barraMenu, tearoff = 0 )
            self.ventana.config(menu = barraMenu, width = 2000, height = 300)

            # Menu "MÉTODOS NÚMERICOS "de la ventana2 
             
            # Tratando de definir la primera operación, es una suma  
         #   barraMenu.add_command(label="Suma", command=suma)

            barraMenu.add_cascade(label ="MÉTODOS NÚMERICOS", menu = menuMetNum)


            # Tratando de definir la primera operación, es una suma  
            # .add_command(label="Suma", command=suma)
            menuMetNum.add_command(label="SUMA 2 NÚMEROS", command=suma)


            menuMetNum.add_command(label = "HORAS QUE FALTAN PARA QUE TERMINE EL AÑO (EN FUNCIÓN DE LAS HORAS).")  # command = horasf
            menuMetNum.add_command(label = "HORAS QUE FALTAN PARA QUE TERMINE EL AÑO (EN FUNCIÓN DE LOS DÍAS).") 
            menuMetNum.add_command(label = "MÉTODO DE DESCARTES Y LA DIVISIÓN SINTÉTICA")
            menuMetNum.add_command(label = "MÉTODO DE BISECCIÓN.")
            menuMetNum.add_command(label = "MÉTODO DEL PUNTO FIJO.")
            menuMetNum.add_command(label = "MÉTODO DE NEWTON - RAPHSON.")
            menuMetNum.add_command(label = "MÉTODO DE GAUSS - JORDAN.")
            menuMetNum.add_command(label = "MÉTODO DE GAUSS - SEIDEL.")
            menuMetNum.add_command(label = "MÉTODO DE JACOBI.")
            menuMetNum.add_command(label = "INTERPOLACIÓN LINEAL.")
            menuMetNum.add_command(label = "EXTRAPOLACIÓN LINEAL.")
            menuMetNum.add_command(label = "INTERPOLACIÓN CUADRÁTICA.")
            menuMetNum.add_command(label = "EXTRAPOLACIÓN CUADRÁTICA.")
            menuMetNum.add_command(label = "EL POLINOMIO INTERPOLADOR DE LAGRANGE.")
            menuMetNum.add_command(label = "APROXIMACIÓN DE UNA SOLUCIÓN POR SERIES DE TAYLOR.")
            menuMetNum.add_command(label = "APROXIMACIÓN DE UNA SOLUCIÓN POR SERIES DE MCLAURIN.")


            #menuArchivo.add_command(label = "Tarea 8: Venta, Compra, y revisión del inventario de un lote de 100 Automóviles")
            menuMetNum.add_command(label = "salir del menú actual")           
            
             
            # MENU DE ECUACIONES DIFERENCIALES 
            menuED = Menu(barraMenu, tearoff = 0 )
            barraMenu.add_cascade(label = "ECUACIONES DIFERENCIALES", menu = menuED)
            menuED.add_command(label = "CLASIFICACIÓN DE UNA ED.")
            menuED.add_command(label = "SOLUCIÓN DE UNA ED POR SEPARACIÓN DE VARIABLES.")
            menuED.add_command(label = "SOLUCIÓN DE UNA ED POR FACTOR INTEGRANTE")
            menuED.add_command(label = "SOLUCIÓN DE UNA ED POR SUSTITUCIÓN")
            menuED.add_command(label = "SOLUCIÓN DE UNA ED EXACTA")
            menuED.add_command(label = "SOLUCION DE UNA ED POR VARIACIÓN DE PARAMÉTROS")
            menuED.add_command(label = "Salir del menú acutal" )

            # MENU DE ESTRUCTURA DE DATOS 
            menuEstrDts = Menu(barraMenu, tearoff = 0 )
            barraMenu.add_cascade(label ="ESTRUCTURA DE DATOS", menu = menuEstrDts)
            menuEstrDts.add_command(label ="Transformación de 2 matrices triangulares inferiores A y B, en un arreglo rectangular AxB.")
            menuEstrDts.add_command(label =" Salir del menú acutal" )
            
            # MENU DE ALGEBRA LINEAL 
            menuLA = Menu(barraMenu, tearoff = 0 )
            barraMenu.add_cascade(label = "ALGEBRA LINEAL", menu = menuLA)
            menuLA.add_command(label = "PENDIENTE DE UNA RECTA")
            menuLA.add_command(label = "CEROS DE UNA FUNCIÓN, MÉTODO DE DESCARTES.")
            menuLA.add_command(label =" Salir del menú acutal" ) 

            # AHORA QUE HE AGREGADO LOS MENÚS DE LA VENTANA, ES NECESARIO AGREGAR LA FUNCIONALIDAD AL BOTON 1
            # Y DESPUES NECESITO ENCONTRAR UNA MANERA DE MOSTRAR EL RESULTADO EN OTRO FRAME, QUE ESTOY A PUNTO DE 
            # DE ESCRIBIR ACÁ ABAJO
            
            
            #  ESTE FRAME SI SE PUEDE DIVIDIR EN UNA GRAN CUADRICULA QUE ES DE HECHO LO QUE NECESITAMOS HACER
            # DEBEMOS DIVIDIR LA PARTE EN AL MENOS 3 O 4 SECCIONES, 1 EN DONDE SE ESPECIFIQUE DE FORMA RAPIDA EL 
            # CALCULO A REALIZAR, DESPUES DE ESO ES NECESARIA UNA SIGUIENTE LINEA, QUE PIDA EL INGRESO DE LOS DATOS 
            # EN SEGUIDA NECESITO OTRA FILA EN DONDE SE MUESTREN LOS RESULTADOS
            # TAMBIEN QUIERO AL PROFESOR BLANCO DICIENDO QUE TODO FUE MUY SIMPLON XD 



            # FRAME 2 
            # El frame donde se mostraran las operaciones realizadas por la calculadora 
            miFrame2 = Frame(self.ventana) # había intentado agregar el recuadro pero con la instrucción "miFrame", en lugar de "miFrame1", el código funciona con "miFrame1 como se ve"
            #miFrame2.grid()
            
            miFrame2.config(background = "midnightblue" ) 
            miFrame2.config(width = "750", height = "515") 
     #       Label(miFrame2, text = "Buenos días usuario, elija un calculo en la barra del menú, en la esquina superior izquierda.",
      #       fg ="white", bg="midnightblue", font = ("Arial", 12)).place(x = 50, y = 0)
                #Label(miFrame1, text = "Ingrese los datos en los recuadros mostrados a continuación", fg ="white", bg="midnightblue", font = ("Arial", 12)).place(x = 50, y = 30)
                # ¿Será prudente agregar una descripción o saludo random cada vez que se inicialice la calculadora del diablo?
            Label(miFrame2, text = " ''Un método numérico es una serie de pasos que se plantean para obtener una solución aproximada de un problema. \nPara lograr este objetivo, se utilizan cálculos puramente aritméticos y lógicos.'' ",
                   fg = "white", bg = "midnightblue", font = ("Arial", 10)).place(x = 10, y = 0)    
            miFrame2.config(bd = 10)  
            miFrame2.config(relief = "groove") 
            miFrame2.config(cursor = "hand2") 
            
            # Funcionalidad de la suma 
            # Etiqueta y Entry 1 
            self.etiqueta1 = tk.Label(miFrame2, text="Ingrese el primer número:").place(x = 10, y = 40) # Etiqueta que define lo que debe hacer el usuario
            self.entrada1 = tk.Entry(miFrame2).place(x = 200, y = 40)   # Entry para agregar el primer numero para realizar la suma 
                  # De acuerdo con la información de TARS, los entry se escriben de la siguiente manera
                  # self.entrada1 = tk.Entry(miFrame2)
                  # self.entrada1.place(x=200, y=40)
                 


            # Etiqueta y Entry 2 
            self.etiqueta2 = tk.Label(miFrame2, text="Ingrese el segundo número:").place(x = 10, y = 90)
            self.entrada2 = tk.Entry(miFrame2).place(x = 200, y = 90) 
            # Crear etiqueta de resultado
            self.etiqueta_resultado = tk.Label(miFrame2, text="Resultado de la suma: ", padx = 55)
            self.etiqueta_resultado.place(x = 10, y = 144) 

            # Eliminamos el metodo pack(), debido a que no hacerlo provoca que todos los datos se amontonen
            #etiqueta1.pack()
            #entrada1 = tk.Entry(miFrame2).place(x = 200, y = 40)  
            #entrada1.pack()
            #etiqueta2 = tk.Label(miFrame2, text="Ingrese el segundo número:")
            #etiqueta2.place(x = 10, y = 30)  
            #entrada2 = tk.Entry(miFrame2)
            #entrada2.place(x = 10, y = 40)  
        
            # Crear botón de cálculo UTILIZAREMOS EL BOTON EJECUTAR PARA TAL PROPOSITO 
            #boton_calcular = tk.Button(miFrame2, text="Calcular", command=suma)
            #boton_calcular.place(x = 10, y = 50)  

            # Crear etiqueta de resultado
            #etiqueta_resultado = tk.Label(miFrame2, text="")
            #etiqueta_resultado.place(x = 10, y = 60)  

            # Entry 1 # Este traté de escribirlo yo 
            #numeroPantalla= StringVar()
            #pantalla = Entry(miFrame2, textvariable = numeroPantalla )
            #pantalla.place(x = 300, y = 100)
            #pantalla.config(background="midnightblue", fg= "red",justify="right")

            miFrame2.pack() 
         #   miFrame2.pack(self.ventana)
            #miFrame1.grid(row = 100, column = 100)
            # También me gustaría que se agregará información sobre el método propiamente dicho, esto antes o 
            # o despues de realizar la operacion asi como un poco de la historia tras el metodo en cuestion 
            # En una parte del frame se recibirán datos, y en otra parte del frame se mostraran los resultados

            
            miFrame3 = Frame(self.ventana)
            miFrame3.pack(side = "left") 
            miFrame3.config(background = "midnightblue" ) 
            miFrame3.config(width = "10", height = "30") 
            miFrame3.config(bd = 10)  
            miFrame3.config(relief = "groove") 
            miFrame3.config(cursor = "hand2") 
            Label(miFrame3, text = "1", fg = "white", bg = "midnightblue", font = ("Arial", 10)).place(x = 0, y = 0)


            # Botones referentes a las operaiones y al cierra de la ventana de trabajo 

            botonEnvio = Button(self.ventana, text = "CERRAR VENTANA", command = self.ventana.destroy) # Al agregar el comando " exit " en el botón " Cerrar ", fue posible finalizar el programa
            botonEnvio.config(cursor = "pirate")
            botonEnvio.place(x = 0, y = 640)

            botonEnvio = Button(self.ventana, text = "INGRESAR DATOS") # Al agregar el comando " exit " en el botón " Cerrar ", fue posible finalizar el programA
            botonEnvio.config(cursor = "pirate")
            botonEnvio.place(x = 120, y = 640)
            
            botonEnvio = Button(self.ventana, text = "EJECUTAR", command = suma) # Al agregar el comando " exit " en el botón " Cerrar ", fue posible finalizar el programa
            botonEnvio.config(cursor = "pirate")
            botonEnvio.place(x = 1090, y = 640)
            
            botonEnvio = Button(self.ventana, text = "NUEVO CÁLCULO") # Al agregar el comando " exit " en el botón " Cerrar ", fue posible finalizar el programa
            botonEnvio.config(cursor = "pirate")
            botonEnvio.place(x = 1240, y = 640)
            


            self.ventana.mainloop() # iNDISPENSABLE PARA PODER TRABAJAR CON LA VENTANA SIN QUE SE CIERRE INMEDIATAMENTE

    def actualizacion(self):       
        hora = time.strftime("%H:%M:%S")
        self.etiquetahms.config(text = hora)
        self.ventana.after(1000, self.actualizacion)

    # Actualiza la fecha del calendario dígital    
    def actualizar_fecha(self):
        datetime_object = datetime.datetime.now()
        today = date.today()
        d1 = today.strftime("%d/%m/%Y")
        self.week_day_label.configure(text=d1)

if __name__ == "__main__":
    main = Ventana()




