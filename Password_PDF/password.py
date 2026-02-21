import pikepdf

old_pdf=pikepdf.Pdf.open('unit.pdf')
no_extr=pikepdf.Permissions(extract=False) #we have to stop the permissions to open the file
old_pdf.save('pro_new.pdf',
             encryption=pikepdf.Encryption(user='akhi03',owner='akhi',allow=no_extr))