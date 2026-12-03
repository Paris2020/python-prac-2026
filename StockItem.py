class StockItem:
    def __init__(self, name):
        self.name = name
        print("{} added to stock. id: {}".format(self.name, id(self)))


    def __del__(self):
        print("{} removed from stock. id: {}".format(self.name, id(self)))


#outside the Class scope
def test_scope():
    item1 = StockItem("Toothbrush")

test_scope()

item2 = StockItem("Toothpaste")
del item2
item3 = StockItem("Floss")


#item_1 = StockItem("Toothbrush")
#item_2 = StockItem("Toothpaste")

#print("*" *30)
#print("item_1 id: {}".format(id(item_1)))
#print("item_2 id: {}".format(id(item_2)))


print()
print("============= END: Collecting garbage ============")
print()

