from library import *



class SystemAdmin:
    total_transactions: int = 0
    @classmethod
    def update_transactions_count(cls, amount: int = 1) -> None :
        cls.total_transactions+=1
    @classmethod
    def report_stats(cls) -> None:
        print(f"total action {cls.total_transactions}")
        print("max dais",Library.max_borrow_day)