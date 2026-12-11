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

def ask_request(journal: RepairJournal) -> RepairRequest | None:
    '''
    ## Поиск заявки по заданному номеру заявки.
    Получает объект класса `RepairJournal`, запрашивает номер заявки и возвращает заявку класса `RepairRequest` либо `None`.
    ### **Параметры:**
    - `journal` - объекта класса `RepairJournal`.
    '''
    req_id = input('Введите номер заявки: ')
    request = journal.find_req(req_id)
    if request is None:
        print('Ошибка: заявка с таким номером не найдена.')
    return request

def save_to_file(journal: RepairJournal):
    columns = ['ticket_id', 'well_id', 'issue', 'priority', 'status', 'worker']
    rows = [req.showme() for req in journal.orders]
    table = pd.DataFrame(rows, columns=columns)
    table.to_csv('data/state.csv', index = False)


def main():
    try:
        file = pd.read_csv('data/state.csv').fillna("")
    except FileNotFoundError:
        file = pd.read_csv('data/seed.csv').fillna("")
        file.to_csv('data/state.csv', index = False)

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
        ans = ''
        menu()
        choice = input('Введите номер команды: ').strip()
        if choice == '0':
            print('Выход...')

        elif choice == '1':
            print('----- НАЗНАЧЕНИЕ БРИГАДЫ -----')
            request = ask_request(journal)
            if request:
                worker = input('Введите бригаду: ')
                ans = request.assign_crew(worker) 
                print(ans)

        elif choice == '2':
            print('----- ЗАКРЫТИЕ ЗАЯВКИ -----')
            request = ask_request(journal)
            if request:
                ans = request.close_req()
                print(ans)
                
        elif choice == '3':
            print('----- ИСПРАВЛЕНИЕ ОПИСАНИЯ -----')
            request = ask_request(journal)
            if request:
                issue = input(f'Введите новое описание заявки {request.req_id}: ')
                ans = request.fix_desc(issue)
                print(ans)

        elif choice == '4':
            print('----- ИЗМЕНЕНИЕ ПРИОРИТЕТА -----')
            request = ask_request(journal)
            if request:
                prior = input(f'Введите новый приоритет заявки {request.req_id}: ')
                ans = request.change_priority(prior)
                print(ans)

        elif choice == '5':
            print('----- РЕГИСТРАЦИЯ НОВОЙ ЗАЯВКИ ------')
            req_id = input('Введите номер новой заявки: ')
            well = input('Введите номер скважины: ')
            issue = input('Введите описание новой заявки: ')
            prior = input('Введите приоритет новой заявки: ')
            ans = journal.register_req(req_id, well, issue, prior)
            print(ans)

        elif choice == '6':
            print('----- ПОИСК КАРТОЧКИ ПО НОМЕРУ -----')
            request = ask_request(journal)
            if request:
                ans = (
                    f'Номер заявки: {request.req_id}\n'
                    f'Скважина: {request.well}\n'
                    f'Описание заявки: {request.issue}\n'
                    f'Приоритет: {request.prior}\n'
                    f'Статус: {request.status}\n'
                    f'Бригада: {request.worker if request.worker else "нет"}\n'
                    )
                print(ans)


        elif choice == '7':
            print('-----ОТКРЫТЫЕ ЗАЯВКИ ПО СКВАЖИНЕ-----')
            well = input('Введите номер скважины: ').strip().upper()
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
            if len(req_id) < 2 or not req_id.startswith('R') or not req_id[1:].isdigit():
                print('Ошибка: используйте формат R01')
            else:
                confirm = input('подтвердите удаление(да/нет): ').strip().lower()
                if confirm not in ['да', 'нет']:
                    print('Ошибка: введите только да или нет')
                else:
                    ans = journal.del_req(req_id, confirm)
                    print(ans)
        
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
                    ans = f'Успешно: переведены заявки: {', '.join(result)}'
                    print(ans)

        else:
            print('Неверный ввод!')

        if 'Успешно' in ans:
            save_to_file(journal)



if __name__ == '__main__':
    main()
