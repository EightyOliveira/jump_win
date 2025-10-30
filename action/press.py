import pyautogui
import random
import time


class Action:
    def __init__(self, distance: float, ratio: float = 1, max_offset_x: int = 100, max_offset_y: int = 100) -> None:
        # 屏幕中心作为基础点击点
        screen_width, screen_height = pyautogui.size()
        self._swipe_x1 = screen_width // 2
        self._swipe_y1 = screen_height // 2

        # 实际控制跳跃时间和距离正比例系数，跳过头了调小
        self.ratio = ratio

        self.distance = distance

        # 最大偏移范围
        self._max_offset_x = max_offset_x
        self._max_offset_y = max_offset_y

    def jump(
        self,
    ) -> float:
        press_time_ms = self.distance * self.ratio
        press_time_ms = max(press_time_ms, 200)
        press_time_sec = press_time_ms / 1000.0
        # print(f"按压时长{press_time_sec}")
        # 生成随机偏移（使用实例属性）
        offset_x = random.randint(-self._max_offset_x, self._max_offset_x)
        offset_y = random.randint(-self._max_offset_y, self._max_offset_y)

        # 计算目标点击位置
        target_x = self._swipe_x1 + offset_x
        target_y = self._swipe_y1 + offset_y

        # 执行操作
        pyautogui.moveTo(target_x, target_y, duration=0.2)
        pyautogui.mouseDown()
        time.sleep(press_time_sec)
        pyautogui.mouseUp()

        print("跳跃操作完成！\n")
        return press_time_ms
