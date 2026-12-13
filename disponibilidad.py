"""Calcula el tiempo fuera de servicio sin duplicar intervalos solapados."""
from argparse import ArgumentParser


def calcular(minutos, cortes):
    if minutos <= 0:
        raise ValueError("La ventana debe ser positiva")
    fin = total = 0
    for inicio, hasta in sorted(cortes):
        if not 0 <= inicio < hasta <= minutos:
            raise ValueError("Cada corte debe estar dentro de la ventana y tener duración positiva")
        total += max(0, hasta - max(inicio, fin))
        fin = max(fin, hasta)
    return total, 100 * (minutos - total) / minutos


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("minutos", type=int)
    parser.add_argument("--corte", type=int, nargs=2, action="append",
                        default=[], metavar=("INICIO", "FIN"))
    args = parser.parse_args()
    try:
        total, porcentaje = calcular(args.minutos, args.corte)
    except ValueError as error:
        parser.error(str(error))
    print(f"Interrupción: {total} min. Disponibilidad: {porcentaje:.5f} %")
