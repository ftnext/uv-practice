FROM astral/uv:0.11-python3.14-trixie

RUN <<EOF
apt-get update
apt-get install -y --no-install-recommends \
    git \
    sudo
apt-get clean
rm -rf /var/lib/apt/lists/*
EOF

RUN <<EOF
useradd -ms /bin/bash vscode
usermod -aG sudo vscode
echo "vscode ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/vscode
chmod 0440 /etc/sudoers.d/vscode
EOF

USER vscode
WORKDIR /workspace

ENV DEVCONTAINER=true
ENV UV_LINK_MODE=copy UV_COMPILE_BYTECODE=1
ENV UV_CACHE_DIR=/home/vscode/.cache/uv
RUN mkdir -p $UV_CACHE_DIR

CMD ["bash"]
