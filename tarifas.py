# ── Clase base (herencia) ─────────────────────────
class Tarifa:
    """Clase base para todos los tipos de tarifa."""

    def __init__(self, nombre):
        self.nombre = nombre

    def calcular(self, distancia, peso):
        pass  # cada subclase lo define diferente

    def mostrar_info(self):
        print(f"  Tarifa: {self.nombre}")


# ── Subclases (herencia de Tarifa) ────────────────

class TarifaEstandar(Tarifa):
    """Tarifa normal del servicio."""

    def __init__(self):
        super().__init__("Estándar")

    def calcular(self, distancia, peso):
        # $4.000 base + $1.000 por km + $500 por kg
        return 4000 + (distancia * 1000) + (peso * 500)


class TarifaExpress(Tarifa):
    """Entrega rápida con recargo del 50%."""

    def __init__(self):
        super().__init__("Express")

    def calcular(self, distancia, peso):
        base = TarifaEstandar().calcular(distancia, peso)
        return base * 1.50  # 50% más cara


class TarifaEconomica(Tarifa):
    """Opción económica, solo cobra por distancia."""

    def __init__(self):
        super().__init__("Económica")

    def calcular(self, distancia, peso):
        return distancia * 800  # solo $800 por km


# ── Gestor de tarifas ────────────────────────────
class GestorTarifas:
    """Gestiona y aplica las tarifas del sistema."""

    def __init__(self):
        self.tarifas = {
            "1": TarifaEstandar(),
            "2": TarifaExpress(),
            "3": TarifaEconomica(),
        }

    def mostrar(self, distancia=5.0, peso=2.0):
        print(f"\n  {'COD':<5} {'TIPO':<12} {'EJEMPLO ({:.0f}km/{:.0f}kg)':>20}".format(distancia, peso))
        print("  " + "─" * 42)
        for cod, tarifa in self.tarifas.items():
            precio = tarifa.calcular(distancia, peso)
            print(f"  [{cod}]  {tarifa.nombre:<12} ${precio:>12,.0f}")

    def calcular(self, codigo, distancia, peso):
        tarifa = self.tarifas.get(str(codigo))
        if tarifa:
            return tarifa.calcular(distancia, peso)
        return 0.0

    def nombre_tarifa(self, codigo):
        tarifa = self.tarifas.get(str(codigo))
        return tarifa.nombre if tarifa else "Desconocida"