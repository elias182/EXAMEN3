from PIL import Image, ImageDraw, ImageFont, ImageOps
import io


ANCHO_CARNET = 400
ALTO_CARNET = 600
FUENTE_PATH = "arial.ttf"


def _cargar_fuentes(fuente_path: str):
    try:
        font_nombre = ImageFont.truetype(fuente_path, 35)
        font_cargo = ImageFont.truetype(fuente_path, 20)
        font_id = ImageFont.truetype(fuente_path, 16)
        font_footer = ImageFont.truetype(fuente_path, 12)
    except IOError:
        font_nombre = ImageFont.load_default()
        font_cargo = ImageFont.load_default()
        font_id = ImageFont.load_default()
        font_footer = ImageFont.load_default()
    return font_nombre, font_cargo, font_id, font_footer


def generar_carnet(
    nombre: str,
    cargo: str,
    num_empleado: str,
    color_fondo: str = "#007bff",
    foto_perfil=None,
    fuente_path: str = FUENTE_PATH,
    guardar_en: str | None = None,
) -> bytes:
    carnet = Image.new("RGB", (ANCHO_CARNET, ALTO_CARNET), color="white")
    draw = ImageDraw.Draw(carnet)
    font_nombre, font_cargo, font_id, font_footer = _cargar_fuentes(fuente_path)

    draw.rectangle([0, 0, ANCHO_CARNET, 180], fill=color_fondo)

    try:
        if foto_perfil is None:
            raise FileNotFoundError

        if hasattr(foto_perfil, "seek"):
            foto_perfil.seek(0)

        foto_original = Image.open(foto_perfil).convert("RGB")
        foto_ajustada = ImageOps.fit(foto_original, (180, 180), centering=(0.5, 0.5))

        mask = Image.new("L", (180, 180), 0)
        mask_draw = ImageDraw.Draw(mask)
        mask_draw.ellipse((0, 0, 180, 180), fill=255)
        carnet.paste(foto_ajustada, (110, 90), mask)
    except Exception:
        # Placeholder cuando no hay foto o el archivo no es valido.
        draw.ellipse((110, 90, 290, 270), fill="#cccccc", outline="#666666", width=2)
        draw.text((150, 170), "SIN FOTO", fill="#333333", font=font_id)

    nombre_final = (nombre or "SIN NOMBRE").upper()
    cargo_final = cargo or "Sin cargo"
    id_final = num_empleado or "SIN-ID"

    draw.text((ANCHO_CARNET / 2, 310), nombre_final, font=font_nombre, fill="black", anchor="mm")
    draw.text((ANCHO_CARNET / 2, 350), cargo_final, font=font_cargo, fill="#555555", anchor="mm")
    draw.line([120, 380, 280, 380], fill=color_fondo, width=3)
    draw.text((ANCHO_CARNET / 2, 410), f"ID: {id_final}", font=font_id, fill="black", anchor="mm")

    draw.rectangle([0, ALTO_CARNET - 60, ANCHO_CARNET, ALTO_CARNET], fill="#f8f9fa")
    draw.text(
        (ANCHO_CARNET / 2, ALTO_CARNET - 30),
        "PROPIEDAD PRIVADA - USO INTERNO",
        font=font_footer,
        fill="#adb5bd",
        anchor="mm",
    )

    salida = io.BytesIO()
    carnet.save(salida, format="PNG")
    png_bytes = salida.getvalue()

    if guardar_en:
        with open(guardar_en, "wb") as f:
            f.write(png_bytes)

    return png_bytes


if __name__ == "__main__":
    archivo = "carnet_JUAN_PEREZ.png"
    generar_carnet(
        nombre="JUAN PEREZ",
        cargo="Director de Marketing",
        num_empleado="EMP-7890",
        color_fondo="#007bff",
        foto_perfil="perfil.jpg",
        guardar_en=archivo,
    )
    print(f"Carnet generado y guardado como: {archivo}")

