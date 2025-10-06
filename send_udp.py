import socket
import struct

# send string data via UDP
def send_udp_data(s_to, s_from, s_message):
    # set UDP connection info
    UDP_IP="192.168.0.1"
    UDP_PORT=1234
    proto_format = f'>16s16s24s'

    # convert strings to bytes
    b_to = s_to.encode(encoding="utf-8")
    b_from = s_from.encode(encoding="utf-8")
    b_message = s_message.encode(encoding="utf-8")

    # create UDP socket
    sock = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

    # pack data using defined protocl format
    data = struct.pack(proto_format, b_to, b_from, b_message)
    print(data)

    # send data over UDP
    sock.sendto(data, (UDP_IP,UDP_PORT))

send_udp_data('Player 1', 'Player 2', 'Good luck, have fun!')
send_udp_data('Player 2', 'Player 1', 'lol gg')
print("Data Sent")

