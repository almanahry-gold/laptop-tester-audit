# laptop-tester-audit

Static analysis of `LaptopTester.exe` v1.0.0 from the GitHub repository `Abanob-Naom/laptop-tester`.

- Asset: `LaptopTester.exe`, 77,992,338 bytes
- SHA-256: `d4c3dd9f5ef272c89b5e417e7cee84ef9d49cc0f8ce8ddbc3fe513efee81783b` (matches the digest GitHub records for the release)
- The binary was never executed. It was unpacked with pyinstxtractor-ng (PyInstaller, Python 3.12) and the code objects were decompiled with Decompyle++ (pycdc); functions pycdc could not handle were read as bytecode disassembly.

## Files

- `laptop_tester_recovered_source.py` - partially recovered Python source, annotated where recovery was partial.
- `laptop_tester_powershell_scripts.txt` - the exact PowerShell scripts the app builds into itself (all passed via `-EncodedCommand`).

## Findings summary

- Tkinter desktop GUI, 13 hardware-inspection pages.
- Hardware facts collected with fixed, read-only PowerShell CIM/WMI queries; no external input reaches a command line.
- No network code at all: no socket, ssl, urllib, http, requests; no URL, host or IP in the app's own code; no telemetry or upload path.
- No registry writes (no winreg import); no persistence, scheduled tasks or startup entries.
- Writes only a test tone in `%TEMP%` and a battery report from `powercfg`.
- No browser data, credentials, keys or documents read.
- No obfuscation or packed second stage found.

## Caveats

- The file is unsigned, the publishing account was three days old at review time, and the app runs elevated (Administrator).
- Recovery is partial: 78 of 174 code objects decompiled cleanly; the rest were read as disassembly, so the recovered source is approximate, not byte-for-byte the original.
