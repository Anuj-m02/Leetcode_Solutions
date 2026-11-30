from collections import defaultdict

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.cnt = 0
        self.d = {}
        for i in range(len(products)) :
            self.d[products[i]] = prices[i]


    def getBill(self, product: list[int], amount: list[int]) -> float:

        curr_amt = 0.0
        self.cnt += 1
        for i in range(len(product)) :
            curr_amt += self.d[product[i]] * amount[i]

        if self.cnt % self.n == 0 :
            curr_amt -= (curr_amt*self.discount)/100
            
        # self.cnt += 1
        return curr_amt


        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)