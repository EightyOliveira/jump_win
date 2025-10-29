import cv2

from base.image_info import ImageInfo

if __name__ == "__main__":
    image_path = "../img/screenshot.png"
    image_info = ImageInfo(image_path)
    if image_info.board_w > 0 and image_info.board_h > 0:
        drawn_image = image_info.image.copy()
        # 在图像上绘制矩形，参数依次为：图像、左上角坐标、右下角坐标、颜色(B,G,R)、线宽(-1表示填充)
        cv2.rectangle(
            drawn_image,
            (image_info.board_x, image_info.board_y),
            (image_info.board_x + image_info.board_w, image_info.board_y + image_info.board_h),
            (0, 255, 0),
            2,
        )

        save_path = "./detected_board.png"
        cv2.imwrite(save_path, drawn_image)
        print(f"已保存检测结果至{save_path}")
    else:
        print("未找到有效的board区域")
