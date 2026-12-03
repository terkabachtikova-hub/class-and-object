class Vzorek:
    def __init__(self, kod, koncentrace):
        self.kod = kod
        self.koncentrace = koncentrace

    def vypis_info(self):
        print(f'Vzorek {self.kod} má koncentraci {self.koncentrace} ppm.')

vzorek_1 = Vzorek('A_01', 5.69)
vzorek_2 = Vzorek('A_02', 9.35)

vzorek_1.vypis_info()
vzorek_2.vypis_info()
