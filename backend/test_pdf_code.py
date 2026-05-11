import os
from reportlab.platypus import SimpleDocTemplate, Image, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import A4

# ---------------------------
# DISH DATA
# ---------------------------

dishes = [
    {
        "name": "Lamb Mandi",
        "price": "$18",
        "image": "test code/butter_chicken_ultra 4 model.png"
    },
    {
        "name": "Chicken Shawarma",
        "price": "$9",
        "image": "test code/butter_chicken_imagen-4generate-001.png"
    },
    {
        "name": "Falafel Plate",
        "price": "$7",
        "image": "test code/butter_chicken_imagen-4generate-001.png"
    }
]

# Add up to 10 dishes here


# ---------------------------
# MENU GENERATOR
# ---------------------------

def create_menu(dishes, restaurant_name="My Restaurant"):

    pdf_file = "restaurant_menu.pdf"

    styles = getSampleStyleSheet()

    story = []

    # Title
    title = Paragraph(f"<b>{restaurant_name}</b>", styles["Title"])
    story.append(title)
    story.append(Spacer(1, 20))

    table_data = []

    for dish in dishes:

        img_path = dish["image"]

        if os.path.exists(img_path):
            img = Image(img_path, width=2*inch, height=2*inch)
        else:
            img = Paragraph("Image not found", styles["Normal"])

        text = Paragraph(
            f"<b>{dish['name']}</b><br/>Price: {dish['price']}",
            styles["BodyText"]
        )

        table_data.append([img, text])

    table = Table(table_data, colWidths=[2.5*inch, 4*inch])

    story.append(table)

    doc = SimpleDocTemplate(pdf_file, pagesize=A4)

    doc.build(story)

    print("Menu generated:", pdf_file)


# ---------------------------
# RUN
# ---------------------------

create_menu(dishes)