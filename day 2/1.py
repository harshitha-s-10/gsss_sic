'''
accept the avg score of the student and print result as follows
0 to 59 fail
60 to 84 second class
85 to 95 first class
96 to 100 excellent
also check for invalid
'''

average_score = int(input("enter the avg score to print the result:"))
if average_score<0 or average_score>100:
    print('invalid')
elif average_score>=0 and average_score<=59:
    print("result is fail")
elif average_score>=60 and average_score<=84:
    print("result is secoond class")
elif average_score>=85 and average_score<=95:
    print("result is first class")
else:
    print("result is excellent")