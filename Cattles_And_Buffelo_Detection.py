import cv2

import numpy as np
import cv2
from ultralytics import YOLO
import random
#import EMAILSender
# import ModelBuilder



def startDetection(filename,mobilenumber):
    model = YOLO("model/breed_trained.pt")
    
    # model_breed =ModelBuilder.getModel(modelpath)
    frame=cv2.imread("download//"+filename)
    #frame=cv2.imread(filename)
    
    detect_params_breed = model.predict(source=[frame], conf=0.1, save=False)
   
    

  
    for box in detect_params_breed[0].boxes:
        clsID = box.cls.numpy()[0]
        conf = box.conf.numpy()[0]
        bb = box.xyxy.numpy()[0]
    
        x1 = int(bb[0])
        x2 = int(bb[2])
        y1 = int(bb[1])
        y2 = int(bb[3])
       
         
        
        class_text = model.names[clsID] 
        value=round(conf, 3)
        #print("value ",value)0.5
        print("class_text = ",class_text)
       
        # class_value=int(clsID)
        print("Confidence : ",value*100)
        if(value>=0.8):
                 
            text_file_path="Cow_Breed//"+class_text+"//"+"info.txt"
            print("Breed is "+class_text)
            print("text_file_path :"+text_file_path)
            with open(text_file_path, 'r') as file:
                file_content = file.read()
                             
            import WhatsAPPSender
            imagepath="download//"+filename
            WhatsAPPSender.sendInfoWA(mobilenumber, imagepath, class_text, file_content)    
#startDetection("D://Cow Image//8.jpeg", "8010161484")