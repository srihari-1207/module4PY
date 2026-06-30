import zipfile,os
path_zip=r"C:\Users\hari\OneDrive\Desktop\iat1 imp program_backup\zip"
path=r"C:\Users\hari\OneDrive\Desktop\iat1 imp program_backup"
os.chdir(path)
x=os.listdir()
with zipfile.ZipFile(path_zip,"w",zipfile.ZIP_DEFLATED) as zf:
    for file in x:
        zf.write("empty-copy.txt")
        