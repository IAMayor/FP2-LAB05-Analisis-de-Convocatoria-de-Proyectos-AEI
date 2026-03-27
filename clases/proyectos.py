# CLASES/proyectos.py
# Archivo base con las clases de proyectos.
# Incluye typing básico y docstrings.

from typing import List


class Proyecto: # 1 concedidos, 2 de gasto concedido, 3 denegados, 4 concedido contrato predoctoral
    """Clase base para almacenar la información básica de cualquier proyecto (concedido o denegado)."""

    def __init__(self, referencia: str, area: str, entidad_solicitante: str, comunidad_autonoma: str) -> None:
        """Inicializa un proyecto base.

        Args:
            referencia (str): Identificador único del proyecto.
            area (str): Área temática.
            entidad_solicitante (str): Entidad que solicitó el proyecto.
            comunidad_autonoma (str): Comunidad Autónoma de la entidad.
        """
        self.referencia = referencia
        self.area = area
        self.entidad_solicitante = entidad_solicitante
        self.comunidad_autonoma = comunidad_autonoma
        self.concedido = False

    def __str__(self) -> str:
        return f"Proyecto {self.referencia} ({self.comunidad_autonoma}) - Concedido: {self.concedido}"


class ProyectoConcedido(Proyecto): #  anexo 1
    """Clase que hereda de Proyecto para proyectos concedidos. Incluye datos económicos y propiedad derivada."""

    def __init__(
        self,
        referencia: str,
        area: str,
        entidad_solicitante: str,
        comunidad_autonoma: str,
        costes_directos: float,
        costes_indirectos: float,
        anticipo: float,
        subvencion: float,
        anualidades: List[float],
    ) -> None:
        """Inicializa un proyecto concedido con datos de presupuesto.

        Comprueba que la suma de costes coincida con anticipo + subvención.
        presupuesto es una propiedad derivada (suma de costes directos + indirectos).

        Args:
            referencia (str): Identificador.
            area (str): Área.
            entidad_solicitante (str): Entidad.
            comunidad_autonoma (str): Comunidad.
            costes_directos (float): Costes directos concedidos.
            costes_indirectos (float): Costes indirectos.
            anticipo (float): Anticipo.
            subvencion (float): Subvención.
            anualidades (List[float]): Lista de 4 valores (2025 y siguientes).
        """
        super().__init__(referencia, area, entidad_solicitante, comunidad_autonoma)
        self.concedido = True
        self.costes_directos = costes_directos
        self.costes_indirectos = costes_indirectos
        self.anticipo = anticipo
        self.subvencion = subvencion
        self.anualidades = anualidades[:4]  # Asegura exactamente 4 valores
        if len(self.anualidades) < 4:
            self.anualidades += [0.0] * (4 - len(self.anualidades))

        # Comprobación requerida por el enunciado
        suma_costes = self.costes_directos + self.costes_indirectos
        suma_anticipo_sub = self.anticipo + self.subvencion
        if abs(suma_costes - suma_anticipo_sub) > 0.01:
            print(f"AVISO: Las sumas no coinciden en {referencia} (costes={suma_costes:.2f}, anticipo+sub={suma_anticipo_sub:.2f})")

        self.contratado_predoctoral = False  # Por defecto; se pone a True solo en la subclase

    @property
    def presupuesto(self) -> float:
        """Propiedad derivada: suma de costes directos e indirectos."""
        return self.costes_directos + self.costes_indirectos

    def __str__(self) -> str:
        return f"Proyecto CONCEDIDO {self.referencia} - Presupuesto: {self.presupuesto:.2f}€"


class ProyectoContrato(ProyectoConcedido): # anexo 4
    """Clase que hereda de ProyectoConcedido para proyectos con contrato predoctoral (añade título)."""

    def __init__(
        self,
        referencia: str,
        area: str,
        entidad_solicitante: str,
        comunidad_autonoma: str,
        costes_directos: float,
        costes_indirectos: float,
        anticipo: float,
        subvencion: float,
        anualidades: List[float],
        titulo: str,
    ) -> None:
        """Inicializa un proyecto con contrato predoctoral.

        Args:
            titulo (str): Título completo del proyecto.
        """
        super().__init__(
            referencia, area, entidad_solicitante, comunidad_autonoma,
            costes_directos, costes_indirectos, anticipo, subvencion, anualidades
        )
        self.contratado_predoctoral = True
        self.titulo = titulo

    def __str__(self) -> str:
        return f"Proyecto CONTRATO {self.referencia} - Título: {self.titulo[:60]}... - Presupuesto: {self.presupuesto:.2f}€"