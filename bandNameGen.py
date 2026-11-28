def bandNameGenerator():
    def greet():
        print("Hello, I am the band name generator!")
    greet()
    cityName=input("Enter a city name:\n")
    petName=input("Enter a pet name:\n")
    bandName= cityName + " " + petName
    print("Your Band name could be: " + bandName)

bandNameGenerator()

