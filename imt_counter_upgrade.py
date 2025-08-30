import asyncio
import time
async def get_input():
    weight = int(input("Введите ваш вес: "))
    height = int(input("Введите ваш рост: "))
    imt = weight / height ** 2 * 10000
    await count(imt)

async def count(imt):
    print(f"Ваш ИМТ: {imt}")
    if imt <= 16:
        print("Выраженный дефицит")
    elif 16 <= imt < 18.5:
        print("Дефицит")
    elif 18.5 <= imt < 25:
        print("Норма")
    elif 25 <= imt < 30:
        print("Предожирение")
    elif 30 <= imt < 35:
        print("Ожирение первой степени")
    elif 35 <= imt < 40:
        print("Ожирение второй степени")
    else:
        print("Ожирение третьей степени")

async def main():
    while True:
        await get_input()


if __name__ == "__main__":
    print("Определение индекса массы тела (ИМТ)")
    print("Формула ИМТ: вес/рост в квадрате")
    print("Для выхода нажмите Ctrl+C\n")
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Остановка программы...")
        time.sleep(1)