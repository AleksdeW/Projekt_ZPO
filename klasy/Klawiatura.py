class Klawiatura:
  def __init__(self):
    self.tekst = ""
    self.tajny_kod = "2137" #trzeba wybrac jakis kod
    
  def dopisz_znak(self, znak):
    self.tekst += znak

  def cofnij(self):
    self.tekst = self.tekst[:-1]

  def sprawdz_jackpot(self):
    if (self.tajny_kod == self.tekst):
      return True
    else:
      return False

  def ok(self):
    wynik = self.tekst
    self.tekst = ""
    return wynik
    
