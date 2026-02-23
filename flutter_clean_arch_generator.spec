# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec for Flutter Clean Architecture Generator
# Build: pyinstaller flutter_clean_arch_generator.spec

block_cipher = None

a = Analysis(
    ['flutter_clean_arch_generator.py'],
    pathex=['.'],
    binaries=[],
    datas=[
        # Include example config files
        ('examples/', 'examples/'),
        ('docs/', 'docs/'),
    ],
    hiddenimports=[
        # Generator package
        'generators',
        'generators.entity_generator',
        'generators.model_generator',
        'generators.repository_generator',
        'generators.usecase_generator',
        'generators.provider_generator',
        'generators.datasource_generator',
        'generators.test_generator',
        'generators.pagination_generator',
        'generators.dio_generator',
        'generators.common_models_generator',
        'generators.common_widgets_generator',
        # UI package
        'ui',
        'ui.modern_theme',
        # Utils package
        'utils',
        'utils.config_manager',
        'utils.file_utils',
        # Standard libs used
        'yaml',
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox',
        'tkinter.filedialog',
        'tkinter.scrolledtext',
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
    name='FlutterCleanArchGenerator',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,     # GUI app — no console window
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    # icon='assets/icon.ico',   # Uncomment and add an icon file to enable
)
