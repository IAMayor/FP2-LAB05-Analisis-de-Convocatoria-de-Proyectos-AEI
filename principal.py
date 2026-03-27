# principal.py

from clases.factoria import Factoria
from collections import defaultdict


def mostrar_estadisticas(g_all, g_concedidos):
    """Muestra estadísticas detalladas de forma clara y organizada."""
    
    print("=" * 80)
    print("                  ESTADÍSTICAS DE LA CONVOCATORIA")
    print("=" * 80)

    # 1. Totales generales
    print("\n1. RESUMEN GENERAL")
    print(f"   Total proyectos solicitados:     {g_all.total():>6}")
    print(f"   Total proyectos concedidos:      {g_concedidos.total():>6}")
    print(f"   Total con contrato predoctoral:  {sum(1 for p in g_concedidos.proyectos if getattr(p, 'contratado_predoctoral', False)):>6}")

    tasa_global = (g_concedidos.total() / g_all.total() * 100) if g_all.total() > 0 else 0
    print(f"   Tasa global de éxito:            {tasa_global:.2f}%")

    # 2. Tasa de éxito por Comunidad Autónoma
    print("\n2. TASA DE ÉXITO POR COMUNIDAD AUTÓNOMA")
    print("-" * 80)
    print(f"{'Comunidad Autónoma':<25} {'Solicitados':>12} {'Concedidos':>12} {'Tasa (%)':>10}")
    print("-" * 80)

    stats_ca = defaultdict(lambda: {'solicitados': 0, 'concedidos': 0})

    for p in g_all.proyectos:
        ca = p.comunidad_autonoma.strip()
        if ca:
            stats_ca[ca]['solicitados'] += 1

    for p in g_concedidos.proyectos:
        ca = p.comunidad_autonoma.strip()
        if ca:
            stats_ca[ca]['concedidos'] += 1

    # Preparar lista para ordenar
    lista_stats = []
    for ca, datos in stats_ca.items():
        sol = datos['solicitados']
        con = datos['concedidos']
        tasa = (con / sol * 100) if sol > 0 else 0.0
        lista_stats.append((ca, sol, con, tasa))

    # Ordenar por tasa descendente
    lista_stats.sort(key=lambda x: x[3], reverse=True)

    for ca, sol, con, tasa in lista_stats:
        if sol > 0:
            print(f"{ca:<25} {sol:>12} {con:>12} {tasa:>9.2f}%")

    # 3. Importes económicos
    print("\n3. IMPORTES CONCEDIDOS")
    total_presupuesto = sum(p.presupuesto for p in g_concedidos.proyectos 
                           if hasattr(p, 'presupuesto'))

    print(f"   Importe total concedido:         {total_presupuesto:,.2f} €")

    # Por comunidad (Top 6)
    importes_por_ca = defaultdict(float)
    for p in g_concedidos.proyectos:
        if hasattr(p, 'presupuesto'):
            importes_por_ca[p.comunidad_autonoma] += p.presupuesto

    print("\n   Top 6 comunidades por importe concedido:")
    top_importes = sorted(importes_por_ca.items(), key=lambda x: x[1], reverse=True)[:6]
    
    for ca, importe in top_importes:
        print(f"      {ca:<22} : {importe:>12,.2f} €")

    print("\n" + "=" * 80)


# ====================== EJECUCIÓN PRINCIPAL ======================

if __name__ == "__main__":
    print("=== INICIANDO ANÁLISIS DE CONVOCATORIA AEI ===\n")

    # Cargar datos
    g_all, g_concedidos, g_contratos = Factoria.crear_gestores()

    # Mostrar estadísticas completas
    mostrar_estadisticas(g_all, g_concedidos)

    # Preparación para futura GUI (datos que podremos reutilizar fácilmente)
    print("\nDatos preparados para interfaz gráfica:")
    print(f"   → Número de comunidades con datos: {len({p.comunidad_autonoma for p in g_all.proyectos if p.comunidad_autonoma})}")
    print("   → Listo para usar en Tkinter (combobox de comunidades, etc.)")