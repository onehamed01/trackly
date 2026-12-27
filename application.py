import random
class Application:
    def __init__(self, company_name, job_title, location, status):
        self.application_id = random.randint(100, 999)
        self.company_name = company_name
        self.job_title = job_title
        self.location = location
        self.status = status
    
    @property
    def application_id(self):
        return self.application_id
    
