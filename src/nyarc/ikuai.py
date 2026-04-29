"""iKuai firmware utilities."""
from .cli import _run

class _IKuai:
    def unpack(self, firmware_path, output_dir):
        out, err, code = _run(["--ikuai-unpack", firmware_path, output_dir])
        return {"stdout": out, "stderr": err, "exitcode": code}
    
    def repack(self, extract_dir, output_path):
        out, err, code = _run(["--ikuai-repack", extract_dir, output_path])
        return {"stdout": out, "stderr": err, "exitcode": code}
    
    def audit(self, rootfs_dir):
        out, err, code = _run(["--ikuai-audit", rootfs_dir])
        return {"stdout": out, "stderr": err, "exitcode": code}

ikuai = _IKuai()
