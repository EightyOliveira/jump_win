import sys
import time
from PIL import ImageGrab
from base.executor import Executor
from base.image_info import ImageInfo
from config import Config
from detect.scan_detector import ScanPositionDetector
from action.press import Action


def screenshot_loop(image_path):
    """
    每隔 interval 秒截取全屏，并覆盖保存为 output_path。
    """
    try:
        screenshot = ImageGrab.grab()
        screenshot.save(image_path)
        print(f"更新截图: {image_path} | 时间: {time.strftime('%H:%M:%S')}")
    except KeyboardInterrupt:
        print("\n截图已停止。")


def run():
    screenshot_loop(Config.image_path)
    image_info = ImageInfo(Config.image_path)
    detector = ScanPositionDetector(image_info)
    executor = Executor()
    executor.exec_detector(detector)
    dist = executor.cal_dist()
    Action(dist, Config.ratio).jump()


if __name__ == "__main__":
    Config.load()
    print(f"{Config.delay_time} 秒后开始截图...")
    time.sleep(Config.delay_time)
    try:
        if Config.loop:
            while True:
                run()
                time.sleep(Config.intervals)
        else:
            run()
    except KeyboardInterrupt:
        sys.exit(1)
        print("\n程序终止")
