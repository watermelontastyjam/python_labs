import cv2
import numpy as np


class CatImage:
    def __init__(self,name,image_path):
        self.name = name
        self.image_path = image_path
        self.mass_image = cv2.imread(image_path)
    def _convolution(self):
        print('convolution')
        pass

