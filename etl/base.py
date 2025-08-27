class Pipeline:
    def extract(self):
        raise NotImplementedError
    
    def transform(self, df):
        raise NotImplementedError
    
    def load(self, df):
        raise NotImplementedError
    
    def run(self):
        data = self.extract()
        transformed = self.transform(data)
        self.load(transformed)