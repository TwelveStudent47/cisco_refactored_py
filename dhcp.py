from netmiko import ConnectHandler

# IP címet átállítani a router IP-jére, ha változtatva lett
router = {
    'device_type': 'cisco_ios',
    'host': '192.168.1.1',      
    'username': 'admin',
    'password': 'cisco',
}

# Router-hez való csatlakozás SSH-n keresztül
router_connection = ConnectHandler(**router)

router_connection.enable()

# Megadjuk a DHCP-t létrehozó parancsokat
list_of_commands = [
    "ip dhcp excluded-address 192.168.1.1 192.168.1.9",
    "ip dhcp excluded-address 192.168.1.1 192.168.1.9",
    "ip dhcp pool LAN",
    "network 192.168.1.0 255.255.255.0",
    "default-router 192.168.1.1",
    "dns-server 8.8.8.8"
]

# Elküldjük a parancsokból álló listát, 
# és ez konfig módban fog lefutni a routeren
router_connection.send_config_set(list_of_commands)

# Bontjuk az SSH kapcsolatot
router_connection.disconnect()

print("Sikeresen lefuttattad a kódot.")