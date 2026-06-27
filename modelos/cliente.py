class cliente:

    def __init__(self, nombre: str, edad: int, telefono: str, frecuente: bool):
        self.nombre = nombre
        self.edad = edad
        self.telefono = telefono
        self.frecuente = frecuente

    def __str__(self):
        return (
            f"Cliente: {self.nombre} | "
            f"Edad: {self.edad} | "
            f"Teléfono: {self.telefono} | "
            f"Cliente frecuente: {self.frecuente}"
        )