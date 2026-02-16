FROM ros:humble-ros-base

WORKDIR /baymax_ws

RUN apt-get update && apt-get install -y \
    python3-colcon-common-extensions \
    python3-setuptools \
    python3-pip \
    python3-ament-package \
    git \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p src
COPY ./baymax_care_companion src/baymax_care_companion

RUN /bin/bash -lc "source /opt/ros/humble/setup.bash && colcon build --symlink-install"

# Auto-source ROS + workspace for EVERY interactive shell
RUN echo "source /opt/ros/humble/setup.bash" >> /root/.bashrc && \
    echo "source /baymax_ws/install/setup.bash" >> /root/.bashrc && \
    echo "echo '🤖 Baymax Care Companion ready. Type: ros2 launch baymax_care_companion baymax_pipeline.launch.py'" >> /root/.bashrc

CMD ["/bin/bash"]
