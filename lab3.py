from enum import Enum

class RoomStatus(Enum):
    AVAILABLE = "Доступний"
    OCCUPIED = "Зайнятий"
    CLEANING = "Прибирання"

class Room:
    def __init__(self, room_number: str, base_price: float, status: RoomStatus = RoomStatus.AVAILABLE):
        self.room_number = room_number
        if base_price < 0:
            raise ValueError("Ціна за номер не може бути від'ємною")
        self.base_price = base_price
        self.status = status

    def calculate_total_price(self, days: int) -> float:
        return self.base_price * days

    def get_info(self) -> str:
        return f"[{self.room_number}] Стандартна ціна: {self.base_price}, Статус: {self.status.value}"

class StandardRoom(Room):
    def __init__(self, room_number: str, base_price: float, has_window: bool, status: RoomStatus = RoomStatus.AVAILABLE):
        super().__init__(room_number, base_price, status)
        self.has_window = has_window

    def calculate_total_price(self, days: int) -> float:
        return self.base_price * days

    def get_info(self) -> str:
        window = "З вікном" if self.has_window else "Без вікна"
        return f"[{self.room_number}] Standard ({window}). Ціна: {self.calculate_total_price(1)} грн. Статус: {self.status.value}"

class Suite(Room):
    def __init__(self, room_number: str, base_price: float, rooms_count: int, status: RoomStatus = RoomStatus.AVAILABLE):
        super().__init__(room_number, base_price, status)
        self.rooms_count = rooms_count

    def calculate_total_price(self, days: int) -> float:
        return (self.base_price * 1.5) * days

    def get_info(self) -> str:
        return f"[{self.room_number}] Suite ({self.rooms_count} кімн.). Ціна: {self.calculate_total_price(1)} грн. Статус: {self.status.value}"

class Hotel:
    def __init__(self):
        self._rooms = []

    def add_room(self, room: Room):
        self._rooms.append(room)

    def show_all(self):
        for room in self._rooms:
            print(room.get_info())

    def __getitem__(self, room_number: str):
        for room in self._rooms:
            if room.room_number == room_number:
                return room
        raise KeyError(f"Номер {room_number} не знайдено")

    def __iter__(self):
        self._iter_index = 0
        self._available_rooms = [r for r in self._rooms if r.status == RoomStatus.AVAILABLE]
        return self

    def __next__(self):
        if self._iter_index < len(self._available_rooms):
            result = self._available_rooms[self._iter_index]
            self._iter_index += 1
            return result
        raise StopIteration

if __name__ == "__main__":
    hotel = Hotel()

    r1 = StandardRoom("101A", 1000.0, has_window=True)
    r2 = Suite("201B", 2000.0, rooms_count=2, status=RoomStatus.OCCUPIED)
    r3 = StandardRoom("102A", 1200.0, has_window=False)

    hotel.add_room(r1)
    hotel.add_room(r2)
    hotel.add_room(r3)

    print("\n--- Усі номери ---")
    hotel.show_all()

    print("\n--- Пошук за ключем ---")
    print(hotel["101A"].get_info())

    print("\n--- Ітератор (лише доступні) ---")
    for room in hotel:
        print(room.get_info())

    print("\n--- Архітектурний краш-тест ---")
    try:
        r4 = StandardRoom("103A", -500.0, has_window=True)
    except ValueError as e:
        print(f"Спрацювала валідація: {e}")
