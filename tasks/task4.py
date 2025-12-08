# tasks/task4.py

def solve():
# Ниже пишите решение задачи
    h,o,p=map(int,input().split())
    print(h+o>p and h+p>o and o+p>h)
    

# Код ниже не трогать! он нужен для тестов
if __name__ == "__main__":
    solve()