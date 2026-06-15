class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points
    @property
    def points(self):
        return self.__points
    @points.setter
    def points(self, value):
        if not isinstance(value, int) or value < 0:
            print("Dữ liệu điểm không hợp lệ!")
        else:
            self.__points = value
    def add_points(self, amount):
        self.points += amount
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000
card1 = MemberCard("Le Van C", 100)
card1.points = -50
result = MemberCard.is_eligible_for_voucher(250000)
print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")