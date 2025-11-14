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

# Megadjuk a futtatni kívánt parancsokat
list_of_commands = [
    "int s0/1/0",
    "ip add 10.0.0.1 255.255.255.0",
    "no sh"
]

# Elküldjük a parancsokból álló listát, 
# és ez konfig módban fog lefutni a routeren
router_connection.send_config_set(list_of_commands)

# Bontjuk az SSH kapcsolatot
router_connection.disconnect()

print("Sikeresen lefuttattad a kódot.")