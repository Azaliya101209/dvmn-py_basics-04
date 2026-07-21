from PIL import Image

r_img = Image.open("monro_red.jpg")
g_img = Image.open("monro_green.jpg")
b_img = Image.open("monro_blue.jpg")

width, height = g_img.size
shift = 30 

r_canvas = Image.new('L', (width, height), 0)
g_canvas = Image.new('L', (width, height), 0)
b_canvas = Image.new('L', (width, height), 0)

r_canvas.paste(r_img, (-shift, 0))
g_canvas.paste(g_img, (0, 0)) 
b_canvas.paste(b_img, (shift, 0)) 

final_image = Image.merge('RGB', (r_canvas, g_canvas, b_canvas))

final_image.save("final_image.jpg")

image_thumb = Image.open("final_image.jpg")


image_thumb.thumbnail((80, 80))  
image_thumb.save("image_cut.jpg")