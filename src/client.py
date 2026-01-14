from time import sleep
from pyModbusTCP.client import ModbusClient

# Create an instance of ModbusServer
client = ModbusClient("192.168.178.207", 12345)
client.open()

while True:
	print(client.read_holding_registers(0,10))
	sleep(2)
	
	
