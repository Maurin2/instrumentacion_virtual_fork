import sys
import warnings

import pyvisa as visa
from matplotlib import pyplot as plt


def buscar_instrumentos(timeout_ms=3000):
    rm = visa.ResourceManager("@py")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        recursos = rm.list_resources("TCPIP?*::INSTR")

    encontrados = []
    for recurso in recursos:
        try:
            handler = rm.open_resource(recurso, timeout=timeout_ms)
            handler.write_termination = "\n"
            try:
                idn = handler.query("*IDN?").strip()
            finally:
                handler.close()
        except Exception as e:
            idn = f"ERROR {type(e).__name__}: {e}"
        encontrados.append((recurso, idn))
    return encontrados