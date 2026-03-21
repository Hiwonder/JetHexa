#!/usr/bin/python3

import math
import threading
import rospy
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import sensor_msgs.msg
import Adafruit_SSD1306
from scipy.spatial.transform import Rotation as R


class PostureNode:
    def __init__(self, name):
        self.screen = Adafruit_SSD1306.SSD1306_128_32(rst=None, i2c_bus=1, gpio=1, i2c_address=0x3C)
        self.screen.begin() # 启动屏幕

        # self.font = ImageFont.truetype('/home/hiwonder/jethexa/src/jethexa_tutorial/misc/wqy-MicroHei.ttf', 8)
        self.font = ImageFont.load_default() # 加载字体

        self.screen.image(Image.fromarray(np.zeros((32, 128), np.uint8)).convert('1')) # 建立 0 缓存
        self.screen.display() # 显示 0 缓存， 就是清空画面

        self.disp_buf = Image.new('1', (self.screen.width, self.screen.height)) # 建立一个 Image 对象用来画图
        self.draw = ImageDraw.Draw(self.disp_buf) # 建立画布

        rospy.init_node(name)
        self.lock = threading.Lock()

        self.rotate = (0, 0, 0)

        # 订阅 imu 话题
        self.imu_sub = rospy.Subscriber("/imu/filtered", sensor_msgs.msg.Imu, self.imu_callback, queue_size=2)
        self.timer = rospy.Timer(rospy.Duration(0.1), self.update_oled)

    
    def update_oled(self, _):
        string = []
        with self.lock:
            string.append("PITCH:{:>.2f}".format(self.rotate[0]))
            string.append("ROLL:{:.2f}".format(self.rotate[1]))
            string.append("YAW:{:.2f}".format(self.rotate[2]))

        self.draw.rectangle((0, 0, self.screen.width, self.screen.height), outline=0, fill=0) # 填充一个黑色框, 就是将缓存全部清空为黑色
        self.draw.text((1, 0), string[0], font=self.font, fill=255) 
        self.draw.text((1, 11), string[1], font=self.font, fill=255) 
        self.draw.text((1, 22), string[2], font=self.font, fill=255)

        # 画出水平线
        r = R.from_euler('xyz', (0, 0, self.rotate[0]), degrees=True) # 用滚转角计算水平线线旋转后的坐标
        ((x2, y2, _), ) = r.apply([(25, 0, 0),])
        self.draw.line(((111 - x2, 16 - y2), (111 + x2, 16 + y2)), fill=255, width=3)

        # 画出竖直线
        line_len = (90 - abs(self.rotate[1])) / 90 * 34 / 2  # 按角度占90度的比例 计算竖直线的长度 
        self.draw.line(((106, 16 - line_len), (106, 16 + line_len)), fill=255, width=2)


        self.screen.image(self.disp_buf) # 将我们的图写入缓存
        self.screen.display()
        
    def imu_callback(self, imu_msg):
        try:
            q = imu_msg.orientation
            r = R.from_quat((q.x, q.y, q.z, q.w))
            self.rotate = r.as_euler('xyz', degrees=True)

        except Exception as e:
            rospy.logerr(str(e))


def main():
    try:
        posture_node = PostureNode('posture_disp')
        rospy.spin()
    except Exception as e:
        rospy.logerr(str(e))

if __name__ == '__main__':
    main()
