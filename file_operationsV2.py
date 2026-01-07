import os
with open(r"C:\Users\Murtaza\Desktop\viewPdf_files\python\demo.txt","a")as f:
   data=f.write("\n my name is murtaza khan")
   print(data)


with open(r"C:\Users\Murtaza\Desktop\viewPdf_files\python\demo.txt","w")as f:
   data=f.write("\n my name is murtaza khan")
   print(data)

with open(r"C:\Users\Murtaza\Desktop\viewPdf_files\python\demo.txt","r")as f:
   data=f.read()
   print(data)

os.remove("demo.txt")