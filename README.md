# Alta disponibilidad

Calcula la disponibilidad observada de un servicio durante una ventana de minutos enteros. Cada corte empieza en el primer minuto indicado y termina justo antes del segundo. Introduce solo periodos en los que los usuarios perdieron el servicio.

## Laboratorio con Python 3.9 o posterior

```sh
python disponibilidad.py 1440 --corte 60 80 --corte 75 90
python -m unittest -v
```

Los dos avisos comparten cinco minutos. El servicio estuvo interrumpido 30 minutos y su disponibilidad fue del 97,91667 %. Si un nodo cae y la réplica mantiene el servicio, omite esa caída. Repite el cálculo con un único minuto de interrupción durante la conmutación y compara el resultado.
