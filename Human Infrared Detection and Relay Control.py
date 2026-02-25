Import RPi. GPIO as GPIO
Import time

Def setup(GPIOnum, OUT_IN):
   GPIO.setmode(GPIO.BCM)
   If OUT_IN == “IN”:
      GPIO.setup(GPOOnum. GPIO.IN. pull_up_down=GPIO.PUD_DOWN)
     Else:
         GPIO.setup(GPIO. GPIO.OUT)

Counter =0
def motion(channel)
   global counter
   counter +=1
   print(“Motion detected {0}”.format(counter))
   LED_Blink(16, 3)
def LED_Blink(GPIOnum, times):
    for i in range(0, times):
       GPIO.output(GPIOnum, GPIO.HIGH)
       time.sleep(0.5)
       GPIO.output(GPIOnum, GPIO.LOW)
       time.sleep(0.5)

if __name__ ==”__main__”:
  try:
     setup(14, “IN”)
     setup(16, “OUT”)
     GPIO.add_event_detect(14, GPIO.RISING, callback=motion, bouncetime=300)
     while True:
         time.sleep(1)
   except KeyboardInterrupt:
       GPIO.cleanup()
