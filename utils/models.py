from pydantic import BaseModel
from typing import Union, Optional
from datetime import datetime
import json
from utils import default_header_user_agent
class API(BaseModel):
    desc: str = "Default"
    url: str
    method: str = "GET"
    header: Optional[Union[str, dict]] = default_header_user_agent()
    data: Optional[Union[str, dict]]
    def replace_data(self, content: Union[str, dict], phone: str) -> str:
        if phone:
            content = str(content).replace("[phone]", phone).replace(
                "[timestamp]", self.timestamp_new()).replace("'", '"')
        try:
            return json.loads(content.replace("'", '"'))
        except:
            return content
    def timestamp_new(self) -> str:
        return str(int(datetime.now().timestamp()))
    def handle_API(self, phone: str=None):
        if phone:
            if self.header == "":
                self.header = {}
                self.header['Referer'] = self.url
        self.header = self.replace_data(self.header, phone)
        if not self.header.get('Referer'):
            self.header['Referer'] = self.url
        self.data = self.replace_data(self.data, phone)
        self.url = self.replace_data(self.url, phone)
        return self