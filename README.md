## 介绍
本项目为微信小游戏跳一跳通过 Python 脚本自动运行(仅限Windows下)。


## 快速开始

```bash
git clone https://github.com/EightyOliveira/jump_win.git
cd jump_win
uv venv
.venv\Scripts\activate
uv sync
```
调节config.yml参数适应自己电脑
```bash
uv run main.py
```
5s内打开微信版跳一跳，并且最大化


## 原理说明

1 程序运行5s后，每隔2s进行一个window全屏截图
2 通过从左往右扫描棋子的像素(100,55,55)，经过推算得到棋子底座中点距离。  
3 将图片进行灰度图像和高斯模糊化之后，检测出边缘轮廓后。由于下一个格子一定是在右上方，所有从上至下扫描图片就能找到下一个物块的起始点，然后再往下探，就能得到终点位置的对角线距离，最后除以2，即目标点坐标。
4 调节系数计算按压时间
5 循环往复



