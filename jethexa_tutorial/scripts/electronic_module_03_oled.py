#!/usr/bin/env python3
# oled_helloworld.py 实现oled屏幕显示hellowolrd

import time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import Adafruit_SSD1306


if __name__ == "__main__":
    # 初始化OLED和相关的资源
    screen = Adafruit_SSD1306.SSD1306_128_32(rst=None, i2c_bus=1, gpio=1, i2c_address=0x3C)
    screen.begin() # 启动屏幕

    # 实现功能用到的变量资源
    # font = ImageFont.load_default() # 加载默认字体
    # 加载 ttf 字体
    font_1 = ImageFont.truetype('/home/hiwonder/jethexa/src/jethexa_tutorial/misc/wqy-MicroHei.ttf', 22)

    screen.image(Image.fromarray(np.zeros((32, 128), np.uint8)).convert('1')) # 建立 0 缓存
    screen.display() # 显示 0 缓存， 就是清空画面

    buf = Image.new('1', (screen.width, screen.height)) # 建立一个 Image 对象用来画图
    draw = ImageDraw.Draw(buf) # 建立画布
    try:
        while True:
            draw.rectangle((0, 0, screen.width, screen.height), outline=0, fill=0) # 填充一个黑色框, 就是将缓存全部清空为黑色
            draw.text((1, 5),   "Hello World!", font=font_1, fill=255) # 画布上画出 Hello World
            screen.image(buf) # 将我们的图写入缓存
            screen.display() # 将缓存写入屏幕
            time.sleep(1)
            draw.rectangle((0, 0, screen.width, screen.height), outline=0, fill=0) # 清空
            draw.text((12, 5),   "你好 世界!", font=font_1, fill=255) # 画中文
            screen.image(buf) # 将图写入缓存
            screen.display() # 将缓存写入屏幕
            time.sleep(1)
    except Exception as e:
        print(e)

