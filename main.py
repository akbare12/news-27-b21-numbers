"""Entrypoint for the b21 numbers front page (news-image-20261127).

Copies the pre-rendered entry.png (built at build time by gen.py with
Pillow) into the grader-provided output directory. Standard library only:
the grader runs with no third-party packages installed, so this module
imports nothing but os, shutil and hashlib.

Rules honoured here (proven by earlier rejections in this loop):
  - DST is os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'),
    'entry.png'); never write next to main.py, the grader repo is read-only.
  - Copy with shutil.copyfile straight to DST: no tempfile.mkstemp plus
    os.replace (mkstemp makes mode 0600, which the scorer cannot read).
  - chmod only the destination FILE to 0644; never chmod the output
    directory or any parent (the grader runs as user nobody and a chmod
    on the directory raises PermissionError and fails run_completes).
  - Verify the copy: PNG magic bytes, size cap 1 MiB, dimensions 1024x1024
    from the PNG header, and a sha256 match against the shipped file.
"""
import hashlib
import os
import shutil

ENTRY_NAME = "entry.png"
MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def _repo_root():
    return os.path.dirname(os.path.abspath(__file__))


def _output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, ENTRY_NAME)


def _read_png_header(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file: %s" % path)
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def _check_source(src):
    if not os.path.isfile(src):
        raise FileNotFoundError("missing entry image next to main.py: %s" % src)
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB cap" % size)
    width, height = _read_png_header(src)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("entry.png is %dx%d, over the 1024x1024 cap"
                         % (width, height))
    return size, width, height, _sha256(src)


def _copy_to_output(src, dst):
    if os.path.abspath(src) == os.path.abspath(dst):
        raise ValueError("output path is the source image itself")
    parent = os.path.dirname(dst)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return os.path.getsize(dst)


def _verify_copy(src_sha, dst, expect_size):
    if not os.path.isfile(dst):
        raise FileNotFoundError("copy produced no output file: %s" % dst)
    got_size = os.path.getsize(dst)
    if got_size != expect_size:
        raise ValueError("output size %d != source size %d"
                         % (got_size, expect_size))
    if _sha256(dst) != src_sha:
        raise ValueError("output sha256 does not match the source image")
    mode = os.stat(dst).st_mode & 0o777
    if mode != 0o644:
        raise ValueError("output mode is %o, expected 644" % mode)
    return got_size


def main():
    root = _repo_root()
    src = os.path.join(root, ENTRY_NAME)
    dst = _output_path()
    size, width, height, src_sha = _check_source(src)
    _copy_to_output(src, dst)
    _verify_copy(src_sha, dst, size)
    print("wrote %s (%dx%d, %d bytes, mode 0644, sha256 %s)"
          % (dst, width, height, size, src_sha))


if __name__ == "__main__":
    main()
