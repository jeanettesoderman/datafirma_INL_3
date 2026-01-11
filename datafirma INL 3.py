"""
Det här är vårt program för att hålla koll på datorer :)
=========================================================

Vi har byggt gjort ett litet system där man kan spara och hantera olika datorer.
De viktigaste sakerna man kan göra är:
- Se alla datorer vi har i vår lista
- Hitta datorer inom ett visst prisintervall (vår första userstorie)
- Ha en egen lista med favoritdatorer (vår andra userstorie)
- Använda snygga popupfönster för att göra allt (vår tredje userstorie)

Vi sparar all information i JSON-filer och har gjort ett grafiskt 
gränssnitt som gör det enkelt att använda programmet.

Våra userstories - här är varför vi valde dem:
--------------------------------------------------
1. Popupfönster: Vi tyckte det var roligare och snyggare än att skriva i terminalen. Det känns mer
   som ett riktigt program.
2. Prisfiltrering: Vi tänkte att det är så här vi själva letar när vi shoppar - man har ofta en budget
   man vill hålla sig till.
3. Favoritlista: Precis som när man shoppar online och kan spara produkter man är intresserad av för
   att jämföra senare.
"""

# === HÄR IMPORTERAR VI ALLT VI BEHÖVER ===
# Vi använder tkinter för att göra fönster och knappar
# messagebox gör så vi kan visa popupfönster
# simpledialog låter användaren skriva in saker i popupfönster
# json behövs för att spara information i filer
# os hjälper oss att hantera filer och mappar
import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os
from typing import List, Dict

# === VIKTIGA SAKER SOM INTE ÄNDRAS ===
# Här bestämmer vi var våra filer ska sparas
DATA_FILE = "data/products.json"  # Här sparas alla datorer
FAVORITES_FILE = "data/favorites.json"  # Här sparas favoriterna

# === STARTDATORER ===
# Här är några exempel på datorer som finns med från början
INITIAL_PRODUCTS = [
    {"model": "Inspiron 15", "manufacturer": "Dell", "serial_number": "12345", "price": 4590},
    {"model": "MacBook Pro", "manufacturer": "Apple", "serial_number": "67890", "price": 8990},
    {"model": "Pavilion 14", "manufacturer": "HP", "serial_number": "54321", "price": 5990},
    {"model": "ThinkPad X1", "manufacturer": "Lenovo", "serial_number": "98765", "price": 7995},
    {"model": "Personal Pc", "manufacturer": "Asus", "serial_number": "54158", "price": 15990},
    {"model": "Infinity A", "manufacturer": "Msi", "serial_number": "56565", "price": 23000},
    {"model": "Aspire Inspire", "manufacturer": "Acer", "serial_number": "83568", "price": 9990}
]

# === DATOR KLASSEN ===
class Dator:
    """
    Klassen som representerar en dator i vårt system.
    
    Varje dator har:
    - En modell (t.ex. "MacBook Pro")
    - En tillverkare (t.ex. "Apple")
    - Ett serienummer (unikt för varje dator)
    - Ett pris (i kronor)
    """
    def __init__(self, model: str, manufacturer: str, serial_number: str, price: float):
        """Skapar en ny dator med grundläggande information"""
        self.model = model
        self.manufacturer = manufacturer
        self.serial_number = serial_number
        self.price = price
    
    def to_dict(self) -> Dict:
        """Konverterar datorobjektet till ett dictionary för JSON-lagring"""
        return {
            "model": self.model,
            "manufacturer": self.manufacturer,
            "serial_number": self.serial_number,
            "price": self.price
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Dator':
        """Skapar ett datorobjekt från ett dictionary"""
        return cls( # cls använder man för att göra metoden mer generell och återanvändbar för eventuella subklasser.
            model=data["model"],
            manufacturer=data["manufacturer"],
            serial_number=data["serial_number"],
            price=data["price"]
        )

# === PRODUCT REPOSITORY KLASSEN ===
class ProductRepository:
    """
    Repository-klass för att hantera datalagring.
    
    Denna klass följer repository pattern och hanterar all interaktion
    med JSON-filer för att:
    - Läsa datorer från fil
    - Spara datorer till fil
    - Hantera favoritlistan
    """
    def __init__(self, data_file: str, favorites_file: str):
     """
   Startar upp repository:
   - data_file: Var datorerna ska sparas
   - favorites_file: Var favoriterna ska sparas
   Skapar också datamappen om den inte finns
   """
     self.data_file = data_file  # Sparar sökväg till datafilen
     self.favorites_file = favorites_file  # Sparar sökväg till favoritfilen  
     self.check_make_folder()  # Skapar datamappen om den inte finns
     
    
    def check_make_folder(self):
        """Kollar om datamappen finns, skapar den om den saknas"""
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
   
    def load_computers(self) -> List[Dator]:
        """
        Läser in datorer från JSON-filen:
        - Öppnar filen och läser data
        - Omvandlar JSON till Dator-objekt  
        - Om filen saknas, skapar ny med startdatorer
        """
        try:
            with open(self.data_file, 'r') as file:
                data = json.load(file)
                return [Dator.from_dict(item) for item in data]
        except FileNotFoundError:
         self.save_computers([Dator.from_dict(item) for item in INITIAL_PRODUCTS])
        return [Dator.from_dict(item) for item in INITIAL_PRODUCTS]

    def save_computers(self, computers: List[Dator]):
        """
        Sparar datorer till JSON-fil:
        - Skapar mappen om den saknas
        - Konverterar Dator-objekt till dictionaries
        - Sparar som JSON
        """
        self.check_make_folder()
        try:
            with open(self.data_file, 'w') as file:
                data = [computer.to_dict() for computer in computers]
                json.dump(data, file, indent=4)
        except Exception as e:
            print(f"Fel vid sparande av datorer: {e}")

    def load_favorites(self) -> List[Dator]:
        """
        Läser in favoriter från JSON-fil:
        - Öppnar filen och läser data
        - Omvandlar JSON till Dator-objekt
        - Om filen saknas, returnerar tom lista
        """
        try:
            with open(self.favorites_file, 'r') as file:
                data = json.load(file)
                return [Dator.from_dict(item) for item in data]
        except FileNotFoundError:
             return []

    def save_favorites(self, favorites: List[Dator]):

        """
        Sparar favoriter till JSON-fil:
        - Kollar att mappen finns
        - Konverterar favorit-objekt till dictionaries
        - Sparar till JSON-fil med snygg formatering (indent=4)
        - Skriver ut felmeddelande om något går fel
        """
        self.check_make_folder()
        try:
            with open(self.favorites_file, 'w') as file:
                data = [favorite.to_dict() for favorite in favorites]
            json.dump(data, file, indent=4)
        except Exception as e:
            print(f"Fel vid sparande av favoriter: {e}")

# === PRODUKTKATALOG KLASSEN ===
class Produktkatalog:
   def __init__(self):
       self.repository = ProductRepository(DATA_FILE, FAVORITES_FILE)
       self.computers = self.repository.load_computers()
       self.favorites = self.repository.load_favorites()

   def list_all_computers(self):
       if not self.computers:
           messagebox.showinfo("Inga datorer", "Det finns inga datorer i systemet just nu.")
           return
           
       computers_info = "\n".join([
           f"Modell: {computer.model}, Tillverkare: {computer.manufacturer}, "
           f"Serienummer: {computer.serial_number}, Pris: {computer.price} kr"
           for computer in self.computers
       ])
       
       messagebox.showinfo("Alla datorer", f"Här är alla datorer i systemet:\n\n{computers_info}")

   def add_computer(self):
       try:
           model = simpledialog.askstring("Ny dator", "Vad heter datormodellen?")
           if not model:
               return
           manufacturer = simpledialog.askstring("Ny dator", "Vem har tillverkat datorn?")
           if not manufacturer:
               return
           serial_number = simpledialog.askstring("Ny dator", "Vad har datorn för serienummer?")
           if not serial_number:
               return
           price = simpledialog.askfloat("Ny dator", "Vad kostar datorn?")
           if price is None:
               return

           new_computer = Dator(model, manufacturer, serial_number, price)
           self.computers.append(new_computer)
           self.repository.save_computers(self.computers)
           messagebox.showinfo("Klart!", f"Vi har lagt till {model} i vår lista.")
       
       except ValueError:
           messagebox.showerror("Fel", "Något blev fel när du skrev in informationen. Försök igen!")

   def filter_by_price(self):
       try:
           min_price = simpledialog.askfloat("Filtrera efter pris", "Vad är minsta priset du vill se?")
           if min_price is None:
               return

           max_price = simpledialog.askfloat("Filtrera efter pris", "Vad är högsta priset du vill se?")
           if max_price is None:
               return

           results = [computer for computer in self.computers 
                     if min_price <= computer.price <= max_price]

           if results:
               computers_info = "\n".join([
                   f"Modell: {computer.model}, Tillverkare: {computer.manufacturer}, "
                   f"Serienummer: {computer.serial_number}, Pris: {computer.price} kr"
                   for computer in results
               ])
               messagebox.showinfo("Datorer i din prisklass", 
                                 f"Här är datorerna som passar din budget:\n{computers_info}")
           else:
               messagebox.showinfo("Inga träffar", 
                                 "Tyvärr hittade vi inga datorer i det prisintervallet.")

       except ValueError:
           messagebox.showerror("Fel", "Du måste skriva in ett nummer som pris!")

   def update_prices(self):
       try:
           percentage = simpledialog.askfloat(
               "Ändra priser", 
               "Hur många procent vill du ändra priserna? (Positivt för höjning, negativt för sänkning)"
           )
           
           if percentage is None:
               return

           changes = []
           for computer in self.computers:
               old_price = computer.price
               new_price = round(old_price * (1 + percentage / 100), 2)
               computer.price = new_price
               changes.append(
                   f"{computer.model}: {old_price} kr -> {new_price} kr"
               )
           
           self.repository.save_computers(self.computers)
           messagebox.showinfo("Prisuppdatering", "\n".join(changes))
       
       except ValueError:
           messagebox.showerror("Fel", "Du måste skriva in ett nummer!")

   def search_computer(self):
       search_term = simpledialog.askstring(
           "Sök efter dator", 
           "Vad vill du söka efter? (modell, tillverkare eller serienummer)"
       )
       if not search_term:
           return

       results = [
           computer for computer in self.computers
           if (search_term.lower() in computer.model.lower() or
               search_term.lower() in computer.manufacturer.lower() or
               search_term == computer.serial_number)
       ]

       if results:
           computers_info = "\n".join([
               f"Modell: {computer.model}, Tillverkare: {computer.manufacturer}, "
               f"Serienummer: {computer.serial_number}, Pris: {computer.price} kr"
               for computer in results
           ])
           messagebox.showinfo("Här är vad vi hittade", computers_info)
       else:
           messagebox.showwarning("Ingen träff", 
                               "Tyvärr hittade vi inga datorer som matchade din sökning.")

   def search_by_manufacturer(self, manufacturer: str) -> List[Dator]:
       return [computer for computer in self.computers 
               if manufacturer.lower() == computer.manufacturer.lower()]

   def update_computer(self):
       search_term = simpledialog.askstring(
           "Uppdatera dator", 
           "Vilken dator vill du ändra? (Skriv modell, tillverkare eller serienummer)"
       )
       
       if not search_term:
           return

       for computer in self.computers:
           if (search_term.lower() in computer.model.lower() or
               search_term.lower() in computer.manufacturer.lower() or
               search_term == computer.serial_number):
               
               what_to_update = simpledialog.askstring(
                   "Vad vill du ändra?", 
                   "Välj vad du vill uppdatera:\n1. Modell\n2. Tillverkare\n3. Serienummer\n4. Pris"
               )
               
               if what_to_update == "1":
                   new_value = simpledialog.askstring("Uppdatera", "Skriv in ny modell:")
                   if new_value:
                       computer.model = new_value
                       
               elif what_to_update == "2":
                   new_value = simpledialog.askstring("Uppdatera", "Skriv in ny tillverkare:")
                   if new_value:
                       computer.manufacturer = new_value
                       
               elif what_to_update == "3":
                   new_value = simpledialog.askstring("Uppdatera", "Skriv in nytt serienummer:")
                   if new_value:
                       computer.serial_number = new_value
                       
               elif what_to_update == "4":
                   try:
                       new_value = simpledialog.askfloat("Uppdatera", "Skriv in nytt pris:")
                       if new_value is not None:
                           computer.price = new_value
                           
                   except ValueError:
                       messagebox.showerror("Fel", "Du måste skriva in ett nummer som pris!")
                       return
               else:
                   messagebox.showwarning("Fel val", "Du måste välja 1, 2, 3 eller 4!")
                   return
               
               self.repository.save_computers(self.computers)
               messagebox.showinfo("Klart!", "Informationen har uppdaterats!")
               return
               
       messagebox.showwarning("Hittade inte", 
                           "Vi hittade ingen dator som matchade det du skrev.")

   def delete_computer(self):
       search_term = simpledialog.askstring(
           "Ta bort dator", 
           "Vilken dator vill du ta bort? (Skriv modell, tillverkare eller serienummer)"
       )
       
       if not search_term:
           return

       original_length = len(self.computers)
       filtered_computers = [
           computer for computer in self.computers
           if not (
               search_term.lower() in computer.model.lower() or
               search_term.lower() in computer.manufacturer.lower() or
               search_term == computer.serial_number
           )
       ]
       
       if len(filtered_computers) < original_length:
           if messagebox.askyesno("Bekräfta", 
                               "Är du säker på att du vill ta bort den här datorn?"):
               self.computers = filtered_computers
               self.repository.save_computers(self.computers)
               messagebox.showinfo("Klart!", "Datorn har tagits bort från systemet.")
       else:
           messagebox.showwarning("Hittade inte", 
                               "Vi hittade ingen dator som matchade det du skrev.")

   def add_to_favorites(self):
       search_term = simpledialog.askstring(
           "Lägg till i favoriter", 
           "Vilken dator vill du lägga till? (Skriv modell, tillverkare eller serienummer)"
       )
       
       if not search_term:
           return
       
       for computer in self.computers:
           if (search_term.lower() in computer.model.lower() or
               search_term.lower() in computer.manufacturer.lower() or
               search_term == computer.serial_number):
               
               if computer not in self.favorites:
                   self.favorites.append(computer)
                   self.repository.save_favorites(self.favorites)
                   messagebox.showinfo("Klart!", 
                                   f"Vi har lagt till {computer.model} i dina favoriter.")
               else:
                   messagebox.showwarning("Redan sparad", 
                                       f"{computer.model} finns redan i dina favoriter.")
               return
       
       messagebox.showwarning("Hittade inte", 
                           "Vi hittade tyvärr ingen dator som matchade det du skrev.")

   def show_favorites(self):
       if not self.favorites:
           messagebox.showinfo("Inga favoriter", "Du har inga sparade favoriter än.")
           return
           
       favorites_info = "\n".join([
           f"Modell: {computer.model}, Tillverkare: {computer.manufacturer}, "
           f"Pris: {computer.price} kr"
           for computer in self.favorites
       ])
       
       messagebox.showinfo("Dina favoriter", 
                       f"Här är dina sparade favoriter:\n\n{favorites_info}")

   def remove_from_favorites(self):
       if not self.favorites:
           messagebox.showinfo("Inga favoriter", 
                           "Du har inga sparade favoriter att ta bort.")
           return
           
       search_term = simpledialog.askstring(
           "Ta bort från favoriter", 
           "Vilken dator vill du ta bort? (Skriv modell eller tillverkare)"
       )
       
       if not search_term:
           return

       original_length = len(self.favorites)
       filtered_favorites = [
           computer for computer in self.favorites
           if not (
               search_term.lower() in computer.model.lower() or
               search_term.lower() in computer.manufacturer.lower()
           )
       ]
       
       if len(filtered_favorites) < original_length:
           if messagebox.askyesno("Bekräfta", 
                               "Är du säker på att du vill ta bort den här datorn från dina favoriter?"):
               self.favorites = filtered_favorites
               self.repository.save_favorites(self.favorites)
               messagebox.showinfo("Klart!", "Datorn har tagits bort från dina favoriter.")
       else:
           messagebox.showwarning("Hittade inte", 
                               "Vi hittade ingen dator i dina favoriter som matchade det du skrev.")

# === HUVUDMENYN OCH PROGRAMMETS HJÄRTA ===
def main():
   """
   Huvudfunktionen som kör programmet:
   - Skapar GUI-fönster
   - Startar produktkatalogen
   - Visar huvudmenyn i en loop
   - Hanterar användarval
   - Avslutar när användaren väljer det
   """
   # Skapa och göm huvudfönstret
   root = tk.Tk()
   root.withdraw()
   
   # Starta katalogen
   catalog = Produktkatalog()
   
   # Huvudloop för programmet
   while True:
       # Visa menyn och få användarens val
       choice = simpledialog.askstring(
           "Vad vill du göra?",
           "Välj något av följande:\n"
           "1. Se alla datorer\n"
           "2. Sök efter en speciell dator\n"
           "3. Se datorer från en viss tillverkare\n"
           "4. Lägg till en ny dator\n"
           "5. Ändra information om en dator\n"
           "6. Ta bort en dator\n"
           "7. Hitta datorer inom ett visst prisintervall\n"
           "8. Ändra alla priser på en gång\n"
           "9. Lägg till en dator i favoriter\n"
           "10. Se dina favoritdatorer\n"
           "11. Ta bort en dator från favoriter\n"
           "12. Avsluta programmet\n"
       )

       # Hantera avslut
       if choice is None or choice == "12":
           messagebox.showinfo("Hejdå!", "Tack för att du använde vårt program!")
           break

       # Hantera olika menyval
       if choice == "1":
           catalog.list_all_computers()
       elif choice == "2":
           catalog.search_computer()
       elif choice == "3":
           # Sök efter tillverkare
           manufacturer = simpledialog.askstring("Sök tillverkare", 
                                               "Vilken tillverkare vill du se datorer från?")
           if manufacturer:
               results = catalog.search_by_manufacturer(manufacturer)
               if results:
                   # Visa hittade datorer
                   computers_info = "\n".join([
                       f"Modell: {computer.model}, Tillverkare: {computer.manufacturer}, "
                       f"Serienummer: {computer.serial_number}, Pris: {computer.price} kr"
                       for computer in results
                   ])
                   messagebox.showinfo("Hittade datorer", computers_info)
               else:
                   messagebox.showwarning("Ingen träff", 
                                        "Vi hittade inga datorer från den tillverkaren.")
       elif choice == "4":
           catalog.add_computer()
       elif choice == "5":
           catalog.update_computer()
       elif choice == "6":
           catalog.delete_computer()
       elif choice == "7":
           catalog.filter_by_price()
       elif choice == "8":
           catalog.update_prices()
       elif choice == "9":
           catalog.add_to_favorites()
       elif choice == "10":
           catalog.show_favorites()
       elif choice == "11":
           catalog.remove_from_favorites()
       else:
           messagebox.showwarning("Oops!", "Du måste välja ett nummer mellan 1 och 12!")
           
   # Stäng programmet
   root.destroy()

# Starta programmet om filen körs direkt
if __name__ == "__main__":
   main()
   tk.mainloop()  # Håll GUI:t igång