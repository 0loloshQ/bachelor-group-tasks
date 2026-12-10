class RepairRequest:
    '''
    ## Работа с заявками на ремонт.
    **Параметры:**
    - `req_id` - *номер заявки,*
    - `well` - *номер скважины,*
    - `issue` - *описание проблемы,* 
    - `prior` - *приоритет,*
    - `status` - *статус заявки,*
    - `worker` - *назначенная бригада.*
    '''
    def __init__(self, req_id, well, issue, prior, status='новая', worker=None): #значения по умолчанию, чтобы
        self.req_id = req_id                                                     #не создавать больше переменных
        self.well = well                                                         #при новой заявке
        self.issue = issue
        self.prior = prior
        self.status = status
        self.worker = worker if worker else None

    def assign_crew(self, worker):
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
        if self.status == 'в работе':
            self.status = 'закрыта'
            ans = f'Успешно: заявка {self.req_id} закрыта.'
        else:
            ans = f'Ошибка: заявка не находится в работе.'
        return ans
    
    def fix_desc(self, issue):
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
    
    def change_priority(self):
        pass

    def showme(self):
        l = [self.req_id, self.well, self.issue, self.prior, self.status, self.worker]
        return l

class RepairJournal:
    """
    ## Журнал заявок на ремонт.
    Принимает список объектов `RepairRequest`.

    **Параметры:**
    * `orders` - список объектов `RepairRequest`.
    """
    def __init__(self, orders=None):
        self.orders = list(orders) if orders else [] #КОПИЯ журнала, чтобы на всякий случай

    def register_req(self):
        pass
    
    def find_req(self, req_id):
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
        