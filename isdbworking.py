import sqlite3
cnect = sqlite3.connect('Picture_Match_Data.db')
cnect = sqlite3.connect('Picture_Match_data.db')
cursor =cnect.cursor()
q1 =  'Select * from Picture_Match_data'
r=cursor.execute(q1)
print(r)
for i in r:
    print(i[0]," ",i[1])
'''
cursor = cnect.cursor()
q1 ="Delete from Picture_Match_Data where score=95"
r=cursor.execute(q1)
cnect.commit()'''
print('meow')

