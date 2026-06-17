import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from abc import ABC, abstractmethod

# sửa lỗi 1:
class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass

class Mage(Hero):
    def use_ultimate(self):
        print("🔥 Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


if __name__ == "__main__":
    print("--- LOADING TRẬN ĐẤU ---")
    
    team_heroes = [Mage(), Assassin()] 
    print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

    print("--- GIAO TRANH TỔNG BẮT ĐẦU ---")
    for hero in team_heroes:
        hero.use_ultimate()