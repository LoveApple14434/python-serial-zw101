from typing import Literal, Tuple, Optional
import serial
import time

def _command_pack(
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

def _print_splited_packs(message:bytes):
    message_list = message.split(b'\xef')
    for mess in message_list:
        print(mess.hex(':'))

def AutoEnroll(com:serial.Serial, id:int=1, enroll_times:int=2, debug:bool=False) -> bool:
    if enroll_times<=0 or enroll_times>=256:
        raise ValueError("input times value must be between 1 and 255")
    command = _command_pack(command=0x31,params=[(id>>8)&0xff,id&0xff,enroll_times,0,8+4+1])
    if debug:
        print(command.hex(':'))

    com.write(command)
    com.flush()
    time.sleep(5)
    write_returns = com.read_all()
    if debug:
        if  write_returns:
            _print_splited_packs(write_returns)
        else:
            print("Receive None")

    if write_returns:
        if len(write_returns)>=10 and write_returns[9]==0:
            # print("Enroll success!")
            return True
        else:
            # print("Enroll fail!")
            return False
    else:
        # print("Recived nothing...")
        return False


def AutoIdentify(com:serial.Serial, score:int, debug:bool=False) -> Optional[Tuple[int, int]]:
    command = _command_pack(command=0x32,params=[score,255,255,0,5])
    if debug:
        print(command.hex(':'))

    com.write(command)
    com.flush()
    time.sleep(5)
    write_returns = com.read_all()
    if debug:
        if  write_returns:
            _print_splited_packs(write_returns)
        else:
            print("Receive None")
    
    if write_returns:
        if write_returns[0:10]==bytes([0xef,1,255,255,255,255,7,0,8,0]):
            # print(f"Identify success, ID:{int.from_bytes(write_returns[11:13])}, score:{int.from_bytes(write_returns[13:15])}")
            return int.from_bytes(write_returns[11:13]), int.from_bytes(write_returns[13:15])
        else:
            # print("Identify fail!")
            return None
    else:
        # print("Recived nothing...")
        return None