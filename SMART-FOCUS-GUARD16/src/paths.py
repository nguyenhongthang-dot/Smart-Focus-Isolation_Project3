"""Quản lý đường dẫn tập trung cho cả chế độ chạy .py lẫn đóng gói .exe.

- resource_path(): file CHỈ ĐỌC đóng gói kèm (vd: assets/alert.wav)
- DATA_DIR       : nơi GHI được (config.json, .env, focus_guard.db, app.log)
    + Chạy .py   : thư mục gốc dự án (giữ nguyên file hiện có của bạn)
    + Chạy .exe  : %APPDATA%\\SmartFocusGuard
"""
import os
import sys

APP_NAME = "SmartFocusGuard"
FROZEN = bool(getattr(sys, "frozen", False))

# Thư mục gốc dự án (cha của src/) khi chạy bằng .py
_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_DIR = _PROJECT_ROOT


def resource_path(relative: str) -> str:
    """Đường dẫn tới file đóng gói kèm (assets...). Chạy .py thì tính từ thư mục gốc dự án."""
    base = getattr(sys, "_MEIPASS", _PROJECT_ROOT)
    return os.path.join(base, relative)


if FROZEN:
    DATA_DIR = os.path.join(
        os.environ.get("APPDATA") or os.path.expanduser("~"), APP_NAME
    )
else:
    DATA_DIR = _PROJECT_ROOT

os.makedirs(DATA_DIR, exist_ok=True)

CONFIG_PATH = os.path.join(DATA_DIR, "config.json")
DB_PATH = os.path.join(DATA_DIR, "focus_guard.db")
LOG_PATH = os.path.join(DATA_DIR, "app.log")

# Ưu tiên .env ở DATA_DIR -> cạnh file .exe -> bên trong gói PyInstaller
_env_candidates = [
    os.path.join(DATA_DIR, ".env"),
    os.path.join(os.path.dirname(sys.executable), ".env"),
    resource_path(".env"),
]
ENV_PATH = next((p for p in _env_candidates if os.path.exists(p)), _env_candidates[0])