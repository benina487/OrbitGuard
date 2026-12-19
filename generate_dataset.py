import os
import random
from PIL import Image, ImageDraw, ImageFont

# medicines list
medicines = ["Paracetamol", "Ibuprofen", "Amoxicillin", "Cetirizine", "Metformin"]

# make folders
os.makedirs("dataset/images", exist_ok=True)
labels_file = open("dataset/labels_train.txt", "w")

# pick all fonts
fonts = [os.path.join("fonts", f) for f in os.listdir("fonts") if f.endswith(".ttf")]

for i in range(1000):  # create 1000 fake prescriptions
    med = random.choice(medicines)
    img = Image.new("L", (200, 50), color=255)  # white background
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(random.choice(fonts), 28)
    draw.text((10, 10), med, font=font, fill=0)

    img_path = f"dataset/images/{i}.png"
    img.save(img_path)

    labels_file.write(f"{img_path}\t{med}\n")

labels_file.close()
print("✅ Dataset created in dataset/ folder")
