import re

palabra = "El servidor responde desde 192.168.0.1 con éxito"
ips = re.findall(r'\b\d+\.\d+\.\d+\.\d+\b', palabra)

print("IPs encontradas:", ips)
