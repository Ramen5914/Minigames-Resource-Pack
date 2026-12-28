#!/usr/bin/env python3
import hashlib
import subprocess
import sys
import uuid
import zipfile
from pathlib import Path

OUTPUT_ZIP = "Minigames-Resource-Pack.zip"
GIT_REF = "HEAD"


def create_archive(output=OUTPUT_ZIP, ref=GIT_REF):
  try:
    subprocess.run(
      ["git", "archive", "--format=zip", "-o", output, ref],
      check=True,
    )
  except FileNotFoundError:
    sys.exit("git is not installed or not on PATH")
  except subprocess.CalledProcessError as e:
    sys.exit(f"git archive failed (exit code {e.returncode})")


def hash_file(path, chunk_size=1024 * 1024) -> tuple[str, bytes]:
  sha1 = hashlib.sha1()
  sha256 = hashlib.sha256()
  with open(path, "rb") as f:
    while chunk := f.read(chunk_size):
      sha1.update(chunk)
      sha256.update(chunk)
  return sha1.hexdigest(), sha256.digest()


def uuid_from_sha256(digest: bytes) -> uuid.UUID:
  return uuid.UUID(bytes=digest[:16], version=8)


def main():
  create_archive()

  path = Path(OUTPUT_ZIP)
  if not zipfile.is_zipfile(path):
    sys.exit(f"Not a valid zip file: {path}")

  sha1_hex, sha256_digest = hash_file(path)
  result = uuid_from_sha256(sha256_digest)

  print(f"File:    {path}")
  print(f"SHA-1:   {sha1_hex}")
  print(f"SHA-256: {sha256_digest.hex()}")
  print(f"UUID:    {result}")


if __name__ == "__main__":
  main()
