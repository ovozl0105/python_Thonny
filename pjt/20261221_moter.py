from machine import Pin, PWM
import time

M1_moter = PWM(Pin(4), freq=10000, duty=0)
M2_moter = PWM(Pin(5), freq=10000, duty=0)
M3_moter = PWM(Pin(40), freq=10000, duty=0)
M4_moter = PWM(Pin(41), freq=10000, duty=0)

a = 50

try:
    while True:
        M1_moter.duty(0)
        M2_moter.duty(0)
        M3_moter.duty(0)
        M4_moter.duty(0)
        print("0")
        time.sleep(2)
        
        M1_moter.duty(a)
        M2_moter.duty(a)
        M3_moter.duty(a)
        M4_moter.duty(a)
        print("5")
        time.sleep(2)
        
        M1_moter.duty(150)
        M2_moter.duty(150)
        M3_moter.duty(150)
        M4_moter.duty(150)
        print("150")
        time.sleep(2)

except KeyboardInterrupt:
    M1_moter.deinit()
    M2_moter.deinit()
    M3_moter.deinit()
    M4_moter.deinit()
    print("코드를 종료합니다")
        

