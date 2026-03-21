#!/usr/bin/env python3
# encoding: utf-8
import os
import math
from re import L
import time
import rospy
import threading
import numpy as np
from jethexa_app import Heart
import jethexa_sdk.misc as misc
import jethexa_sdk.pid as pid
import geometry_msgs.msg as geo_msg
import sensor_msgs.msg as sensor_msg
from jethexa_controller import client
from std_srvs.srv import Empty, Trigger, TriggerRequest, TriggerResponse
from std_srvs.srv import SetBool, SetBoolRequest, SetBoolResponse
from jethexa_controller_interfaces.srv import SetInt64, SetInt64Request, SetInt64Response
from jethexa_controller_interfaces.srv import SetFloat64List, SetFloat64ListRequest, SetFloat64ListResponse

MAX_SCAN_ANGLE = 360 # 激光的扫描角度,去掉总是被遮挡的部分degree

class LidarController:
    def __init__(self, name):
        rospy.init_node(name, anonymous=True)
        self.name = name
        self.running_mode = 0
        self.threshold = 0.4 # meters
        self.scan_angle = math.radians(90)  # radians
        self.speed = 0.08
        self.last_act = 0
        self.timestamp = 0
        self.pid_yaw = pid.PID(0.8, 0, 0.05)
        self.pid_dist = pid.PID(0.6, 0, 0.05)
        self.lock = threading.RLock()
        self.lidar_sub = None
        self.jethexa = client.Client(self)
        self.lidar_type = ""
        self.start_scan = self.__empty
        self.stop_scan = self.__empty

        if "LIDAR_TYPE" in os.environ:
            self.lidar_type = os.environ["LIDAR_TYPE"]
            if "YDLIDAR" in self.lidar_type:
                rospy.wait_for_service("/stop_scan")
                rospy.wait_for_service("/start_scan")
                self.stop_scan = rospy.ServiceProxy("/stop_scan", Empty);
                self.start_scan = rospy.ServiceProxy("/start_scan", Empty);
                self.stop_scan()

        self.enter_srv = rospy.Service(self.name + "/enter", Trigger, self.enter_srv_callback)
        self.exit_srv = rospy.Service(self.name + "/exit", Trigger, self.exit_srv_callback)
        self.set_running_srv = rospy.Service(self.name + "/set_running", SetInt64, self.set_running_srv_callback)
        self.set_parameters_srv = rospy.Service(self.name + "/set_parameters", SetFloat64List, self.set_parameters_srv_callback)
        self.heart = Heart(self.name + "/heartbeat", 5, lambda _: self.exit_srv_callback(None))
        # self.client_pub.publish(geo_msg.Twist())

    def __empty(self):
        pass

    def reset_value(self):
        self.running_mode = 0
        self.threshold = 0.4
        self.speed = 0.08
        self.last_act = 0
        self.timestamp = 0
        self.scan_angle = math.radians(90)
        self.pid_yaw.clear()
        self.pid_dist.clear()
        try:
            if self.lidar_sub is not None:
                self.lidar_sub.unregister()
        except Exception as e:
            rospy.logerr(str(e))

    # 进入玩法
    def enter_srv_callback(self, _):
        rospy.loginfo("lidar enter")
        self.reset_value()
        self.start_scan()
        self.lidar_sub = rospy.Subscriber('scan', sensor_msg.LaserScan, self.lidar_callback) 
        return TriggerResponse(success=True)
    
    # 退出玩法
    def exit_srv_callback(self, _):
        rospy.loginfo('lidar exit')
        self.stop_scan()
        self.reset_value()
        self.jethexa.traveling(gait=-2)
        return TriggerResponse(success=True)

    # 设置运行模式
    def set_running_srv_callback(self, req: SetInt64Request):
        rsp =SetInt64Response(success=True)
        new_running_mode = req.data
        rospy.loginfo("set_running " + str(new_running_mode))
        if not 0 <= new_running_mode <= 3:
            rsp.success = False
            rsp.message = "Invalid running mode {}".format(new_running_mode)
        else:
            with self.lock:
                self.running_mode = new_running_mode
                if self.running_mode == 0:
                    self.jethexa.traveling(gait=-2)
        self.jethexa.cmd_vel_pub.publish(geo_msg.Twist())
        return rsp

    # 设置运行参数
    def set_parameters_srv_callback(self, req: SetFloat64ListRequest):
        rsp = SetFloat64ListResponse(success=True)
        new_parameters = req.data
        new_threshold, new_scan_angle, new_speed = new_parameters
        rospy.loginfo("n_t:{:2f}, n_a:{:2f}, n_s:{:2f}".format(new_threshold, new_scan_angle, new_speed))
        if not 0.3 <= new_threshold <= 1.5:
            rsp.success = False
            rsp.message = "New threshold ({:.2f}) is out of range (0.3 ~ 1.5)".format(new_threshold)
            return rsp
        """
        if not 0 <= new_scan_angle <= 90:
            rsp.success = False
            rsp.message = "New scan angle ({:.2f}) is out of range (0 ~ 90)"
            return rsp
        """
        if not new_speed > 0:
            rsp.success = False
            rsp.message = "Invalid speed"
            return rsp

        with self.lock:
            self.threshold = new_threshold
            #self.scan_angle = math.radians(new_scan_angle)
            self.speed = new_speed
        
        return rsp
    

    def lidar_callback(self, lidar_data:sensor_msg.LaserScan):
        ranges = list(lidar_data.ranges)
        ranges = list(9999 if r < 0.15 else r for r in ranges) # 小于15cm当作无限远
        twist = geo_msg.Twist()
        with self.lock:
            angle = self.scan_angle / 2
            # # 避障
            if self.running_mode == 1 and self.timestamp <= time.time():
                angle_index = int(angle / lidar_data.angle_increment + 0.50)
                if "YDLIDAR" not in self.lidar_type:
                    left_ranges = ranges[:angle_index]
                    right_ranges = ranges[-angle_index - 1:]
                    min_index_left = np.argmin(np.array(left_ranges))
                    min_index_right = np.argmin(np.array(right_ranges))
                else:
                    left_ranges = ranges[int(len(lidar_data.ranges) / 2):][:angle_index]
                    right_ranges = ranges[:int(len(lidar_data.ranges) / 2)][::-1][:angle_index]
                    min_index_left = np.argmin(np.array(left_ranges))
                    min_index_right = np.argmin(np.array(right_ranges))
                    #print(right_ranges[min_index_right], min_index_right * lidar_data.angle_increment)
                    #print(left_ranges[min_index_left], min_index_left * lidar_data.angle_increment)

                min_dist_left = left_ranges[min_index_left]
                min_dist_right =  right_ranges[min_index_right]

                if min_dist_left <= self.threshold and min_dist_right > self.threshold: # 左侧有障碍
                    twist.linear.x = self.speed / 6
                    max_angle = math.radians(90)
                    w = self.speed * 3
                    twist.angular.z = -w
                    self.jethexa.cmd_vel_pub.publish(twist)
                    self.timestamp = time.time() + (max_angle / w) * 0.5

                elif min_dist_right < self.threshold: # 右侧有障碍
                    twist.linear.x = self.speed / 6
                    max_angle = math.radians(90)
                    w = self.speed * 3
                    twist.angular.z = w
                    self.jethexa.cmd_vel_pub.publish(twist)
                    self.timestamp = time.time() + (max_angle / w) * 0.5

                else: # 没有障碍
                    self.last_act = 0
                    twist.linear.x = self.speed
                    self.jethexa.cmd_vel_pub.publish(twist)

            # 追踪
            elif self.running_mode == 2:
                if "YDLIDAR" not in self.lidar_type:
                    start_index = int(angle / lidar_data.angle_increment + 0.50)
                    start_angle = lidar_data.angle_min + angle
                    ranges = ranges[start_index:-start_index]
                    min_index = np.argmin(np.array(ranges)) # 找出距离最小值
                    dist = ranges[min_index]
                    angle = lidar_data.angle_min + lidar_data.angle_increment * min_index # 计算最小值对应的角度
                    angle = angle - math.pi if angle > 0 else math.pi + angle
                else:
                    start_index = int(angle / lidar_data.angle_increment + 0.50)
                    start_angle = lidar_data.angle_min + angle
                    ranges = ranges[start_index:-start_index] 
                    min_index = np.argmin(np.array(ranges)) # 找出距离最小值
                    dist = ranges[min_index]
                    angle = start_angle + lidar_data.angle_increment * min_index # 计算最小值对应的角度

                if (dist < self.threshold or dist < 0.5) and abs(0.35 - dist) > 0.04:
                    self.pid_dist.update(0.35 - dist)
                    twist.linear.x = misc.set_range(self.pid_dist.output, -self.speed * 0.7, self.speed * 0.7)
                else:
                    self.pid_dist.clear()

                if dist < self.threshold and abs(math.degrees(angle)) > 5: # 控制左右
                    self.pid_yaw.update(-angle)
                    if twist.linear.x != 0:
                        twist.angular.z = misc.set_range(self.pid_yaw.output, -0.25, 0.25)
                    else:
                        twist.linear.x = misc.set_range(self.pid_dist.output, -self.speed * 6, self.speed * 6)
                else:
                    self.pid_yaw.clear()

                self.jethexa.cmd_vel_pub.publish(twist)

            # 追踪旋转, 报警
            elif self.running_mode == 3:
                # 拼合距离数据, 从右半侧逆时针到左半侧
                min_index = np.argmin(np.array(ranges)) # 找出距离最小值
                dist = ranges[min_index]
                angle = lidar_data.angle_min + lidar_data.angle_increment * min_index # 计算最小值对应的角度
                if "YDLIDAR" not in self.lidar_type:
                    angle = angle - math.pi if angle > 0 else math.pi + angle

                #print(dist, math.degrees(angle))
                z = 0
                if dist < self.threshold and abs(math.degrees(angle)) > 5: # 控制左右
                    self.pid_yaw.update(-angle)
                    z = misc.set_range(self.pid_yaw.output, -self.speed * 6, self.speed * 6)
                else:
                    z = 0
                    self.pid_yaw.clear()
                self.jethexa.cmd_vel(0, 0, z)


if __name__ == "__main__":
    node = LidarController('lidar_app')
    try:
        rospy.spin()
    except Exception as e:
        rospy.logerr(str(e))
