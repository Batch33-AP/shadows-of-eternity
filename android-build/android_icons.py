# Writes the game icon into every Android mipmap density and removes the adaptive icon XML so the PNG is used.
import os, glob, shutil
from PIL import Image
res = "android/app/src/main/res"
src = Image.open("www/icon-512.png").convert("RGB")
for d, s in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
    for name in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
        p = f"{res}/mipmap-{d}/{name}"
        if os.path.exists(p) or name != "ic_launcher_foreground.png":
            os.makedirs(os.path.dirname(p), exist_ok=True)
            src.resize((s, s), Image.LANCZOS).save(p)
shutil.rmtree(f"{res}/mipmap-anydpi-v26", ignore_errors=True)
for f in glob.glob(f"{res}/values/ic_launcher_background.xml"):
    os.remove(f)
print("icons ok")
