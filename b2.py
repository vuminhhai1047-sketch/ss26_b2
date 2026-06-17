from abc import ABC, abstractmethod
# Lớp cha: Khuôn mẫu Tướng (Abstract Base Class)
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        """Phương thức trừu tượng buộc lớp con phải định nghĩa"""
        pass

# Lớp con 1: Pháp Sư
class Mage(Hero):
    def use_ultimate(self):
        print("Phap Su tung chieu MUA SAO BANG")

# Lớp con 2: Sát Thủ
class Assassin(Hero):
    def use_ultimate(self):
        print("Sat Thu tung chieu AM SAT TU PHIA SAU")

def handle_load_battle():
    print("--- LOADING TRAN DAU ---")
    try:
        team = [Mage(), Assassin()]
        print("Tai tran dau thanh cong Các tuong da san sang")
        return team
    except TypeError as e:
        print(f"Khong the tai tran dau vi loi thiet ke nhan vat: {e}")
        return None

def handle_total_attack(team):
    if not team:
        print("Khong co du lieu doi hinh de tan cong")
        return
        
    print("\n--- GIAO TRANH TONG BAT DAU ---")
    # Tinh Da hinh (Polymorphism)
    for hero in team:
        hero.use_ultimate()

def main():
    team_heroes = None
    
    while True:
        print("\n===== RIKKEI STUDIOS - AUTO BATTLE SYSTEM =====")
        print("1 Tai tran dau")
        print("2 Kich hoat tong tan cong")
        print("3 Thoat")
        
        choice = input("Chon chuc nang (1-3): ")
        
        if choice == '1':
            team_heroes = handle_load_battle()
        elif choice == '2':
            if team_heroes:
                handle_total_attack(team_heroes)
            else:
                print("Vui long tai tran dau o chuc nang 1 truoc")
        elif choice == '3':
            print("Chuong trinh ket thuc")
            break
        else:
            print("Lua chon khong hop le")

if __name__ == "__main__":
    main()