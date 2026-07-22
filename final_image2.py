from PIL import Image

img = Image.open("monro.jpg")
r, g, b = img.split()
width, height = img.size

shift = 100
half_shift = shift // 2  # Равно 50

r_left_crop = r.crop((shift, 0, width, height))
r_mid_crop = r.crop((half_shift, 0, width - half_shift, height))
r_final = Image.blend(r_left_crop, r_mid_crop, 0.5)

b_right_crop = b.crop((0, 0, width - shift, height))
b_mid_crop = b.crop((half_shift, 0, width - half_shift, height))
b_final = Image.blend(b_right_crop, b_mid_crop, 0.5)

g_final = g.crop((half_shift, 0, width - half_shift, height))

final_image = Image.merge('RGB', (r_final, g_final, b_final))

final_image.thumbnail((80, 80))
final_image.save("monro_thumb.jpg")