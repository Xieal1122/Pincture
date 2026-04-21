from pyzbar import pyzbar
from PIL import Image
import numpy as np
import cv2

class PicScan:
    text=""
    def __init__(self, ori_img, new_img):
        img1=Image.open(ori_img).convert("RGB")
        img2=Image.open(new_img).convert("RGB")
        arr1 = np.array(img1)
        arr2 = np.array(img2)
        result = np.zeros_like(img1)
        result[:, :, 0] = arr1[:, :, 0] - arr2[:, :, 0]
        result[:, :, 1] = arr1[:, :, 1] - arr2[:, :, 1]
        result[:, :, 2] = arr1[:, :, 2] - arr2[:, :, 2]
        mask = np.any(result >2, axis=2)
        arr_qr = (mask * 255).astype(np.uint8)
        img_qr = Image.fromarray(arr_qr)

        blurred = cv2.GaussianBlur(arr_qr, (5, 5), 0)
        _, binary = cv2.threshold(blurred, 128, 255, cv2.THRESH_BINARY)
        decoded_objects = pyzbar.decode(binary)
        try:
            self.text=decoded_objects[0].data.decode('utf-8')
            img_qr.show()
        except:
            self.text=decoded_objects
            img_qr.show()
    def txt(self):
        return self.text