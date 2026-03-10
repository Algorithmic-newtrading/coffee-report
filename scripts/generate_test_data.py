import csv
import random
from datetime import datetime, timedelta

# Список имён студентов (30 человек)
students = [
    "Иван Кузнецов", "Дмитрий Морозов", "Михаил Павлов", "Никита Соловьев",
    "Алексей Смирнов", "Сергей Козлов", "Павел Новиков", "Артем Григорьев",
    "Елена Волкова", "Дарья Петрова", "Татьяна Васильева", "Анна Белова",
    "Ольга Новикова", "Виктория Федорова", "Мария Соколова", "Александр Попов",
    "Владимир Лебедев", "Константин Николаев", "Григорий Зайцев", "Роман Богданов",
    "Наталья Семенова", "Ирина Фролова", "Светлана Морозова", "Юлия Васильева",
    "Анастасия Козлова", "Екатерина Павлова", "Кирилл Степанов", "Денис Яковлев",
    "Антон Макаров", "Валерия Соколова"
]

# Предметы
exams = ["Математика", "Физика", "Программирование", "Английский", "История"]

# Настроения
moods = ["отл", "норм", "устал", "зомби", "не выжил", "труп", "легенда"]

# Генерируем данные за 30 дней
start_date = datetime(2024, 6, 1)
dates = [start_date + timedelta(days=i) for i in range(30)]

# Создаём CSV файл в корневой папке
with open('students_coffee.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['student', 'date', 'coffee_spent', 'sleep_hours', 'study_hours', 'mood', 'exam'])
    
    for student in students:
        # У каждого студента свой базовый уровень кофе
        base_coffee = random.randint(100, 800)
        
        for date in dates:
            # С вероятностью 10% студент не пил кофе в этот день
            if random.random() < 0.1:
                coffee = 0
            else:
                # Добавляем случайные колебания
                coffee = base_coffee + random.randint(-50, 150)
                coffee = max(0, coffee)  # не ниже 0
            
            sleep = round(random.uniform(2, 9), 1)
            study = random.randint(2, 12)
            mood = random.choice(moods)
            exam = random.choice(exams)
            
            writer.writerow([
                student,
                date.strftime('%Y-%m-%d'),
                coffee,
                sleep,
                study,
                mood,
                exam
            ])

print(f"✅ Сгенерировано {len(students)} студентов за {len(dates)} дней")
print(f"📁 Файл: students_coffee.csv")
print(f"📊 Всего записей: {len(students) * len(dates)}")