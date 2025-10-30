import yaml
import os


class Config:
    # 可选：定义默认值或允许的字段
    image_path: str = "./img/screenshot.png"

    # 每隔多少秒截图一次
    intervals = 3

    # 隔多少秒之后启动程序
    delay_time = 5

    # 执行一次还是循环执行
    loop = True

    # 跳跃系数，用来决定跳跃距离和按压时间的关系
    ratio: float = 1.0

    # 中间方框最左侧像素点往内偏移一丢丢，排除掉扫描边框影响
    board_x_left_pixel = 8

    # 中间方框最右侧像素点往内偏移一丢丢，排除掉扫描边框影响
    board_x_right_pixel = 8

    # 左上角数字的图标，扫描时候需排除掉，代表从上边框到图标下面的像素距离
    num_icon = 300

    # 左下角返回的图标，扫描时候需排除掉，代表从下边框到图标上面的像素距离
    return_icon = 200

    @classmethod
    def load(cls, filepath="config.yaml"):
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"配置文件 {filepath} 不存在")
        with open(filepath, "r", encoding="utf-8") as f:
            try:
                data = yaml.safe_load(f)
            except yaml.YAMLError as e:
                raise ValueError(f"YAML 解析错误: {e}")

        if data is None:
            data = {}
        for key, value in data.items():
            setattr(cls, key, value)
