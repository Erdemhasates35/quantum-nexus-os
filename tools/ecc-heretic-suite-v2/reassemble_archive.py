#!/usr/bin/env python3
"""Reassemble Base64 archive chunks and recover one missing Base64 character by SHA-256."""
from __future__ import annotations
import argparse
import base64
import binascii
import hashlib
import re
import zipfile
from io import BytesIO
from pathlib import Path

ALPHABET = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="
ARCHIVE_NAME = "ECC_HERETIC_SUITE_v2.zip"
REQUIRED_MEMBERS = ("ecc_heretic_core.py", "telemetry.py", "cli.py", "heretic_ece_unified_control_plane.ts")

def decode_chunk(value: bytes) -> bytes:
    return base64.b64decode(b"".join(value.split()), validate=True)

def recover_archive(chunks: list[bytes], expected_sha256: str) -> tuple[bytes, str | None]:
    compact = [b"".join(chunk.split()) for chunk in chunks]
    decoded: list[bytes | None] = []
    malformed: list[int] = []
    for index, chunk in enumerate(compact):
        try:
            decoded.append(decode_chunk(chunk))
        except (binascii.Error, ValueError):
            decoded.append(None)
            malformed.append(index)
    if not malformed:
        archive = b"".join(part for part in decoded if part is not None)
        actual = hashlib.sha256(archive).hexdigest()
        if actual != expected_sha256:
            raise ValueError(f"Archive checksum mismatch: expected {expected_sha256}, got {actual}")
        return archive, None
    if len(malformed) != 1:
        raise ValueError(f"Expected at most one malformed chunk; found {len(malformed)}")
    bad_index = malformed[0]
    raw = compact[bad_index]
    prefix = b"".join(part for part in decoded[:bad_index] if part is not None)
    suffix = b"".join(part for part in decoded[bad_index + 1:] if part is not None)
    prefix_hash = hashlib.sha256(prefix)
    for position in range(len(raw) + 1):
        for character in ALPHABET:
            candidate = raw[:position] + bytes((character,)) + raw[position:]
            try:
                recovered_part = base64.b64decode(candidate, validate=True)
            except (binascii.Error, ValueError):
                continue
            digest = prefix_hash.copy()
            digest.update(recovered_part)
            digest.update(suffix)
            if digest.hexdigest() == expected_sha256:
                return prefix + recovered_part + suffix, f"chunk-{bad_index:02d}@{position}"
    raise ValueError(f"Unable to recover malformed chunk {bad_index:02d} using manifest SHA-256")

def read_manifest(directory: Path) -> str:
    manifest = (directory / "SHA256SUMS.txt").read_text(encoding="utf-8")
    for line in manifest.splitlines():
        match = re.match(r"^([0-9a-fA-F]{64})\s+" + re.escape(ARCHIVE_NAME) + r"$", line.strip())
        if match:
            return match.group(1).lower()
    raise ValueError(f"{ARCHIVE_NAME} checksum was not found in SHA256SUMS.txt")

def verify_zip(archive: bytes) -> None:
    with zipfile.ZipFile(BytesIO(archive)) as bundle:
        bad_member = bundle.testzip()
        if bad_member:
            raise ValueError(f"ZIP CRC validation failed for {bad_member}")
        names = set(bundle.namelist())
        missing = [name for name in REQUIRED_MEMBERS if not any(item.endswith(name) for item in names)]
        if missing:
            raise ValueError(f"ZIP is missing required source members: {', '.join(missing)}")

def self_test() -> None:
    original = b"PK\x03\x04" + bytes(range(256)) * 20 + b"PK\x05\x06"
    encoded = base64.b64encode(original)
    chunks = [encoded[:400], encoded[400:800], encoded[800:]]
    damaged = chunks[1][:137] + chunks[1][138:]
    rebuilt, location = recover_archive([chunks[0], damaged, chunks[2]], hashlib.sha256(original).hexdigest())
    if rebuilt != original or location is None:
        raise AssertionError("single-character recovery self-test failed")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--diagnose", action="store_true", help="Decode with canonical padding and validate ZIP CRC without enforcing manifest hash")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print("ARCHIVE_RECOVERY_SELF_TEST: PASS")
        if args.directory is None and args.output is None:
            return 0
    if args.directory is None or args.output is None:
        parser.error("--directory and --output are required unless --self-test is used alone")
    directory = args.directory.resolve(strict=True)
    output = args.output.resolve()
    paths = sorted(directory.glob("ECC_HERETIC_SUITE_v2.chunk.*.b64"))
    expected_names = [f"ECC_HERETIC_SUITE_v2.chunk.{i:02d}.b64" for i in range(14)]
    if [path.name for path in paths] != expected_names:
        raise ValueError("Archive chunk sequence must contain exactly 14 contiguous files")
    expected_hash = read_manifest(directory)
    archive_path = directory / ARCHIVE_NAME
    archive = None
    recovered = None
    archive_source = None

    # The checked-in ZIP is the authoritative source when it matches the manifest.
    # This avoids reconstructing a valid archive from damaged transport chunks.
    if archive_path.is_file():
        candidate = archive_path.read_bytes()
        candidate_hash = hashlib.sha256(candidate).hexdigest()
        if candidate_hash == expected_hash:
            verify_zip(candidate)
            archive = candidate
            archive_source = "checked-in-archive"
            actual_hash = candidate_hash

    if archive is None and args.diagnose:
        normalized = []
        for path in paths:
            raw = b"".join(path.read_bytes().split()).rstrip(b"=")
            raw += b"=" * (-len(raw) % 4)
            normalized.append(base64.b64decode(raw, validate=True))
        archive = b"".join(normalized)
        actual_hash = hashlib.sha256(archive).hexdigest()
        archive_source = "base64-chunks-diagnostic"
    elif archive is None:
        archive, recovered = recover_archive([path.read_bytes() for path in paths], expected_hash)
        actual_hash = hashlib.sha256(archive).hexdigest()
        archive_source = "base64-chunks"

    if not args.diagnose and actual_hash != expected_hash:
        raise ValueError(f"Post-recovery checksum mismatch: {actual_hash}")
    verify_zip(archive)
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite existing output: {output}")
    output.write_bytes(archive)
    if args.diagnose:
        print(f"ARCHIVE_DIAGNOSTIC: ZIP_CRC_PASS expected_sha256={expected_hash} actual_sha256={actual_hash} bytes={len(archive)} source={archive_source}")
    else:
        print(f"ARCHIVE_RECONSTRUCTION: PASS sha256={actual_hash} bytes={len(archive)} recovered={recovered or 'none'} source={archive_source}")
    print(f"ARCHIVE_OUTPUT: {output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
