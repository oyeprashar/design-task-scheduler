from src.models.greeting_printing_worker import GreetingPrintingModel
from src.worker.worker import Worker
import json


class GreetingPrintingWorker(Worker):


    def execute(self, task):
        greetingPayload  = GreetingPrintingModel(**json.loads(task.body))
        print(greetingPayload.greeting," ",greetingPayload.name)