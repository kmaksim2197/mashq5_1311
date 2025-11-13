class SmartDevice:
    def __init__(self, name, restricted=False):
        self.__name = name
        self.__is_on = False
        self.__restricted = restricted

    def get_name(self):
        return self.__name

    def is_on(self):
        return self.__is_on

    def is_restricted(self):
        return self.__restricted

    def turn_on(self):
        self.__is_on = True
        return True

    def turn_off(self):
        self.__is_on = False
        return True

    def get_status(self):
        status = "yoqilgan" if self.__is_on else "o'chirilgan"
        restricted = " (cheklangan)" if self.__restricted else ""
        return f"{self.__name}: {status}{restricted}"


class SmartHome:
    def __init__(self):
        self.__devices = {}

    def add_device(self, device):
        self.__devices[device.get_name()] = device
        print(f"Qurilma qo'shildi: {device.get_name()}")

    def get_device(self, name):
        return self.__devices.get(name)

    def list_devices(self):
        return list(self.__devices.values())

    def list_available_for_guest(self):
        return [d for d in self.__devices.values() if not d.is_restricted()]


class Guest:
    def __init__(self, name):
        self.__name = name

    def control_device(self, smarthome, device_name, action):
        device = smarthome.get_device(device_name)
        if not device:
            print(f"Xato: '{device_name}' topilmadi.")
            return False
        if device.is_restricted():
            print(f"Ruxsat yo'q: '{device_name}' faqat admin uchun.")
            return False
        
        if action == "on":
            device.turn_on()
            print(f"{self.__name} yoqdi: {device_name}")
        elif action == "off":
            device.turn_off()
            print(f"{self.__name} o'chirdi: {device_name}")
        else:
            print("Noto'g'ri buyruq. 'on' yoki 'off' kiriting.")
            return False
        return True


class Admin(Guest):
    def control_device(self, smarthome, device_name, action):
        device = smarthome.get_device(device_name)
        if not device:
            print(f"Xato: '{device_name}' topilmadi.")
            return False
        
        if action == "on":
            device.turn_on()
            print(f"Admin yoqdi: {device_name}")
        elif action == "off":
            device.turn_off()
            print(f"Admin o'chirdi: {device_name}")
        else:
            print("Noto'g'ri buyruq. 'on' yoki 'off' kiriting.")
            return False
        return True


def main():
    home = SmartHome()

    lamp = SmartDevice("Yotoqxona chirog'i")
    tv = SmartDevice("Televizor")
    camera = SmartDevice("Xavfsizlik kamerasi", restricted=True)
    thermostat = SmartDevice("Termostat", restricted=True)

    home.add_device(lamp)
    home.add_device(tv)
    home.add_device(camera)
    home.add_device(thermostat)

    guest = Guest("Mehmon")
    admin = Admin("Admin")

    print("\n=== Smart Uy Tizimiga Xush Kelibsiz ===\n")

    while True:
        print("\n1. Mehmon sifatida boshqarish")
        print("2. Admin sifatida boshqarish")
        print("3. Qurilmalarni ko'rish")
        print("4. Chiqish")
        choice = input("\nTanlovingiz (1-4): ").strip()

        if choice == '1':
            print("\nMehmon uchun mavjud qurilmalar:")
            for d in home.list_available_for_guest():
                print(f"  - {d.get_name()}")
            name = input("\nQurilma nomi: ").strip()
            action = input("Amal (on/off): ").strip().lower()
            guest.control_device(home, name, action)

        elif choice == '2':
            print("\nAdmin barcha qurilmalarga kirishi mumkin:")
            for d in home.list_devices():
                print(f"  - {d.get_name()}")
            name = input("\nQurilma nomi: ").strip()
            action = input("Amal (on/off): ").strip().lower()
            admin.control_device(home, name, action)

        elif choice == '3':
            print("\nBarcha qurilmalar holati:")
            for d in home.list_devices():
                print(f"  - {d.get_status()}")

        elif choice == '4':
            print("Dastur tugadi. Xayr!")
            break

        else:
            print("Noto'g'ri tanlov. 1-4 oralig'ida raqam kiriting.")


if __name__ == "__main__":
    main()
