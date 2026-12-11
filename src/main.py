import pandas as pd
from classes import RepairJournal, RepairRequest

def menu():
    """
    ## Отрисовка главного меню в терминале.
    Выводит рамку с нумерованными командами, выход по `0`.
    """
    commands = (
        '1. Назначить бригаду',
        '2. Закрыть заявку',
        '3. Исправить описание',
        '4. Изменить приоритет',
        '5. Зарегестрировать новую заявку',
        '6. Найти карточку по номеру',
        '7. Открытые заявки по скважине',
        '8. Удалить новую заявку',
        '9. Очередь заявок',
        '10. Загрузка бригад',
        '11 Скважины с 2 и более открытыми заявками',
        '12. Передать заявки другой бригаде',
        '0. Выйти')
    size = 100
    line = '+' + '-' *size + '+'
    print(f'{line}\n|{'ЖУРНАЛ':^{size}}|\n{line}')
    for com in commands:
        print(f'|{com:^{size}}|')
    print(line)


    

def main():
    file = pd.read_csv('data/seed.csv').fillna("")
    ids = list(file['ticket_id'])
    wells = list(file['well_id'])
    issues = list(file['issue'])
    priors = list(file['priority'])
    statuses = list(file['status'])
    workers = list(file['worker'])

    orders = []
    for i in range(len(ids)):
        request = RepairRequest(ids[i], wells[i], issues[i], priors[i], statuses[i], workers[i])
        orders.append(request)

    journal = RepairJournal(orders)

    choice = ''
    while choice != '0':
        menu()
        choice = input('Введите номер команды: ')
        if choice == '0':
            print('Выход...')

        elif choice == '1':
            print('Назначение бригады...')

        elif choice == '2':
            print('Закрытие заявки...')

        elif choice == '3':
            print('Исправление описания...')

        elif choice == '4':
            print('Изменение приоритета...')

        elif choice == '5':
            print('Регистрация новой заявки...')

        elif choice == '6':
            print('Поиск карточки по номеру...')

        elif choice == '7':
            print('-----ОТКРЫТЫЕ ЗАЯВКИ ПО СКВАЖИНЕ-----')
            well = input('Введите номер скважины: ')
            if len(well)!= 3 or not well.startswith('W') or not well[1:].isdigit():
                print('Ошибка: формат W01')
            else:
                result = journal.find_w(well)
                if len(result) == 0:
                    print('Открытые заявки не найдены')
                else:
                    for order in result:
                        print(order.req_id, order.well, order.issue, order.prior, order.status, sep=", ")

        elif choice == '8':
            print('-----УДАЛЕНИЕ НОВОЙ ЗАЯВКИ-----')
            req_id = input('Введите номер заявки: ').strip().upper()
            if len(req_id) != 3 or not req_id.startswith('R') or not req_id[1:].isdigit():
                print('Ошибка: используйте формат R01')
            else:
                ans = input('подтвердите удаление(да/нет): ')
                if ans not in ['да', 'нет']:
                    print('Ошибка: введите только да или нет')
                else:
                    journal.del_req(req_id,ans)
        
        elif choice == '9':
            print('----- ОЧЕРЕДЬ ОТКРЫТЫХ ЗАЯВОК -----')
            result = journal.queue_req()
            if len(result) == 0:
                print('Открытых заявок нет')
            else:
                for order in result:
                    print(order.req_id, order.well, order.issue,
                          order.prior, order.status, sep=', ')

        elif choice == '10':
            print('-----ЗАГРУЗКА БРИГАД-----')
            result = journal.worker_load()
            if len(result) == 0:
                print('Заявок в работе нет')
            else:
                for i in range(len(result)):
                    if result[i] not in result[:i]:
                        print(result[i], result.count(result[i]), sep=', ')

        elif choice == '11':
            print('-----СКВАЖИНЫ С 2 И БОЛЕЕ ОТКРЫТЫМИ ЗАЯВКАМИ-----')
            result = journal.find_b_w()
            if len(result) == 0:
                print('Таких скважин нет')
            else:
                for well in result:
                    print(well)

        elif choice == '12':
            print('-----Передать заявки другой бригаде-----')
            old_worker = input('Введите старую бригаду: ').strip().title()
            new_worker = input('Введите новую бригаду: ').strip().title()
            if old_worker == '' or new_worker == '':
                print('Ошибка: название бригады не может быть пустым')
            elif old_worker == new_worker:
                print('Ошибка: выберите другую бригаду')
            else:
                result = journal.transfer_req(old_worker, new_worker)
                if len(result) == 0:
                    print('Заявки для перевода не найдены')
                else:
                    print('Переведены заявки:', ', '.join(result))

        else:
            print('Неверный ввод!')


if __name__ == '__main__':
    main()
