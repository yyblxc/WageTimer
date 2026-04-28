# -*- mode: python ; coding: utf-8 -*-
# 在 macOS 上执行 build_mac.sh 生成 dist/WageTimer（单文件，无扩展名）
# 架构与当前 python3 一致（Apple Silicon 或 Intel）；需在对应 Mac 上各打一包才能双架构分发。

a = Analysis(
    ['desktop/desktop_main.py'],
    pathex=['desktop'],
    binaries=[],
    datas=[],
    hiddenimports=['wage_timer.calculator'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='WageTimer',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=True,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
