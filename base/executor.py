import math

from base.detector import DetectPosition


class Executor:

    def exec_detector(self, detect: DetectPosition) -> None:
        self._chess_pos = detect.find_chess_pos()
        self._target_pos = detect.find_target_pos()
        print(f"棋子坐标:{self._chess_pos},终点位置:{self._target_pos}")

    def cal_dist(self):
        return math.dist(self._chess_pos, self._target_pos)
