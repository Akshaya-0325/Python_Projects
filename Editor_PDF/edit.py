import pikepdf

#reverse the pdf
'''old_pdf=pikepdf.Pdf.open('unit1.pdf')
old_pdf.pages.reverse()
old_pdf.save("rev.pdf")'''

#delete the pages
'''old_pdf=pikepdf.Pdf.open('unit1.pdf')
del old_pdf.pages[1:3]
old_pdf.save('del_pdf.pdf')'''

#replace pages
old_pdf=pikepdf.Pdf.open('unit1.pdf')
old_pdf.pages[4]=old_pdf.pages[0]
old_pdf.save('replace.pdf')