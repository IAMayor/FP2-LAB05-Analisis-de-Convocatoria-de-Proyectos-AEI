# LAB05. "Análisis de la Convocatoria de Proyectos AEI".

> FP2-2026 LAB05. "Análisis de la Convocatoria de Proyectos AEI".

## 🚀 Características
* La estructura está diseñada exactamente como pedía el boletín: 'Laboratorio 5.pdf'
* Ejecutar con `principal.py` es lo mínimo pedido
* Ejecutar con `main_gui.py` para hacerlo con interfaz de ventana.

### 1. Jerarquía de herencia de la clase Proyecto

        Proyecto (clase base)
            │
            └── ProyectoConcedido (hereda de Proyecto)
                    │
                    └── ProyectoContrato (hereda de ProyectoConcedido)
        

#### 1.1. Proyecto
Es la clase más general. Sirve tanto para proyectos concedidos como denegados.
Atributos: referencia, area, entidad_solicitante, comunidad_autonoma, concedido = False

#### 1.2. ProyectoConcedido *(hereda de Proyecto)*
- Pone concedido = True

- Añade: 
costes_directos, costes_indirectos, anticipo, subvencion, anualidades (lista de 4 valores)

- Añade la propiedad derivada @property 
def presupuesto(self) → suma de costes directos + indirectos
- Añade contratado_predoctoral = False (por defecto)

#### 1.3. ProyectoContrato *(hereda de ProyectoConcedido)*
- Pone contratado_predoctoral = True
- Añade solo el atributo titulo

###    2. Clases Gestor *(No heredan entre sí.)* 
Son tres clases independientes (contenedores):

    Gestor_Proyectos          → contiene objetos de tipo Proyecto (todos)
    Gestor_ProyectosConcedidos → contiene solo ProyectoConcedido y subclases
    Gestor_ProyectosContrato   → contiene solo ProyectoContrato

Cada una tiene:
- Una lista interna (self.proyectos)
- Método add(proyecto) 
- Método total() que devuelve len(self.proyectos)

 
## 🛠️ Tecnologías Utilizadas
* [Python 3.x](https://www.python.org) 
* Librerías: `pandas`, `tktinker`, etc.
* Hemos utilizado `pandas` usando `openpyxl`solo para leer los ficheros `excel`
* Utilizamos `tktinker` para la interfaz con la clase [VentanaAnalisis]() que por ahora solo hemos utilizado con un combobox para seleccionar Comunidad Autónoma. 

## 📋 Ficheros de datos 
Se puede ver las resoluciones de una convocatoria de 2024. 
Los resultados de proyectos solicitados y concedidos se recogen en distintos `.xlsx` contenidos en la carpeta `/datos`.
Para este ejercicio se han seleccionado cuatro Anexos: 
- Anexo I: proyectos concedidos 
- Anexo II: presupuesto de gasto concedido para los proyectos del Anexo I 
- Anexo III: proyectos denegados 
- Anexo IV: proyectos del anexo I que tiene concedido contrato predoctoral

## ⚙️ Instalación y Configuración
Pasos para configurar el entorno:

1. Clonar el repositorio:
   ```bash
   git clone https//github.com/IAMayor/FP2-LAB05-Analisis-de-Convocatoria-de-Proyectos-AEI.git
