from random import uniform
from time import sleep
from pyModbusTCP.server import ModbusServer

# Create an instance of ModbusServer
server = ModbusServer("127.0.0.1", 12345, no_block=True)

try:
	print("Start server...")
	server.start()
	print("Server is online")
	state = [0]
	
	while True:
		word_list = [int(uniform(0, 100)) for x in range(100)]
		server.data_bank.set_holding_registers(0, word_list)
		server.data_bank.set_input_registers(0, word_list)
		if state != server.data_bank.get_holding_registers(1):
			state = server.data_bank.get_holding_registers(1)
			print("Value of Holding Register 1 has changed to " + str(state))
		sleep(2.0)

except KeyboardInterrupt:
	print("Shutdown server ...")
	server.stop()
	print("Server is offline")
