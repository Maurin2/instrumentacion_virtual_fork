import warnings

import pyvisa as visa


def buscar_instrumentos(timeout_ms=3000):
    """
    Busca instrumentos por LAN (broadcast VXI-11 de pyvisa-py) y les pide el *IDN?.

    Devuelve una lista de tuplas (recurso, idn).
    """
    rm = visa.ResourceManager("@py")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        recursos = rm.list_resources("TCPIP?*::INSTR")

    encontrados = []
    for recurso in recursos:
        try:
            handler = rm.open_resource(recurso, timeout=timeout_ms)
            handler.write_termination = "\n"  # el Rigol DS2202 no responde con "\r\n"
            try:
                idn = handler.query("*IDN?").strip()
            finally:
                handler.close()
        except Exception as e:
            idn = f"ERROR {type(e).__name__}: {e}"
        encontrados.append((recurso, idn))
    return encontrados


if __name__ == "__main__":
    for recurso, idn in buscar_instrumentos():
        print(f"{recurso:32} {idn}")
