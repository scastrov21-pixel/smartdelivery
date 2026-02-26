class Pedido:
    """Representa un pedido de envío."""

    contador = 1  # lleva el conteo de IDs automáticamente

    def __init__(self, cliente, telefono, origen, destino, peso):
        self.id       = f"PED-{Pedido.contador:03d}"
        Pedido.contador += 1
        self.cliente  = cliente
        self.telefono = telefono
        self.origen   = origen
        self.destino  = destino
        self.peso     = peso          # en kilogramos
        self.estado   = "Pendiente"
        self.tarifa   = 0.0
        self.repartidor = None

    def mostrar(self):
        rep = self.repartidor if self.repartidor else "Sin asignar"
        print(f"  [{self.id}] {self.cliente} | {self.origen} → {self.destino}")
        print(f"         Peso: {self.peso} kg | Estado: {self.estado} | "
              f"Repartidor: {rep} | Tarifa: ${self.tarifa:,.0f}")


class GestorPedidos:
    """Almacena y gestiona todos los pedidos."""

    def __init__(self):
        self.pedidos = []

    def registrar(self, cliente, telefono, origen, destino, peso):
        pedido = Pedido(cliente, telefono, origen, destino, peso)
        self.pedidos.append(pedido)
        print(f"\n  ✔ Pedido {pedido.id} registrado para {cliente}.")
        print(f"    📱 Notificación enviada al {telefono}")
        return pedido

    def buscar(self, pedido_id):
        for p in self.pedidos:
            if p.id == pedido_id:
                return p
        return None

    def listar(self):
        if not self.pedidos:
            print("  ⚠ No hay pedidos registrados.")
            return
        for p in self.pedidos:
            p.mostrar()

    def pendientes(self):
        return [p for p in self.pedidos if p.estado == "Pendiente"]

    def total(self):
        return len(self.pedidos)