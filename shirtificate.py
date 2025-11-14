# Importing the necessary module and class
from fpdf import FPDF

# PDF is a subclass of FPDF, dormant header() function defined
class PDF(FPDF):
    def header(self):
        # Setting font: helvetica bold 15
        self.set_font("times", style="B", size=50)
        # Moving cursor to the right:
        self.cell(80)
        # Printing title:
        self.cell(30, 10, "CS50 Shirtificate", border=None, align="C")
        # Performing a line break:
        self.ln(20)

# Function to get the user's name
def get_name():
    name = input("Name: ")
    return name

# Instantiation of inherited class
pdf = PDF()
# Creation of new page
pdf.add_page()

# shirtificate.png inserted at the horizontal center of the page
img_width = 150.7  # mm
page_width = pdf.w
x = (page_width - img_width) / 2
pdf.image("shirtificate.png", x=x, y=60, w=img_width, h=img_width * 1.2)

# User's name retrieved and printed in white at an appropriate location on the image
user_name = get_name()
pdf.set_xy(x=x, y=110)
pdf.set_font("times", style="B", size=20)
pdf.set_text_color(r=255, g=255, b=255)
pdf.cell(img_width, 10, f"{user_name} took CS50", border=None, align="C")

# Resulting file saved as shirtificate.pdf
pdf.output("shirtificate.pdf")



