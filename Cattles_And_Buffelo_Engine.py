import time
import DataKeeper
import EmailReader
#import WhatsAppSender
#"innovatusproject.testing@gmail.com","ixvo xoty qgds adta"
emailid="innovatusproject.testing@gmail.com"
email_security_key="ixvo xoty qgds adta"
DataKeeper.setEmailData(emailid, email_security_key)
unique_lst=[]
import Cattles_And_Buffelo_Detection



while True:
    count=1
    time.sleep(5)
    print("Visited the Email ID")
    wa_str="Hi, You have Received following emails\n"
    status=0
    emaildata_list=EmailReader.read_email_from_gmail()
    print("emaildata_list", emaildata_list)
    for single_email in emaildata_list:
        if single_email not in unique_lst:
            status=1
            unique_lst.append(single_email)
            emailfrom= single_email[0]
            emailsub= single_email[1]
            fileName=single_email[2]
            countstr=str(count)
          #  wa_str=wa_str+"Email No : ["+countstr+"]\n"
            wa_str=wa_str+"FROM :"+emailfrom+"\n"
            wa_str=wa_str+"SUBJECT :"+emailsub+"\n"
            wa_str=wa_str+"fileName :"+fileName+"\n\n\n"
            count=count+1
            print(wa_str)
            Cattles_And_Buffelo_Detection.startDetection(fileName,emailsub)
    
    if(status==1):
        print(wa_str)
        # WhatsAppSender.sendMsgonWA(wa_str, mobilenumber)
        
    else:
        print("You have No new emails Received")  
        
    print("\n\n ==================================================================\n\n")    
    time.sleep(30)      
            

    
#Cattles_And_Buffelo_Detection.startDetection("1.jpeg","8010161484")
    
  
