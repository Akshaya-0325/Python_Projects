from pdf2image import convert_from_path


images=convert_from_path("cover_letter.pdf")

images[0].save("page1.png",'PNG')
print('Success')


#pdf2image is a Python wrapper around Poppler tools (pdftoppm)
#📌 This function converts PDF pages into PIL Image objects

#Poppler must be installed (poppler-utils)