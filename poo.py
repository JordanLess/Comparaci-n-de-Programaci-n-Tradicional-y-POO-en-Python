class Day:
    """
    Clase base que representa los datos meteorológicos de un día.
    Implementa encapsulamiento del atributo de temperatura mediante un
    atributo "privado" (_temperature) y propiedades get/set para validación.
    """

    def __init__(self, temperature: float, date: str = ""):
        # Guardamos la temperatura en el atributo "privado"
        self._temperature = None
        # la propiedad temperature realizará la validación
        self.temperature = temperature
        # opcional: fecha en formato texto (ej: "2025-12-10")
        self.date = date

    @property
    def temperature(self) -> float:
        """Getter: devuelve la temperatura."""
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        """Setter: valida y asigna la temperatura."""
        try:
            temp = float(value)
        except (TypeError, ValueError):
            raise ValueError("La temperatura debe ser un número (int o float).")
        # ejemplo de restricción razonable (opcional)
        if temp < -100 or temp > 100:
            raise ValueError("La temperatura está fuera de rangos plausibles.")
        self._temperature = temp

    def get_temperature(self) -> float:
        """Método que devuelve la temperatura (interfaz para uso polimórfico)."""
        return self.temperature

    def __str__(self):
        """Representación por defecto del día."""
        if self.date:
            return f"Day({self.date}): {self.temperature}"
        return f"Day: {self.temperature}"
class AnnotatedDay(Day):
    """
    Subclase de Day que agrega una nota/descripción.
    Muestra herencia y polimorfismo: puede usarse donde se espera un Day,
    y sobreescribe __str__ para mostrar información extendida.
    """

    def __init__(self, temperature: float, date: str = "", nota: str = ""):
        super().__init__(temperature, date=date)
        self.nota = nota

    def __str__(self):
        base = super().__str__()
        if self.nota:
            return f"{base} - Nota: {self.nota}"
        return base
class Week:
    """
    Clase para administrar una colección de objetos Day (o subclases).
    Tiene métodos para agregar días, calcular promedio, min y max.
    """

    def __init__(self):
        self._days = []  # lista privada de objetos Day

    def add_day(self, day: Day):
        """
        Agrega un objeto Day o una subclase.
        Validamos que tenga el método get_temperature (interfaz mínima).
        """
        if not hasattr(day, "get_temperature") or not callable(day.get_temperature):
            raise TypeError("El objeto agregado debe implementar el método get_temperature().")
        self._days.append(day)

    def average(self) -> float | None:
        """Calcula y devuelve el promedio de las temperaturas; None si no hay días."""
        if not self._days:
            return None
        total = 0.0
        for d in self._days:
            total += d.get_temperature()
        return total / len(self._days)

    def minimum(self) -> float | None:
        """Devuelve la temperatura mínima o None si no hay días."""
        if not self._days:
            return None
        temps = [d.get_temperature() for d in self._days]
        return min(temps)

    def maximum(self) -> float | None:
        """Devuelve la temperatura máxima o None si no hay días."""
        if not self._days:
            return None
        temps = [d.get_temperature() for d in self._days]
        return max(temps)

    def list_days(self) -> list:
        """Devuelve la lista de objetos Day almacenados (copia superficial)."""
        return list(self._days)
def read_day_from_input(index: int = 1) -> Day:
    """
    Pide al usuario ingresar una temperatura y opcionalmente una fecha y nota.
    Devuelve un objeto Day (puedes cambiar a AnnotatedDay si quieres notas).
    """
    while True:
        entrada = input(f"Ingrese la temperatura para el día {index} (ej: 23.5): ").strip()
        try:
            temp = float(entrada)
            break
        except ValueError:
            print("Entrada inválida. Ingrese un número (ej: 20 o 20.5).")
    date = input("Ingrese la fecha (opcional, ej: 2025-12-10), o ENTER para omitir: ").strip()
    nota = input("Ingrese una nota corta (opcional), o ENTER para omitir: ").strip()
    # Si el usuario puso nota, devolvemos AnnotatedDay; si no, un Day simple.
    if nota:
        return AnnotatedDay(temp, date=date, nota=nota)
    return Day(temp, date=date)


def populate_week_from_input(num_days: int = 7) -> Week:
    """Crea una Week solicitando al usuario num_days días."""
    week = Week()
    for i in range(1, num_days + 1):
        day_obj = read_day_from_input(i)
        week.add_day(day_obj)
    return week
def main():
    print("Programa POO: registro semanal de temperaturas.")
    # Puedes permitir que el usuario indique cuántos días
    try:
        num = int(input("¿Cuántos días desea ingresar? (ENTER para 7): ") or 7)
        if num <= 0:
            raise ValueError
    except ValueError:
        print("Entrada inválida; se usarán 7 días por defecto.")
        num = 7

    week = populate_week_from_input(num)

    avg = week.average()
    mini = week.minimum()
    maxi = week.maximum()

    print("\nResumen semanal:")
    for d in week.list_days():
        # Usamos la representación de cada objeto (polimorfismo con __str__)
        print(" -", d)

    if avg is None:
        print("No se ingresaron datos.")
    else:
        print(f"\nPromedio: {avg:.2f}")
        print(f"Máxima: {maxi:.2f}")
        print(f"Mínima: {mini:.2f}")


if __name__ == "__main__":
    main()
