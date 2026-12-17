from PIL import Image
from pathlib import Path

carpeta = Path("static/img/recuerdos")

for archivo in carpeta.glob("*"):
    if archivo.suffix.lower() not in [".jpg", ".jpeg"]:
        continue

    try:
        imagen = Image.open(archivo).convert("RGB")
        imagen.thumbnail((1800, 1800), Image.Resampling.LANCZOS)
        imagen.save(
            archivo,
            "JPEG",
            quality=82,
            optimize=True,
            progressive=True
        )
        print(f"Optimizada: {archivo.name}")
    except Exception as error:
        print(f"Error: {archivo.name} - {error}")

print("\n¡Optimización terminada!")
