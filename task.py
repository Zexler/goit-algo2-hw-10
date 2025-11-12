# Визначення класу Teacher
class Teacher:
    '''Ініціалізація викладача з ім'ям, прізвищем, віком, email та предметами'''
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        # Множина для зберігання призначених предметів
        self.assigned_subjects = set()
        
def create_schedule(subjects, teachers):
    '''
    Призначає викладачів на предмети, використовуючи жадібний алгоритм
   
    Стратегія:
    1. На кожному кроці шукаємо викладача, який може покрити
       максимальну кількість ще не покритих предметів.
    2. Якщо таких викладачів декілька, обираємо наймолодшого.
    '''

    # Створюємо копію множини предметів, які потрібно покрити
    subjects_to_cover = set(subjects)

    # Створюємо копію списку доступних викладачів
    available_teachers = list(teachers)

    # Список викладачів, яких ми обрали для розкладу
    final_schedule = []

    # Цикл, поки є предмети для покриття
    while subjects_to_cover:
        # Ініціалізація змінних для пошуку найкращого викладача
        best_teacher = None
        max_subjects_covered = 0

        # Пошук найкращого кандидата
        for teacher in available_teachers:
            # Знаходимо, які *нові* предмети може покрити цей викладач
            subjects_can_cover = teacher.can_teach_subjects.intersection(subjects_to_cover)
            count = len(subjects_can_cover)

            if count > max_subjects_covered:
                # Знайшли викладача, який покриває більше предметів
                max_subjects_covered = count
                best_teacher = teacher
            elif count == max_subjects_covered and count > 0:
                # Якщо кількість покритих предметів однакова, обираємо наймолодшого викладача
                if teacher.age < best_teacher.age:
                    best_teacher = teacher

        # Обробка результатів пошуку
        if best_teacher:
            # Знайшли викладача, додаємо його до розкладу
            final_schedule.append(best_teacher)

            # Предмети, які ми йому призначаємо
            assigned = best_teacher.can_teach_subjects.intersection(subjects_to_cover)
            best_teacher.assigned_subjects = assigned

            # Оновлюємо множину предметів для покриття
            subjects_to_cover -= assigned

            # Видаляємо призначеного викладача зі списку доступних викладачів
            available_teachers.remove(best_teacher)
        else:
            # Якщо не знайшли жодного викладача, який може покрити залишені предмети, 
            # повертаємо None
            return None
        
    # Якщо цикл завершився успішно, повертаємо сформований розклад
    return final_schedule

if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    # Створення списку викладачів
    teachers = [
        Teacher('Олександр', 'Иваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'})
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        total_subjects_covered = set()
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"    Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
            total_subjects_covered.update(teacher.assigned_subjects)

        print(f"Загалом покрито предметів: {len(total_subjects_covered)} з {len(subjects)}")
        print(f"Всього залучено викладачів: {len(schedule)}")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
