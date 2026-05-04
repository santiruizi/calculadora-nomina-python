from tkinter import *
from tkinter import messagebox
from tkinter import simpledialog

def principal():
    respuesta = messagebox.askyesno(title="respuesta" ,message="Desea calcular el salario de un empleado?")
    
    salarioT = 0
    
    while respuesta == True:
        nombre = simpledialog.askstring("Nombre","Digite el nombre del empleado: ")
        tipo = simpledialog.askinteger("Tipo","Digite el tipo de empleado [1-2]: ")
        while tipo != 1 and tipo != 2:
            messagebox.showerror("Error","Error en el tipo")
            tipo =simpledialog.askinteger("Tipo","Digite el tipo de empleado [1-2]: ")
        salario = simpledialog.askfloat("Salario","Digite el salario del empleado: ") 
        while salario <= 0:
            messagebox.showerror("Error","Error en el salario.")
            salario = simpledialog.askfloat("Salario","Digite el salario del empleado: ") 
        incremento = funciones_SantiagoRuiz_Gallego_2460348.calcularIncrementos(tipo, salario)
        salarioN = funciones_SantiagoRuiz_Gallego_2460348.calcularSalarioNeto(salario, incremento)
        
        salarioT = salarioT + salarioN
        
        nombre_var.set(nombre)
        tipo_var.set(tipo)
        salarioM_var.set(salario)
        salarioN_var.set(salarioN)
        respuesta = messagebox.askyesnocancel(title="respuesta" ,message="Desea calcular el salario de un empleado?")
        
    nomina_var.set(salarioT)


def salir():
    ventana.destroy()

ventana = Tk()

ventana.title("Nomina indeterminado")
ventana.geometry("300x350")
ventana.resizable(0,0)
#ventana.config(bg="#CCFFFF")

contenedor1 = Frame(ventana)
contenedor1.config(bd=5,relief="sunken")

bIniciar = Button(contenedor1,width=12, text="Iniciar", command=principal)
bIniciar.grid(row=0, column=0, padx=5, pady=5)

bSalir = Button(contenedor1, width=12, text="Salir", command=salir)
bSalir.grid(row=0, column=1, padx=5, pady=5)

contenedor1.pack(pady=15)

#Contenedor2
contenedor2 = LabelFrame(ventana, text="Datos del empleado")
contenedor2.config(bd=5, relief="sunken")

etNombre = Label(contenedor2, text="Nombre:").grid(row=0, column=0, padx=2, pady=2)
nombre_var = StringVar()
ctNombre = Entry(contenedor2, textvariable=nombre_var)
ctNombre.grid(row=0, column=1, padx=5, pady=5)
ctNombre.config(state="readonly")

etTipo = Label(contenedor2, text="Tipo:").grid(row=1, column=0, padx=2, pady=2)
tipo_var = IntVar()
ctTipo = Entry(contenedor2, textvariable=tipo_var)
ctTipo.grid(row=1, column=1, padx=5, pady=5)
ctTipo.config(state="readonly")

etSalarioM = Label(contenedor2, text="Salario mensual:").grid(row=2, column=0, padx=5, pady=5)
salarioM_var = DoubleVar()
ctSalarioM = Entry(contenedor2, textvariable=salarioM_var)
ctSalarioM.grid(row=2, column=1, padx=5, pady=5)
ctSalarioM.config(state="readonly")

etSalarioN = Label(contenedor2, text="Salario neto:").grid(row=3, column=0, padx=5, pady=5)
salarioN_var = DoubleVar()
ctSalarioN = Entry(contenedor2,textvariable=salarioN_var)
ctSalarioN.grid(row=3, column=1, padx=5, pady=5)
ctSalarioN.config(state="readonly")


contenedor2.pack(pady=15)

#Contenedor3

contenedor3 =Frame(ventana)
contenedor3.config(bd=5, relief="sunken")

etNomina = Label(contenedor3, text="Total nómina:").grid(row=0, column=0, padx=5, pady=5)
nomina_var = DoubleVar()
ctNomina = Entry(contenedor3, textvariable=nomina_var)
ctNomina.grid(row=0, column=1, padx=5,pady=5)
ctNomina.config(state="readonly")

contenedor3.pack(pady=15)

ventana.mainloop()

