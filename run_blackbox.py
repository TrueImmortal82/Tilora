"""run_blackbox.py — Tilora BlackBox v2 Zero-Disk In-Memory Launcher.
  - Anti-debug shield (sys.gettrace, IsDebuggerPresent, CheckRemoteDebuggerPresent).
  - Verifies Ed25519 digital signature on dist/Tilora.bbx (asymmetric publisher attestation).
  - Decrypts container directly into RAM (AES-256-GCM + PBKDF2-HMAC-SHA256).
  - Mounts compiled .pyc bytecode & virtual assets into sys.meta_path (ZERO files written to disk).
  - Launches Tilora desktop app directly from RAM.
"""
from __future__ import annotations

import ctypes, hashlib, importlib.abc, importlib.machinery, io, marshal, os, struct, sys, types, zipfile
from pathlib import Path
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

MAGIC_HEADER = b"TILBBX01"
FORMAT_CURRENT = 2
SALT_SIZE = 16
NONCE_SIZE = 12
SIG_SIZE = 64
WRAPPED_DK_SIZE = 48
HEADER_SIZE = len(MAGIC_HEADER) + 2 + SALT_SIZE + NONCE_SIZE + NONCE_SIZE + WRAPPED_DK_SIZE
PBKDF2_ITERATIONS = 100_000

# Publisher Ed25519 PUBLIC key (synced automatically by scripts/build_blackbox.py)
RELEASE_PUBLIC_KEY_HEX = "360f5e281de21600820c9cce0a1f8f049868f382ffccd4563e3f137ba1207326"


def check_debugger() -> bool:
    if sys.gettrace() is not None:
        return True
    if sys.platform == "win32":
        try:
            k32 = ctypes.windll.kernel32
            if k32.IsDebuggerPresent():
                return True
            remote = ctypes.c_bool(False)
            if k32.CheckRemoteDebuggerPresent(k32.GetCurrentProcess(), ctypes.byref(remote)) and remote.value:
                return True
        except Exception:
            pass
    return False


def get_master_secret(base_dir: Path) -> bytes:
    env_k = os.environ.get("TILORA_SOVEREIGN_KEY_512")
    if env_k:
        return bytes.fromhex(env_k.strip())
    for cand in (base_dir / ".security" / "sovereign_512.key", Path(os.environ.get("APPDATA", "")) / "Tilora" / "sovereign_512.key"):
        if cand.exists():
            return bytes.fromhex(cand.read_text("utf-8").strip())
    raise RuntimeError("Sovereign 512-bit key not found (fail-closed). Set TILORA_SOVEREIGN_KEY_512 or provide .security/sovereign_512.key.")


def verify_and_decrypt(container: bytes, master: bytes) -> bytes:
    if len(container) < HEADER_SIZE + SIG_SIZE or not container.startswith(MAGIC_HEADER):
        raise ValueError("Invalid or corrupted Tilora.bbx container.")
    fmt = struct.unpack("<H", container[8:10])[0]
    if fmt != FORMAT_CURRENT:
        raise ValueError(f"Unsupported BlackBox format version: {fmt}")
    body, sig = container[:-SIG_SIZE], container[-SIG_SIZE:]
    pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(RELEASE_PUBLIC_KEY_HEX))
    try:
        pub.verify(sig, body)
    except InvalidSignature:
        raise ValueError("Ed25519 signature verification FAILED — container was tampered with!")
    off = 10
    salt = body[off:off + SALT_SIZE]; off += SALT_SIZE
    nonce_wrap = body[off:off + NONCE_SIZE]; off += NONCE_SIZE
    nonce_data = body[off:off + NONCE_SIZE]; off += NONCE_SIZE
    wrapped_dk = body[off:off + WRAPPED_DK_SIZE]; off += WRAPPED_DK_SIZE
    ciphertext = body[off:]
    kek = hashlib.pbkdf2_hmac("sha256", master, salt, PBKDF2_ITERATIONS, dklen=32)
    data_key = AESGCM(kek).decrypt(nonce_wrap, wrapped_dk, MAGIC_HEADER)
    return AESGCM(data_key).decrypt(nonce_data, ciphertext, MAGIC_HEADER)


class MemoryZipModuleFinder(importlib.abc.MetaPathFinder):
    def __init__(self, zip_bytes: bytes):
        self._zip = zipfile.ZipFile(io.BytesIO(zip_bytes), "r")
        self._files = set(self._zip.namelist())
        self._cache: dict[str, bytes] = {}

    def get_resource_bytes(self, rel_path: str) -> bytes | None:
        norm = rel_path.replace("\\", "/").lstrip("/")
        if norm in self._files:
            if norm not in self._cache:
                self._cache[norm] = self._zip.read(norm)
            return self._cache[norm]
        return None

    def find_spec(self, fullname, path=None, target=None):
        rel = fullname.replace(".", "/")
        if f"{rel}/__init__.pyc" in self._files:
            return importlib.machinery.ModuleSpec(fullname, _MemoryZipLoader(self, f"{rel}/__init__.pyc", True), is_package=True)
        if f"{rel}.pyc" in self._files:
            return importlib.machinery.ModuleSpec(fullname, _MemoryZipLoader(self, f"{rel}.pyc", False), is_package=False)
        return None


class _MemoryZipLoader(importlib.abc.Loader):
    def __init__(self, finder: MemoryZipModuleFinder, zip_path: str, is_pkg: bool):
        self.finder, self.zip_path, self.is_pkg = finder, zip_path, is_pkg

    def create_module(self, spec): return None

    def exec_module(self, module: types.ModuleType):
        raw = self.finder.get_resource_bytes(self.zip_path)
        if not raw: raise ImportError(self.zip_path)
        code = marshal.loads(raw[16:])
        module.__file__ = f"<blackbox:{self.zip_path}>"
        module.__loader__ = self
        if self.is_pkg:
            module.__path__ = [f"<blackbox:{self.zip_path[:-13]}>"]
            module.__package__ = module.__name__
        else:
            module.__package__ = module.__name__.rpartition(".")[0]
        exec(code, module.__dict__)


def mount_tilora(bbx_path: Path | None = None) -> MemoryZipModuleFinder:
    if check_debugger():
        raise RuntimeError("Debugger detected — BlackBox execution aborted.")
    base_dir = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent
    bbx = bbx_path or (base_dir / "Tilora.bbx" if (base_dir / "Tilora.bbx").exists() else base_dir / "dist" / "Tilora.bbx")
    if not bbx.exists():
        raise FileNotFoundError(f"Tilora.bbx not found at {bbx}")
    os.environ["TILORA_BLACKBOX"] = "1"
    master = get_master_secret(base_dir)
    zip_bytes = verify_and_decrypt(bbx.read_bytes(), master)
    finder = MemoryZipModuleFinder(zip_bytes)
    sys.meta_path.insert(0, finder)
    import paths
    paths.BBX_MOUNT = finder
    return finder


def main():
    mount_tilora()
    import main as tilora_main
    tilora_main.main()


if __name__ == "__main__":
    main()
