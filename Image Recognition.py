from keras.models import load_model
import zipfile
import os
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
import os

# 取得目前執行檔案的路徑
current_directory = os.path.dirname(os.path.abspath(__file__))

# 定義模型路徑（假設模型名稱為'dogcatmodel.h5'）
model_filename = 'dogcatmodel.h5'
model_path = os.path.join(current_directory, model_filename)

# 定義壓縮檔案路徑和解壓縮後的目標路徑
zip_filename = 'dogcatimages.zip'
zip_file_path = os.path.join(current_directory, zip_filename)
extracted_path = current_directory  # 解壓縮後存放圖片的目標路徑為目前執行檔案所在的資料夾
# 載入模型
model = load_model(model_path)

# 解壓縮圖片檔案
with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
    zip_ref.extractall(extracted_path)

# 函式：預測並顯示結果
def predict_and_display(image_path):
    img = Image.open(image_path)
    img = img.resize((150, 150))  # 調整圖片大小以符合模型需求（如果有需要）
    plt.imshow(img)
    plt.axis('off')
    plt.show()

    img = np.array(img) / 255.0  # 正規化圖片數值（依照模型訓練時的預處理）
    img = np.expand_dims(img, axis=0)  # 加入 batch 維度

    prediction = model.predict(img)
    if prediction[0][0] > 0.5:
        print("預測結果：貓")
    else:
        print("預測結果：狗")

# 讀取並預測圖片
for root, dirs, files in os.walk(extracted_path):
    for file in files:
        if file.endswith('.jpg') or file.endswith('.png'):  # 確認檔案是圖片格式
            file_path = os.path.join(root, file)
            print('圖片檔案:', file_path)
            predict_and_display(file_path)
