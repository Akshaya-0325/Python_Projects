from pikepdf import Pdf,Name,PdfImage

old_pdf=Pdf.open('unit56.pdf')
page_1=old_pdf.pages[1] #selecting the page number in which we have to extract images

# print(list(page_1.images.keys())) ['/Image1'] it gives list of images in that particular page 

raw_image=page_1.images['/Image1'] #Fetches the raw image object from the PDF. This is not yet a usable image file
pdf_img=PdfImage(raw_image) #Wraps the raw PDF image into a PdfImage object. Allows extraction to PNG/JPEG. Handles color space, filters, compression automatically
pdf_img.extract_to(fileprefix='test1')

