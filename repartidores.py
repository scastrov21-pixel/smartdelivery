class Repartidor:
    """Representa un repartidor de la empresa."""

    contador = 1

    def __init__(self, nombre, telefono, vehiculo, zona):
        self.id        = f"REP-{Repartidor.contador:02d}"
        Repartidor.contador += 1
        self.nombre    = nombre
        self.telefono  = telefono
        self.vehiculo  = vehiculo   # "Moto", "Bicicleta", "Camioneta"
        self.zona      = zona
        self.disponible = True
        self.entregas  = 0

    def mostrar(self):
        estado = "✅ Disponible" if self.disponible else "🔴 Ocupado"
        print(f"  [{self.id}] {self.nombre} | {self.vehiculo} | "
              f"Zona: {self.zona} | {estado} | Entregas: {self.entregas}")


class GestorRepartidores:
    """Almacena y gestiona el equipo de repartidores."""

    def __init__(self):
        self.repartidores = []
        self._cargar_demo()

    def _cargar_demo(self):
        """Carga repartidores de prueba al inicio."""
        self.registrar("Juan Pérez",   "3001111111", "Moto",      "Norte")
        self.registrar("María López",  "3002222222", "Bicicleta", "Centro")
        self.registrar("Carlos Ruiz",  "3003333333", "Camioneta", "Sur")

    def registrar(self, nombre, telefono, vehiculo, zona):
        r = Repartidor(nombre, telefono, vehiculo, zona)
        self.repartidores.append(r)
        return r

    def disponibles(self):
        return [r for r in self.repartidores if r.disponible]

    def asignar_automatico(self, pedido):
        """Asigna automáticamente el primer repartidor disponible."""
        libres = self.disponibles()
        if not libres:
            print("  ⚠ No hay repartidores disponibles.")
            return False

        # Asignar el que tiene menos entregas
        repartidor = min(libres, key=lambda r: r.entregas)
        repartidor.disponible = False
        pedido.repartidor = repartidor.nombre
        pedido.estado = "En ruta"
        print(f"\n  🛵 Repartidor asignado: {repartidor.nombre} ({repartidor.vehiculo})")
        print(f"     📱 Notificación enviada al {pedido.telefono}")
        return True

    def liberar(self, nombre):
        for r in self.repartidores:
            if r.nombre == nombre:
                r.disponible = True
                r.entregas += 1
                return

    def listar(self):
        if not self.repartidores:
            print("  ⚠ No hay repartidores registrados.")
            return
        for r in self.repartidores:
            r.mostrar()

    def total(self):
        return len(self.repartidores)