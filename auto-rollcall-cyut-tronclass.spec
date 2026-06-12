# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path

from PyInstaller.utils.hooks import collect_submodules


APP_NAME = "auto-rollcall-cyut-tronclass"
ROOT = Path(globals().get("SPECPATH", ".")).resolve()
ENTRYPOINT = ROOT / "troCYUT" / "tron.py"


def safe_collect_submodules(package_name):
    try:
        return collect_submodules(package_name)
    except Exception:
        return []


# Keep local user data outside the bundle. The executable creates or updates
# config.yaml next to itself on first run, and runtime folders such as state/,
# log/, cookies/, tests/, and external reference projects must never be bundled.
# Keep HIDDEN_IMPORTS in sync with `python -m troCYUT.tron package-check --json`;
# frozen builds require lazy connection-probe, radar, and teacher helper modules.
DATAS = []

HIDDEN_IMPORTS = sorted(
    set(
        [
            "troCYUT.account_store",
            "troCYUT.account_runtime_store",
            "troCYUT.adapter_bridge",
            "troCYUT.adapter_server",
            "troCYUT.auth_runtime",
            "troCYUT.app_blueprint",
            "troCYUT.app_qr_experience",
            "troCYUT.app_shell",
            "troCYUT.app_shell_dashboard",
            "troCYUT.app_shell_polish",
            "troCYUT.bot_handlers",
            "troCYUT.bot_runtime",
            "troCYUT.bot_status",
            "troCYUT.cli_accounts",
            "troCYUT.cli_app",
            "troCYUT.cli_bot",
            "troCYUT.cli_courses",
            "troCYUT.cli_main",
            "troCYUT.cli_parser",
            "troCYUT.cli_provider",
            "troCYUT.cli_qr",
            "troCYUT.cli_research",
            "troCYUT.cli_system",
            "troCYUT.cli_teacher",
            "troCYUT.clipboard_qr",
            "troCYUT.config_runtime",
            "troCYUT.config_editor",
            "troCYUT.config_view",
            "troCYUT.connection_probe",
            "troCYUT.course_discovery",
            "troCYUT.debug_capture",
            "troCYUT.discord_adapter",
            "troCYUT.discord_gateway",
            "troCYUT.global_radar_solver",
            "troCYUT.local_scanner",
            "troCYUT.line_adapter",
            "troCYUT.input_safety",
            "troCYUT.logging_runtime",
            "troCYUT.monitor_runtime",
            "troCYUT.notification_delivery",
            "troCYUT.number_rollcall",
            "troCYUT.number_runtime",
            "troCYUT.notification_bus",
            "troCYUT.observability",
            "troCYUT.package_diagnostics",
            "troCYUT.pending_qr",
            "troCYUT.providers",
            "troCYUT.qr_rollcall",
            "troCYUT.qr_runtime",
            "troCYUT.qr_teacher_runtime",
            "troCYUT.radar_rollcall",
            "troCYUT.radar_map_assist",
            "troCYUT.radar_solver",
            "troCYUT.radar_runtime",
            "troCYUT.release_builder",
            "troCYUT.research_mode",
            "troCYUT.research_sandbox",
            "troCYUT.release_checklist",
            "troCYUT.rollcall_progress",
            "troCYUT.rollcall_engine",
            "troCYUT.rollcall_models",
            "troCYUT.rollcall_runtime",
            "troCYUT.runtime_context",
            "troCYUT.runtime_helpers",
            "troCYUT.simple_config",
            "troCYUT.group_runtime",
            "troCYUT.status_reports",
            "troCYUT.telegram_adapter",
            "troCYUT.teacher_rollcall",
            "troCYUT.tron_http",
            "troCYUT.ux_tools",
            "troCYUT.webview_sync",
            "aiohttp",
            "aiohttp.web",
            "yaml",
        ]
        + safe_collect_submodules("nacl")
    )
)

EXCLUDES = [
    "aiohttp.pytest_plugin",
    "cv2",
    "greenlet",
    "keyring",
    "keyrings",
    "mypy",
    "numpy",
    "PIL",
    "Pillow",
    "playwright",
    "playwright.async_api",
    "pyee",
    "pyzbar",
    "pydantic",
    "pydantic_core",
    "pytest",
    "setuptools",
    "tests",
]

a = Analysis(
    [str(ENTRYPOINT)],
    pathex=[str(ROOT)],
    binaries=[],
    datas=DATAS,
    hiddenimports=HIDDEN_IMPORTS,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=EXCLUDES,
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name=APP_NAME,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    # UPX can trigger more antivirus false positives for small Windows tools.
    upx=False,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name=APP_NAME,
)
