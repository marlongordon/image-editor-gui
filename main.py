from PIL import Image, ImageFilter, ImageEnhance


with Image.open("figma.png") as picture:
    #picture.show()

    rgb_picture = picture.convert("RGB")

    black_white = picture.convert("L")
    black_white.save("gray.png")

    mirror = picture.transpose(Image.FLIP_LEFT_RIGHT)
    mirror.save("mirror.png")

    sharp = picture.filter(ImageFilter.SHARPEN)
    sharp.save("sharp.png")

    blur = rgb_picture.filter(ImageFilter.BLUR)
    blur.save("blur.png")

    # Image Enhance
    contrast = ImageEnhance.Contrast(rgb_picture)
    contrast = contrast.enhance(2.5)
    contrast.save("contrast.png")

    saturation = ImageEnhance.Color(rgb_picture).enhance(2.5)
    saturation.save("saturation.png")