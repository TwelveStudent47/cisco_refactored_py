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

# Egy soros parancs elküldése a routernek, nem konfig módban, 
# visszakapunk egy listát
default_config = router_connection.send_command("show startup-config")

# Létrehozza a "default_config.txt"-t, 
# majd beleírja a "default_config" lista tartalmát
with open("default_config.txt", "w") as file:
    file.writelines(default_config)

# Bontjuk az SSH kapcsolatot
router_connection.disconnect()

print("Sikeresen lementetted az alapértelmezett konfigurációt")