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

    def assign_crew(self):
        pass

    def close_req(self):
        pass
    
    def fix_desc(self):
        pass
    
    def change_priority(self):
        pass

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
    
    def find_req(self):
        pass

    #Дальше твое Асечкчкчкчкчкчк, пиши как хочешь
    def find_w(self, well):
        result = []
        for order in self.orders: #перебор всех заявок
            if order.well == well and order.status == 'новая' or order.status == 'в работе':
                result.append(order) 
        return result
    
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
        