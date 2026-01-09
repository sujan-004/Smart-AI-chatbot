# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for creating executable
"""

import os
import sys

# Get paths - assumes spec file is run from backend directory
backend_dir = os.path.abspath('.')
project_root = os.path.dirname(backend_dir)

block_cipher = None

# Check if frontend dist exists
frontend_dist = os.path.join(project_root, 'frontend', 'dist')
datas = []

if os.path.exists(frontend_dist):
    datas.append((frontend_dist, 'frontend_dist'))

# Include database file if it exists
db_file = os.path.join(backend_dir, 'college_chatbot.db')
if os.path.exists(db_file):
    datas.append((db_file, '.'))

a = Analysis(
    ['run.py'],
    pathex=[backend_dir],
    binaries=[],
    datas=datas,
    hiddenimports=[
        'uvicorn.lifespan.on',
        'uvicorn.lifespan.off',
        'uvicorn.protocols.websockets.auto',
        'uvicorn.protocols.websockets.websockets_impl',
        'uvicorn.protocols.http.auto',
        'uvicorn.protocols.http.h11_impl',
        'uvicorn.protocols.http.httptools_impl',
        'uvicorn.loops.auto',
        'uvicorn.loops.asyncio',
        'uvicorn.logging',
        'fastapi',
        'pydantic',
        'sqlalchemy',
        'transformers',
        'torch',
        'sentence_transformers',
        'faiss',
        'sklearn',
        'pytesseract',
        'PIL',
        'langdetect',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='CollegeChatbot',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,  # Set to False if you want a windowed app (no console)
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Add path to .ico file if you have one
)
