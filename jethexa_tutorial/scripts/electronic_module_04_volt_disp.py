#!/usr/bin/env python3
# 实现oled屏幕显示舵机电压, 及位置

import argparse
import rospy
import sys
import time
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import Adafruit_SSD1306
import time
from jethexa_sdk import serial_servo


if __name__ == "__main__":
    argv = rospy.myargv(argv=sys.argv)
    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument('servo_id',  metavar="SERVO ID", nargs='?', type=int, help="舵机 ID", default=1) # 添加舵机 id 参数
    argv = parser.parse_args(argv[1:]) # 解析输入参数

    servo_id = argv.servo_id if type(argv.servo_id) is int else argv.servo_id[0]
    assert(servo_id > 0)

    # 初始化OLED和相关的资源
    screen = Adafruit_SSD1306.SSD1306_128_32(rst=None, i2c_bus=1, gpio=1, i2c_address=0x3C)
    screen.begin() # 启动屏幕

    # 实现功能用到的变量资源
    # font = ImageFont.load_default() # 加载默认字体
    # 加载 ttf 字体
    font_1 = ImageFont.truetype('/home/hiwonder/jethexa/src/jethexa_tutorial/misc/wqy-MicroHei.ttf', 16)

    screen.image(Image.fromarray(np.zeros((32, 128), np.uint8)).convert('1')) # 建立 0 缓存
    screen.display() # 显示 0 缓存， 就是清空画面

    buf = Image.new('1', (screen.width, screen.height)) # 建立一个 Image 对象用来画图
    draw = ImageDraw.Draw(buf) # 建立画布

    serial_servo.load_or_unload_write(servo_id, 0) # servo_id 号舵机卸力, 我们可以扭动3号舵机测试位置显示是否变化

    try:
        while True:
            volt_str = "电压: {:0.2f} v".format(serial_servo.read_vin(servo_id) / 1000.0) # 读取 servo_id 号舵机的当前供电电压
            position_str = "位置: %d" % serial_servo.read_pos(servo_id)  # 读取 serov_id 号舵机的位置

            draw.rectangle((0, 0, screen.width, screen.height), outline=0, fill=0) # 填充一个黑色框, 就是将缓存全部清空为黑色
            draw.text((1, 0), volt_str, font=font_1, fill=255) # 画布上画出 Hello World
            draw.text((1, 15), position_str, font=font_1, fill=255) # 画布上画出 Hello World
            screen.image(buf) # 将我们的图写入缓存
            screen.display()
            time.sleep(0.2)

    except Exception as e:
        print(e)




