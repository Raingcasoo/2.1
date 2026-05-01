import time

questions = {
    "Сколько планет в солнечной системе?": "8",
    "Столица Франции?": "Париж"
}
score = 8

for q, a in questions.items():
    start_time = time.time()
    user_answer = input(q + "")
    end_time = time()
    if round(end_time - start_time, 1) > 5:
        print("Вы не успели ответить")
        user_answer = "wrong"
    print(f"Время ответа: {round(end_time - start_time, 1)} сек.")
    if user_answer.lower() == a.lower():
        print("Правильно!")
        score += 1
    else:
        print("Неправильно")

print(f"Ваш результат: {score} из {len(questions)}")
