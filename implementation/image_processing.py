"""
Модуль image_processing.py

Реализация интерфейса IImageProcessing с использованием библиотеки OpenCV.

Содержит класс ImageProcessing, предоставляющий методы для обработки изображений:
- свёртка изображения с ядром
- преобразование RGB-изображения в оттенки серого
- гамма-коррекция
- обнаружение границ (оператор Кэнни)
- обнаружение углов (алгоритм Харриса)
- обнаружение окружностей (метод пока не реализован)

Модуль предназначен для учебных целей (лабораторная работа по курсу "Технологии программирования на Python").
"""

import cv2


import numpy as np


class ImageProcessing():
    """
    Реализация интерфейса IImageProcessing с использованием библиотеки OpenCV.

    Предоставляет методы для обработки изображений, включая свёртку, преобразование
    в оттенки серого, гамма-коррекцию, а также обнаружение границ, углов и окружностей.

    Методы:
        _convolution(image, kernel): Выполняет свёртку изображения с ядром.
        _rgb_to_grayscale(image): Преобразует RGB-изображение в оттенки серого.
        _gamma_correction(image, gamma): Применяет гамма-коррекцию.
        edge_detection(image): Обнаруживает границы (Canny).
        corner_detection(image): Обнаруживает углы (Harris).
        circle_detection(image): Обнаруживает окружности (HoughCircles).
    """

    @staticmethod
    def _convolution( image: np.ndarray, kernel: np.ndarray) -> np.ndarray:
        """
        Выполняет свёртку изображения с заданным ядром.

        Использует функцию cv2.filter2D для применения ядра к изображению.

        Args:
            image (np.ndarray): Входное изображение (может быть цветным или чёрно-белым).
            kernel (np.ndarray): Ядро свёртки (матрица).

        Returns:
            np.ndarray: Изображение после применения свёртки.
        """
        kernel_height,kernel_width = kernel.shape

        padding_height = kernel_height // 2
        padding_width = kernel_width // 2

        if len(image.shape) == 3:
            height,width,canals = image.shape

            padded_image = np.pad(image, (
                (padding_height,padding_height),
                (padding_width,padding_width),(0,0)),
                mode = 'constant')

            new_image = np.zeros((height,width, canals))

            for i in range(height):
                for j in range(width):
                    for canal in range(canals):
                        new_image[i][j][canal] = np.sum(kernel*padded_image[i:i+kernel_height,
                                                               j:j+kernel_width,
                                                               canal])
        else:
            height,width = image.shape
            padded_image = np.pad(image,
                                  ((padding_height,padding_height),
                                   (padding_width,padding_width),(0,0)),
                                  mode = 'constant')

            new_image = np.zeros((height,width))
            for i in range(height):
                for j in range(width):
                    new_image[i][j] = np.sum(kernel*padded_image[i:i+kernel_height,
                                                    j:j+kernel_width])

        return new_image.astype(np.uint8)
    @staticmethod
    def _rgb_to_grayscale(image: np.ndarray) -> np.ndarray:
        """
        Преобразует RGB-изображение в оттенки серого.


        Использует функцию cv2.cvtColor для преобразования цветного изображения
        в чёрно-белое.

        Args:
            image (np.ndarray): Входное RGB-изображение.

        Returns:
            np.ndarray: Одноканальное изображение в оттенках серого.
        """
        BW_image = image[:,:,0].copy()
        return BW_image
    @staticmethod
    def _gamma_correction(image: np.ndarray, gamma: float) -> np.ndarray:
        """
        Применяет гамма-коррекцию к изображению.

        Коррекция осуществляется с помощью таблицы преобразования значений пикселей.

        Args:
            image (np.ndarray): Входное изображение.
            gamma (float): Коэффициент гамма-коррекции (>0).

        Returns:
            np.ndarray: Изображение после гамма-коррекции.
        """
        image = 255 * (image/255)**(gamma)
        return image.astype(np.uint8)

    @staticmethod
    def edge_detection(image: np.ndarray) -> np.ndarray:
        """
        Выполняет обнаружение границ на изображении.

        Использует оператор Кэнни (cv2.Canny) для выделения границ.
        Предварительно изображение преобразуется в оттенки серого.

        Args:
            image (np.ndarray): Входное изображение (RGB).

        Returns:
            np.ndarray: Одноканальное изображение с выделенными границами.
        """
        gray = ImageProcessing._rgb_to_grayscale(image)
        sobel_x = np.array([[-1,0,1],[-2,0,2],[-1,0,1]])
        sobel_y = np.array([[-1,-2,-1],[0,0,0],[1,2,1]])

        grad_x = ImageProcessing._convolution(gray,sobel_x)
        grad_y = ImageProcessing._convolution(gray,sobel_y)

        result_grad = np.sqrt(grad_x.astype(np.float32)**2 + grad_y.astype(np.float32)**2)
        edges = result_grad.astype(np.uint8)

        # Создаем черное изображение того же размера


        return edges

    def corner_detection(image: np.ndarray) :
        """
        Выполняет обнаружение углов на изображении с помощью детектора Харриса.
        Векторная реализация для повышения производительности.

        Args:
            image (np.ndarray): Входное изображение (RGB).

        Returns:
            np.ndarray: Изображение с выделенными углами (красные точки на исходном изображении).
        """
        # Преобразуем изображение в оттенки серого
        gray = ImageProcessing._rgb_to_grayscale(image)
        gray = gray.astype(np.float32)

        # Вычисляем градиенты
        sobel_x = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
        sobel_y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])

        Ix = ImageProcessing._convolution(gray, sobel_x)
        Iy = ImageProcessing._convolution(gray, sobel_y)

        # Вычисляем компоненты матрицы M
        Ix2 = Ix * Ix
        Iy2 = Iy * Iy
        Ixy = Ix * Iy

        # Гауссово размытие
        gaussian_kernel = np.array([[1, 2, 1],
                                    [2, 4, 2],
                                    [1, 2, 1]]) / 16.0

        Ix2_smooth = ImageProcessing._convolution(Ix2, gaussian_kernel)
        Iy2_smooth = ImageProcessing._convolution(Iy2, gaussian_kernel)
        Ixy_smooth = ImageProcessing._convolution(Ixy, gaussian_kernel)

        k = 0.04

        det_M = Ix2_smooth * Iy2_smooth - Ixy_smooth * Ixy_smooth
        trace_M = Ix2_smooth + Iy2_smooth
        R = det_M - k * (trace_M ** 2)

        # Пороговая обработка
        threshold = 0.01 * R.max()
        corners = R > threshold

        # Создаем результат
        result_image = image.copy()

        # Находим координаты углов
        y_coords, x_coords = np.where(corners)

        # Рисуем красные точки в местах углов
        for y, x in zip(y_coords, x_coords):
            cv2.circle(result_image, (x, y), 3, (0, 0, 255), -1)

        return result_image