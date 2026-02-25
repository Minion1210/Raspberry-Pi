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


(預測農作物)
import joblib

# 載入先前訓練好的模型
model_filename = 'crop_model.pkl'
loaded_model = joblib.load(model_filename)

# 定義要預測的特徵資料
# 這裡以示例資料作為單筆預測，您可以替換成您的實際資料
new_data = [[60, 55, 44, 23.00445915, 82.3207629, 7.840207144, 263.9642476]]

# 使用模型進行預測
predicted_class = loaded_model.predict(new_data)

# 輸出預測結果

print(f"預測的農田適用作物為: {predicted_class}")
