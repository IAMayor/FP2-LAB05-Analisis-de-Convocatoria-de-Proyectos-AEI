# CLASES/factoria.py

import pandas as pd
import os
from typing import Tuple, Dict, List

from .proyectos import Proyecto, ProyectoConcedido, ProyectoContrato
from .gestor import Gestor_Proyectos, Gestor_ProyectosConcedidos, Gestor_ProyectosContrato


class Factoria:
    """Factoría para crear los gestores desde los Excels de la carpeta 'datos'."""

    @staticmethod
    def crear_gestores() -> Tuple[Gestor_Proyectos, Gestor_ProyectosConcedidos, Gestor_ProyectosContrato]:
        """
        Lee los cuatro ficheros y construye los tres gestores.
        """
        base = "datos"
        if not os.path.exists(base):
            raise FileNotFoundError(f"No existe la carpeta '{base}'")

        archivos = {
            'I':   os.path.join(base, "Anexo I.xlsx"),
            'II':  os.path.join(base, "Anexo II.xlsx"),
            'III': os.path.join(base, "Anexo III.xlsx"),
            'IV':  os.path.join(base, "Anexo IV.xlsx"),
        }

        # Verificar existencia
        for k, path in archivos.items():
            if not os.path.exists(path):
                raise FileNotFoundError(f"Falta el archivo: {path}")

        print("Todos los archivos existen. Cargando...\n")

        df_i   = pd.read_excel(archivos['I'],   dtype=str)
        df_ii  = pd.read_excel(archivos['II'],  dtype=str)
        df_iii = pd.read_excel(archivos['III'], dtype=str)
        df_iv  = pd.read_excel(archivos['IV'],  dtype=str)

        # ────────────────────────────────────────────────
        # NOMBRES REALES DE COLUMNAS (según salida que compartiste)
        # ────────────────────────────────────────────────
        ref_col      = "REFERENCIA"
        area_col     = "AREA"
        entidad_col  = "ENTIDAD SOLICITANTE"
        ca_col       = "CCAA Entidad Solicitante"

        # Anexo II
        direct_col   = "CD_COSTES_DIRECTOS"
        indirect_col = "CI_COSTES_INDIRECTOS"
        anticipo_col = "ANTICIPO_REEMBOLSABLE"
        sub_col      = "SUBVENCION"

        # Anualidades (orden aproximado: 2025, 2026, 2027, 2028)
        anual_cols   = ["ANTICIPO_2025", "SUBVENCION_2026", "SUBVENCION_2027", "SUBVENCION_2028"]

        # Anexo IV
        titulo_col   = "TITULO DEL PROYECTO"

        # ────────────────────────────────────────────────
        # Diccionario presupuestos (Anexo II)
        # ────────────────────────────────────────────────
        financial: Dict[str, tuple] = {}
        for _, row in df_ii.iterrows():
            ref = str(row.get(ref_col, "")).strip()
            if not ref:
                continue
            try:
                direct    = float(str(row.get(direct_col, "0")).replace(",", ".").strip() or "0")
                indirect  = float(str(row.get(indirect_col, "0")).replace(",", ".").strip() or "0")
                anticipo  = float(str(row.get(anticipo_col, "0")).replace(",", ".").strip() or "0")
                sub       = float(str(row.get(sub_col, "0")).replace(",", ".").strip() or "0")

                anual = []
                for col in anual_cols:
                    val = str(row.get(col, "0")).replace(",", ".").strip()
                    anual.append(float(val or "0"))

                while len(anual) < 4:
                    anual.append(0.0)

                financial[ref] = (direct, indirect, anticipo, sub, anual)
            except:
                pass

        # ────────────────────────────────────────────────
        # Diccionario títulos con contrato predoctoral (Anexo IV)
        # ────────────────────────────────────────────────
        contratos: Dict[str, str] = {}
        for _, row in df_iv.iterrows():
            ref = str(row.get(ref_col, "")).strip()
            if ref:
                titulo = str(row.get(titulo_col, "Sin título")).strip()
                contratos[ref] = titulo

        # ────────────────────────────────────────────────
        # Crear gestores
        # ────────────────────────────────────────────────
        g_all        = Gestor_Proyectos()
        g_concedidos = Gestor_ProyectosConcedidos()
        g_contratos  = Gestor_ProyectosContrato()

        # Concedidos
        for _, row in df_i.iterrows():
            ref = str(row.get(ref_col, "")).strip()
            if not ref:
                continue

            area    = str(row.get(area_col, ""))
            entidad = str(row.get(entidad_col, ""))
            ca      = str(row.get(ca_col, ""))

            if ref in financial:
                direct, indirect, anticipo, sub, anual = financial[ref]
                if ref in contratos:
                    p = ProyectoContrato(ref, area, entidad, ca, direct, indirect, anticipo, sub, anual, contratos[ref])
                    g_all.add(p)
                    g_concedidos.add(p)
                    g_contratos.add(p)
                else:
                    p = ProyectoConcedido(ref, area, entidad, ca, direct, indirect, anticipo, sub, anual)
                    g_all.add(p)
                    g_concedidos.add(p)
            else:
                # raro, pero por si acaso
                p = Proyecto(ref, area, entidad, ca)
                g_all.add(p)

        # Denegados
        for _, row in df_iii.iterrows():
            ref = str(row.get(ref_col, "")).strip()
            if not ref:
                continue
            area    = str(row.get(area_col, ""))
            entidad = str(row.get(entidad_col, ""))
            ca      = str(row.get(ca_col, ""))
            p = Proyecto(ref, area, entidad, ca)
            g_all.add(p)

        print(f"Gestores creados:")
        print(f"  Total proyectos:       {g_all.total():>6}")
        print(f"  Concedidos:            {g_concedidos.total():>6}")
        print(f"  Con contrato predoctoral: {g_contratos.total():>6}\n")

        return g_all, g_concedidos, g_contratos