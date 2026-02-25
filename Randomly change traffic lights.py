# 設置GPIO模式為BCM
GPIO.setmode(GPIO.BCM)

# 定義红、黄、綠三個燈的引腳號
red_pin = 2
yellow_pin = 3
green_pin = 4

# 設置GPIO引腳為輸出模式
GPIO.setup(red_pin, GPIO.OUT)
GPIO.setup(yellow_pin, GPIO.OUT)
GPIO.setup(green_pin, GPIO.OUT)

try:
    while True:
        # 随機選擇一個顏色點亮
        color = random.choice([red_pin, yellow_pin, green_pin])
        GPIO.output(color, GPIO.HIGH)
        time.sleep(1)
        GPIO.output(color, GPIO.LOW)
        time.sleep(1)

except KeyboardInterrupt:
    # 當按下Ctrl+C時，停止程序並清理GPIO設置
    GPIO.cleanup()
