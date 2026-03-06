lass Circle:
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def area(self):
        return self._radius ** 2 * 3.14159
############################################################################################################
class Temperature:
    def __init__(self):
        self._celsius = 0

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value >= -273.15:
            self._celsius = value

############################################################################################################
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height


############################################################################################################
class Config:
    def __init__(self):
        self._port = 80

    @property 
    def port(self):
        return self._port


    @port.setter
    def port(self, value):
        try:
            self._port = int(value)
        except ValueError:
            pass
        
############################################################################################################
class Converter:
    def __init__(self):
        self._meters = 0


    @property
    def meters(self):
        return self._meters


    @meters.setter
    def meters(self, value):
        if value >= 0:
            self._meters = value

    @property
    def kilometers(self):
        return self._meters / 1000

    @kilometers.setter
    def kilometers(self, value):
        if value >= 0:
            self._meters = value * 1000