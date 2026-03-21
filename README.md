# JetHexa

English | [中文](README_cn.md)


## Product Overview

### About JetHexa

JetHexa is a full-featured hexapod robot powered by the NVIDIA Jetson Nano, combining real-time legged locomotion with advanced computer vision and autonomous navigation. Built on ROS (Robot Operating System), JetHexa goes far beyond a typical walking robot — it is an open research and education platform designed for those who want to explore the frontier of embodied AI.

Six independently controlled legs give JetHexa remarkable mobility: it walks, rotates, sidesteps, and adapts to uneven terrain in real time. Mounted on a head with pan-tilt servos is a depth camera, enabling a full suite of computer vision applications — from color tracking to human pose estimation. A 360° LiDAR module enables simultaneous localization and mapping (SLAM), autonomous navigation, and multi-robot formation control.

Whether you're a robotics researcher, an AI engineer, or an advanced maker, JetHexa provides a production-quality hardware platform with a clean, extensible ROS codebase to build on.


### The Core: A Legged Robot Built for Serious Research

JetHexa's hardware architecture is engineered to handle the demands of both locomotion and perception simultaneously.

**NVIDIA Jetson Nano Compute**: The onboard computer is a Jetson Nano — capable of running neural network inference at the edge. This means deep learning models for face detection, hand gesture recognition, human pose estimation, waste classification, and more all run directly on the robot without relying on a cloud backend.

**18-DOF Hexapod Kinematics**: Six legs, each with three degrees of freedom (coxa, femur, tibia), give JetHexa a total of 18 independently controlled joints. All joints are driven by high-torque bus servos with position and velocity feedback, fully described in URDF for ROS integration.

**Pan-Tilt Head with Depth Camera**: A two-axis servo head carries a depth (RGB-D) camera at the front of the robot, enabling 3D perception, object tracking, and visual feedback for reactive behaviors.

**360° LiDAR**: A planar LiDAR scanner (YDLidar) mounted on top provides full 360° environmental sensing for SLAM, obstacle avoidance, and multi-point autonomous navigation.

**IMU Sensor**: An onboard MPU6050 IMU provides attitude (pitch/roll/yaw) data, enabling self-balancing behaviors and odometry fusion via EKF.

**OLED Display & RGB LED**: Real-time status information is shown on an onboard OLED display, with RGB LEDs providing visual feedback for application states.

**Offline Voice Control**: An iFlytek microphone array with offline ASR enables wake-word detection and voice command control without internet dependency.


### The Software Stack: ROS All the Way Down

JetHexa runs entirely on ROS (Kinetic/Melodic/Noetic compatible), with a clean, modular package structure covering every layer from low-level servo control to high-level AI applications.

**Gait Controller (`jethexa_controller`)**: The core locomotion package implements multiple walking gaits (tripod gait, wave gait, etc.) and exposes a velocity command interface (`cmd_vel`) for seamless integration with the ROS navigation stack. An inverse kinematics engine computes per-leg joint angles from foot position targets.

**SLAM Stack (`jethexa_slam`)**: Supports multiple mapping backends — Gmapping (2D), Cartographer (2D/3D), and RTAB-Map (3D with RGB-D). Odometry is fused from laser scan-based estimates (RF2O) and IMU data using an Extended Kalman Filter (EKF), giving stable localization even on legged platforms with non-smooth motion.

**Autonomous Navigation (`jethexa_navigation`)**: Built on `move_base` with TEB local planner. Supports AMCL-based localization on a pre-built map, multi-point waypoint navigation, and costmap-based obstacle avoidance. A depth camera mode is also supported as an alternative to LiDAR.

**Multi-Robot Formation (`jethexa_multi`)**: A dedicated package for coordinating multiple JetHexa robots simultaneously, supporting synchronized formation walking and collaborative navigation.

**Vision Pipeline (`vision_utils`, `jethexa_interfaces`)**: A shared computer vision utility library provides image processing primitives, neural network inference wrappers (MobileNetV3, VGG, YOLOv5, MTCNN), and color/contour analysis tools used across all vision-based applications.

**Application Layer (`jethexa_app`, `jethexa_tutorial`)**: Dozens of ready-to-run Python scripts demonstrate the full breadth of JetHexa's capabilities — from basic board control to AI-driven creative applications.


### What You Can Build

JetHexa ships with a rich library of tutorial scripts organized by capability tier:

**Board-Level Control** — Bus servo position/speed control, PWM servo control, buzzer output, IMU attitude reading, serial port communication.

**Electronic Module Applications** — RGB LED animations, OLED display control, voltage display, real-time posture visualization, facial expression display, AprilTag detection and display, hand gesture recognition.

**Simple Locomotion** — Speed control, tripod gait, forward/backward, rotation, lateral movement, diagonal walking.

**Advanced Locomotion** — Velocity curves, straight-line precision walking, square path walking, inverse kinematics-driven body posture, wave gait, rhythmic motion sequences.

**OpenCV Vision** — Color blob detection and tracking, AprilTag detection and tracking, AR overlay rendering.

**Deep Learning Applications** — Waste classification (YOLOv5), face detection (MTCNN), hand detection and gesture recognition, facial expression recognition, human pose estimation, face mask detection, KCF object tracking.

**AI Creative Applications** — Finger tracking locomotion control, face tracking, expression-driven control, hand gesture walking control, human pose-driven robot control, line following, target following, self-balancing, ball kicking.

**Voice Control** — Offline wake-word detection and ASR-based command control using the iFlytek microphone array.

**SLAM & Navigation** — Gmapping SLAM, Cartographer SLAM, RTAB-Map 3D mapping, autonomous multi-point navigation, multi-robot formation control.


## Official Resources

### Official Hiwonder

- **Official Website**: [https://www.hiwonder.com/](https://www.hiwonder.com/)
- **Product Page**: [https://www.hiwonder.com/products/jethexa](https://www.hiwonder.com/products/jethexa)
- **Official Documentation**: [https://docs.hiwonder.com/projects/JetHexa/en/latest/](https://docs.hiwonder.com/projects/JetHexa/en/latest/)
- **Technical Support**: support@hiwonder.com


## Getting Started

### Hardware Requirements

- JetHexa hexapod robot
- 12V power supply (battery or DC adapter)
- HDMI monitor, USB keyboard/mouse (for initial setup)
- Wi-Fi network (for SSH access and ROS communication)
- YDLidar sensor (included)
- Depth camera (included)
- iFlytek microphone array (optional, for voice control)

### Software Setup

1. Flash the provided Jetson Nano system image to an SD card
2. Boot the robot and connect via HDMI or SSH over Wi-Fi
3. Source the ROS workspace: `source ~/jethexa_ws/devel/setup.bash`
4. Launch the base system: `roslaunch jethexa_bringup base.launch`
5. Run any tutorial script from `jethexa_tutorial/scripts/`

Refer to the [official documentation](https://docs.hiwonder.com/projects/JetHexa/en/latest/) for detailed hardware assembly, network configuration, and application tutorials.


## Repository Structure

```
JexHexa/
├── jethexa_bringup/          # System launch files and startup scripts
├── jethexa_controller/       # Gait controller, IK engine, ROS interfaces
│   └── jethexa_controller_interfaces/  # Custom ROS messages and services
├── jethexa_description/      # URDF robot model and RViz configurations
│   └── meshes/               # STL mesh files for visualization
├── jethexa_navigation/       # Autonomous navigation (move_base, AMCL, TEB)
├── jethexa_slam/             # SLAM configurations (Gmapping, Cartographer, RTAB-Map)
├── jethexa_multi/            # Multi-robot formation and navigation
├── jethexa_peripherals/      # Drivers: LiDAR, camera, IMU, joystick, OLED
├── jethexa_interfaces/       # Application-level ROS service definitions
├── jethexa_app/              # Application heartbeat and lifecycle utilities
├── jethexa_tutorial/         # Tutorial scripts (board, locomotion, vision, AI, SLAM)
│   └── scripts/              # 70+ ready-to-run Python examples
├── jethexa_sdk/              # Low-level SDK for hardware communication
├── vision_utils/             # Shared CV and deep learning utility library
├── xf_mic_asr_offline/       # iFlytek offline ASR voice control module
├── third_party/              # Third-party ROS packages (YDLidar driver)
├── ActionSets/               # Predefined motion sequences and action groups
└── lab_config/               # Lab/classroom configuration files
```


## Community & Support

- **GitHub Issues**: Report bugs and request features
- **Email Support**: support@hiwonder.com
- **Documentation**: Comprehensive guides and tutorials at [docs.hiwonder.com](https://docs.hiwonder.com/projects/JetHexa/en/latest/)


## License

This project is open-source and available for educational and research purposes.

---

**Hiwonder** - Empowering Innovation in Robotics Education
