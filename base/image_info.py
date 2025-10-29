import cv2
import sys

import numpy as np


class ImageInfo:
    def __init__(self, image_path: str) -> None:
        self._image_path = image_path
        self.image = cv2.imread(image_path)
        if self.image is None:
            print(f"无法加载图像: {image_path}")
            sys.exit(1)

        self.height, self.width = self.image.shape[:2]
        self.board_x: int = 0
        self.board_y: int = 0
        self.board_w: int = 0
        self.board_h: int = 0
        self.edges = None  # 边缘图像

        self._detect_edges()
        self._determine_scan_board()

    def _detect_edges(self, blur_kernel=(5, 5), canny_low=50, canny_high=150) -> None:
        """
        对输入图像进行边缘检测预处理，并将结果保存到 self.edges
        """
        gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, blur_kernel, 0)
        self.edges = cv2.Canny(blurred, canny_low, canny_high)

    def _determine_scan_board(self) -> None:
        """
        基于边缘图像检测最大外轮廓，并计算其边界框
        """
        if self.edges is None:
            raise RuntimeError("边缘图像未生成，请先调用 _detect_edges")

        lower_black = np.array([0, 0, 0])
        upper_black = np.array([15, 15, 15])  # 容差范围，避免完全黑

        mask = cv2.inRange(self.image, lower_black, upper_black)

        # 找到非黑区域（即有效区域）
        non_black_mask = cv2.bitwise_not(mask)  # 反转：非黑区域为白色

        # 查找轮廓
        contours, _ = cv2.findContours(non_black_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        max_contour = None
        max_area = 0

        for contour in contours:
            area = cv2.contourArea(contour)
            if area > max_area:
                max_area = area
                max_contour = contour

        if max_contour is not None:
            x, y, w, h = cv2.boundingRect(max_contour)
            self.board_x = x
            self.board_y = y
            self.board_w = w
            self.board_h = h
        else:
            print("未找到任何有效轮廓")
            sys.exit(1)
