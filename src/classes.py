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
    def method7(self):
        pass
    
    def method8(self):
        pass
    
    def method9(self):
        pass
    
    def method10(self):
        pass
    
    def method11(self):
        pass
    
    def method12(self):
        pass
        