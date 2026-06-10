import subprocess
import re

TARGET_NETWORK = "192.168.0."

print("\n📡 DISPOSITIVOS CONECTADOS NA SUA REDE\n")

output = subprocess.check_output("arp -a", shell=True).decode(errors="ignore")

pattern = r"(\d+\.\d+\.\d+\.\d+)\s+([0-9a-fA-F-]{17})"
matches = re.findall(pattern, output)

# função simples pra identificar fabricante pelo MAC
def guess_vendor(mac):
    prefix = mac.upper()[0:8]

    vendors = {
        "84-D8-1B": "Seu roteador?",
        "1A-1E-79": "Dispositivo móvel / PC",
        "FF-FF-FF": "Broadcast (ignorar)"
    }

    return vendors.get(prefix, "Desconhecido")

devices = []

for ip, mac in matches:

    if ip.startswith(TARGET_NETWORK):

        if mac.lower() == "ff-ff-ff-ff-ff-ff":
            continue

        vendor = guess_vendor(mac)

        devices.append({
            "ip": ip,
            "mac": mac,
            "vendor": vendor
        })

if not devices:
    print("⚠ Nenhum dispositivo encontrado.")
else:
    for d in devices:
        print(f"✔ IP: {d['ip']} | MAC: {d['mac']} | POSSÍVEL: {d['vendor']}")