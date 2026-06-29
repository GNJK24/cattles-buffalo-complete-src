import pywhatkit as pwk

def sendInfoWA(mobilenumber,imagepath, breed_type, description):
   
    words = breed_type.split('_') 
    breed=words[0]
    mobilenumber="+91"+mobilenumber
    
  
    
    message="Dear User \n"+ " The uploaded Image belong to the "+breed+" Breed \n"
    message=message+"Following is the Description of the Breed : \n"+description+" \n =========================================\n"
    message=message+". And also attached sent Image for your reference. \n ";
    message=message+" Regards - \n Automatic Breed  Detection System"
   
 
  
    pwk.sendwhats_image(mobilenumber,imagepath,message)
   