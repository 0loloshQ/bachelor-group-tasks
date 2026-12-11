class RepairRequest:
    '''
    ## Работа с заявками на ремонт.
    Принимает параметры заявки.
    ### **Параметры:**
    - `req_id` - номер заявки;
    - `well` - номер скважины;
    - `issue` - описание проблемы;
    - `prior` - приоритет;
    - `status` - статус заявки;
    - `worker` - назначенная бригада.
    '''
    def __init__(self, req_id, well, issue, prior, status='новая', worker=None): #значения по умолчанию, чтобы 
        self.req_id = req_id                                                     #не создавать больше переменных при новой заявке
        self.well = well
        self.issue = issue
        self.prior = prior
        self.status = status
        self.worker = worker if worker else None

    #1
    def assign_crew(self, worker):
        '''
        ## Назначение бригады.
        Назначает бригаду заявке со статусом `"новая"`.
        ### **Параметры:**
        - `worker` - назначаемая бригада.
        '''
        if self.status == 'в работе':
            ans = 'Ошибка: заявка уже в работе.'
        elif self.status == 'закрыта':
            ans = 'Ошибка: заявка закрыта.'
        elif not worker or not worker.strip():
            ans = 'Ошибка: пустое имя бригады.'
        else:
            self.status = 'в работе'
            self.worker = worker.strip()
            ans = f'Успешно: заявке {self.req_id} назначена бригада {self.worker}.'
        return ans

    #2
    def close_req(self):
        '''
        ## Закрытие заявки.
        Изменяет статус заявки с `"в работе"` на `"закрыта"`.
        '''
        if self.status == 'в работе':
            self.status = 'закрыта'
            ans = f'Успешно: заявка {self.req_id} закрыта.'
        else:
            ans = f'Ошибка: заявка не находится в работе.'
        return ans

    #3
    def fix_desc(self, issue):
        '''
        ## Изменение описания заявки.
        Принимает описание заявки и заменяет прошлое значение.
        ### **Параметры:**
        - `issue` - описание проблемы.
        '''
        if self.status == 'в работе':
            ans = 'Ошибка: заявка уже в работе.'
        elif self.status == 'закрыта':
            ans = 'Ошибка: заявка закрыта.'
        elif not issue or not issue.strip():
            ans = 'Ошибка: пустое описание заявки.'
        else:
            self.issue = issue.strip()
            ans = f'Успешно: изменено описание заявки {self.req_id}.'
        return ans

    #4
    def change_priority(self, prior):
        '''
        ## Изменение приоритета.
        Принимает приоритет (`обычный`, `высокий`) и заменяет прошлое значение.
        ### **Параметры:**
        - `prior` - приоритет.
        '''
        if self.status == 'закрыта':
            ans = 'Ошибка: заявка закрыта.'
        elif not prior or not prior.strip():
            ans = 'Ошибка: пустой приоритет заявки.'
        else:
            prior = prior.strip().lower()
            if prior not in ('обычный', 'высокий'):
                ans = 'Ошибка: недопустимый приоритет заявки.'
            elif prior == self.prior:
                ans = f'Приоритет не изменился: у заявки {self.req_id} уже установлен приоритет {self.prior}.'
            else:
                self.prior = prior
                ans = f'Успешно: изменен приоритет заявки {self.req_id}.'
        return ans

    def showme(self):
        '''
        ## `вспомогательная функция`
        Возвращает список параметров объекта типа `RepairRequest`.
        '''
        l = [self.req_id, self.well, self.issue, self.prior, self.status, self.worker]
        return l

class RepairJournal:
    """
    ## Журнал заявок на ремонт.
    Принимает список объектов класса `RepairRequest`.

    ### **Параметры:**
    * `orders` - список объектов класса `RepairRequest`.
    """
    def __init__(self, orders: list[RepairRequest] | None =None):
        self.orders = list(orders) if orders else [] #КОПИЯ журнала, чтобы на всякий случай

    #5
    def register_req(self, req_id, well, issue, prior):
        '''
        ## Регистрация новой заявки.
        Создаёт новую заявку типа `RepairRequest`. Созданная заявка получает статус `"новая"`, не имеет `бригады`.
        ### **Параметры:**
        - `req_id` - номер заявки;
        - `well` - номер скважины;
        - `issue` - описание проблемы;
        - `prior` - приоритет.
        '''
        if not (req_id and req_id.strip() and well and well.strip() and issue and issue.strip() and prior and prior.strip()):
            ans = 'Ошибка: все поля должны быть заполнены.'
        else:
            req_id = req_id.strip().upper()
            well = well.strip().upper()
            issue = issue.strip()
            prior = prior.strip().lower()
            if self.find_req(req_id) is not None:
                ans = f'Ошибка: заявка с номером {req_id} уже существует.'
            elif prior not in ('обычный', 'высокий'):
                ans = 'Ошибка: недопустимый приоритет заявки.'
            else:
                req = RepairRequest(req_id, well, issue, prior)
                self.orders.append(req)
                ans = f'Успешно: создана заявка с номером {req_id}.'
        return ans

    #6
    def find_req(self, req_id):
        '''
        ## Поиск заявки.
        Принимает номер заявки и ищет её в журнале типа `RepairJournal`, возвращает объект класса `RepairRequest` или `None`.
        ### **Параметры:**
        - `req_id` - номер заявки.
        '''
        req_id = req_id.strip().upper() if req_id else ''
        ans = None
        for request in self.orders:
            if request.req_id == req_id:
                ans = request
        return ans

    #Дальше твое Асечкчкчкчкчкчк, пиши как хочешь
    #7
    def find_w(self, well):
        well = well.strip().upper() if well else ''
        result = []
        for order in self.orders: #перебор всех заявок
            if order.well == well and (order.status == 'новая' or order.status == 'в работе'):
                result.append(order) 
        return result

    #8
    def del_req(self, req_id, ans):
        req_id = req_id.strip().upper() if req_id else ''
        ans = ans.strip().lower() if req_id else ''
        if ans == 'да':  
            for order in self.orders:  #перебор заявки
                if order.req_id == req_id:  #ищем заявку по номеру
                    if order.status == 'новая':  
                        self.orders.remove(order)
                        return f'Успешно: заявка {req_id} успешно удалена'
                    else:
                        return 'Ошибка: удалить можно только новую заявку'
            return 'Ошибка: заявка не найдена'
        else:
            return 'Удаление отменено'
    
    #9
    def sort_order(self, order):
        return (order.prior != 'высокий', order.req_id) #сначала высокий приоритет,затем номер заявки
    def queue_req(self):
        result = []  
        for order in self.orders:
            if order.status != 'закрыта':
                result.append(order) #все заявки,которые прошли,добавляем в список
        result.sort(key=self.sort_order) #сортируем заявки с помощью первой функции
        return result

    #10
    def worker_load(self):
        result = []
        for order in self.orders:
            if order.status == 'в работе':
                result.append(order.worker)
        return result

    #11
    def find_b_w(self):
        result = []  
        for order in self.orders:  
            if order.status == 'новая' or order.status == 'в работе':  #проверяем, открыта ли заявка
                count = 0  #счётчик заявок
                for other in self.orders:  #перебираем все заявки повторно
                    if other.well == order.well and (other.status == 'новая' or other.status == 'в работе'):
                        count += 1  
                if count >= 2 and order.well not in result:  
                    result.append(order.well) 
        return result 

    #12
    def transfer_req(self, old_worker, new_worker): #старая и новая бригада
        old_worker = old_worker.strip() if old_worker else ''
        new_worker = new_worker.strip() if new_worker else ''
        result = [] 
        for order in self.orders:  #перебор всех заявок
            if order.status == 'в работе' and order.worker.upper() == old_worker.upper():
                order.worker = new_worker  #меняем бригаду
                result.append(order.req_id)  
        return result
        