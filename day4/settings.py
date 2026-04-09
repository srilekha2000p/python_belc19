from abc import ABC, abstractmethod

class BaseDownstreamService(ABC):
    @abstractmethod
    def ask_settings_data(self) -> dict:
        pass

class TaxDownstreamService(BaseDownstreamService):
    def ask_settings_data(self) -> dict:
        #Make an API call to the service
        #Get the value and return
        return {"taxSettings":{"settings1":True, "settings2": False}}
    
class CommerceDownstreamService(BaseDownstreamService):
    def ask_settings_data(self) -> dict:
        #Make an API call to the service
        #Get the value and return
        return {"commerceSettings":{"settings1":False, "settings2": False}}
    
class ReportingDownstreamService(BaseDownstreamService):
    def ask_settings_data(self) -> dict:
        #Make an API call to the service
        #Get the value and return
        return {"reportingSettings":{"settings1":True, "settings2": False}}
    
class ProcessDownstreamServices:
    def process_downstream(self, downstream_list: list[BaseDownstreamService]) -> list[dict]:
        results = list[dict]()
        for downstream in downstream_list:
            results.append(downstream.ask_settings_data())

        return results
    
p=ProcessDownstreamServices()
data = p.process_downstream([TaxDownstreamService(), ReportingDownstreamService(), CommerceDownstreamService()])
print(data)