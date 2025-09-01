import socket
from datetime import datetime

with open('./server_log.txt', 'w') as logFile:
    # Specify the IP address and port number
    # (use "127.0.0.1" for localhost on local machine)
    # Create a socket and bind the socket to the address
    # TODO start
    HOST, PORT = "127.0.0.1", 2101
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    # TODO end

    while True:
        # Listen to any request
        # TODO start
        s.listen(1)
        # TODO end

        now = datetime.now()
        print("The Server is running..")
        logFile.write(now.strftime("%H:%M:%S ") + "The Server is running..\n")
        logFile.flush()

        while True:
            try:
                # Accept a new request
                # TODO start
                Client, Addr = s.accept()
                # TODO end

                while True:
                    Client.send(b"Please input a question for calculation")
                    # Recieve the data from the client, and send the answer back to the client
                    # Ask if the client want to terminate the process
                    # Terminate the process or continue
                    # TODO start
                    Message = Client.recv(1024).decode("utf-8")
                    
                    str1 = ""
                    num1, num2 = 0, 0
                    for index, letter in enumerate(Message):
                        if letter == '+':
                            num1 = int(str1)
                            num2 = int(Message[index+1 :])
                            Message = round(num1 + num2, 1)
                            break
                        elif letter == '-':
                            num1 = int(str1)
                            num2 = int(Message[index+1 :])
                            Message = round(num1 - num2, 1)
                            break
                        elif letter == '*':
                            num1 = int(str1)
                            num2 = int(Message[index+1 :])
                            Message = round(num1 * num2, 1)
                            break
                        elif letter == '/':
                            num1 = int(str1)
                            num2 = int(Message[index+1 :])
                            Message = round(num1 / num2, 1)
                            break
                        else:
                            str1 += letter

                    Client.send(str(format(Message, '.1f')).encode())
                    Client.send(b"Do you wish to continue? (Y/N)")
                    Action = Client.recv(1).decode("utf-8")
                    if Action == 'Y':
                        pass
                    elif Action == 'N':
                        Client.close()
                        break
                    else:
                        Client.send(b"Please type (Y/N)")
                    # TODO end
            except ValueError:
                continue
        break
    logFile.close()
    # Close the socket
    # TODO start
    # TODO end
