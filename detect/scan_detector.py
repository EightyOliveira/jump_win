import sys

from base.detector import DetectPosition
from base.image_info import ImageInfo
from config import Config


class ScanPositionDetector(DetectPosition):
    def __init__(self, image_info: ImageInfo):
        self.image_info = image_info

    def find_chess_pos(self) -> tuple[int, int]:
        # OpenCV 是 [B, G, R]，索引是 [y, x]
        image_info = self.image_info
        img = image_info.image
        height, width = image_info.height, image_info.width

        valid_y_coords = []
        mid_points = []
        for y in range(height):
            left_chess_pos = float("inf")
            right_chess_pos = -1

            for x in range(width):
                pixel = img[y, x]
                if (95 < pixel[0] < 110) and (53 < pixel[1] < 63) and (50 < pixel[2] < 60):
                    if x < left_chess_pos:
                        left_chess_pos = x
                    if x > right_chess_pos:
                        right_chess_pos = x

            if right_chess_pos != -1:
                valid_y_coords.append(y)
                mid_point = (left_chess_pos + right_chess_pos) // 2
                mid_points.append(mid_point)
                # print(f"{y}行 : 左边界 {left_chess_pos}, 右边界 {right_chess_pos}, 中点 {mid_point}")

        if not valid_y_coords or not mid_points:
            print("未在图像中找到符合条件的棋子位置")
            sys.exit(1)

        avg_y = sum(valid_y_coords) // len(valid_y_coords)
        avg_x = sum(mid_points) // len(mid_points)

        return avg_x, avg_y

    def find_target_pos(self) -> tuple[int, int]:
        edges_image = self.image_info.edges
        assert edges_image is not None, "边缘图像未生成"
        height, width = edges_image.shape[:2]

        # 初始化目标顶部点
        top_x = 0
        top_y = height

        # 限制范围，扫得更快
        roi_x_start = self.image_info.board_x + Config.board_x_left_pixel
        roi_x_end = self.image_info.board_x + self.image_info.board_w - Config.board_x_right_pixel
        roi_y_start = Config.num_icon
        roi_y_end = height - Config.return_icon

        for y in range(roi_y_start, roi_y_end):
            for x in range(roi_x_start, roi_x_end):
                if edges_image[y, x] == 255:
                    if y < top_y:
                        top_y = y
                        top_x = x

        if top_y == height:
            raise ValueError("未找到目标顶部边缘点")

        # 从顶部点正下方开始，寻找底部边缘点
        bottom_y = top_y
        for y in range(top_y + 10, height):
            if edges_image[y, top_x] == 255:
                bottom_y = y
                # print(f"底部边缘点: ({top_x}, {y})")
                break

        # 计算垂直中心位置
        center_y = (top_y + bottom_y) // 2
        return (top_x, center_y)
