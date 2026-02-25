from machine import Pin, PWM
import time
import random
import neopixel


red = Pin(14, Pin.OUT)
yellow = Pin(25, Pin.OUT)
green = Pin(27, Pin.OUT)
blue = Pin(32, Pin.OUT)

buzz = Pin(19, Pin.OUT)
my_neo = neopixel.NeoPixel(Pin(18), 16)

button = Pin(21, Pin.IN, Pin.PULL_UP)
button2 = Pin(22,Pin.IN, Pin.PULL_UP)


servo = PWM(Pin(12))
servo.freq(50)

leds = [red, yellow, green, blue]
servo_positions = [125, 95, 65, 25]
original_position = 125


target = random.randint(0, 3)
print("Target is:", target)


servo.duty(servo_positions[target])
time.sleep(1.5)
servo.duty(original_position)
time.sleep(0.5)


leds[target].on()
time.sleep(1)
leds[target].off()


while True:
    
    if button2.value()==0:
            
        for i in range(4):   

            leds[i].on()
            time.sleep(0.1)
            leds[i].off()
        

            if button.value() == 0:
                time.sleep(0.3)

                if i == target:
                    print("Correct timing!")
                    for n in range(16):
                        my_neo[n] = (0, 255, 0)
                        my_neo.write()
                    
                 
                
                    red.off()
                    yellow.off()
                    green.off()
                    blue.off()
                else:
                    print("Wrong timing!")
                    for n in range(16):
                        my_neo[n] = (255, 0, 0)
                        my_neo.write()
                  
                       
                    buzz.on()
                    time.sleep(0.2)
                    buzz.off()
                    