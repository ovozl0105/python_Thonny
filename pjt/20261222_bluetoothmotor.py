from machine import Pin, PWM
import time
import bluetooth

M1_motor = PWM(Pin(4), freq=10000, duty=0)
M2_motor = PWM(Pin(5), freq=10000, duty=0)
M3_motor = PWM(Pin(40), freq=10000, duty=0)
M4_motor = PWM(Pin(41), freq=10000, duty=0)

NAME = "CAM-DW201-문은선"

UART = bluetooth.UUID("6E400001-B5A3-F393-E0A9-E50E24DCCA9E")
TX = (bluetooth.UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E"), bluetooth.FLAG_NOTIFY)
RX = (bluetooth.UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E"),
  bluetooth.FLAG_WRITE | bluetooth.FLAG_WRITE_NO_RESPONSE)
SERVICE = (UART, (TX, RX))

ble = bluetooth.BLE()
ble.active(True)
((tx_handle, rx_handle),) = ble.gatts_register_services((SERVICE,))


duty_data = 0
conn = None
command = ""   

def make_payload(name):
    n = name.encode()
    return bytes([2, 0x01, 0x06]) + bytes([len(n) + 1, 0x09]) + n

def advertise():
    ble.gap_advertise(100_000, adv_data=make_payload(NAME))

def ble_irq(event, data):
    global conn, command
    if event == 1:                              # 폰이 연결됨
        conn = data[0]
        print("연결됨")
    
    elif event == 2:                            # 연결이 끊김
        conn = None
        print("끊김 → 다시 이름 알리기")
        advertise()
    elif event == 3:                            # 3 = 폰이 RX 에 글자를 써 넣음
        command = ble.gatts_read(rx_handle).decode().strip()   # 읽어서 포스트잇에 적어 둔다

ble.irq(ble_irq)

def send(msg):
    print(msg)
if conn is not None:
    ble.gatts_notify(conn, tx_handle, msg.encode())
    
def duty_set(duty_data):
    m1 = m2 = m3 = m4 = duty_data
    M1_motor.duty(m1)
    M2_motor.duty(m2)
    M3_motor.duty(m3)
    M4_motor.duty(m4)
    print(duty_data)

advertise()
print("이름 알리는 중:", NAME)

try:
    while True:
        if command:
            if command == "1":
                duty_set(100)
                send("모터 켜짐")
                
            elif command == "0":
                duty_set(0)
                send("모터 꺼짐")
            else:
                send("모르는 명령:" + command)
                command = ""
                time.sleep_ms(10)
    
except KeyboardInterrupt:
    duty_set(0)
    M1_motor.deinit()
    M2_motor.deinit()
    M3_motor.deinit()
    M4_motor.deinit()
    ble.gap_advertise(None)
    ble.active(False)
    print("코드를 종료합니다.")


