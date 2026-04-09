class Order: #In reality, this will point to an order table in DB

    # Class level variable
    order_count = 0
    def __init__(self, order_id, user_id, amount, order_cnt=0):
        #object level variables
        self.order_id = order_id
        self.user_id = user_id
        self.amount = amount
        self.order_status = "CREATED"
        self.order_cnt = order_cnt+1
        #class level variable. Hence accessed as classname.variable_name
        Order.order_count += 1
    def cancel(self):
        if self.order_status == "CANCELLED" or self.order_status == "SHIPPED":
            print("Cannot cancel")
        else:
            print("ORDER CANCELLED")

order1 = Order(1,12,500)
order1.cancel()
print(order1.order_cnt)
print(Order.order_count)

order2 = Order(2,3,1600)
order2.cancel()
print(order2.order_cnt)
print(Order.order_count)
