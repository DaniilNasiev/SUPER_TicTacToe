# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks.tcl_tk import tcltk_info

if not tcltk_info.available:
    raise SystemExit("Install Python with Tcl/Tk support before building the game.")

a = Analysis(
    ['../SUPER_TicTacToe.py'],
    pathex=[],
    binaries=[],
    datas=[('SUPER_TicTacToe-transparent.ico', 'packaging')],
    hiddenimports=[],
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
    name='SUPER_TicTacToe',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['SUPER_TicTacToe-transparent.ico'],
)
