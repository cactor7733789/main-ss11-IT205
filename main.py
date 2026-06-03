# number = (1,2,3,4)

# print(number[1])

# thong_tin = ("Nguyen Van A", 20, "CNTT6", 8.5)

# for i , value in enumerate(thong_tin, start=1):
#     print(i, value)

#dictionary giống object 

dictionary = {
    'khoa': '10cm',
    'khang': '20cm',
    'đức':'độc thân'
}

print(dictionary['đức'])



dictionary['tài'] = 18 
del dictionary['tài']

for key,value in dictionary.items():
    print(key, ':',value)

