import zw101
import serial

com29 = serial.Serial("COM29",57600)

if zw101.AutoEnroll(com29,id=2,enroll_times=5,debug=True):
    print("enroll success")
else:
    print("enroll failure")
input("Press enter to continue...")
result = zw101.AutoIdentify(com29,64,True)
if result:
    print(f"Identify success, id={result[0]}, score={result[1]}")
