from machine import Pin, PWM
import time

M1_moter = PWM(Pin(4), freq=10000, duty=0)
M2_moter = PWM(Pin(5), freq=10000, duty=0)
M3_moter = PWM(Pin(40), freq=10000, duty=0)
M4_moter = PWM(Pin(41), freq=10000, duty=0)

speed0 = 0
speed100 = 100

try:
    while True:
        M1_moter.duty(speed0)
        M2_moter.duty(speed0)
        M3_moter.duty(speed0)
        M4_moter.duty(speed0)
        print("0")
        time.sleep(2)
        
        M1_moter.duty(speed100)
        M2_moter.duty(speed0)
        M3_moter.duty(speed0)
        M4_moter.duty(speed0)
        print("5")
        time.sleep(2)
        
        M1_moter.duty(speed100)
        M2_moter.duty(speed100)
        M3_moter.duty(speed0)
        M4_moter.duty(speed0)
        print("100")
        time.sleep(2)
        
        M1_moter.duty(speed100)
        M2_moter.duty(speed100)
        M3_moter.duty(speed100)
        M4_moter.duty(speed0)
        print("150")
        time.sleep(2)
        
        M1_moter.duty(speed100)
        M2_moter.duty(speed100)
        M3_moter.duty(speed100)
        M4_moter.duty(speed100)
        print("150")
        time.sleep(2)

except KeyboardInterrupt:
    M1_moter.deinit()
    M2_moter.deinit()
    M3_moter.deinit()
    M4_moter.deinit()
    print("코드를 종료합니다")