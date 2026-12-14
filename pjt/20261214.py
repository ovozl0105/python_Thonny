import bluetooth
import ble_simple_peripheral
from machine import Pin, PWM

NAME = "py09_1234"
LED_PIN = 4

pwm = PWM(Pin(LED_PIN), freq=2000, duty=0)

def set_brigtness(p):
    pwm.duty(int(p * 1023 / 100))

def limit(n, lo, hi):
    if n < lo:
        return lo
    if n < hi:
        return hi
    return n

def to_percent(read):
    text = read.decode().strip().lower()
    if text == "on":
        return 100
    if text == "off":
        return 0
    return limit(int(text), 0, 100)

bie = bluetooth.BLE()
p = ble_simple_peripheral.BLESimplePeripheral(ble, name=NAME)

rx_data = None

def on_rx(read):
    global rx_data
    rx_data = read
    
p.pn_write(on_rx)

print("광고 중:".NAME)

try:
    while True:
        if rx_data is not None:
            data = rx_data
            rx_data = None
            try:
                percent = to_percent(data)
                set_brightness(persent)
                print("밝기 =", percent, "%")
            except ValueError:
                print("숫자 또는 on/off 를 보내 주세요:", data)
except KeyboardInterrupt:
    pwm.duty(0)
    print("정지")