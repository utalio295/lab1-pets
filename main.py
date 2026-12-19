import json
import xml.etree.ElementTree as ET


# Собственное исключение
class AgeError(Exception):
    pass


# Класс домашнего животного
class Pet:

    def __init__(self, name, animal_type, age):
        if not isinstance(age, int) or isinstance(age, bool):
            raise ValueError("Возраст должен быть целым числом")

        if age < 0:
            raise AgeError("Возраст не может быть отрицательным")

        self.name = name
        self.animal_type = animal_type
        self.age = age

    def show_info(self):
        print("Кличка:", self.name)
        print("Вид:", self.animal_type)
        print("Возраст:", self.age)


# Класс для работы со списком животных
class PetList:

    def __init__(self):
        self.pets = []

    # Добавление животного
    def add_pet(self):
        name = input("Введите кличку: ")
        animal_type = input("Введите вид животного: ")
        age = int(input("Введите возраст: "))

        pet = Pet(name, animal_type, age)
        self.pets.append(pet)

        print("Животное добавлено!")

    # Вывод списка животных
    def show_pets(self):
        if len(self.pets) == 0:
            print("Список животных пуст!")
            return

        for i in range(len(self.pets)):
            print("\nЖивотное №", i + 1)
            self.pets[i].show_info()

    # Удаление животного
    def delete_pet(self):
        if len(self.pets) == 0:
            print("Список животных пуст!")
            return

        self.show_pets()

        number = int(input("Введите номер животного: "))

        if number < 1 or number > len(self.pets):
            print("Животного с таким номером нет!")
        else:
            self.pets.pop(number - 1)
            print("Животное удалено!")

    # Сохранение в JSON
    def save_json(self):
        data = []

        for pet in self.pets:
            animal = {
                "name": pet.name,
                "animal_type": pet.animal_type,
                "age": pet.age
            }

            data.append(animal)

        with open("pets.json", "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

        print("Данные сохранены в pets.json!")

    # Загрузка из JSON
    def load_json(self):
        with open("pets.json", "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Неверная структура JSON!")

        new_pets = []

        for animal in data:
            pet = Pet(
                animal["name"],
                animal["animal_type"],
                animal["age"]
            )

            new_pets.append(pet)

        self.pets = new_pets

        print("Данные загружены из pets.json!")

    # Сохранение в XML
    def save_xml(self):
        root = ET.Element("pets")

        for pet in self.pets:
            animal = ET.SubElement(root, "pet")

            ET.SubElement(animal, "name").text = pet.name
            ET.SubElement(animal, "animal_type").text = pet.animal_type
            ET.SubElement(animal, "age").text = str(pet.age)

        tree = ET.ElementTree(root)

        ET.indent(tree, space="    ")

        tree.write("pets.xml", encoding="utf-8", xml_declaration=True)

        print("Данные сохранены в pets.xml!")

    # Загрузка из XML
    def load_xml(self):
        tree = ET.parse("pets.xml")
        root = tree.getroot()

        if root.tag != "pets":
            raise ValueError("Неверная структура XML!")

        new_pets = []

        for animal in root.findall("pet"):
            name = animal.findtext("name")
            animal_type = animal.findtext("animal_type")
            age = int(animal.findtext("age"))

            if name is None or animal_type is None:
                raise ValueError("Не хватает данных о животном!")

            pet = Pet(name, animal_type, age)

            new_pets.append(pet)

        self.pets = new_pets

        print("Данные загружены из pets.xml!")


# Основная часть программы
pet_list = PetList()
while True:
    print("\n----- ДОМАШНИЕ ЖИВОТНЫЕ -----")
    print("1. Добавить животное")
    print("2. Показать животных")
    print("3. Удалить животное")
    print("4. Сохранить в JSON")
    print("5. Загрузить из JSON")
    print("6. Сохранить в XML")
    print("7. Загрузить из XML")
    print("0. Выйти")

    choice = input("Выберите действие: ")

    try:
        if choice == "1":
            pet_list.add_pet()

        elif choice == "2":
            pet_list.show_pets()

        elif choice == "3":
            pet_list.delete_pet()

        elif choice == "4":
            pet_list.save_json()

        elif choice == "5":
            pet_list.load_json()

        elif choice == "6":
            pet_list.save_xml()

        elif choice == "7":
            pet_list.load_xml()

        elif choice == "0":
            print("Программа завершена!")
            break

        else:
            print("Такого пункта меню нет!")

    except AgeError as error:
        print("Ошибка:", error)

    except FileNotFoundError:
        print("Ошибка: файл не найден!")

    except json.JSONDecodeError:
        print("Ошибка: неправильный формат JSON!")

    except ET.ParseError:
        print("Ошибка: неправильный формат XML!")

    except ValueError:
        print("Ошибка: введите целое число или проверьте данные файла!")

    except (KeyError, TypeError):
        print("Ошибка: неправильная структура данных в файле!")

    except OSError:
        print("Ошибка при работе с файлом!")