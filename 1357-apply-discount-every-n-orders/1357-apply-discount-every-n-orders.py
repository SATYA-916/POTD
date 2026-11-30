class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.d,self.a,self.dis,self.no={},n,(100-discount)/100,0
        for i in range(len(products)):
            self.d[products[i]]=prices[i]
    def getBill(self, product: list[int], amount: list[int]) -> float:
        x=0
        self.no+=1
        for i in range(len(product)):
            x+=self.d[product[i]]*amount[i]
        if self.no%self.a==0:
            x*=self.dis
        return x

        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)