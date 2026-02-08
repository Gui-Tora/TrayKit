from bluetooth import *
from bluetooth_battery import BatteryStateQuerier, BatteryQueryError, BluetoothError

print ("performing inquiry...")

nearby_devices = bluetooth.discover_devices(lookup_names = True, lookup_class = True)

print ("found %d devices" % len(nearby_devices))
