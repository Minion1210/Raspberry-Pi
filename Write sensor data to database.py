import Adafruit_DHT
import time
import LED
sensor = Adafruit_DHT.DHT11
GPIO = 14
while True:
    LED.Setup(2,'OUT')
    currenTime = time.strftime("%H:%M:%S")
    humidity. temperature = Adafruit_DHT.read_retry(sensor,GPIO)
    if humidity is not None and temperature is not None:
        print(currenTime,'-> Temp={0}*C Humidity={1}%'.format(temperature, humidity))
       
        if (temperature >25 and  humidity>60):
            LED.TumOnLED(2)
            time.sleep(1)
            LED.TumOffLED(2)
            time.sleep(1)
        else:
           print('Failed to get reading. Try again')
        time.sleep(5) #連續讀感間隔時間大於5秒

(MySQL Connector 模組連接資料庫)
import mysql.connector
from mysql.connector import Error

try:
    # 連接 MySQL/MariaDB 資料庫
    connection = mysql.connector.connect(
        host='163.15.172.128',          # 主機名稱
        database='aidb', # 資料庫名稱
        user='sid01',        # 帳號
        password='1234')  # 密碼

    if connection.is_connected():

        # 顯示資料庫版本
        db_Info = connection.get_server_info()
        print("資料庫版本：", db_Info)

        # 顯示目前使用的資料庫
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE();")
        record = cursor.fetchone()
        print("目前使用的資料庫：", record)
