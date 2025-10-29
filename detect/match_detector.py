from base.detector import DetectPosition
from base.image_info import ImageInfo
import cv2


class MatchPositionDetector(DetectPosition):
    def __init__(self, image_info: ImageInfo):
        self.image_info = image_info

    def find_chess_pos(self) -> tuple[int, int]:
        """
        在图像中找到棋子的位置。
        tips:s这个有点不太稳定,有时候会检测到错误的位置
        """
        chess_template_image = cv2.imread("chess.jpg", 0)
        if chess_template_image is None:
            raise FileNotFoundError("无法加载棋子模板图像: chess.jpg")

        gray_image = cv2.cvtColor(self.image_info.image, cv2.COLOR_BGR2GRAY)
        match_result = cv2.matchTemplate(gray_image, chess_template_image, cv2.TM_CCOEFF_NORMED)
        _, max_similarity, _, top_left_corner = cv2.minMaxLoc(match_result)

        # 计算棋子中心点坐标（假设模板大小为棋子大小）
        template_height, template_width = chess_template_image.shape[:2]
        chess_center_x = top_left_corner[0] + template_width // 2
        chess_center_y = top_left_corner[1] + template_height // 2

        return (chess_center_x, chess_center_y)

    def find_target_pos(self) -> tuple[int, int]:
        """
        未实现,不靠扫描屏幕像素
        纯靠opencv 模式匹配和轮廓检测出合适的坐标点?
        """
        return (0, 0)
