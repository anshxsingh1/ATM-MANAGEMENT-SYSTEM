from Utils import Acc_Details



def Pin_authentication():   
   while True:
      Acc_number=int(input("Enter Your 10 Digit Account Number :"))
      if len(str(Acc_number))==10:
               def Pin_input():
                  Acc_pin=int(input("Enter Your 4 Digit Account Pin :"))
                  if len(str(Acc_pin))==4: 
                     Acc_Details.update({Acc_number:Acc_pin})
                     print({"Account number : Pin Number"})
                     print("⬇️")
                     print("YOUR ACCOUNT DETAILS ARE: ","ACCOUNT NUMBER : ",Acc_number,", ACCOUNT PIN : ",Acc_Details.get(Acc_number,0))
                     print("\n\nTHIS IS ONLY FOR EDUCATION PURPOSE❌\n\n")
                  
                     print(Acc_Details)

                     print("\n\nIT IS NOT YOUR ACC. DON'T MISUSE IT❌❌\n\n")
                     
            
                  else:
                     print("INVALID PIN FORMAT❌")
                     Pin_input()
               Pin_input()
               break

      else:
         print("INVALID ACCOUNT FORMAT❌")
                 
         
         

           
               
    
              