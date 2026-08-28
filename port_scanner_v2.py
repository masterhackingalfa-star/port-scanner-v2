import socket

open_ports = []

def make_connection(host, port ,timeout = 0.5):
    if port == 22 or port == 80 or port == 443:
        make_con = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        make_con.settimeout(timeout)
        resulte = make_con.connect_ex((host, port))
        if resulte == 0:
            port_protocole = "tcp"
            the_open_port = [port, port_protocole]
            open_ports.append(the_open_port)
        make_con.close()
    else:
        make_con = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        make_con.settimeout(timeout)
        data = b"HEAD / HTTP/1.1\r\nHost: target.com\r\n\r\n"
        try:
            make_con.sendto(data, (host, port))
            resulte , addr = make_con.recvfrom(1024)
            port_protocole = "udp"
            the_open_port = [port, port_protocole]
            open_ports.append(the_open_port)
        except (socket.timeout, ConnectionResetError, socket.error):
            pass
        finally:
            make_con.close()




ip_server = "google.com"
ports = [22,53,67,80,443]


for i in ports:
    make_connection(ip_server, i)

for i in open_ports:
    print(f'The port {i[0]} is open! his protocole: {i[1]}')