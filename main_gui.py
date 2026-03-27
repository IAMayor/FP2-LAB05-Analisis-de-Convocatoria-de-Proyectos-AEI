# main_gui.py
# Interfaz gráfica con Tkinter para la convocatoria AEI

import tkinter as tk
from tkinter import ttk
from clases.factoria import Factoria
from collections import defaultdict
from PIL import Image, ImageTk


class VentanaAnalisis(tk.Tk):
    """Ventana principal de la aplicación."""

    def __init__(self):
        super().__init__()
        
        self.title("Análisis Convocatoria Proyectos AEI - Generación de Conocimiento 2024")
        self.geometry("900x700")
        self.configure(bg="#F8F9FA")  # Fondo casi blanco / gris muy claro

        # Cargar los datos al iniciar
        self.g_all, self.g_concedidos, self.g_contratos = Factoria.crear_gestores()

        self.logo_photo = None
        self.crear_widgets()
        self.cargar_comunidades()

    def crear_widgets(self):
        """Crea todos los elementos de la interfaz."""

        # 1. CONTENEDOR SUPERIOR (Para logo y selección)
        frame_superior = tk.Frame(self, bg="#F8F9FA")
        frame_superior.pack(side="top", fill="x", padx=40, pady=15)   # ← más desplazado a la derecha

        # --- COLUMNA 1: Solo el Logo --- (NO lo tocamos)
        frame_logo = tk.Frame(frame_superior, bg="#F8F9FA")
        frame_logo.pack(side="left", anchor="nw")

        try:
            img = Image.open("logoUSIA3.png")
            self.logo_photo = ImageTk.PhotoImage(img)
            tk.Label(frame_logo, image=self.logo_photo, bg="#F8F9FA").pack()
        except Exception:
            tk.Label(frame_logo, text="US", font=("Arial", 40, "bold"), 
                    fg="#00BFFF", bg="#F8F9FA").pack()

        # --- COLUMNA 2: Título y Selección (uno debajo del otro) ---
        frame_contenido_derecha = tk.Frame(frame_superior, bg="#F8F9FA")
        frame_contenido_derecha.pack(side="left", fill="both", expand=True, padx=(35, 0))  # ← desplazado a la derecha

        # Título
        tk.Label(frame_contenido_derecha, 
                 text="Análisis de la Convocatoria de Proyectos AEI",
                 font=("Arial", 18, "bold"), 
                 bg="#F8F9FA", fg="#1F3A68").pack(anchor="w", pady=(0, 20))   # ← más espacio debajo del título

        # Frame de Selección
        frame_seleccion = tk.Frame(frame_contenido_derecha, bg="#F8F9FA")
        frame_seleccion.pack(padx=(40,0),fill="x")

        # Etiqueta del combo
        tk.Label(frame_seleccion, text="Selecciona Comunidad Autónoma:", 
                 font=("Arial", 11), bg="#F8F9FA").pack(anchor="w",padx=(40,0), pady=(8, 6))

        # ComboBox (más corto y con espacio)
        self.combo_ca = ttk.Combobox(frame_seleccion, state="readonly", 
                                     font=("Arial", 10), width=32)
        self.combo_ca.pack(anchor="w", pady=(0, 22),padx=(40,0))   # ← más espacio entre combo y botones

        # Botones
        btn_ver = tk.Button(frame_seleccion, text="Mostrar Estadísticas", 
                            command=self.mostrar_estadisticas_ca,
                            bg="#4A90E2", fg="white", font=("Arial", 10, "bold"),
                            width=20, height=2)
        btn_ver.pack(side="left", padx=(0, 12))

        btn_todas = tk.Button(frame_seleccion, text="Todas las Comunidades", 
                              command=self.mostrar_todas_comunidades,
                              bg="#2ECC71", fg="white", font=("Arial", 10, "bold"),
                              width=20, height=2)
        btn_todas.pack(side="left", padx=5)

        # ---------------------------------------------------------
        # 2. ÁREA DE RESULTADOS
        # ---------------------------------------------------------
        tk.Label(self, text="Resultados:", font=("Arial", 11, "bold"), 
                 bg="#F8F9FA").pack(anchor="w", padx=40, pady=(25, 8))

        self.text_resultados = tk.Text(self, height=25, font=("Consolas", 10),
                                       bg="#FFFFFF", fg="#2C3E50", wrap="word")
        self.text_resultados.pack(padx=40, pady=5, fill="both", expand=True)

        # Scrollbar
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.text_resultados.yview)
        scrollbar.pack(side="right", fill="y", padx=(0, 40), pady=5)
        self.text_resultados.configure(yscrollcommand=scrollbar.set)

        
    def cargar_comunidades(self):
        """Carga todas las comunidades en el Combobox."""
        comunidades = sorted({p.comunidad_autonoma.strip() 
                            for p in self.g_all.proyectos 
                            if p.comunidad_autonoma.strip()})
        self.combo_ca['values'] = comunidades
        
        if comunidades:
            self.combo_ca.set(comunidades[0])   # Selecciona la primera por defecto

    def mostrar_estadisticas_ca(self):
        """Muestra estadísticas de la comunidad seleccionada."""
        ca_seleccionada = self.combo_ca.get().strip()
        if not ca_seleccionada:
            self.mostrar_mensaje("Por favor, selecciona una comunidad autónoma.")
            return

        self.text_resultados.delete(1.0, tk.END)

        # Calcular estadísticas
        solicitados = sum(1 for p in self.g_all.proyectos 
                         if p.comunidad_autonoma.strip() == ca_seleccionada)
        concedidos = sum(1 for p in self.g_concedidos.proyectos 
                        if p.comunidad_autonoma.strip() == ca_seleccionada)
        tasa = (concedidos / solicitados * 100) if solicitados > 0 else 0

        importe_ca = sum(p.presupuesto for p in self.g_concedidos.proyectos 
                        if p.comunidad_autonoma.strip() == ca_seleccionada 
                        and hasattr(p, 'presupuesto'))

        contratos_predoc = sum(1 for p in self.g_contratos.proyectos 
                              if p.comunidad_autonoma.strip() == ca_seleccionada)

        # Mostrar resultados
        resultado = f"""ESTADÍSTICAS DE {ca_seleccionada.upper()}

{'Comunidad:':<25} {ca_seleccionada}
{'Proyectos solicitados:':<25} {solicitados}
{'Proyectos concedidos:':<25} {concedidos}
{'Tasa de éxito:':<25} {tasa:.2f} %

{'Importe total concedido:':<25} {importe_ca:,.2f} €
{'Proyectos con contrato predoctoral:':<25} {contratos_predoc}

{'─' * 50}
"""
        self.text_resultados.insert(tk.END, resultado)

    def mostrar_todas_comunidades(self):
        """Muestra tabla con todas las comunidades."""
        self.text_resultados.delete(1.0, tk.END)

        stats = defaultdict(lambda: {'solicitados': 0, 'concedidos': 0, 'importe': 0.0})

        for p in self.g_all.proyectos:
            ca = p.comunidad_autonoma.strip()
            if ca:
                stats[ca]['solicitados'] += 1

        for p in self.g_concedidos.proyectos:
            ca = p.comunidad_autonoma.strip()
            if ca:
                stats[ca]['concedidos'] += 1
                if hasattr(p, 'presupuesto'):
                    stats[ca]['importe'] += p.presupuesto

        # Ordenar por tasa descendente
        lista = []
        for ca, datos in stats.items():
            tasa = (datos['concedidos'] / datos['solicitados'] * 100) if datos['solicitados'] > 0 else 0
            lista.append((ca, datos['solicitados'], datos['concedidos'], tasa, datos['importe']))

        lista.sort(key=lambda x: x[3], reverse=True)

        texto = "TASA DE ÉXITO POR COMUNIDAD AUTÓNOMA\n"
        texto += "=" * 70 + "\n"
        texto += f"{'Comunidad':<25} {'Solicitados':>12} {'Concedidos':>12} {'Tasa %':>10} {'Importe (€)':>15}\n"
        texto += "-" * 70 + "\n"

        total_solicitados = total_concedidos = total_importe = 0
        for ca, sol, con, tasa, imp in lista:
            texto += f"{ca:<25} {sol:>12} {con:>12} {tasa:>9.2f} {imp:>15,.2f}\n"
            total_solicitados += sol
            total_concedidos += con
            total_importe += imp

        # Línea final con Total España
        tasa_global = (total_concedidos / total_solicitados * 100) if total_solicitados > 0 else 0
        texto += "-" * 75 + "\n"
        texto += f"{'TOTAL ESPAÑA':<25} {total_solicitados:>12} {total_concedidos:>12} "
        texto += f"{tasa_global:>9.2f} {total_importe:>15,.2f}\n"

        self.text_resultados.insert(tk.END, texto)

    def mostrar_mensaje(self, mensaje: str):
        """Muestra un mensaje en el área de texto."""
        self.text_resultados.delete(1.0, tk.END)
        self.text_resultados.insert(tk.END, f"\n{mensaje}\n")


# ====================== EJECUCIÓN ======================
if __name__ == "__main__":
    app = VentanaAnalisis()
    app.mainloop()