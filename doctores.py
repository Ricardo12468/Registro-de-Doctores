import tkinter as tk
from tkinter import ttk,messagebox

ventana_principal=tk.Tk()
ventana_principal.title("Registro de Doctores")
ventana_principal.geometry("600x400")


frame_doctores=tk.Frame(ventana_principal)
frame_doctores.pack(pady=10)

tk.Label(frame_doctores,text="Nombre:").grid(row=0,column=0,sticky="w",pady=5,padx=5)
nombreD=tk.Entry(frame_doctores)
nombreD.grid(row=0,column=1,pady=5,padx=5)

tk.Label(frame_doctores,text="Especialidad:").grid(row=1,column=0,sticky="w",pady=5,padx=5)
especialidad_var=tk.StringVar()
comboEspecialidad=ttk.Combobox(frame_doctores,textvariable=especialidad_var, values=("Cardiología","Pediatría","Traumatología","Neurología"))
comboEspecialidad.grid(row=1,column=1,pady=5,padx=5)

tk.Label(frame_doctores,text="Edad:").grid(row=2,column=0,sticky="w",pady=5,padx=5)
edadD=tk.Spinbox(frame_doctores,from_=0,to=100,width=5)
edadD.grid(row=2,column=1,pady=5,padx=5)

tk.Label(frame_doctores,text="Teléfono:").grid(row=3,column=0,sticky="w",pady=5,padx=5)
telefonoD=tk.Entry(frame_doctores)
telefonoD.grid(row=3,column=1,pady=5,padx=5)

#botones
btn_frame=tk.Frame(frame_doctores)
btn_frame.grid(row=4,column=0,columnspan=2,pady=5)

btn_eliminar=tk.Button(btn_frame,text="Eliminar",bg="red",fg="white",command="")
btn_eliminar.grid(row=0,column=1,padx=5)
#treeview
treeview_doctores=ttk.Treeview(frame_doctores,columns=("Nombre","Especialidad","Edad","Telefono"),show="headings")

treeview_doctores.heading("Nombre",text="Nombre")
treeview_doctores.heading("Especialidad",text="Especialidad")
treeview_doctores.heading("Edad",text="Edad")
treeview_doctores.heading("Telefono",text="Teléfono")

treeview_doctores.column("Nombre",width=150)
treeview_doctores.column("Especialidad",width=120)
treeview_doctores.column("Edad",width=50,anchor="center")
treeview_doctores.column("Telefono",width=100)
doctor_data=[]
def registrarDoctores():
    Doctor={
        "Nombre": nombreD.get(),
        "Edad": edadD.get(),
        "Especialidad": especialidad_var.get(),
        "Telefono": telefonoD.get()
    }
    doctor_data.append(Doctor)
    cargar_treeview()
btn_registrar=tk.Button(btn_frame,text="Registrar",bg="green",fg="white",command=registrarDoctores)
btn_registrar.grid(row=0,column=0,padx=5)


#Ubicar Treeview en grid
treeview_doctores.grid(row=5,column=0,columnspan=2,sticky="nsew",padx=5,pady=10)
# Cargar TreeView
def cargar_treeview():
    for item in treeview_doctores.get_children():
        treeview_doctores.delete(item)
    for i, item in enumerate(doctor_data):
        treeview_doctores.insert("", "end", iid=str(i), values=(
            item["Nombre"],
            item["Edad"],
            item["Especialidad"],
            item["Telefono"]
        ))

#Scrollbar vertical
scroll_y=ttk.Scrollbar(frame_doctores,orient="vertical",command=treeview_doctores.yview)
treeview_doctores.configure(yscrollcommand=scroll_y.set)
scroll_y.grid(row=5,column=2,sticky="ns")


ventana_principal.mainloop()

