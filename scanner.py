import socket

def port_scanner(target_ip):
    print(f"\n--- {target_ip} Hedefi Taranıyor ---")
    
    # Siber güvenlikte en kritik portlar
    target_ports = [21, 22, 23, 25, 53, 80, 110, 443, 3306, 3389]

    for port in target_ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5) # Hızlı tarama için yarım saniye
        
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"[+] Port {port}: AÇIK (Servis Tespit Edildi)")
        
        s.close()

if __name__ == "__main__":
    target = input("Taramak istediğiniz IP adresini veya alan adını girin: ")
    port_scanner(target)