#  Network Device Scanner

Um simples scanner de rede local feito em Python que utiliza a tabela ARP do sistema para identificar dispositivos conectados na mesma rede.

Ele exibe:

- IP dos dispositivos
- MAC Address
- Identificação básica (roteador, dispositivo desconhecido, etc.)

---

## Funcionalidades

- Detecta dispositivos conectados na rede local (LAN)
- Lê a tabela ARP do sistema
- Filtra dispositivos da mesma sub-rede
- Exibe lista organizada e legível
- Identificação básica por MAC (heurística simples)

---


---

## Como usar

### 1. Clone o repositório

```bash
git clone https://github.com/benides/local-network-inspector

python scanner.py
