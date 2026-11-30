from machine import Pin
import time

LED_PIN = 4
BUTTON_PIN = 0
ON_VALUE =1
OFF_VALUE = 0 
PRESSED_VALUE = 0
PERIOD = 0.01 
levels = [0.1, 0.3, 0.6, 0.9]
index = 0
was_pressed = False

led = Pin(LED_PIN, Pin.OUT, value=OFF_VALUE)
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)


def button_control():
    global was_pressed, index
    if button.value() == 0:
        if was_pressed == False: 
            index = index + 1
            if index > 4:
                index = 0
                
    if button.value() == 0:
        was_pressed = True
    else:
        was_pressed = False
        return index
    
def get_ratio(index):
    ratio = levels[index]
    return ratio

def ratio_control(ratio):
    #global on_time, off_time
    on_time = PERIOD * ratio
    off_time = PERIOD - on_time
    return  on_time, off_time

def led_control(on_time, off_time):
    #global on_time, off_time
    if on_time > 0:
        led.value(1)
        time.sleep(on_time)
    led.value(0)
    time.sleep(off_time)
        
    
while True :

    led_control(*ratio_control(get_ratio(button_control())))