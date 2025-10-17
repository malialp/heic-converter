from PIL import Image
import pillow_heif
import os
import glob
from PIL import ImageOps
from PIL.PngImagePlugin import PngInfo


def convert_heic_to_png(input_path, output_path=None):
    """
    Convert a single HEIC file to PNG format while preserving metadata.
    Automatically corrects image orientation based on EXIF data.

    Args:
        input_path (str): Path to the input HEIC file
        output_path (str, optional): Path for the output PNG file. If None, uses input filename with .png extension

    Returns:
        bool: True if conversion successful, False otherwise
    """
    try:
        pillow_heif.register_heif_opener()
        image = Image.open(input_path)

        exif_bytes = image.info.get("exif")
        icc_profile = image.info.get("icc_profile")
        xmp_bytes = image.info.get("xmp")

        image = ImageOps.exif_transpose(image)

        if output_path is None:
            output_path = os.path.splitext(input_path)[0] + ".png"

        save_kwargs = {}
        if exif_bytes:
            save_kwargs["exif"] = exif_bytes
        if icc_profile:
            save_kwargs["icc_profile"] = icc_profile

        pnginfo = None
        if xmp_bytes:
            try:
                pnginfo = PngInfo()
                pnginfo.add_text(
                    "XML:com.adobe.xmp", xmp_bytes.decode("utf-8", "ignore")
                )
            except Exception:
                pnginfo = None

        image.save(output_path, "PNG", pnginfo=pnginfo, **save_kwargs)
        print(
            f"✅ {os.path.basename(input_path)} → {os.path.basename(output_path)} (metadata preserved)"
        )
        return True

    except Exception as e:
        print(f"❌ Error: {os.path.basename(input_path)} - {str(e)}")
        return False


def convert_all_heic_files():
    """
    Convert all HEIC files in the input folder to PNG format.
    Creates output folder if it doesn't exist and processes all .heic/.HEIC files.
    """
    input_folder = "input"
    output_folder = "output"

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"📁 {output_folder} folder created.")

    if not os.path.exists(input_folder):
        print(f"❌ {input_folder} folder not found!")
        return

    heic_patterns = [
        os.path.join(input_folder, "*.heic"),
        os.path.join(input_folder, "*.HEIC"),
    ]

    heic_files = []
    for pattern in heic_patterns:
        heic_files.extend(glob.glob(pattern))

    if not heic_files:
        print(f"📂 No HEIC files found in {input_folder} folder.")
        return

    print(f"🔍 Found {len(heic_files)} HEIC files.")
    print("=" * 50)

    successful_conversions = 0
    failed_conversions = 0

    for heic_file in heic_files:
        filename = os.path.basename(heic_file)
        name_without_ext = os.path.splitext(filename)[0]
        output_path = os.path.join(output_folder, f"{name_without_ext}.png")

        if convert_heic_to_png(heic_file, output_path):
            successful_conversions += 1
        else:
            failed_conversions += 1

    print("=" * 50)
    print(f"📊 Process completed!")
    print(f"✅ Successful: {successful_conversions}")
    print(f"❌ Failed: {failed_conversions}")
    print(f"📁 Outputs: in {output_folder} folder")


if __name__ == "__main__":
    convert_all_heic_files()
