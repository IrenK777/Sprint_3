import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque(self,name):
        try:           
            if len(name) == 0 or len(name) > 40:      
                raise ValueError('Нельзя добавить товар, если в его названии нет символов или их больше 40')            
            if name not in self.__item_price:
                raise NameError('Позиция отсутствует в товарном справочнике') 
          
        except ValueError as e:
            print(e)
        except NameError as e:
            print(e) 
        else:
            self.__name_items.append(name)
            self.__number_items += 1

    def delete_item_from_check(self, name):
        try:
            if name not in self.__name_items:
                raise NameError('Позиция отсутствует в чеке')
        except NameError as e:
            print(e)
        else:
           self.__name_items.remove(name) 
           self.__number_items -= 1

    def check_amount(self):
        total = []
        for name in self.__name_items:
            total.append(self.__item_price[name])

        amount = sum(total)
        
        if len(self.__name_items) > 10:
            return amount * 0.9
        return amount

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        for name in self.__name_items:
            if self.__tax_rate[name] == 20:
                twenty_percent_tax.append(name)
        
        total = []
        for name in twenty_percent_tax:
             total.append(self.__item_price[name])

        tax_sum = 0
        for price in total:
            tax_sum += price * 0.2

        if len(self.__name_items) > 10:
            return tax_sum * 0.9
        return tax_sum
    
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        for name in self.__name_items:
            if self.__tax_rate[name] == 10:
                ten_percent_tax.append(name)
        
        total = []
        for name in ten_percent_tax:
             total.append(self.__item_price[name])

        tax_sum = 0
        for price in total:
            tax_sum += price * 0.1

        if len(self.__name_items) > 10:
            return tax_sum * 0.9
        return tax_sum

    def total_tax(self):
        return self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()

    
    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            value = int(telephone_number)
            if value < 0:
                raise ValueError('Необходимо ввести цифры')
            if len(telephone_number) > 10:
                raise ValueError('Необходимо ввести 10 цифр после "+7"')
        except ValueError as e:
            print(e)
        else:
            return f'+7{telephone_number}'



