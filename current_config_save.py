from netmiko import ConnectHandler
import datetime as time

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

# A datetime modul segítsével lekérjük az aktuális időt
now = time.datetime.now()

# Úgy formázzuk az időt, 
# hogy ilyen formátumban legyen: 
# Év_Hónap_Nap_Óra_Perc_Másodperc
formatted_time = now.strftime("%Y_%m_%d_%H_%M_%S")

# Megadjuk a kívánt formátumot, 
# hogy hogyan mentse majd le a jelenleg futó konfigot
config_name = f"config_{formatted_time}.txt"

# # Egy soros parancs elküldése a routernek, nem konfig módban,
# ami alapján megkapjuk a jeleleg futó konfigot, 
# egy listaként
current_config = router_connection.send_command("show running-config")

# Létrehozza a konfig fájlt a megadott formátum alapján,
# majd beleírja a "current_config" lista tartalmát
with open(config_name, "w") as file:
    file.writelines(current_config)

# Bontjuk az SSH kapcsolatot
router_connection.disconnect()

print(f"Sikeresen lementetted a jelenleg futó configot ebbe a fájlba: {config_name}")