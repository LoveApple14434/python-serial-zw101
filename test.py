import serial
import time
from typing import Literal

def command_pack(
        address=0xffffffff,
        pack_type:Literal[0x01,0x02,0x08]=0x01,
        command=0x01,
        params=[]
    ) -> bytes:
    
    pack_length = 1+len(params)+2
    check_sum = 0
    
    ret_lst = [0xef,0x01,(address>>24)&0xff,(address>>16)&0xff,(address>>8)&0xff,address&0xff,pack_type,(pack_length>>8)&0xff,pack_length&0xff,command]

    for param in params:
        ret_lst.append(param)
    
    for byte in ret_lst[6:]:
        check_sum+=byte

    ret_lst.append((check_sum>>8)&0xff)
    ret_lst.append(check_sum&0xff)

    return bytes(ret_lst)

def print_splited_packs(message:bytes):
    message_list = message.split(b'\xef')
    for mess in message_list:
        print(mess.hex(':'))
    # print(message_list)


com29 = serial.Serial("COM29",57600)
print(com29.is_open)

# command = command_pack(command=0x31,params=[0,1,2,0,8])

# print(command.hex(':'))

# com29.write(command)

# com29.flush()

# time.sleep(5)
# write_returns = com29.read_all()
# if  write_returns:
#     print_splited_packs(write_returns)
# else:
#     print("Receive None")
# time.sleep(5)

# command_shake = command_pack(command=0x35,params=[])
# print(command_shake.hex(':'))
# com29.write(command_shake)

command2 = command_pack(command=0x32,params=[64,0,1,0,5])
input("press enter to continue...")
print(command2.hex(':'))
com29.write(command2)

time.sleep(5)
read_returns = com29.read_all()
if  read_returns:
    print_splited_packs(read_returns)
else:
    print("Receive None")
time.sleep(1)