#pic_gen.py
import qrcode
from PIL import Image, ImageDraw, ImageFont
import numpy as np

class PicGen:
    def __init__(self,ori_img,new_file,data):
        img = Image.open(ori_img).convert("RGB")
        arr = np.array(img)
        arr[arr == 255] = 253
        arr[arr == 254] = 253
        arr[arr == 253] = 252
        width, height = img.size
        Box_size = min(width, height)//105

        qr = qrcode.QRCode(
            version=20,
            error_correction=qrcode.constants.ERROR_CORRECT_Q,
            box_size=Box_size,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)
        img_qr = qr.make_image(fill='black', back_color='white',mode='1')
        #img_qr.save("qr.jpg")

        arr_qr = np.array(img_qr)
        width_qr,height_qr = img_qr.size
        size_qr = max(width_qr,height_qr)
        for i in range(size_qr):
            for j in range(size_qr):
                if arr_qr[i,j] >0:
                    arr[i,j,0]+=2
                    arr[i,j,1]+=2
                    arr[i,j,2]+=2
        new_img = Image.fromarray(arr)
        new_img.save(new_file)
