from pedidos      import GestorPedidos
from repartidores import GestorRepartidores
from tarifas      import GestorTarifas


# ── Funciones de utilidad ────────────────────────

def titulo(texto):
    print("\n" + "=" * 50)
    print(f"  {texto}")
    print("=" * 50)

def pausar():
    input("\n  Presione ENTER para continuar...")

def pedir_texto(mensaje):
    while True:
        valor = input(f"  {mensaje}: ").strip()
        if valor:
            return valor
        print("  ⚠ Este campo es obligatorio.")

def pedir_numero(mensaje, minimo=0.1):
    while True:
        try:
            valor = float(input(f"  {mensaje}: "))
            if valor >= minimo:
                return valor
            print(f"  ⚠ Debe ser mayor a {minimo}.")
        except ValueError:
            print("  ⚠ Ingrese un número válido.")


# ── Menú principal ───────────────────────────────

def menu_principal():
    pedidos      = GestorPedidos()
    repartidores = GestorRepartidores()
    tarifas      = GestorTarifas()

    while True:
        titulo("SmartDelivery S.A.S. — Gestión de Envíos")
        print("""
  [1]  Registrar nuevo pedido
  [2]  Ver todos los pedidos
  [3]  Asignar repartidor a pedido
  [4]  Marcar pedido como entregado
  [5]  Ver repartidores
  [6]  Registrar repartidor
  [7]  Ver tarifas
  [8]  Resumen general
  [0]  Salir
        """)
        opcion = input("  Seleccione una opción: ").strip()

        if   opcion == "1": registrar_pedido(pedidos, tarifas)
        elif opcion == "2": ver_pedidos(pedidos)
        elif opcion == "3": asignar_repartidor(pedidos, repartidores)
        elif opcion == "4": entregar_pedido(pedidos, repartidores)
        elif opcion == "5": ver_repartidores(repartidores)
        elif opcion == "6": registrar_repartidor(repartidores)
        elif opcion == "7": ver_tarifas(tarifas)
        elif opcion == "8": resumen(pedidos, repartidores)
        elif opcion == "0":
            print("\n  ¡Hasta luego! — SmartDelivery S.A.S.\n")
            break
        else:
            print("  ⚠ Opción inválida, intente de nuevo.")


# ── Opción 1: Registrar pedido ───────────────────

def registrar_pedido(pedidos, tarifas):
    titulo("REGISTRAR NUEVO PEDIDO")

    cliente  = pedir_texto("Nombre del cliente")
    telefono = pedir_texto("Teléfono")
    origen   = pedir_texto("Dirección de origen")
    destino  = pedir_texto("Dirección de destino")
    peso     = pedir_numero("Peso del paquete en kg", 0.1)

    # Mostrar tarifas disponibles
    print("\n  ── Seleccionar tipo de envío ──")
    tarifas.mostrar(distancia=5.0, peso=peso)
    opcion_tarifa = input("\n  Tipo de envío [1=Estándar, 2=Express, 3=Económica]: ").strip()
    if opcion_tarifa not in ["1", "2", "3"]:
        opcion_tarifa = "1"

    # Distancia estimada (en producción vendría de un API de mapas)
    distancia = pedir_numero("Distancia estimada en km", 0.5)

    # Calcular tarifa
    valor_tarifa = tarifas.calcular(opcion_tarifa, distancia, peso)
    nombre_tarifa = tarifas.nombre_tarifa(opcion_tarifa)

    # Registrar el pedido
    pedido = pedidos.registrar(cliente, telefono, origen, destino, peso)
    pedido.tarifa = valor_tarifa

    print(f"\n  Tipo de envío : {nombre_tarifa}")
    print(f"  Distancia     : {distancia} km")
    print(f"  Tarifa final  : ${valor_tarifa:,.0f}")

    pausar()


# ── Opción 2: Ver pedidos ────────────────────────

def ver_pedidos(pedidos):
    titulo("PEDIDOS REGISTRADOS")
    pedidos.listar()
    print(f"\n  Total: {pedidos.total()} pedido(s)")
    pausar()


# ── Opción 3: Asignar repartidor ─────────────────

def asignar_repartidor(pedidos, repartidores):
    titulo("ASIGNAR REPARTIDOR")

    pendientes = pedidos.pendientes()
    if not pendientes:
        print("  ✅ No hay pedidos pendientes de asignación.")
        pausar()
        return

    print("  Pedidos pendientes:")
    for p in pendientes:
        print(f"    {p.id} — {p.cliente} ({p.origen} → {p.destino})")

    pedido_id = pedir_texto("ID del pedido a asignar (ej: PED-001)").upper()
    pedido = pedidos.buscar(pedido_id)

    if not pedido:
        print(f"  ✗ No se encontró el pedido {pedido_id}.")
        pausar()
        return

    if pedido.estado != "Pendiente":
        print(f"  ⚠ El pedido ya está en estado: {pedido.estado}")
        pausar()
        return

    repartidores.asignar_automatico(pedido)
    pausar()


# ── Opción 4: Marcar como entregado ─────────────

def entregar_pedido(pedidos, repartidores):
    titulo("MARCAR PEDIDO COMO ENTREGADO")

    pedido_id = pedir_texto("ID del pedido (ej: PED-001)").upper()
    pedido = pedidos.buscar(pedido_id)

    if not pedido:
        print(f"  ✗ Pedido no encontrado.")
    elif pedido.estado == "Entregado":
        print(f"  ⚠ Este pedido ya fue entregado.")
    elif pedido.estado == "Pendiente":
        print(f"  ⚠ El pedido no tiene repartidor asignado aún.")
    else:
        pedido.estado = "Entregado"
        if pedido.repartidor:
            repartidores.liberar(pedido.repartidor)
        print(f"\n  ✅ Pedido {pedido.id} marcado como entregado.")
        print(f"     📱 Notificación enviada al {pedido.telefono}")

    pausar()


# ── Opción 5: Ver repartidores ───────────────────

def ver_repartidores(repartidores):
    titulo("REPARTIDORES")
    repartidores.listar()
    disp = len(repartidores.disponibles())
    total = repartidores.total()
    print(f"\n  Disponibles: {disp} de {total}")
    pausar()


# ── Opción 6: Registrar repartidor ───────────────

def registrar_repartidor(repartidores):
    titulo("REGISTRAR REPARTIDOR")

    nombre   = pedir_texto("Nombre completo")
    telefono = pedir_texto("Teléfono")
    zona     = pedir_texto("Zona de cobertura")

    print("\n  Vehículo:")
    print("   [1] Moto   [2] Bicicleta   [3] Camioneta")
    op = input("  Seleccione: ").strip()
    vehiculos = {"1": "Moto", "2": "Bicicleta", "3": "Camioneta"}
    vehiculo = vehiculos.get(op, "Moto")

    r = repartidores.registrar(nombre, telefono, vehiculo, zona)
    print(f"\n  ✔ Repartidor registrado: {r.nombre} ({r.vehiculo}) — Zona {r.zona}")
    pausar()


# ── Opción 7: Ver tarifas ────────────────────────

def ver_tarifas(tarifas):
    titulo("TARIFAS DE ENVÍO")
    print("\n  Ejemplo con 5 km y 2 kg:")
    tarifas.mostrar(5.0, 2.0)
    print("\n  Fórmulas:")
    print("  Estándar  → $4.000 + ($1.000 × km) + ($500 × kg)")
    print("  Express   → Estándar × 1.50  (50% más cara)")
    print("  Económica → $800 × km  (solo distancia)")
    pausar()


# ── Opción 8: Resumen ────────────────────────────

def resumen(pedidos, repartidores):
    titulo("RESUMEN GENERAL")

    total_p     = pedidos.total()
    pendientes  = len(pedidos.pendientes())
    en_ruta     = len([p for p in pedidos.pedidos if p.estado == "En ruta"])
    entregados  = len([p for p in pedidos.pedidos if p.estado == "Entregado"])
    ingresos    = sum(p.tarifa for p in pedidos.pedidos if p.estado == "Entregado")
    total_r     = repartidores.total()
    disponibles = len(repartidores.disponibles())

    print(f"""
  PEDIDOS
  ─────────────────────────────
  Total registrados : {total_p}
  Pendientes        : {pendientes}
  En ruta           : {en_ruta}
  Entregados        : {entregados}

  REPARTIDORES
  ─────────────────────────────
  Total             : {total_r}
  Disponibles       : {disponibles}
  Ocupados          : {total_r - disponibles}

  INGRESOS
  ─────────────────────────────
  Total generado    : ${ingresos:,.0f}
    """)
    pausar()


# ── Punto de entrada ─────────────────────────────

if __name__ == "__main__":
    menu_principal()