# CLASES/gestor.py
# Contenedores (gestores) para cada tipo de proyecto.
# Muy simple (no demasiado pythonico).

from typing import List

# Importamos solo para typing (no circular)
from .proyectos import Proyecto, ProyectoConcedido, ProyectoContrato


class Gestor_Proyectos:
    """Gestor (contenedor) para TODOS los proyectos (concedidos + denegados)."""

    def __init__(self) -> None:
        self.proyectos: List[Proyecto] = []

    def add(self, proyecto: Proyecto) -> None:
        """Añade un proyecto (puede ser de subclase)."""
        self.proyectos.append(proyecto)

    def total(self) -> int:
        """Devuelve número total de registros."""
        return len(self.proyectos)


class Gestor_ProyectosConcedidos:
    """Gestor solo para proyectos concedidos (tipo ProyectoConcedido o subclase)."""

    def __init__(self) -> None:
        self.proyectos: List[ProyectoConcedido] = []

    def add(self, proyecto: ProyectoConcedido) -> None:
        self.proyectos.append(proyecto)

    def total(self) -> int:
        return len(self.proyectos)


class Gestor_ProyectosContrato:
    """Gestor solo para proyectos con contrato predoctoral."""

    def __init__(self) -> None:
        self.proyectos: List[ProyectoContrato] = []

    def add(self, proyecto: ProyectoContrato) -> None:
        self.proyectos.append(proyecto)

    def total(self) -> int:
        return len(self.proyectos)