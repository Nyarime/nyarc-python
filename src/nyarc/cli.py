"""Wrapper around Nyarc CLI binary."""
import subprocess, json, shutil, os

def _find_nyarc():
    """Find nyarc binary."""
    path = shutil.which("nyarc")
    if path: return path
    # Common install paths
    for p in ["/usr/local/bin/nyarc", os.path.expanduser("~/.local/bin/nyarc")]:
        if os.path.isfile(p): return p
    raise FileNotFoundError("nyarc binary not found. Install: curl -fsSL https://nyarc.bbie.net/install.sh | bash")

def _run(args, timeout=300):
    """Run nyarc CLI and return output."""
    nyarc = _find_nyarc()
    result = subprocess.run([nyarc] + args, capture_output=True, text=True, timeout=timeout)
    return result.stdout, result.stderr, result.returncode

def version():
    out, _, _ = _run(["-v"])
    return out.strip()

def detect(firmware_path):
    out, _, _ = _run(["detect", firmware_path])
    return out.strip()

def unpack(firmware_path, output_dir=None):
    args = ["--fw", firmware_path]
    if output_dir: args = ["--ikuai-unpack", firmware_path, output_dir]  # TODO: generic unpack
    out, err, code = _run(args)
    return {"stdout": out, "stderr": err, "exitcode": code}

def analyze(binary_path):
    out, _, _ = _run(["--analyze-binary", binary_path])
    return out.strip()

def report(firmware_path, output=None, format="html"):
    args = ["--report", firmware_path]
    if output: args += ["--output", output]
    out, err, code = _run(args)
    return {"stdout": out, "stderr": err, "exitcode": code}
