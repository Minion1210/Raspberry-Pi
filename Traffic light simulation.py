import RPi.GPIO as GPIO
import time
 
def Setup(GPIOnum, OUT_IN):
    GPIO.setmode(GPIO.BCM)
   
    if OUT_IN == "OUT":
        GPIO.setup(GPIOnum, GPIO.OUT)
    else:
        GPIO.setup(GPIOnum, GPIO.IN)
       
def TurnOnLED(GPIOnum):
    GPIO.output(GPIOnum, True)
   
def TurnOffLED(GPIOnum):
    GPIO.output(GPIOnum, False)
   
def GetGPIOStatus(GPIOnum):
    GPIO_State = GPIO.input(GPIOnum)
    return GPIO_State
 
if __name__ == "__main__":
    try:                                           //設定燈的腳位
        Setup(4, "IN")
        print("The status of the GPIO{0} is {1}".format(4, GetGPIOStatus(4)))
        Setup(4, "OUT")
        Setup(3, "IN")
        print("The status of the GPIO{0} is {1}".format(3, GetGPIOStatus(3)))
        Setup(3, "OUT")
        Setup(2, "IN")
        print("The status of the GPIO{0} is {1}".format(2, GetGPIOStatus(2)))
        Setup(2, "OUT")
       
        while True:                               
            TurnOffLED(4)   //綠燈熄滅
            TurnOffLED(3)   //黃燈熄滅
            TurnOffLED(2)   //紅燈熄滅
            time.sleep(1)    //等待一秒
            TurnOnLED(4)    //綠燈亮
            time.sleep(1)     //等待一秒
            TurnOffLED(4)    //綠燈熄滅
            for i in range(5):   //寫五次的迴圈
                TurnOnLED(3)   //黃燈亮
                time.sleep(0.5)  //等待0.5秒
                TurnOffLED(3)   //黃燈熄滅
                time.sleep(0.5)  //等待0.5秒
            TurnOnLED(2)     //紅燈亮
            time.sleep(2)      //等待2秒
            TurnOffLED(2)     //紅燈熄滅
            time.sleep(2)      //等待2秒
            TurnOffLED(4)     //綠燈熄滅
            TurnOffLED(3)     //黃燈熄滅
            TurnOffLED(2)     //紅燈熄滅
    except KeyboardInterrupt:
        GPIO.cleanup()
