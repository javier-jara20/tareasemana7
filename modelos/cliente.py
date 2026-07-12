from dataclasses import dataclass

@dataclass
class Cliente:
    """
    Clase Cliente utilizando dataclass.
    """

    id_cliente: int
    nombre: str
    correo: str