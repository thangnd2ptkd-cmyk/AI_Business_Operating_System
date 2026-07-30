import subprocess
from pathlib import Path

from app.core.config import settings


def ssot_repo_status() -> dict:
    """Kiem tra kho Markdown SSOT (Phan 0: Markdown la SSOT) co ket noi duoc khong.

    Chi doc trang thai git — khong ghi, khong commit (dung Trạm nao duoc phep ghi
    la quyet dinh cua Phase sau, khong phai Phase 0).
    """
    repo_path = Path(settings.ssot_repo_path).resolve()
    try:
        result = subprocess.run(
            ["git", "-C", str(repo_path), "rev-parse", "--is-inside-work-tree"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        reachable = result.returncode == 0 and result.stdout.strip() == "true"
    except (OSError, subprocess.SubprocessError):
        reachable = False

    return {"path": str(repo_path), "reachable": reachable}
