from abc import ABC, abstractmethod


class DetectPosition(ABC):

    @abstractmethod
    def find_chess_pos(self) -> tuple[int, int]:
        """返回棋子坐标 (x, y)"""
        pass

    @abstractmethod
    def find_target_pos(self) -> tuple[int, int]:
        """返回目标落点坐标 (x, y)"""
        pass
