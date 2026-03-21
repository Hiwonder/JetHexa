# JetHexa

[English](README.md) | 中文


## 产品概述

### 关于 JetHexa

JetHexa 是一款以 NVIDIA Jetson Nano 为核心计算平台的全功能六足机器人，将实时足式运动控制与先进的计算机视觉及自主导航能力深度融合。基于 ROS（机器人操作系统）构建，JetHexa 远不止是一台会走路的机器人——它是一个面向具身智能前沿研究与教育的开放平台。

六条独立控制的机械腿赋予 JetHexa 出色的运动灵活性：前进、旋转、横走、自适应非平整地形，全程实时响应。头部搭载的云台深度摄像头支持完整的计算机视觉应用体系，从颜色追踪到人体姿态估计，一应俱全。360° 激光雷达模块则赋予了它 SLAM 建图、自主导航和多机编队的核心能力。

无论你是机器人研究人员、AI 工程师，还是资深创客，JetHexa 都提供了一个具备生产级硬件品质和清晰可扩展 ROS 代码架构的研究平台。


### 核心：为严肃研究打造的足式机器人

JetHexa 的硬件架构经过精心设计，能够同时应对高强度运动控制与感知计算的双重挑战。

**NVIDIA Jetson Nano 计算核心**：板载 Jetson Nano 具备在边缘端运行神经网络推理的能力。这意味着人脸检测、手势识别、人体姿态估计、垃圾分类等深度学习模型全部在机器人本地运行，无需依赖云端。

**18自由度六足运动学**：六条腿，每条腿拥有三个自由度（髋节、股节、胫节），共计 18 个独立控制的关节。所有关节由支持位置和速度反馈的大扭矩总线舵机驱动，并通过完整的 URDF 模型集成至 ROS。

**云台深度摄像头**：双轴舵机云台搭载深度（RGB-D）摄像头，安装于机器人正前方，支持三维感知、目标追踪以及视觉反馈驱动的自适应行为。

**360° 激光雷达**：顶部安装的平面激光雷达（YDLidar）提供全方位环境感知，用于 SLAM 建图、避障和多点自主导航。

**IMU 传感器**：板载 MPU6050 惯性测量单元提供实时姿态数据（俯仰/横滚/偏航），支持自平衡行为以及通过 EKF 进行里程计融合。

**OLED 显示屏与 RGB LED**：OLED 屏幕实时显示系统状态信息，RGB LED 为应用运行状态提供直观的视觉反馈。

**离线语音控制**：搭配科大讯飞麦克风阵列的离线语音识别模块，支持唤醒词检测和语音指令控制，无需联网即可使用。


### 软件生态：从底层到顶层，全栈 ROS

JetHexa 完整运行在 ROS 之上（兼容 Kinetic/Melodic/Noetic），具备清晰、模块化的功能包结构，覆盖从底层舵机控制到高层 AI 应用的每一个层次。

**步态控制器（`jethexa_controller`）**：核心运动控制功能包实现了多种行走步态（三角步态、波形步态等），并对外提供标准速度指令接口（`cmd_vel`），可无缝接入 ROS 导航栈。逆运动学引擎根据足端目标位置计算各关节角度。

**SLAM 建图栈（`jethexa_slam`）**：支持多种建图后端——Gmapping（2D）、Cartographer（2D/3D）和 RTAB-Map（带 RGB-D 的 3D 建图）。里程计通过激光里程计（RF2O）与 IMU 数据的 EKF 融合，为足式非平滑运动平台提供稳定的定位输出。

**自主导航（`jethexa_navigation`）**：基于 `move_base` 框架，使用 TEB 局部规划器。支持基于 AMCL 的预建地图定位、多点导航路径规划以及代价地图动态避障。同时支持深度摄像头替代激光雷达的导航模式。

**多机编队（`jethexa_multi`）**：专用功能包，支持多台 JetHexa 同时协同工作，实现同步编队行走和协作导航。

**视觉处理管线（`vision_utils`、`jethexa_interfaces`）**：共享的计算机视觉工具库，提供图像处理基础函数、神经网络推理封装（MobileNetV3、VGG、YOLOv5、MTCNN）以及颜色和轮廓分析工具，被所有视觉应用功能包复用。

**应用层（`jethexa_app`、`jethexa_tutorial`）**：数十个开箱即用的 Python 示例脚本，全面展示 JetHexa 的能力边界——从基础板级控制到 AI 驱动的创意应用。


### 你能做什么

JetHexa 提供了按能力层级分类的丰富教程脚本库：

**板级控制** — 总线舵机位置/速度控制、PWM 舵机控制、蜂鸣器输出、MPU6050 姿态读取、串口通信。

**电子模块应用** — RGB LED 动画、OLED 显示控制、实时电压显示、实时姿态可视化、表情显示、AprilTag 检测与展示、手势识别显示。

**基础运动控制** — 速度控制、三角步态、前进/后退、原地旋转、横向平移、对角行走。

**高级运动控制** — 速度曲线规划、直线精准行走、正方形路径行走、逆运动学驱动机体姿态控制、波形步态、节律运动序列。

**OpenCV 视觉** — 颜色色块检测与追踪、AprilTag 检测与追踪、AR 实景叠加渲染。

**深度学习应用** — 垃圾分类（YOLOv5）、人脸检测（MTCNN）、手部检测与手势识别、表情识别、人体姿态估计、口罩检测、KCF 目标追踪。

**AI 创意玩法** — 手指追踪运动控制、人脸追踪、表情驱动控制、手势控制行走、人体姿态驱动机器人、巡线行走、目标跟随、自平衡站立、踢球对抗。

**语音控制** — 基于科大讯飞麦克风阵列的离线唤醒词检测与语音指令控制。

**SLAM 与导航** — Gmapping 建图、Cartographer 建图、RTAB-Map 三维建图、多点自主导航、多机编队协同控制。


## 官方资源

### 幻尔科技官方

- **官方网站**: [https://www.hiwonder.com/](https://www.hiwonder.com/)
- **产品页面**: [https://www.hiwonder.com/products/jethexa](https://www.hiwonder.com/products/jethexa)
- **官方文档**: [https://docs.hiwonder.com/projects/JetHexa/en/latest/](https://docs.hiwonder.com/projects/JetHexa/en/latest/)
- **技术支持**: support@hiwonder.com


## 快速开始

### 硬件准备

- JetHexa 六足机器人整机
- 12V 电源（电池或 DC 适配器）
- HDMI 显示器、USB 键盘鼠标（初次配置用）
- Wi-Fi 网络（用于 SSH 远程访问和 ROS 通信）
- YDLidar 激光雷达（已随机附带）
- 深度摄像头（已随机附带）
- 科大讯飞麦克风阵列（可选，语音控制用）

### 软件环境搭建

1. 将官方提供的 Jetson Nano 系统镜像烧录至 SD 卡
2. 启动机器人，通过 HDMI 或 Wi-Fi SSH 连接
3. 加载 ROS 工作空间：`source ~/jethexa_ws/devel/setup.bash`
4. 启动基础系统：`roslaunch jethexa_bringup base.launch`
5. 从 `jethexa_tutorial/scripts/` 运行任意教程示例脚本

详细的硬件组装、网络配置和应用教程请参考[官方文档](https://docs.hiwonder.com/projects/JetHexa/en/latest/)。


## 仓库结构

```
JexHexa/
├── jethexa_bringup/          # 系统启动文件与开机脚本
├── jethexa_controller/       # 步态控制器、逆运动学引擎、ROS 接口
│   └── jethexa_controller_interfaces/  # 自定义 ROS 消息与服务定义
├── jethexa_description/      # URDF 机器人模型与 RViz 配置
│   └── meshes/               # 三维可视化 STL 网格文件
├── jethexa_navigation/       # 自主导航（move_base、AMCL、TEB 规划器）
├── jethexa_slam/             # SLAM 配置（Gmapping、Cartographer、RTAB-Map）
├── jethexa_multi/            # 多机编队与协作导航
├── jethexa_peripherals/      # 外设驱动：激光雷达、摄像头、IMU、手柄、OLED
├── jethexa_interfaces/       # 应用层 ROS 服务接口定义
├── jethexa_app/              # 应用心跳机制与生命周期管理工具
├── jethexa_tutorial/         # 教程脚本（板级控制、运动、视觉、AI、SLAM）
│   └── scripts/              # 70+ 开箱即用的 Python 示例
├── jethexa_sdk/              # 硬件通信底层 SDK
├── vision_utils/             # 共享视觉与深度学习工具库
├── xf_mic_asr_offline/       # 科大讯飞离线语音识别控制模块
├── third_party/              # 第三方 ROS 功能包（YDLidar 驱动）
├── ActionSets/               # 预定义动作序列与动作组
└── lab_config/               # 实验室/课堂配置文件
```


## 社区与支持

- **GitHub Issues**: 提交问题反馈和功能建议
- **邮件支持**: support@hiwonder.com
- **文档资料**: 完整教程与开发指南请访问 [docs.hiwonder.com](https://docs.hiwonder.com/projects/JetHexa/en/latest/)


## 许可证

本项目开源，可用于教育和研究目的。

---

**幻尔科技** - 赋能机器人教育创新
