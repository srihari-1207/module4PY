import shutil,os
#it can move,rename,copy,copytree,delete

#src=r"C:\Users\hari\OneDrive\Desktop\python\sumofn.py" #which we want to change
#dest=r"C:\Users\hari\OneDrive\Desktop\iat1 imp program" #where we want to send
#shutil.move(src,dest) #FOR MOVING A FILE  DESKTOP CANT BE MOVED

#src=r"C:\Users\hari\OneDrive\Desktop\iat1 imp program\sumofn.py" #it will copy from here
#dest=r"C:\Users\hari\OneDrive\Desktop\iat1 imp program\program1.py" #it will paste here
#shutil.copy(src,dest) #for copying
  
#src=r"C:\Users\hari\OneDrive\Desktop"
#os.chdir(src) 
#shutil.copytree("iat1 imp program","iat1 imp program_backup") #creating a backup of the folder,folder and backup folder should be in a same dir\folder

#os.unlink(path)->delete a file
#os.rmdir(path) ->delete dir but the dir should be empty
#shutil.rmtree(path)->it will delete dir

#import send2trash
#path=r" "                 #for safely deleting
#send2trash.send2trash(path) # it will move to recycle bin 