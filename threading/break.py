import threading

# A simple shared counter (like your Cutlery)
class BankAccount:
    def __init__(self):
        self.balance = 0

    def update(self, amount):
        local_copy = self.balance
        # FORCE SWITCH HERE
        import time
        time.sleep(0) 
        local_copy += amount
        self.balance = local_copy

account = BankAccount()

def worker():
    for _ in range(100000):
        account.update(1)

# Create 2 threads
threads = [threading.Thread(target=worker) for _ in range(2)]

for t in threads:
    t.start()

for t in threads:
    t.join()

print(f"Expected Balance: 200000")
print(f"Actual Balance:   {account.balance}")