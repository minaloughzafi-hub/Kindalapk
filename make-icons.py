"""يولّد icon.png (إذا لم يوجد) ثم أيقونات أندرويد داخل مجلد android/."""
import os, shutil
from PIL import Image, ImageDraw

def draw_icon(s=512):
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * .22), fill="#1f2937")
    # جهاز قراءة
    d.rounded_rectangle([s * .26, s * .13, s * .74, s * .87], radius=int(s * .05), fill="#374151")
    d.rounded_rectangle([s * .30, s * .18, s * .70, s * .74], radius=int(s * .02), fill="#e7e7e2")
    for i in range(7):
        y = s * (.24 + i * .065)
        w = s * (.30 if i % 3 != 2 else .2)
        d.rounded_rectangle([s * .35, y, s * .35 + w, y + s * .018], radius=3, fill="#6b7280")
    d.rounded_rectangle([s * .42, s * .79, s * .58, s * .81], radius=4, fill="#9ca3af")
    return img

if not os.path.exists("icon.png"):
    draw_icon().save("icon.png")

res = "android/app/src/main/res"
if os.path.isdir(res):
    src = Image.open("icon.png").convert("RGBA")
    for folder, px in {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}.items():
        out = f"{res}/mipmap-{folder}"
        os.makedirs(out, exist_ok=True)
        ic = src.resize((px, px), Image.LANCZOS)
        for name in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
            ic.save(f"{out}/{name}")
    shutil.rmtree(f"{res}/mipmap-anydpi-v26", ignore_errors=True)
    print("android icons written")
