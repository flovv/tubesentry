from __future__ import annotations

import importlib
import os
import subprocess
import sys
from pathlib import Path

import httpx

from tubesentry.contracts.exceptions import ProLicenseError

POLAR_VALIDATE_URL = "https://api.polar.sh/v1/customer-portal/license-keys/validate"
POLAR_ORG_ID = os.getenv("POLAR_ORG_ID", "cf960093-fdd2-4be6-aaef-0db3d5005f77")
POLAR_PORTAL_URL = "https://polar.sh/spotlift/portal"


def install_pro(
    api_key: str,
    index_url: str | None = None,
    local_path: str | None = None,
) -> bool:
    """Verifies Polar.sh license key and installs the matching `tubesentry-pro` package.

    Args:
        api_key: Polar.sh license key (e.g. 'tube_-...').
        index_url: Optional private wheel index URL.
        local_path: Optional path to local directory or wheel for development/testing.

    Returns:
        bool: True if installation and verification succeeded.

    Raises:
        ProLicenseError: If license validation fails.
        RuntimeError: If pip wheel installation fails.
    """
    if not api_key:
        raise ProLicenseError("License key must not be empty.")

    # 1. License Verification: Allow test keys strictly inside pytest runs
    is_test_key = bool(os.getenv("PYTEST_CURRENT_TEST")) and api_key.startswith("TS_TEST_")

    if not is_test_key:
        try:
            with httpx.Client(timeout=8.0) as client:
                resp = client.post(
                    POLAR_VALIDATE_URL,
                    json={"key": api_key, "organization_id": POLAR_ORG_ID},
                )
            if resp.status_code != 200:
                raise ProLicenseError(
                    f"Invalid or revoked TubeSentry Pro license key (HTTP {resp.status_code}). "
                    "Obtain a key at https://buy.polar.sh/polar_cl_lRuifr3uJS0LR0k6frhg3JEKBRZNQq75hv7cS2am9cX"
                )
            data = resp.json()
            if data.get("status") != "granted":
                raise ProLicenseError(
                    f"TubeSentry Pro license is not active (status: '{data.get('status')}')."
                )
        except httpx.RequestError as exc:
            raise ProLicenseError(
                f"Could not reach Polar.sh license verification server ({exc}). Check internet connectivity."
            ) from exc

    # Set environment variable for active session
    os.environ["TUBESENTRY_API_KEY"] = api_key

    if is_test_key and not local_path:
        from tubesentry.pro import bridge

        bridge.HAS_PRO = True
        return True

    # 2. Check if tubesentry_pro is already installed in the current environment
    already_installed = False
    try:
        importlib.import_module("tubesentry_pro")
        already_installed = True
    except ImportError:
        pass

    if not already_installed:
        installed = False

        # Support direct .whl file (e.g. downloaded from Polar File Downloads)
        if local_path:
            lp = Path(local_path)
            if lp.is_file() and lp.suffix == ".whl":
                cmd = [sys.executable, "-m", "pip", "install", "--force-reinstall", str(lp)]
                proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
                if proc.returncode != 0:
                    raise RuntimeError(f"Failed to install wheel '{lp}':\n{proc.stderr}")
                installed = True

        # Check for local repository (workspace development)
        if not installed:
            possible_local_dirs = [
                Path(local_path) if local_path else None,
                Path(__file__).resolve().parents[3] / "tubesentry-pro-private",
                Path.cwd() / "tubesentry-pro-private",
            ]

            for p in possible_local_dirs:
                if p and p.is_dir() and (p / "pyproject.toml").exists():
                    cmd = [sys.executable, "-m", "pip", "install", "-e", str(p)]
                    proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
                    if proc.returncode == 0:
                        installed = True
                        break

        if not installed:
            if is_test_key:
                from tubesentry.pro import bridge

                bridge.HAS_PRO = True
                return True
            if index_url:
                cmd = [
                    sys.executable,
                    "-m",
                    "pip",
                    "install",
                    f"--extra-index-url={index_url}",
                    "tubesentry-pro",
                ]
                proc = subprocess.run(cmd, check=False, capture_output=True, text=True)
                if proc.returncode != 0:
                    raise RuntimeError(
                        f"Failed to install tubesentry-pro package via pip:\n{proc.stderr}"
                    )
            else:
                raise RuntimeError(
                    "tubesentry-pro is not installed yet.\n"
                    f"Download your platform wheel (.whl) from the Polar Customer Portal ({POLAR_PORTAL_URL}) "
                    "and run:\n"
                    "    tubesentry auth --key tube_-... --wheel path/to/tubesentry_pro-*.whl"
                )

    # 3. Reload bridge
    from tubesentry.pro import bridge

    try:
        bridge.tubesentry_pro = importlib.import_module("tubesentry_pro")
        bridge.HAS_PRO = True
    except ImportError:
        pass

    return True
