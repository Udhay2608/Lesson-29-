class India():
    def capital(self):
        print("New Delhi is the capital of India")
    def language(self):
        print("Hindi is the most used language in India")
    def type(self):
        print("India is an emerging counrty")
class USA():
    def capital(self):
        print("Washington DC is the capital of India")
    def language(self):
        print("Engish is the most used language in India")
    def type(self):
        print("USA is a highly developed counrty")
obj_ind=India()
obj_usa=USA()
for country in (obj_ind,obj_usa):
    country.capital
    country.language
    country.type