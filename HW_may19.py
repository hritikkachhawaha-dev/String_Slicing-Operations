# Slice your full name 

name ='Hritik Pravin Kachhawaha'

# Slice first name with(+,+,+)
print(name[0:6:1])  #output - Hritik
# Slice first name with(-,-,-)
print(name[-24:-18]) #output - Hritik
# Slice first name with(-,+,+)
print(name[-24:6:1]) #output - Hritik
# Slice first name with(+,+,-)
print(name[6::-1])     #output - kitirH
# Slice first name with(+,-,-)
print(name[0:-18:-1])
# Slice first name with(+,-,+)

# Slice first name with(-,-,+)






# Slice middle name with(+,+,+)
print(name[7:13:1])    #output - Pravin 
# Slice middle name with(-,-,-)
print(name[-17:-11])   #output - Pravin

# Slice last name with(+,+,+)
print(name[14:24:1])    #output - Kachhawaha
#Slice last name with(-,-,-)
print(name[-10:])   #output - Kachhawaha