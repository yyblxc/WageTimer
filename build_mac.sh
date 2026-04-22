#!/usr/bin/env bash
# 必须在 macOS 上运行（不可在 Windows 上交叉编译）。
# 若无苹果电脑：把仓库推到 GitHub，在 Actions 里运行「Build macOS binary」，下载产物 zip。
# 用法：chmod +x build_mac.sh && ./build_mac.sh
set -euo pipefail
cd "$(dirname "$0")"

if [[ "$(uname -s)" != "Darwin" ]]; then
  echo "错误：请在苹果电脑（macOS）上执行本脚本。"
  exit 1
fi

echo "Installing PyInstaller..."
python3 -m pip install -q "pyinstaller>=6.0"

echo "Building single-file app from WageTimer_mac.spec..."
python3 -m PyInstaller --noconfirm --clean WageTimer_mac.spec

chmod +x "dist/WageTimer" 2>/dev/null || true

echo ""
echo "完成: dist/WageTimer"
echo "可将该文件压缩后发给其他 Mac；对方解压后可在终端执行: ./WageTimer"
echo "或在访达中右键 → 打开（首次若被拦截，需在 系统设置 → 隐私与安全性 中允许）。"
echo "说明：可执行文件架构与本机 Python 一致（Apple 芯片或 Intel），需分别在两类机器上各打一次包才能覆盖两种 Mac。"
