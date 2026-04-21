#!/bin/bash
set -e

echo "#-------------------------#"
echo " Beginning Install Process"
echo "#-------------------------#"

echo ""

echo "#-------------------------#"
echo "   Installing ROS2 Jazzy  "
echo "#-------------------------#"

echo ">> Step 1: Setup Locale"

locale  # check for UTF-8

sudo apt update && sudo apt install -y locales
sudo locale-gen en_US en_US.UTF-8
sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
export LANG=en_US.UTF-8

locale  # verify settings

echo ">> Step 2: Enable Required Repositories"

sudo apt install -y software-properties-common
sudo add-apt-repository -y universe

# install curl
sudo apt update && sudo apt install curl -y

echo ">> Step 3: Download ros-apt-source package for provided keys"

export ROS_APT_SOURCE_VERSION=$(curl -s https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | grep -F "tag_name" | awk -F'"' '{print $4}')
curl -L -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.$(. /etc/os-release && echo ${UBUNTU_CODENAME:-${VERSION_CODENAME}})_all.deb"
sudo dpkg -i /tmp/ros2-apt-source.deb

echo ">> Step 4: Install ROS 2"

sudo apt update
sudo apt upgrade -y

sudo apt install -y ros-jazzy-desktop

echo ">> Step 5: Install rosdep"

sudo apt-get install -y python3-rosdep
if [ ! -f /etc/ros/rosdep/sources.list.d/20-default.list ]; then
    sudo rosdep init
fi
rosdep update

echo ">> Step 6: Configure ~/.bashrc"

source /opt/ros/jazzy/setup.bash
grep -qxF 'source /opt/ros/jazzy/setup.bash' ~/.bashrc || echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc

echo ">> Step 6: Install colcon"
sudo apt install -y python3-colcon-common-extensions

echo ""
echo "#-------------------------#"
echo "#     Installing Rust     "
echo "#-------------------------#"

curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y

echo ""
echo "#-------------------------#"
echo "#      Installing JJ      "
echo "#-------------------------#"

# To install the latest release
cargo install --locked --bin jj jj-cli

grep -qxF 'source <(COMPLETE=bash jj)' ~/.bashrc || echo "source <(COMPLETE=bash jj)" >> ~/.bashrc

echo ""
echo "#-------------------------#"
echo "#     Installing tmux     "
echo "#-------------------------#"

echo ">> Step 1: Install tmux"

sudo apt update && sudo apt install -y tmux

echo ">> Step 2: Install TPM"

sudo apt install -y git

if [ ! -d "$HOME/.tmux/plugins/tpm" ]; then
    git clone https://github.com/tmux-plugins/tpm ~/.tmux/plugins/tpm
fi

echo ">> Step 3: Write tmux config"

echo ">> Step 3: Write tmux config"

# Create the config file
cat <<EOT > ~/.tmux.conf
set -g default-terminal "screen-256color"

set -g base-index 1 # start windows numbering at 1

set -g history-limit 10000

# --- Plugins ---
set -g @plugin 'tmux-plugins/tpm'
set -g @plugin 'tmux-plugins/tmux-sensible'
set -g @plugin 'tmux-plugins/tmux-resurrect'
set -g @plugin 'tmux-plugins/tmux-continuum'

set -g @continuum-restore 'on'
set -g @continuum-save-interval '5'

# Initialize TMUX plugin manager (keep this line at the very bottom)
run '~/.tmux/plugins/tpm/tpm'
EOT

echo ""
echo "#-------------------------#"
echo "# Installation Successful  "
echo "#-------------------------#"