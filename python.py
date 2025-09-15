import datetime

today=datetime.datetime.today()

if today.strftime("%A")=="Friday" or today.strftime("%A")=="Saturday":
        p=datetime.datetime.today()+datetime.timedelta(days=3)
        print("Your order has beend delevired on" ,
        p.strftime('%d'),p.strftime("%A"),p.strftime('%Y'))


elif today.strftime("%A")=="Sunday":
    print("YOUR ORDER CANT PLACED")

else:
    datetime.datetime.today()
    o=datetime.datetime.today()+datetime.timedelta(days=2)
    print("Your order has been delevired on" ,
        o.strftime('%d'),o.strftime("%A"),o.strftime('%Y'))
