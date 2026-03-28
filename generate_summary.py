from PIL import Image, ImageDraw, ImageFont
import os

# Create a blank image with a light background
width, height = 1200, 800
background_color = (248, 249, 254)  # surface_bright
image = Image.new('RGB', (width, height), background_color)
draw = ImageDraw.Draw(image)

# Colors
primary_color = (0, 70, 119)        # #004677
secondary_color = (116, 91, 0)      # #745b00
accent_gold = (252, 211, 83)        # #fcd353
text_color = (25, 28, 32)           # #191c20

# Draw a top border
draw.rectangle([0, 0, width, 10], fill=primary_color)

# Header
# Note: Since I don't have the Thai font file path, I will use default font and English labels
# and add a placeholder for where you can add Thai labels if needed.
try:
    # Try to find a system font
    font_bold = ImageFont.truetype("arial.ttf", 60)
    font_medium = ImageFont.truetype("arial.ttf", 30)
    font_small = ImageFont.truetype("arial.ttf", 20)
except:
    font_bold = ImageFont.load_default()
    font_medium = ImageFont.load_default()
    font_small = ImageFont.load_default()

# Drawing Text (Using English for compatibility, but layout is for PA Summary)
draw.text((50, 50), "PA PERFORMANCE SUMMARY 2568", fill=primary_color, font=font_bold)
draw.text((50, 130), "Ms. Porjai | Thesaban Tha-it School", fill=secondary_color, font=font_medium)

# Draw 3 Pillar boxes
pillar_width = 350
pillar_height = 150
pillar_y = 200

# Pillar 1
draw.rectangle([50, pillar_y, 50+pillar_width, pillar_y+pillar_height], fill=primary_color)
draw.text((70, pillar_y+20), "1. LEARNING MANAGEMENT", fill=(255,255,255), font=font_small)
draw.text((70, pillar_y+60), "08/08 INDICATORS", fill=accent_gold, font=font_medium)
draw.rectangle([70, pillar_y+110, 380, pillar_y+115], fill=accent_gold) # Progress bar

# Pillar 2
draw.rectangle([425, pillar_y, 425+pillar_width, pillar_y+pillar_height], fill=secondary_color)
draw.text((445, pillar_y+20), "2. SUPPORT & SERVICE", fill=(255,255,255), font=font_small)
draw.text((445, pillar_y+60), "04/04 INDICATORS", fill=accent_gold, font=font_medium)
draw.rectangle([445, pillar_y+110, 755, pillar_y+115], fill=accent_gold)

# Pillar 3
draw.rectangle([800, pillar_y, 800+pillar_width, pillar_y+pillar_height], fill=(28, 68, 120))
draw.text((820, pillar_y+20), "3. SELF-DEVELOPMENT", fill=(255,255,255), font=font_small)
draw.text((820, pillar_y+60), "03/03 INDICATORS", fill=accent_gold, font=font_medium)
draw.rectangle([820, pillar_y+110, 1130, pillar_y+115], fill=accent_gold)

# Stats Section
draw.rectangle([50, 400, 1150, 650], fill=(242, 243, 249), outline=(200, 200, 200))
draw.text((80, 430), "STUDENT OUTCOMES & KEY METRICS", fill=primary_color, font=font_medium)

# Draw some "cards" inside stats
card_x = [80, 350, 620, 890]
card_labels = ["DOCUMENTS", "ORDERS", "PASS RATE", "ACTIVE LEARN"]
card_vals = ["25+", "16", "85%", "100%"]

for i in range(4):
    draw.rectangle([card_x[i], 480, card_x[i]+230, 600], fill=(255,255,255))
    draw.text((card_x[i]+10, 490), card_labels[i], fill=secondary_color, font=font_small)
    draw.text((card_x[i]+10, 530), card_vals[i], fill=primary_color, font=font_bold)

# Footer
draw.text((width//2 - 200, 720), "'Innovation for Excellence in Education'", fill=(180, 180, 180), font=font_medium)

# Save the image
image.save('PA_Summary_2568.png')
print("Image saved as PA_Summary_2568.png")
