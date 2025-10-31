import cv2
from base.image_info import ImageInfo


image_path = "./img/screenshot.png"
image_info = ImageInfo(image_path)

edges_image = image_info.edges
assert edges_image is not None, "边缘图像未生成"
height, width = edges_image.shape[:2]

# 初始化目标顶部点
top_x = 0
top_y = height

# 限制范围，扫得更快
roi_x_start = image_info.board_x + 8
roi_x_end = image_info.board_x + image_info.board_w - 8
roi_y_start = 300
roi_y_end = height - 200


# print(f"roi_x_start: {roi_x_start}")
# print(f"roi_x_end: {roi_x_end}")
# print(f"roi_y_start: {roi_y_start}")
# print(f"roi_y_end: {roi_y_end}")
for y in range(roi_y_start, roi_y_end):
    for x in range(roi_x_start, roi_x_end):
        if edges_image[y, x] == 255:
            if y < top_y:
                top_y = y
                top_x = x
# (1500,600)
# print((top_x, top_y))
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
res = (top_x, center_y)


drawn_image = image_info.image.copy()


cv2.line(drawn_image, (0, top_y), (2560, top_y), (0, 0, 255), 2)
cv2.line(drawn_image, (0, bottom_y), (2560, bottom_y), (0, 0, 255), 2)

# 可以选择性地在图像上标出中心点
cv2.circle(drawn_image, (top_x, center_y), 10, (255, 0, 0), -1)  # 中心点用蓝色圆圈标注

save_path = "./image_with_target_pos.png"
cv2.imwrite(save_path, drawn_image)
print(f"已保存检测结果至{save_path}")
