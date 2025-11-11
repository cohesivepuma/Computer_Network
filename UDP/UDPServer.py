from socket import * # import socket module
serverPort = 12000 # server port

serverSocket = socket(AF_INET, SOCK_DGRAM) # create a socket object, AF_INET is the address family for IPv4, SOCK_DGRAM is the socket type for UDP
serverSocket.bind(('', serverPort)) # bind the socket to the port
print("The server is ready to receive") # print the message to the user
while True: # loop to receive the message from the client
    message, clientAddress = serverSocket.recvfrom(2048) # receive the message from the client, message is the message received from the client, clientAddress is the address of the client
    modifiedMessage = message.upper() # convert the message to uppercase
    serverSocket.sendto(modifiedMessage, clientAddress) # send the message to the client
serverSocket.close() # close the socket