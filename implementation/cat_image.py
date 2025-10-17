import cv2
import numpy as np
from implementation.image_processing import ImageProcessing


class CatImage:
    processor = ImageProcessing  # поле класаа

    def __init__(self, name, image_path, np_image=None):
        self.name = name
        self.image_path = image_path
        if (np_image is None):
            self.np_image = cv2.imread(image_path)
        else:
            self.np_image = np_image
    def __str__(self):
        return self.name

    def __add__(self, other):
        new_name = f'{self.name} and {other.name}'
        new_image_path = self.image_path[:len(self.image_path) - len('.jpg')] + " plus " + other.image_path[
                                                                                           len('images/') + 1:]
        target_size = (min(self.np_image.shape[1], other.np_image.shape[1]),
                       min(self.np_image.shape[0], other.np_image.shape[0]))

        resized_self = cv2.resize(self.np_image, target_size)
        resized_other = cv2.resize(other.np_image, target_size)
        new_np_image = resized_self + resized_other
        cv2.imwrite(new_image_path, new_np_image)
        return CatImage(new_name, new_image_path, new_np_image)


    def __sub__(self, other):
        new_name = f'{self.name} and {other.name}'
        new_image_path = self.image_path[:len(self.image_path) - len('.jpg')] + " sub " + other.image_path[
                                                                                          len('images/') + 1:]
        target_size = (min(self.np_image.shape[1], other.np_image.shape[1]),
                       min(self.np_image.shape[0], other.np_image.shape[0]))

        resized_self = cv2.resize(self.np_image, target_size)
        resized_other = cv2.resize(other.np_image, target_size)

        new_np_image = resized_self - resized_other
        cv2.imwrite(new_image_path, new_np_image)
        return CatImage(new_name, new_image_path, new_np_image)


    def edge_detection(self):
        image_output = f'{self.image_path[:len(self.image_path) - len(".jpg")]}_edge_detection.jpg'
        result = self.processor.edge_detection(image=self.np_image)
        cv2.imwrite(image_output, result)

    def corner_detectioni(self):
        image_output = f'{self.image_path[:len(self.image_path) - len(".jpg")]}_edge_detection.jpg'
        result = self.processor.corner_detection(image=self.np_image)
        cv2.imwrite(image_output, result)

    def convolution(self):
        kernel = np.ones((5, 5), np.float32) / 25
        image_output = f'{self.image_path[:len(self.image_path) - len(".jpg")]}_edge_detection.jpg'
        result = self.processor._convolution(image=self.np_image, kernel=kernel)
        cv2.imwrite(image_output, result)
