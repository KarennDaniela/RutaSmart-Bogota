
import tkinter as tk
from tkinter import ttk, messagebox

from base_conocimiento import ESTACIONES
from busqueda import buscar_ruta


def iniciar_interfaz():

    ventana = tk.Tk()
    ventana.title("RutaSmart Bogotá")
    ventana.geometry("1100x700")
    ventana.minsize(950, 650)
    ventana.configure(bg="#14283F")

    # Colores
    fondo = "#14283F"
    panel = "#213B54"
    azul = "#087DC1"
    blanco = "#FFFFFF"
    verde = "#7CE4AA"
    gris = "#B4C7DC"

    # Variables
    origen = tk.StringVar(value="Portal Norte")
    destino = tk.StringVar(value="Portal Sur")
    preferencia = tk.StringVar(value="tiempo")
    hora_pico = tk.BooleanVar(value=False)
    cierre = tk.BooleanVar(value=False)

    # Estilos
    estilo = ttk.Style()
    estilo.theme_use("clam")
    estilo.configure("TCombobox", padding=8)

    # Encabezado
    tk.Label(
        ventana,
        text="RutaSmart Bogotá",
        font=("Segoe UI", 30, "bold"),
        bg=fondo,
        fg="#61C8FF"
    ).pack(pady=(20, 0))

    tk.Label(
        ventana,
        text="Sistema inteligente de movilidad urbana",
        font=("Segoe UI", 12),
        bg=fondo,
        fg=gris
    ).pack(pady=(0, 8))

    # Contenedor de las dos columnas
    contenedor = tk.Frame(ventana, bg=fondo)
    contenedor.pack(
        fill="both", expand=True, padx=25, pady=10
    )

    contenedor.columnconfigure(0, weight=1)
    contenedor.columnconfigure(1, weight=2)
    contenedor.rowconfigure(0, weight=1)

    izquierda = tk.Frame(
        contenedor, bg=panel, padx=20, pady=20
    )
    izquierda.grid(
        row=0, column=0, sticky="nsew", padx=(0, 10)
    )

    derecha = tk.Frame(
        contenedor, bg=panel, padx=20, pady=20
    )
    derecha.grid(
        row=0, column=1, sticky="nsew"
    )

    # Panel izquierdo
    tk.Label(
        izquierda,
        text="Planifica tu viaje",
        font=("Segoe UI", 19, "bold"),
        bg=panel,
        fg=blanco
    ).pack(anchor="w", pady=(0, 15))

    def etiqueta(texto):
        tk.Label(
            izquierda,
            text=texto,
            font=("Segoe UI", 11, "bold"),
            bg=panel,
            fg=blanco
        ).pack(anchor="w", pady=(6, 3))

    etiqueta("Estación de origen")

    ttk.Combobox(
        izquierda,
        textvariable=origen,
        values=ESTACIONES,
        state="readonly",
        font=("Segoe UI", 11)
    ).pack(fill="x")

    etiqueta("Estación de destino")

    ttk.Combobox(
        izquierda,
        textvariable=destino,
        values=ESTACIONES,
        state="readonly",
        font=("Segoe UI", 11)
    ).pack(fill="x")

    etiqueta("Preferencias de viaje")

    opciones = [
        ("Menor tiempo de viaje", "tiempo"),
        ("Menos transbordos", "transbordos"),
    ]

    for texto, valor in opciones:
        tk.Radiobutton(
            izquierda,
            text=texto,
            variable=preferencia,
            value=valor,
            bg=panel,
            fg=blanco,
            selectcolor=fondo,
            activebackground=panel,
            activeforeground=blanco,
            font=("Segoe UI", 11)
        ).pack(anchor="w", pady=3)

    etiqueta("Condiciones del transporte")

    tk.Checkbutton(
        izquierda,
        text="Simular hora pico",
        variable=hora_pico,
        bg=panel,
        fg=blanco,
        selectcolor=fondo,
        activebackground=panel,
        activeforeground=blanco,
        font=("Segoe UI", 10)
    ).pack(anchor="w")

    tk.Checkbutton(
        izquierda,
        text="Simular cierre de Calle 26",
        variable=cierre,
        bg=panel,
        fg=blanco,
        selectcolor=fondo,
        activebackground=panel,
        activeforeground=blanco,
        font=("Segoe UI", 10)
    ).pack(anchor="w")

    # Panel derecho
    tk.Label(
        derecha,
        text="Tu itinerario",
        font=("Segoe UI", 19, "bold"),
        bg=panel,
        fg=blanco
    ).pack(anchor="w", pady=(0, 15))

    # Indicadores del recorrido
    indicadores = tk.Frame(derecha, bg=panel)
    indicadores.pack(fill="x", pady=(0, 15))

    tiempo_var = tk.StringVar(value="--")
    transbordos_var = tk.StringVar(value="--")

    def indicador(nombre, variable):

        tarjeta = tk.Frame(
            indicadores, bg=fondo, padx=10, pady=12
        )
        tarjeta.pack(
            side="left", fill="both", expand=True, padx=3
        )

        tk.Label(
            tarjeta,
            text=nombre,
            bg=fondo,
            fg=gris,
            font=("Segoe UI", 10)
        ).pack()

        tk.Label(
            tarjeta,
            textvariable=variable,
            bg=fondo,
            fg=verde,
            font=("Segoe UI", 21, "bold")
        ).pack()

    indicador("Tiempo", tiempo_var)
    indicador("Transbordos", transbordos_var)
    

    # Resultados con barra de desplazamiento
    resultados = tk.Frame(derecha, bg=fondo)
    resultados.pack(fill="both", expand=True)

    barra = ttk.Scrollbar(resultados)
    barra.pack(side="right", fill="y")

    cuadro = tk.Text(
        resultados,
        bg=fondo,
        fg=blanco,
        font=("Segoe UI", 11),
        wrap="word",
        relief="flat",
        padx=15,
        pady=15,
        yscrollcommand=barra.set
    )
    cuadro.pack(side="left", fill="both", expand=True)

    barra.config(command=cuadro.yview)

    # Estilos de los resultados
    cuadro.tag_configure(
        "titulo",
        foreground="#61C8FF",
        font=("Segoe UI", 14, "bold")
    )

    cuadro.tag_configure(
        "bus",
        foreground=verde,
        font=("Segoe UI", 13, "bold")
    )

    cuadro.tag_configure(
        "transbordo",
        foreground="#F4C65D",
        font=("Segoe UI", 11, "bold")
    )

    cuadro.insert(
        tk.END,
        "Selecciona las estaciones y busca tu ruta."
    )
    cuadro.config(state="disabled")

    # Consultar ruta
    def consultar_ruta():

        if origen.get() == destino.get():
            messagebox.showwarning(
                "Advertencia",
                "Selecciona estaciones diferentes."
            )
            return

        resultado = buscar_ruta(
            origen.get(),
            destino.get(),
            preferencia.get(),
            hora_pico.get(),
            cierre.get()
        )

        cuadro.config(state="normal")
        cuadro.delete("1.0", tk.END)

        if resultado is None:

            tiempo_var.set("--")
            transbordos_var.set("--")
            

            cuadro.insert(
                tk.END,
                "No se encontró una ruta disponible."
            )

            cuadro.config(state="disabled")
            return

        tiempo_var.set(f"{resultado['tiempo']} min")
        transbordos_var.set(str(resultado["transbordos"]))
        

        cuadro.insert(
            tk.END, "RUTA RECOMENDADA\n\n", "titulo"
        )

        cuadro.insert(
            tk.END,
            " → ".join(resultado["ruta"]) + "\n\n"
        )

        cuadro.insert(
            tk.END,
            "INSTRUCCIONES DE VIAJE\n\n",
            "titulo"
        )

        for i, tramo in enumerate(
                resultado["instrucciones"]):

            if i > 0:
                cuadro.insert(
                    tk.END,
                    f"Transbordo en {tramo['origen']}\n\n",
                    "transbordo"
                )

            cuadro.insert(
                tk.END,
                f"BUS {tramo['bus']}\n",
                "bus"
            )

            cuadro.insert(
                tk.END,
                f"Sentido: {tramo['nombre']}\n"
                f"Subir en: {tramo['origen']}\n"
                f"Bajar en: {tramo['destino']}\n\n"
            )

        cuadro.insert(
            tk.END,
            "Fin del recorrido.\n",
            "bus"
        )

        cuadro.see("1.0")
        cuadro.config(state="disabled")


    # Intercambiar estaciones
    def intercambiar_estaciones():
        origen_actual = origen.get()
        origen.set(destino.get())
        destino.set(origen_actual)
        limpiar_resultados()

    # Limpiar panel de resultados
    def limpiar_resultados():
        tiempo_var.set("--")
        transbordos_var.set("--")

        cuadro.config(state="normal")
        cuadro.delete("1.0", tk.END)
        cuadro.insert(
            tk.END,
            "Selecciona las estaciones y busca tu ruta."
        )
        cuadro.config(state="disabled")

    # Restablecer la consulta
    def limpiar_consulta():
        origen.set("Portal Norte")
        destino.set("Portal Sur")
        preferencia.set("tiempo")
        hora_pico.set(False)
        cierre.set(False)
        limpiar_resultados()




    # Boton principal
    tk.Button(
        izquierda,
        text="BUSCAR RUTA",
        command=consultar_ruta,
        bg=azul,
        fg=blanco,
        activebackground="#096BA3",
        activeforeground=blanco,
        font=("Segoe UI", 12, "bold"),
        relief="flat",
        cursor="hand2",
        pady=12
    ).pack(side="bottom", fill="x", pady=(8, 0))


    tk.Button(
        izquierda,
        text="LIMPIAR CONSULTA",
        command=limpiar_consulta,
        bg="#435469",
        fg=blanco,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        cursor="hand2",
        pady=7
    ).pack(side="bottom", fill="x", pady=4)

    tk.Button(
        izquierda,
        text="INTERCAMBIAR ESTACIONES",
        command=intercambiar_estaciones,
        bg="#435469",
        fg=blanco,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        cursor="hand2",
        pady=7
    ).pack(side="bottom", fill="x", pady=4)




    # Pie de pagina
    tk.Label(
        ventana,
        text="RutaSmart Bogotá | Proyecto académico | "
             "Red simplificada y tiempos simulados",
        bg=fondo,
        fg=gris,
        font=("Segoe UI", 9)
    ).pack(pady=10)

    ventana.mainloop()
