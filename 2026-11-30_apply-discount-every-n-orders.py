# LeetCode Problem of the Day - 2026-11-30
# Title: Apply Discount Every n Orders
# Difficulty: Medium
# Topics: Array, Hash Table, Design
# Link: https://leetcode.com/problems/apply-discount-every-n-orders/
#
# Problem:
# There is a supermarket where the products sold are represented as two
# parallel integer arrays products and prices, where the ith product has
# ID products[i] and price prices[i].
#
# When a customer is paying, their bill is represented as two parallel
# integer arrays product and amount, where the jth product they purchased
# has ID product[j], and amount[j] is how much of the product they bought.
# Their subtotal is the sum of each amount[j] * (price of the jth product).
#
# The supermarket decided to have a sale. Every nth customer paying for
# their groceries will be given a percentage discount. The discount amount
# is given by discount, where they will be given discount percent off their
# subtotal. More formally, if their subtotal is bill, then they would
# actually pay bill * ((100 - discount) / 100).
#
# Implement the Cashier class:
#   Cashier(int n, int discount, int[] products, int[] prices)
#       Initializes the object with n, the discount, and the products
#       and their prices.
#   double getBill(int[] product, int[] amount)
#       Returns the final total of the bill with the discount applied
#       (if any). Answers within 10^-5 of the actual value are accepted.
#
# Example 1:
#   Input:
#   ["Cashier","getBill","getBill","getBill","getBill","getBill","getBill","getBill"]
#   [[3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100]],[[1,2],[1,2]],
#    [[3,7],[10,10]],[[1,2,3,4,5,6,7],[1,1,1,1,1,1,1]],[[4],[10]],
#    [[7,3],[10,10]],[[7,5,3,1,6,4,2],[10,10,10,9,9,9,7]],[[2,3,5],[5,3,2]]]
#   Output: [null,500.0,4000.0,800.0,4000.0,4000.0,7350.0,2500.0]
#   Explanation:
#   Cashier cashier = new Cashier(3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100]);
#   cashier.getBill([1,2],[1,2]);                        // 500.0, 1st customer, no discount.
#                                                        // bill = 1*100 + 2*200 = 500.
#   cashier.getBill([3,7],[10,10]);                      // 4000.0, 2nd customer, no discount.
#   cashier.getBill([1,2,3,4,5,6,7],[1,1,1,1,1,1,1]);    // 800.0, 3rd customer, 50% discount.
#                                                        // Original bill = 1600, actual = 1600 * 0.5.
#   cashier.getBill([4],[10]);                           // 4000.0, 4th customer, no discount.
#   cashier.getBill([7,3],[10,10]);                      // 4000.0, 5th customer, no discount.
#   cashier.getBill([7,5,3,1,6,4,2],[10,10,10,9,9,9,7]); // 7350.0, 6th customer, 50% discount.
#   cashier.getBill([2,3,5],[5,3,2]);                    // 2500.0, 7th customer, no discount.
#
# Constraints:
#   1 <= n <= 10^4
#   0 <= discount <= 100
#   1 <= products.length <= 200
#   prices.length == products.length
#   1 <= products[i] <= 200
#   1 <= prices[i] <= 1000
#   The elements in products are unique.
#   1 <= product.length <= products.length
#   amount.length == product.length
#   product[j] exists in products.
#   1 <= amount[j] <= 1000
#   The elements of product are unique.
#   At most 1000 calls will be made to getBill.
#   Answers within 10^-5 of the actual value will be accepted.
#
# Approach:
#   Store the product id -> price mapping in a hash table at construction
#   time so each bill line is an O(1) price lookup. Keep a counter of how
#   many customers have paid; on every nth customer, multiply the subtotal
#   by (100 - discount) / 100.
#
# Time Complexity: O(m) per getBill call, where m is the number of distinct
#   products on the bill (one hash-table lookup per line item).
# Space Complexity: O(p) for the price map, where p is products.length.
#   getBill itself uses O(1) extra space.

from typing import List


class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.price = dict(zip(products, prices))
        self.customer_count = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.customer_count += 1
        bill = sum(self.price[p] * a for p, a in zip(product, amount))
        if self.customer_count % self.n == 0:
            bill *= (100 - self.discount) / 100
        return bill


if __name__ == "__main__":
    cashier = Cashier(3, 50, [1, 2, 3, 4, 5, 6, 7],
                      [100, 200, 300, 400, 300, 200, 100])
    expected = [500.0, 4000.0, 800.0, 4000.0, 4000.0, 7350.0, 2500.0]
    bills = [
        ([1, 2], [1, 2]),
        ([3, 7], [10, 10]),
        ([1, 2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1, 1]),
        ([4], [10]),
        ([7, 3], [10, 10]),
        ([7, 5, 3, 1, 6, 4, 2], [10, 10, 10, 9, 9, 9, 7]),
        ([2, 3, 5], [5, 3, 2]),
    ]
    for (product, amount), want in zip(bills, expected):
        got = cashier.getBill(product, amount)
        assert abs(got - want) < 1e-5, f"expected {want}, got {got}"

    # Extra checks: discount on every customer, and zero discount.
    every = Cashier(1, 10, [5], [100])
    assert abs(every.getBill([5], [2]) - 180.0) < 1e-5
    none = Cashier(2, 100, [5], [100])
    assert abs(none.getBill([5], [1]) - 100.0) < 1e-5
    assert abs(none.getBill([5], [1]) - 0.0) < 1e-5

    print("All self-tests passed.")
