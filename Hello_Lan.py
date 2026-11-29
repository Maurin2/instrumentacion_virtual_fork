import matplotlib.pyplot as plt
import pyvisa as visa

from inst_virtual_lib.osciloscopios import RigolDs2202

IP_OSC = "192.168.1.100"

rm = visa.ResourceManager()
handler = rm.open_resource(f"TCPIP::{IP_OSC}::INSTR", timeout=10000)
osc = RigolDs2202(handler)

osc.print_id()
t, v = osc.get_trace(canal=1)
osc.close()

plt.plot(t, v)
plt.show()
