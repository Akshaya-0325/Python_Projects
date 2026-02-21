# from pdf2docx import Converter

# old_pdf='cover_letter.pdf'
# new_docx='new.docx'

# obj=Converter(old_pdf)
# obj.convert(new_docx)
# obj.close()


from docx2pdf import convert

#convert('filename.docx','new_filename.pdf')
convert("new.docx","newPdf.pdf")

#docx2pdf is not implemented for linux as it requires Microsoft Word to be installed