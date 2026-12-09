from pathlib import Path
p = Path(r"C:\Users\BSDC\Documents\deepseek-harness\default-workspace\yuneng\tools\build.ps1")
b = p.read_bytes()
b2 = b.replace(b"$versionName = '1.2.0'", b"$versionName = '1.2.2'")
b2 = b2.replace(b"$versionCode = 13", b"$versionCode = 14")
p.write_bytes(b2)
print("bom", b2[:3], "changed", b != b2, "len", len(b2))
