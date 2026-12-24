#!/usr/bin/env python3

from datetime import date
import pandas as pd
import sys


class SmartphoneResearch:
    def __init__(self, file_str):
        self.today_date = date.today()
        self.file_str = file_str

    def get_info_html(self):
        text = ""
        segments = []
        output_segms = []
        dict_list = []
        with open(self.file_str, "r") as file:
            text = file.read()
            text = text.split("товар и мы постараемся его найти!")[1]
            text = text.split("Вы недавно смотрели")[0]
        text = text.replace(" <h", "\n<h")
        lines = text.split("\n")
        rlines = []
        for line in lines:
            stw = True
            if line.startswith("<htt"):
                stw = False
            if line.startswith("/"):
                stw = False
            if line.endswith(">"):
                stw = False
            if line == "":
                stw = False
            if line.startswith("В наличии"):
                stw = False
            if line.startswith("Пункты"):
                stw = False
            if line.startswith("Доставим"):
                stw = False
            if line.find("Старт продаж") != -1:
                stw = False
            if line.find("www") != -1:
                stw = False
            if line.find("✕") != -1:
                stw = False
            if line.find("dns") != -1:
                stw = False
            if line.find("product") != -1:
                stw = False
            if line.find("smartfon") != -1:
                stw = False
            if stw:
                rlines.append(line)
        text = " ".join(rlines)
        text = text.replace("Нет в наличии ", "Купить ")
        text = text.replace("Купить ", "Купить\n")
        with open("out.txt", "w") as outfile:
            outfile.write(text)
        lines = text.split("\n")
        rlines = []
        for i, line in enumerate(lines):
            if line.startswith("Фотография"):
                line = line.split("Фотография готовится ")[1]
            else:
                pos1 = line.find('"')
                if pos1 > 6:
                    line = "".join(list(line)[pos1-3:])
                    pos1 = line.find('"')
                if pos1 != -1:
                    pos2 = line.find('"', pos1+1)
                line = "".join(list(line)[pos2-pos1:])
                pos3 = line.find(("".join(list(line)[0:pos2-pos1+1])), 1)
                line = "".join(list(line)[:pos3-1]) + \
                    "".join(list(line)[pos3+pos2-pos1:])
            rlines.append(line)
        self.lines = rlines
        return 1

    def get_info_dict(self):
        dict_list = []
        for i, line in enumerate(self.lines):
            dict_phone = {}
            if line.find("Смартфон ") != -1:
                phone = line.split("Смартфон ")[1]
                pos = phone.find(' ')
                vendor = "".join(list(phone)[:pos])
                dict_phone["Бренд"] = vendor
                phone = "".join(list(phone)[pos+1:])
                pos = phone.find(" ГБ")
                model = "".join(list(phone)[:pos])
                models = model.split(" ")
                models.pop()
                model = " ".join(models)
                dict_phone["Модель"] = model
            else:
                dict_phone["Бренд"] = "-"
                dict_phone["Модель"] = "-"

            if line.find("Сравнить ") != -1:
                rate = line.split("Сравни")[1]
                if rate.find(" *") != -1:
                    if rate.find("отзыв") != -1:
                        rews = rate.split("|")[1]
                        rews = rews.split(" ")[0]
                    else:
                        rews = "-"
                    rate = rate.split(" *")[1]
                else:
                    rate = "-"
                    rews = "-"
                dict_phone["Рейтинг"] = rate
                dict_phone["Отзывы"] = rews
            else:
                dict_phone["Рейтинг"] = "-"
                dict_phone["Отзывы"] = "-"

            if line.find(" ГБ ") != -1:
                color = line.split("ГБ ")[1]
                color = color.split(" ")[0]
                dict_phone["Цвет"] = color
            else:
                dict_phone["Цвет"] = "-"

            if line.find("Дисплей:") != -1:
                display = line.split("Дисплей: ")[1]
                if display.find(" Гц") != -1:
                    disp_flag = False
                else:
                    disp_flag = True
                pos = display.find('"')
                diag = "".join(list(display)[:pos])
                dict_phone["Диагональ"] = diag
                screen = display.split(", ")[1]
                dict_phone["Экран_(размер)"] = screen
                if disp_flag:
                    screen = display.split(", ")[2]
                    pos = screen.find(" Связь")
                    screen = "".join(list(screen)[:pos])
                    dict_phone["Экран_(тип)"] = screen
                    dict_phone["Экран_(Гц)"] = "-"
                else:
                    screen = display.split(", ")[2]
                    if screen.find(" Гц") == -1:
                        dict_phone["Экран_(тип)"] = screen
                        display = display.split(", ")[3]
                        pos = display.find(" Связь")
                        screen = "".join(list(display)[:pos])
                        dict_phone["Экран_(Гц)"] = screen[:-3]
                    else:
                        dict_phone["Экран_(тип)"] = "-"
                        pos = screen.find(" Связь")
                        screen = "".join(list(screen)[:pos])
                        dict_phone["Экран_(Гц)"] = screen[:-3]

            else:
                dict_phone["Диагональ"] = "-"
                dict_phone["Экран_(размер)"] = "-"
                dict_phone["Экран_(тип)"] = "-"
                dict_phone["Экран_(Гц)"] = "-"

            if line.find("Связь:") != -1:
                connect = line.split("Связь: ")[1]
                pos1 = connect.find(', eSIM')
                pos2 = connect.find(', Nano-SIM')
                pos = 0
                if pos1 == -1:
                    pos = pos2
                else:
                    if pos1 < pos2 and pos2 > -1:
                        pos = pos1
                    if pos2 < pos1 and pos2 > -1:
                        pos = pos2
                    if pos2 == -1:
                        pos = pos1
                connect_type = "".join(list(connect)[:pos])
                dict_phone["Связь_(тип)"] = connect_type
                connect = "".join(list(connect)[pos+2:])
                if connect.find('Процессор:') != -1:
                    pos = connect.find('Процессор:')
                else:
                    pos = connect.find('Память')
                sim_type = "".join(list(connect)[:pos-1])
                dict_phone["Связь_(сим)"] = sim_type
            else:
                dict_phone["Связь_(тип)"] = "-"
                dict_phone["Связь_(сим)"] = "-"

            if line.find("Процессор:") != -1:
                proc = line.split("Процессор: ")[1]
                pos1 = proc.find(' Память')
                pos2 = proc.find(', ')
                if pos1 == -1:
                    dict_phone["Процессор_(тип)"] = "!!!!"
                    dict_phone["Процессор_(ядра)"] = "!!!!"
                else:
                    if pos2 != -1:
                        proc_type = "".join(list(proc)[:pos2])
                        dict_phone["Процессор_(тип)"] = proc_type
                        proc = "".join(list(proc)[pos2+2:])
                        proc_core = "".join(list(proc)[:pos1-pos2-2])
                        dict_phone["Процессор_(ядра)"] = proc_core
                    else:
                        proc_type = "".join(list(proc)[:pos1])
                        dict_phone["Процессор_(тип)"] = proc_type
                        dict_phone["Процессор_(ядра)"] = "-"
            else:
                dict_phone["Процессор_(тип)"] = "-"
                dict_phone["Процессор_(ядра)"] = "-"

            if line.find("Память (ОЗУ/ПЗУ):") != -1:
                mem = line.split("Память (ОЗУ/ПЗУ): ")[1]
                pos1 = mem.find(' Камера')
                pos2 = mem.find(' / ')
                if pos1 == -1:
                    pos1 = mem.find(' Питание')
                    if pos1 == -1:
                        dict_phone["Память_(ОЗУ)"] = "!!!!"
                        dict_phone["Память_(ПЗУ)"] = "!!!!"
                    else:
                        if pos2 != -1:
                            mem_ram = "".join(list(mem)[:pos2])
                            dict_phone["Память_(ОЗУ)"] = mem_ram
                            mem = "".join(list(mem)[pos2+3:])
                            mem_rom = "".join(list(mem)[:pos1-pos2-3])
                            dict_phone["Память_(ПЗУ)"] = mem_rom
                        else:
                            dict_phone["Память_(ОЗУ)"] = "####"
                            dict_phone["Память_(ПЗУ)"] = "####"
                else:
                    if pos2 != -1:
                        mem_ram = "".join(list(mem)[:pos2])
                        dict_phone["Память_(ОЗУ)"] = mem_ram
                        mem = "".join(list(mem)[pos2+3:])
                        mem_rom = "".join(list(mem)[:pos1-pos2-3])
                        dict_phone["Память_(ПЗУ)"] = mem_rom
                    else:
                        dict_phone["Память_(ОЗУ)"] = "####"
                        dict_phone["Память_(ПЗУ)"] = "####"
            else:
                dict_phone["Память_(ОЗУ)"] = "-"
                dict_phone["Память_(ПЗУ)"] = "-"

            if line.find("Защита от") != -1:
                protection = line.split("Защита от ")[1]
                pos1 = protection.find('-')
                pos2 = protection.find('[')
                if pos1 == -1:
                    pos1 = 100
                if pos1 < pos2:
                    pos = pos1
                else:
                    pos = pos2
                protection = "".join(list(protection)[:pos])
                dict_phone["Защита_от"] = protection
            else:
                dict_phone["Защита_от"] = "-"

            if line.find("Камера:") != -1:
                camera = line.split("Камера:")[1]
                pos = camera.find(' Мп')
                camera = "".join(list(camera)[:pos])
                dict_phone["Камера(Мп)"] = camera
            else:
                dict_phone["Камера(Мп)"] = "-"

            if line.find(" мА*ч") != -1:
                bat = line.split(" мА*ч")[0]
                bat_lines = bat.split(", ")
                bat = bat_lines[len(bat_lines)-1]
                dict_phone["Батарея(мА*ч)"] = bat
            else:
                dict_phone["Батарея(мА*ч)"] = "-"

            if line.find(" ₽") != -1:
                price = line.split(" ₽")[0]
                price = "".join(price.split(" ")[-2:])
                dict_phone["Цена_руб."] = price
            else:
                dict_phone["Цена_руб."] = "-"

            dict_list.append(dict_phone)
        self.dict_list = dict_list
        return 1


def prepare_report(file_str):
    report = SmartphoneResearch(file_str)
    report.get_info_html()
    print(f"Всего записей: {len(report.lines)}")
    # for i in range(3, 5):
    #    print(report.lines[i])
    report.get_info_dict()
    df = pd.DataFrame(report.dict_list)
    df.to_csv("ready_phones.csv", index=None)
    text = "\n".join(report.lines)
    with open("out1.txt", "w") as outfile:
        outfile.write(text)
    # with open("phones.txt", "w") as output:
    #    output.writelines(lines)


def main(file_str):
    try:
        prepare_report(file_str)
    except Exception as e:
        print(f"Возникла ошибка при подготовке файла: {e}")


if __name__ == '__main__':
    if len(sys.argv) == 2:
        main(sys.argv[1])
    else:
        print("Некорректное количество аргументов. Необходим один аргумент с адресом к файлу для обработки.")
