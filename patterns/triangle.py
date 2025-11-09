''' #
    ##
    ###
    ####
'''
# n=4
# i=0
# while i<n:
#     i+=1
#     j=1
#     while j<=i:
#         print("#", end="")
#         j+=1
#     print()

for i in range(4):
    for j in range(i+1):
        print("#", end="")
    print()