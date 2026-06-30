#walking a directory tree
import os
path=r"C:\Users\hari\OneDrive\Desktop\iat1 imp program" 
for curr,subfolders,files in os.walk(path):
    #to acccess folder name fro the path
    x=curr.split(os.path.sep)[-1]
    print(f"the current dir is {x}")
    for folder in subfolders:
        print(f"the subfolder of {x} is {folder}")
    for file in files:
        print(f"the files in {x} is {file}")
    print()

#it will return 3 things
# 1 current dir, 2 list of files, 3 list of subfolders
