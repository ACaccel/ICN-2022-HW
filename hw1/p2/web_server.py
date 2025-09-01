from multiprocessing import connection
import socket
# Note: After finishing the program, try to type http://HOST:PORT/index.html in your browser for test

# Create a socket and bind the socket to the address
# TODO start
HOST, PORT = "127.0.0.1", 2101
ServerSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
ServerSocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
ServerSocket.bind((HOST, PORT))
ServerSocket.listen(5)
# TODO end

while True:
    print('Ready to serve...\n')

    # Establish the connection
    # TODO start
    ConnectionSocket, Addr = ServerSocket.accept()
    # handle connection timeout
    ConnectionSocket.settimeout(3)
    # TODO end

    print(Addr, "connected\n")

    try:
        # Receive a HTTP request from the client
        # TODO start
        RecvMessage = ConnectionSocket.recv(1024).decode("utf-8")
        # TODO end

        print(RecvMessage)

        if RecvMessage == "":
            RecvMessage = "/ /"
        print(RecvMessage.split()[1], '\n')
        FileName = RecvMessage.split()[1].partition("/")[2]
        if FileName == '':
            FileName = 'index.html'
        f = open(FileName, 'r', encoding='utf-8')

        # Read data from the file that the client requested
        # Split the data into lines for further transmission
        # TODO start
        DataInFile = f.readlines()
        f.close()
        # TODO end

        # Send one HTTP header line into socket
        # Send HTTP Status to the client
        # TODO start
        # TODO end

        # Send the Content Type to the client
        # TODO start
        # TODO end

        # Send the content of the requested file to the client
        sendMessage = ""
        sendMessage += "HTTP/1.1 200 OK\r\n"
        sendMessage += "Content-Type: text/html;\r\n\r\n"
        for line in DataInFile:
            sendMessage += line
        ConnectionSocket.send(sendMessage.encode("utf-8"))

        ConnectionSocket.close()

    except socket.timeout:
        print("Connection time out")
        ConnectionSocket.close()
    except IOError:
        # Send the response message if the file is not found
        # TODO start
        ConnectionSocket.send(b"HTTP/1.1 404 NOT FOUND\r\n\r\n<h1>404 NOT FOUND</h1>")
        print("404 NOT FOUND")
        # TODO end

        # Close client socket
        # TODO start
        ConnectionSocket.close()
        # TODO end
ServerSocket.close()
