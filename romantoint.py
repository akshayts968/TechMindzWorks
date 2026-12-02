# # dict =  {"I" : 1,"V" : 5,"X":10,"L":50,"C":100,"D":500,"M":1000}

# data = "XLX"
# val = 0
# i = 0
# length = len(data)
# while(i < len(data)):
#     if data[i] == "I":
        
#         if i+1 < length and data[i+1] == "V":
#             val += 4
#             i += 1
#         elif i+1 < length and data[i+1] == "X":
#                     val += 9
#                     i += 1
#         else:
#             val += 1
#     elif data[i] == "X":
#             print(i)
#             if i+1 < length and  data[i+1] == "L":
#                 val += 40
#                 i += 1
#             elif i+1 < length and data[i+1] == "C":
#                         val += 90
#                         i += 1
#             else:
#                 val += 10
#     elif data[i] == "C":
#                 print(i)
#                 if i+1 < length and  data[i+1] == "D":
#                     val += 400
#                     i += 1
#                 elif i+1 < length and data[i+1] == "M":
#                             val += 900
#                             i += 1
#                 else:
#                     val += 100
#     elif data[i] == "C":
           
#     i = i+1
# print(i)
# print(val)