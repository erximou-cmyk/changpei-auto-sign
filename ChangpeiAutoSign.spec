# PyInstaller spec for Windows onedir distribution.
from PyInstaller.utils.hooks import collect_all

datas = []
binaries = []
hiddenimports = []

for package in ("PySide6", "shiboken6", "playwright", "greenlet", "winotify"):
    package_datas, package_binaries, package_hidden = collect_all(package)
    datas += package_datas
    binaries += package_binaries
    hiddenimports += package_hidden

a = Analysis(
    ["launcher.py"],
    pathex=["."],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["PySide6.scripts.deploy_lib"],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="ChangpeiAutoSign",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    icon=None,
)
worker = EXE(
    pyz, a.scripts, [], exclude_binaries=True,
    name="ChangpeiWorker", debug=False, strip=False, upx=False,
    console=True,
)
coll = COLLECT(
    exe,
    worker,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name="ChangpeiAutoSign",
)
