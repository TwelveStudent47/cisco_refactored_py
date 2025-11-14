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

# Az alap konfigurációból betölti a konfigot 
# és egy listába tárolja azt
with open("default_config.txt", "r") as file:
    list_of_commands = file.readlines()

# Elküldjük a parancsokból álló listát, 
# és ez konfig módban fog lefutni a routeren
router_connection.send_config_set(list_of_commands)

# Bontjuk az SSH kapcsolatot
router_connection.disconnect()

print("Sikeresen lefuttattad a kódot.")