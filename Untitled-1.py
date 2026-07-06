print() -> wykonalna
input() -> podawanie wartości do zmiennej


Zmienne:
    1. string #-> przechowuje ciąg znaków (Standardowa zmienna w przypadku wartośći tekstowej)
        " ",' ',""" """
    2. integer #-> liczba całkowita (sstandardowa zmienna w przypadku wartości liczbowej)

    3. float #-> liczby niecałkowite (wartości po przecinku)

    4. boolean #-> True lub False

#Zmienne nie mogą zawierać spacji, zazwyczaj w zapisie zmiennej stosujemy _

Zmiana zmiennej np na integer:
    x = int(x)
   # Można zmienić typ zmiennej odrazu przed inputem np: 
        x - int(input(wartość zmiennej)) #-> zmienia od razu zmienną z deafult (string) na integer
#Aby sprawdzić typ zmiennej:
    print(type(x))

Działania matematyczne:
    x + y  #(Dodawanie)
    x - y  #(Odejmowanie)
    x * y  #(Mnożenie)
    x /  y #(Dzielenie)
    x // y #(Dzielenie jeśli chcemy otrzymać liczbę całkowitą)
    x ** y #(Potęgowanie)
    x % y  #(Reszta z dzielenia)


Operatory:
    x = 5
    y = 6
    #Równości ->
     print(x == y) #-> False
    #Różności -> 
     print(x != y) #-> True
    #Większości -> 
     print(x > y) #-> False
    #Mniejszości -> 
     print(x < y) #-> True
    #Większa lub równa -> 
     print(x >= y) #-> False
    #Mniejsza lub równa -> 
     print(x <= y) #-> True

Operatory logiczne:
    and #-> wszystkie warunki muszą zostać spełnione, żeby dać True
    or #-> Przynajmniej jeden warunek musi zostać spełniony, żeny dać False
    x = 3
    y = 2
    print(x > y and y == 2) # -> True
    print(x > y and y != 2) # -> False
    print(x > y or y != 2) # -> True
    print(x > y or y == 2) # -> True

Instrukcje warunkowe:
    if # -> "Jeżeli"
    else # -> W innym przypadku niż "if"
    elif # -> Jeżeli jest więcej niż jeden warunek a jden warunek jest spełełniany

        wiek = int(input("Podaj wiek: "))
        if wiek >= 21:
            print("Możesz kupić piwo w Stanach i Polsce")
        elif wiek >= 18:
            print("Możesz kupić piwo tylko w Polsce")
        else:
            print("Jeszcze za wcześnie")

Pętle:
    while # -> wykonuje się dopóki spełniony jest dany warunek
        n = 1
        while n <= 10:
            print(n)
            n *= 2

    for # -> Pętla for (w połączeniu z funkcją range) - służy do powtarzania kodu dla kolejnych liczb w określonym zakresie
        for i in range(2, 9, 2): # pierwsza wartość to pozycja od której zaczyna się wyliczanie (w tym przypadku "1" bo jest drugą liczbą w kolejności po "0"),
                                # druga wartość to wartości w jakich operujemy,
                                # trzecia wartość to o ile chcemy zwiększać nasze wyliczenie w tym przypadku zwiększamy o 2 więc wartości jakie zostaną pokazane to 2 4 6 8
            print(i) # zaczynamy liczyć od 0

Zakończenie pętli:
    'break' # zatrzymuje działanie pętli
        for i in range(2, 10, 2):
            if i == 6: #jeżeli warunek zostanie spełniony, pętla zatrzyma się nie podając wartości warunku
                break
            print(i) #break możemy dać także po princie gdzie pętla zostanie zakończona na warunku

    'continue' # pomija obecne wykonanie pętli
        for i in range(2, 10, 2):
            if i == 6:
                continue
            print(i)

Lista: # zbiór różnych elementów przechowywanych w kolejności, otoczonych kwadratowymi nawiasami [].
 #Listy posiadają indexy, które są liczone od pozycji 0
    lista = [0, 0.5] # Wartości listy
    lista.insert(2, 1.5) # pierwsza pozycja to pozycja na której z kolei chcemy dodać wartość do listy, druga to sama wartość 
                        # jeżeli na danej pozycji będzie już wartość, wymusimy tym przesunięcie jej na kolejną pozycję wstawiająć insertowaną przez nas wartość
    print(lista[1]) # w nawiasie [] podajemy numer indeksu jaki chcemy wyświetlić, bez tego wyświetlona zostanie cała lista
                    # jeżeli w nawiasie podamy wartość minusową, zostanie wyświetlona pozycja z listy liczona od końca
# przez listy możemy przejśc pętlami np. "for"

    lista = [0, 0.5, "tak" 2, 8, 5]
    lista2 = ["nie", 7, "nie wiem"]

    lista3 = lista + lista2 # łączymy ze sobą listy
    lista.sort() # sortujemy indexy w liście
    lista.sort(reverse = True) # sortujemy indexy w kolejności od końca

    lista.remove(0.5) # usuwamy wartość z listy nie podajemy indexu
    lista.pop(1) #usuwamy index, w tym przypadku "0.5", podając indexy ujemne tak jak poprzednio działamy na indexach licząc od końca
    lista.clear() #"czyścimy" całą listę
        for element in lista: # deklarujemy pętlą indexy z listy po czym je wyświetlamy
            print(element)

Wycinki list:
    lista1 = [0, 1, 2, 3, 4, 5]
    lista2 = lista1[1:4:2] # wycinamy indexy z listy, pierwsza wartość to index początkowy, druga to końcowy
                         # jeżeli chcemy wyciąć całą listę zostawiamy tylko ":"
                         # trzeci argument to przeskok, co który index ma być wyświetlany
    print(lista2)


        wylosowana = 14
        moje = [1, 2, 10, 14]
        print(wylosowana in moje) #sprawdzamy czy dana liczba znajduje się na liście


Zbiór # kolekcja unikalnych i nieuporządkowanych elementów. Może zawierać różne typy danych, takie jak liczby, napisy lub inne obiekty, i jest reprezentowany przez nawiasy klamrowe {}.

        zbiór = set() #tworzymy pusty zbiór
        zbiór.add(1)  #dodajemy element do zbioru'
        zbiór.add("tak")
        zbiór.remove(1) #usuwamy element ze zbioru
        print(zbiór)
    # Wartości w zbiorach nie są indexami

    zbiór1 = {1, 2, 4}
    zbiór2 = {1, 4, 5, 6}
    zbiór3 = zbiór1.union(zbiór2) #łączymy zbiór 1 ze zbiorem 2 w zbiór 3, elementy które się powtarzają nie są powielane
        for element in zbiór3: #wyciągamy pętlą elementy ze zbiorów
            print(element)


    zbior1 = {1, 2, 4}
    lista1 = [1, 2, 3, 4, 5]
    lista1.extend(zbiór1) #dodajemy zbiór do listy, w tym przypadku elementy są powielane
        for element in lista1:
            print(element)


Krotka # uporządkowana i niezmienna struktura danych, której elementy mogą być różnych typów. Krotka jest reprezentowana przez nawiasy okrągłe ().

    krotka = (1, 2, "tak", 1)
    print(krotka[0]) #sprawdzamy co znajduje się na pozycji 0 w krotce
    print(1 in krotka) #sprawdzamy czy wartość "1" znajduje się w krotce
    print(1 not in krotka) #sprawdzamy czy wartość "1" NIE znajduje się w krotce
    print(krotka.count(1)) #sprawdzamy ile razy dana wartość pojawiła się w krotce
    print(krotka[1:-1]) #pokazuje nam elementy od pozycji 1 do ostatniej


Słownik # struktura danych, która przechowuje pary klucz : wartość, umożliwiając szybkie odnajdywanie wartości na podstawie unikalnych kluczy.
            #Python puste nawiasy klamrowe traktuje jako słownik
 słownik = {"Jan": "jan.kowalski@gmail.com", #klucz od wartości oddziela :
            "Robert": "robertlewandowski@wp.pl",
            "Hubert": "umbertoormano@onet.com"}

    print(słownik["Jan"]) #wyświetlamy wartość pod kluczem "Jan"
    
    słownik["Jan"] = "jan.niekowalski@gmail.com" #zmiana watrości w danym kluczu
    print(słownik["Jan"]) #wyświetlamy zmienioną wartość w kluczu "Jan"

    for klucz in słownik.keys(): #wyświetlamy pętlą for "klucze" w słowniku
        print(klucz) # w tym przypadku wyda nam "Jan" "Robert" i "Hubert"
        print(słownik[klucz]) #w tym przypadku pętla wydaje nam wartości kluczy

    for wartość in słownik.values(): #taką pętlę stosujemy jeżeli chcemy zobaczyć od razu wartości
        print(wartość) 

    for klucz, wartość in słownik.items():
        print(klucz + " : " + wartość) #wyświetlamy klucze i wartości
    

    print(słownik.get("Robert")) #wyświetlamy wartość w kluczu "Robert" bez użycia pętli
    print(słownik["Andrzej"]) #w tym przypadku przy sprawdzaniu nieistniejącego klucza dostaniemy error
    print(słownik.get("Andrzej")) #w tym przypadku przy sprawdzaniu nieistniejącego klucza dostaniemy none

    print(słownik.pop("Jan")) #usuwamy wartość ze słownika, przy czym zwróci wartość usuwanego klucza
    print(słownik) # pokaże klucze i wartości bez usuniętego klucza

    słownik["Andrzej"] = "andrzej.nowak@o2.com" #dodajewmy do słownika nowy klucz z wartością
    słownik.update({"Andrzej": "andrzej.nowak@o2.com"}) # drugi sposób na dodanie klucza z wartością

    słownik.clear() #czyścimy słownik

    print("Jan" in słownik) # sprawdzamy czy dany klucz znajduje się w słowniku, nie działa w przypadku wartości
    print("jan.niekowalski@gmail.com" in słownik.values()) #sprawdzamy czy dana wartość znajduje się w słowniku można użyć także "not in"




Operacje na ciągach znaków:

    imie = "Jan"
    nazwisko = "Kowalski"
    imię_i_nazwisko = imie + " " + nazwisko # jeżeli łączymy dwie zmienne poza finkcją print
    print(imie, nazwisko) #wyświetlamy dwie zmienne
       
    print(imie * 3) #na stringach możemy przeprowadzać operacje matematyczne, w tym przypadku wyświetlamy go 3 razy

    print(imie, nazwisko, sep="*", end="koniec linii") # sep -> separator, end -> wartość na końcu linii
    print("jan \nkowalski") # \n -> oddzielenie wartości w nowej linijce
       

Podobieństwo stringów do list:

    liczby = "1234"
    print(len(liczby)) # len -> wyświetlamy "długość", czyt. ile znaków znajduje się w stringu
                        # ze stringów tak jak w listach możemy tworzyć wycinki, podawać indexy oraz używać do tego pętli oraz sprawdzać czy dana wartość znajduje się w stringu


    liczby = "12341"
    print(liczby.count("1")) #"liczymy" ile razy dana wartość znajduje się w stringu

    #każdy znak jest osobnym elementem w stringu
    dni_tygodnia = "poniedziałek wtorek środa czwartek piątek sobota niedziela"
    dni_tygodnia = dni_tygodnia.split(" ") #tworzymy listę ze stringa, gdzie separatorem wartości jest " " spacja
    dni_tygodnia = "-".join(dni_tygodnia) #łączymy elementy znakiem "-", czyt. zamieniamy " " na "-"
    print(dni_tygodnia)



    imię = input("Podaj imię: ")
    print(imię.capitalize()) #po podaniu wartości, zawsze zamienia pierwszą literę na wielką, pozostałe zostają małe
    print(imię.title()) # zamienia pierwsze litery każdego słowa na wielkie
    print(imię.upper()) # zamienia wszystkie wpisywane litery na wielkie
    print(imię.lower()) # zamienia wszystkie wpisywane litery na małe

    imię = input("Podaj imię: ")
    if imię.endswith("a"): #sprawdzamy czy wpisywana watrość stringa kończy się na dany znak, analogicznie sprawdzamy czy zaczyna się daną literą string.startswith()
        print("Najpewniej jesteś kobietą")
    else:
        print("Najpewniej jesteś mężczyzną")


    nr_tel = input("Podaj numer telefonu: ")
    if "-" in nr_tel:   #sprawdzamy czy użytkownik wpisuje daną wartość
        nr_tel = nr_tel.replace("-","") #zamieniamy daną wartość na inną
        nr_tel = nr_tel.strip() #usuwamy nieporządane wartości na początku i końcu, spacja jest domyślnym argumentem
        nr_tel = nr_tel.lstrip() #usuwa wartości tylko z lewej strony
        nr_tel = nr_tel.rstrip() #usuwa wartości tylko z prawej strony
    print(nr_tel)


Sprawdzanie stringów:
# liter alfabetu
    print("abc".isalpha()) # -> True
    print("a12".isalpha()) # -> False

# znaków alfanumerycznych - litery i liczby
    print("a12".isalnum()) # -> True
    print("a12.".isalnum()) # -> False
# cyfr
    print("123".isnumeric()) # -> True
    print("-123.45".isnumeric()) # -> False
# spacji
    print(" ".isspace()) # -> True
    print("        .      ".isspace()) # -> False



Funkcje # fragmenty kodu odpowiedzialne za wykonanie określonego zadania. Kod wewnątrz funkcji pozostaje nieużywany,
          #dopóki funkcja nie zostanie wywołana. Możemy wielokrotnie wywoływać tę samą funkcję z różnymi danymi, co pozwala nam uniknąć powtarzania tych samych kroków i uprościć nasz program.

def funkcja(napis): #definiowanie funkcji
    print(napis)

funkcja(" coś wyświetlam ")

def dodaj(a, b): #definiujemy funkcję
    print(a + b) #

dodaj(1, 2) #jeżeli funkcja przyjumje 2 argumenty, to 2 argumenty musimy podać na wyjściu
    

def dodaj(*args): #fukcję args możemy używać jak krotki
    print(args)
dodaj(0, 1, 2)