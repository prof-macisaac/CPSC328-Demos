from socket import * 

serverPort = 12000 

serverSocket = socket(AF_INET, SOCK_DGRAM)

serverSocket.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)

serverSocket.bind(('', serverPort)) 
	# binds port number 12000 to server's socket
	# when anyone sends a packet to port 12000, packet will be directed to this socket
	
print("The server is ready to receive") 
while True: 
	# when packet arrives at server's socket, packet's data is put into message
	# clientAddress will be used for return  
	message, clientAddress = serverSocket.recvfrom(2048)
    # modifies the message
	modifiedMessage = message.decode("utf-8").upper()
	print(f"SENDING: {modifiedMessage}, TO: {clientAddress}")
    # attaches the client's address to the capitalized message nd sends packet into server's socket
	serverSocket.sendto(modifiedMessage.encode(), clientAddress)
