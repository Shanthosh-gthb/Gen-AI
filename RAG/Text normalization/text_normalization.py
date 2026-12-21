import re
class TextNormalization:
    def __init__(self,data):
        if type(data) == str:
            self.data=data
        else:
            print('Invalid data type')
            exit()
    def remove_html_tags(self,data:str)->str:
        self.data=re.sub(r'</?[a-zA-Z0-9]+>','',self.data)
    def remove_URLs(self)->str:
        self.data=re.sub(r'https?://www\.[a-zA-Z0-9]+\.[a-zA-Z0-9]{2,}','',self.data)
    def lower_case(self)->str:
        self.data=self.data.lower().strip()
